"""Restore the reference-parity fixtures this archive links instead of ships.

JSS uploads are limited to 50 MB, so the archive leaves out the
reference-parity fixtures that no reproduction step of the article reads
(see ``replication/EXTERNAL-FIXTURES.md``). ``replication/external_fixtures.json``
lists each one with its SHA-256. This script takes them from the
source release and writes only the listed files, each checked against its
hash. It needs nothing beyond the Python standard library.

    python replication/fetch_external_fixtures.py               # download the release commit's tarball
    python replication/fetch_external_fixtures.py --tarball F   # a tarball already on disk
    python replication/fetch_external_fixtures.py --source DIR  # a checkout of the release
    python replication/fetch_external_fixtures.py --check       # verify what is present
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
MANIFEST = HERE / "external_fixtures.json"
#: The archive root: ``Paper-JSS/replication/`` sits two levels below it.
ROOT = HERE.parents[1]
PREFIX = "tests/"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _load() -> dict:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for item in manifest["files"]:
        rel = PurePosixPath(item["path"])
        # Write nowhere but tests/, whatever the list says.
        if not item["path"].startswith(PREFIX) or ".." in rel.parts or rel.is_absolute():
            raise SystemExit(f"FAIL -- refusing manifest path {item['path']!r}")
    return manifest


def _write(item: dict, data: bytes) -> bool:
    if _sha256(data) != item["sha256"]:
        print(f"FAIL -- SHA-256 mismatch: {item['path']}")
        return False
    target = ROOT / item["path"]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return True


def _from_source(manifest: dict, source: Path) -> tuple[int, list[str]]:
    written, failed = 0, []
    for item in manifest["files"]:
        path = source / item["path"]
        if not path.is_file():
            failed.append(item["path"])
            continue
        if _write(item, path.read_bytes()):
            written += 1
        else:
            failed.append(item["path"])
    return written, failed


def _from_tarball(manifest: dict, tarball: Path) -> tuple[int, list[str]]:
    wanted = {item["path"]: item for item in manifest["files"]}
    written, failed = 0, []
    with tarfile.open(tarball, "r:*") as tf:
        for member in tf:
            if not member.isfile():
                continue
            # GitHub tarballs put everything under one top directory.
            parts = PurePosixPath(member.name).parts
            rel = "/".join(parts[1:])
            item = wanted.pop(rel, None)
            if item is None:
                continue
            fh = tf.extractfile(member)
            if fh is None or not _write(item, fh.read()):
                failed.append(rel)
            else:
                written += 1
    failed.extend(sorted(wanted))
    return written, failed


def _download(url: str, dest: Path) -> None:
    print(f"Downloading {url}")
    request = urllib.request.Request(url, headers={"User-Agent": "statspai-jss-replication"})
    with urllib.request.urlopen(request, timeout=600) as resp, dest.open("wb") as out:
        shutil.copyfileobj(resp, out)


def _check(manifest: dict) -> list[str]:
    bad = []
    for item in manifest["files"]:
        path = ROOT / item["path"]
        if not path.is_file() or _sha256(path.read_bytes()) != item["sha256"]:
            bad.append(item["path"])
    return bad


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    group = ap.add_mutually_exclusive_group()
    group.add_argument("--tarball", type=Path, help="a source tarball of the release")
    group.add_argument("--source", type=Path, help="a checkout of the release")
    group.add_argument("--check", action="store_true",
                       help="report whether every listed file is present and intact")
    ap.add_argument("--url", help="override the tarball URL in the manifest")
    args = ap.parse_args()

    manifest = _load()
    n = manifest["linked_file_count"]
    if args.check:
        bad = _check(manifest)
        print(f"{n - len(bad)} of {n} linked fixtures present and intact")
        return 1 if bad else 0
    if args.source is not None:
        written, failed = _from_source(manifest, args.source.resolve())
    elif args.tarball is not None:
        written, failed = _from_tarball(manifest, args.tarball.resolve())
    else:
        with tempfile.TemporaryDirectory() as tmp:
            tarball = Path(tmp) / "source.tar.gz"
            _download(args.url or manifest["source_tarball_url"], tarball)
            written, failed = _from_tarball(manifest, tarball)
    print(f"{written} of {n} linked fixtures written, each SHA-256 checked")
    if failed:
        print(f"FAIL -- {len(failed)} missing or mismatched, first: {failed[:5]}")
        return 1
    print("OK -- the reference-parity suite can now run: python -m pytest tests/reference_parity -q")
    return 0


if __name__ == "__main__":
    sys.exit(main())
