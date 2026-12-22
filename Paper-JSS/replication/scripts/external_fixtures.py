"""Which reference-parity fixtures the JSS archive carries, and which it links.

JSS accepts uploads of at most 50 MB and asks authors to replace a larger
supplementary file with download instructions and a link. The package's
reference-parity fixtures (``tests/reference_parity/_fixtures``) grew past
that limit on their own: about 32 MiB of the archive at 1.61.0. Most of them
back unit-level evidence for functions the article does not study, and no
step of the article's reproduction reads them.

This script splits the fixtures in two.

*Kept in the archive* is every fixture that any of the following reads or
names:

1. the article's reproduction paths, observed rather than assumed: Tier 1
   (``replication/reproduce.py``), ``--recompute parity-py`` and
   ``--recompute provenance`` run under a Python audit hook that logs each
   fixture opened, globbed or listed (``fixture_read_trace.json``), plus the
   reference-parity tests the manuscript cites by path and every test the
   configuration map of ``sp.validation_scope`` cites as evidence;
2. any file of the archive outside ``tests/reference_parity``, by file name
   (the manuscript, the replication scripts and results, ``src/``,
   the Track A/B/C trees);
3. the sources of the traced tests and of the forest-seed generators, by
   file name (an existence check opens nothing, so the trace alone would miss
   it).

Generator scripts and every non-data file stay too. *Linked* is every other
data file (``.csv``, ``.json``, ``.gz``): ``external_fixtures.json`` records
its path, size and SHA-256, and ``replication/fetch_external_fixtures.py``
restores it from the tagged source release and checks each hash.

Usage::

    python replication/scripts/external_fixtures.py --trace LOG [LOG ...]
    python replication/scripts/external_fixtures.py          # rebuild from the stored trace
    python replication/scripts/external_fixtures.py --check  # verify, write nothing
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from _paths import PAPER_ROOT, release_version, statspai_root  # noqa: E402

ROOT = statspai_root()
FIXTURES = ROOT / "tests" / "reference_parity" / "_fixtures"
REPLICATION = PAPER_ROOT / "replication"
MANIFEST = REPLICATION / "external_fixtures.json"
TRACE = REPLICATION / "results" / "fixture_read_trace.json"
INSTRUCTIONS = REPLICATION / "EXTERNAL-FIXTURES.md"
REPO_URL = "https://github.com/brycewang-stanford/StatsPAI"

#: Only data files move out; scripts, do-files and notes always stay.
DATA_SUFFIXES = {".csv", ".json", ".gz"}

#: Tests the manuscript or the packager names by path, beyond Tier 1.
#: Their reads are in the stored trace; their sources are scanned by name.
TRACED_TESTS = (
    "tests/reference_parity/test_causal_forest_aipw_recovery.py",
    "tests/reference_parity/test_ebalance_weightit_parity.py",
    "tests/reference_parity/test_fect_interflex_cv_parity.py",
    "tests/reference_parity/test_grf_parity.py",
    "tests/reference_parity/test_grf_seed_mc_equivalence.py",
    "tests/reference_parity/test_iv_card_aer_parity.py",
    "tests/reference_parity/test_iv_small_Stata_parity.py",
    "tests/reference_parity/test_scm_recovery.py",
    "tests/reference_parity/test_sunab_event_time_aggregate_parity.py",
    "tests/reference_parity/test_validation_entry_points.py",
)
#: ``--recompute forest-seed`` runs these inside the fixture directory.
FOREST_SEED_GENERATORS = (
    "tests/reference_parity/_fixtures/_generate_grf_seed_mc_py.py",
    "tests/reference_parity/_fixtures/_generate_grf_seed_mc_R.R",
)

#: Files the reference-parity suite reads outside ``_fixtures/`` that the
#: archive does not carry (found by running the suite from an unpacked
#: archive, 2026-12-22). Linked like the fixtures, so the whole suite runs
#: once they are fetched.
SUITE_FILES_OUTSIDE_FIXTURES = (
    "tests/agent_bench/data/wage_gap.csv",
    "tests/fixtures/book_dec05r2_multilevel/schiz.csv",
    "tests/fixtures/book_dec05r2_multilevel/toenail.csv",
    "tests/fixtures/book_dec05r2_multilevel/xtp.csv",
    "tests/fixtures/cs_jackknife/castle.csv",
    "tests/fixtures/cs_jackknife/castle_reference.json",
    "tests/fixtures/divorce_no_fault_panel.csv",
    "tests/fixtures/rcs_aggregation/rcs_panel.csv",
)

#: Files that list every fixture by name without reading any: the data
#: inventory of the archive and the parity evidence index.
INVENTORIES = {
    REPLICATION / "results" / "data_provenance_audit.json",
    REPLICATION / "results" / "data_provenance_audit.md",
    ROOT / "src" / "statspai" / "_parity_index.json",
}

_NAME = re.compile(r"[A-Za-z0-9_.\-/]+\.(?:csv|json|gz)\b")
_TEXT_SUFFIXES = {
    ".py", ".R", ".r", ".do", ".ado", ".sh", ".md", ".tex", ".txt", ".json",
    ".toml", ".yml", ".yaml", ".cfg", ".ini", ".bib", ".csv",
}


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def _fixture_files() -> list[Path]:
    return sorted(p for p in FIXTURES.rglob("*") if p.is_file())


def _read_trace_logs(logs: list[Path]) -> dict:
    """Turn audit-hook logs into fixture paths, glob patterns and listed dirs."""
    opened: set[str] = set()
    patterns: set[str] = set()
    listed: set[str] = set()
    root = str(ROOT.resolve()) + os.sep
    for log in logs:
        for line in log.read_text(encoding="utf-8").splitlines():
            event, _, path = line.partition("\t")
            path = os.path.normpath(path)
            if not path.startswith(root):
                continue
            rel = Path(path[len(root):]).as_posix()
            if event == "glob.glob":
                patterns.add(rel)
            elif event in {"os.listdir", "os.scandir", "os.walk"}:
                listed.add(rel)
            elif (ROOT / rel).is_file():
                opened.add(rel)
    return {
        "opened": sorted(opened),
        "glob_patterns": sorted(patterns),
        "listed_dirs": sorted(listed),
    }


def _traced_keep(trace: dict, files: list[Path]) -> set[str]:
    rels = [_rel(p) for p in files]
    keep = set(trace["opened"])
    for pattern in trace["glob_patterns"]:
        keep.update(r for r in rels if fnmatch.fnmatchcase(r, pattern))
    top = _rel(FIXTURES)
    for d in trace["listed_dirs"]:
        # The fixture directory itself is listed by every glob over it; the
        # glob pattern already says which files that call wanted. A listed
        # subdirectory is kept whole.
        if d == top:
            continue
        keep.update(r for r in rels if r.startswith(d.rstrip("/") + "/"))
    return keep


def _names_in(paths) -> set[str]:
    names: set[str] = set()
    for path in paths:
        if path.suffix not in _TEXT_SUFFIXES or not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for token in _NAME.findall(text):
            names.add(token.rsplit("/", 1)[-1])
    return names


def _archive_text_outside_fixtures() -> list[Path]:
    import jss_submission_package as package  # noqa: WPS433

    candidates = list(package._iter_files(package.PAPER_INCLUDE_DIRS + package.PAPER_INCLUDE_FILES))
    candidates.extend(package._iter_files(package.PAPER_EXTRA_INCLUDE_FILES))
    candidates.extend(package._iter_files(package.ROOT_INCLUDE_DIRS + package.ROOT_INCLUDE_FILES))
    ref = ROOT / "tests" / "reference_parity"
    out = []
    for path in candidates:
        if ref in path.parents:
            continue
        if path in {MANIFEST, TRACE, INSTRUCTIONS} or path in INVENTORIES:
            continue  # lists of every file name, not readers of the files
        if ROOT / "src" / "statspai" / "schemas" in path.parents:
            continue  # the registry export repeats each evidence path
        if package._excluded_before_external(path):
            continue
        out.append(path)
    return out


def scope_tests() -> list[str]:
    """Every test file the ``sp.validation_scope`` configuration map cites."""
    if str(ROOT / "src") not in sys.path:
        sys.path.insert(0, str(ROOT / "src"))
    import importlib

    importlib.import_module("statspai.validation_scope")
    scopes = sys.modules["statspai.validation_scope"].SCOPES
    found: set[str] = set()

    def walk(obj, depth=0):
        if depth > 12:
            return
        if isinstance(obj, str):
            found.update(re.findall(r"tests/[A-Za-z0-9_/.\-]+\.py", obj))
        elif isinstance(obj, dict):
            for k, v in obj.items():
                walk(k, depth + 1)
                walk(v, depth + 1)
        elif isinstance(obj, (list, tuple, set, frozenset)):
            for v in obj:
                walk(v, depth + 1)
        elif hasattr(obj, "__dict__") and not callable(obj):
            walk(vars(obj), depth + 1)

    walk(scopes)
    return sorted(t for t in found if (ROOT / t).is_file())


def _git_tracked(prefix: str) -> set[str]:
    """Paths under ``prefix`` that the release tarball contains (git-tracked)."""
    try:
        out = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "-z", "--", prefix],
            capture_output=True, text=True, check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        # Inside an unpacked archive: the stored manifest is the record.
        stored = json.loads(MANIFEST.read_text(encoding="utf-8"))
        return {i["path"] for i in stored["files"]}
    return {p for p in out.stdout.split("\0") if p}


def _release_commit() -> str:
    """The StatsPAI commit the archive is built from (the release commit).

    The download URL names the commit rather than the tag, so it resolves
    before the tag is pushed and cannot move afterwards. Inside an unpacked
    archive there is no git checkout; the stored manifest then supplies it.
    """
    try:
        out = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True,
        )
        return out.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return json.loads(MANIFEST.read_text(encoding="utf-8"))["source_commit"]


def build(trace: dict) -> dict:
    import jss_submission_package as package  # noqa: WPS433

    files = _fixture_files()
    traced = _traced_keep(trace, files)
    archive_names = _names_in(_archive_text_outside_fixtures())
    source_names = _names_in(
        [ROOT / t for t in TRACED_TESTS]
        + [ROOT / g for g in FOREST_SEED_GENERATORS]
        + [ROOT / t for t in trace.get("test_sources", [])]
    )
    reasons = {"traced": 0, "named_in_archive": 0, "named_in_traced_source": 0,
               "not_data": 0}
    tracked = _git_tracked("tests/reference_parity/_fixtures")
    linked = []
    excluded_by_packager = 0
    for path in files:
        rel = _rel(path)
        if package._excluded_before_external(path):
            # Formats the archive never carries (Stata .dta inputs, for
            # instance). The suite still reads them, so they are linked if
            # the release has them; untracked build litter is skipped.
            if rel in tracked:
                excluded_by_packager += 1
                linked.append(
                    {"path": rel, "bytes": path.stat().st_size, "sha256": _sha256(path)}
                )
            continue
        if path.suffix not in DATA_SUFFIXES:
            reasons["not_data"] += 1
        elif rel in traced:
            reasons["traced"] += 1
        elif path.name in archive_names:
            reasons["named_in_archive"] += 1
        elif path.name in source_names:
            reasons["named_in_traced_source"] += 1
        else:
            linked.append(
                {"path": rel, "bytes": path.stat().st_size, "sha256": _sha256(path)}
            )
    for rel in SUITE_FILES_OUTSIDE_FIXTURES:
        path = ROOT / rel
        linked.append({"path": rel, "bytes": path.stat().st_size, "sha256": _sha256(path)})
    linked.sort(key=lambda item: item["path"])
    version = release_version()
    commit = _release_commit()
    return {
        "description": (
            "Reference-parity fixtures linked rather than shipped: the JSS "
            "upload limit is 50 MB. No reproduction step of the article reads "
            "them. replication/fetch_external_fixtures.py restores them from "
            "the source release and checks every SHA-256."
        ),
        "statspai_version": version,
        "git_tag": f"v{version}",
        "source_commit": commit,
        "source_tarball_url": f"{REPO_URL}/archive/{commit}.tar.gz",
        "fixture_file_count": len(files),
        "kept_file_count": sum(reasons.values()),
        "kept_reason_counts": reasons,
        "linked_reason_counts": {
            "unread_data": len(linked) - excluded_by_packager
            - len(SUITE_FILES_OUTSIDE_FIXTURES),
            "format_not_shipped": excluded_by_packager,
            "outside_fixtures": len(SUITE_FILES_OUTSIDE_FIXTURES),
        },
        "scope_test_count": len(trace.get("scope_tests", [])),
        "linked_file_count": len(linked),
        "linked_bytes": sum(item["bytes"] for item in linked),
        "files": linked,
    }


def _instructions(manifest: dict) -> str:
    mib = manifest["linked_bytes"] / 2**20
    reasons = manifest["linked_reason_counts"]
    return f"""# Reference-parity fixtures not included in this archive

JSS accepts uploads of at most 50 MB. This archive therefore leaves out
{manifest['linked_file_count']:,} data files of the test suite, {mib:.1f} MiB
uncompressed. The reproduction steps of the article need none of them:

- {reasons['unread_data']:,} of the {manifest['fixture_file_count']:,} files under
  `tests/reference_parity/_fixtures/`, inputs and reference outputs of parity
  tests that nothing in the article's evidence chain runs;
- {reasons['format_not_shipped']} Stata `.dta` inputs there, a format the archive
  does not carry (the staggered SDID tests read them);
- {reasons['outside_fixtures']} data files the suite reads from elsewhere under `tests/`.

We traced file access while running Tier 1, `--recompute parity-py`,
`--recompute provenance`, the tests the manuscript cites, and the
{manifest['scope_test_count']} tests that `sp.validation_scope` cites as configuration-level
evidence. The trace is in `replication/results/fixture_read_trace.json`.
The archive includes every CSV, JSON or gzip fixture that any of these runs
opened, matched by a glob or listed. It also includes every fixture whose
name appears in another file of the archive.

`replication/external_fixtures.json` lists each omitted file with its size and
SHA-256. They are restored from the source of release
{manifest['statspai_version']} (commit `{manifest['source_commit'][:9]}`, included in tag
`{manifest['git_tag']}`). Run

```bash
cd Paper-JSS
../.venv/bin/python replication/fetch_external_fixtures.py
```

The script downloads `{manifest['source_tarball_url']}`,
writes only the listed files, and fails if any hash differs. With a local
copy of the release, pass `--tarball FILE` (the tarball above) or
`--source DIR` (a checkout of the release) instead. Afterwards the whole
reference-parity suite runs from the archive with
`python -m pytest tests/reference_parity -q`. One of its tests,
`test_hdfe_fit_stats_reghdfe.py::test_unicode_column_names_parse`, fails
there by construction: the archive transliterates its source files to ASCII,
so the Unicode column names that test parses are no longer in it.
"""


def check(manifest: dict, trace: dict) -> list[str]:
    failures = []
    stored = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else None
    if stored is None:
        return [f"missing {MANIFEST.relative_to(PAPER_ROOT)}"]
    if stored != manifest:
        a = {i["path"]: i["sha256"] for i in stored.get("files", [])}
        b = {i["path"]: i["sha256"] for i in manifest["files"]}
        extra = sorted(set(a) - set(b))
        new = sorted(set(b) - set(a))
        changed = sorted(p for p in set(a) & set(b) if a[p] != b[p])
        failures.append(
            "external_fixtures.json is stale: "
            f"{len(extra)} listed but now kept, {len(new)} new, "
            f"{len(changed)} hashes changed; first: {(extra + new + changed)[:5]}"
        )
    if INSTRUCTIONS.exists() and INSTRUCTIONS.read_text(encoding="utf-8") != _instructions(manifest):
        failures.append("EXTERNAL-FIXTURES.md is stale")
    traced = set(trace["opened"])
    # A format the archive never carries (.dta) is linked even when read.
    leaked = sorted(
        traced
        & {i["path"] for i in manifest["files"] if Path(i["path"]).suffix in DATA_SUFFIXES}
    )
    if leaked:
        failures.append(f"traced fixtures would be linked, not shipped: {leaked[:5]}")
    return failures


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--trace", nargs="+", type=Path,
                    help="audit-hook logs to store as the new fixture read trace")
    ap.add_argument("--check", action="store_true", help="verify, write nothing")
    args = ap.parse_args()

    if args.trace:
        trace = _read_trace_logs(args.trace)
        trace["scope_tests"] = scope_tests()
        trace["test_sources"] = sorted(set(TRACED_TESTS) | set(trace["scope_tests"]))
        trace["traced_paths"] = [
            "replication/reproduce.py --tier 1",
            "replication/reproduce.py --recompute parity-py",
            "replication/reproduce.py --recompute provenance",
            "pytest on the manuscript-cited reference-parity tests",
            "pytest on every test the sp.validation_scope configuration map cites",
        ]
        trace["statspai_version"] = release_version()
        TRACE.write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
        print(f"OK -- wrote {TRACE.relative_to(PAPER_ROOT)} "
              f"({len(trace['opened'])} fixtures opened)")
    if not TRACE.exists():
        print(f"FAIL -- no stored trace at {TRACE}; run with --trace first")
        return 1
    trace = json.loads(TRACE.read_text(encoding="utf-8"))
    manifest = build(trace)
    if args.check:
        failures = check(manifest, trace)
        for f in failures:
            print(f"FAIL -- {f}")
        if not failures:
            print(f"OK -- {manifest['linked_file_count']} linked fixtures match the tree")
        return 1 if failures else 0
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    INSTRUCTIONS.write_text(_instructions(manifest), encoding="utf-8")
    print(
        f"OK -- {manifest['kept_file_count']} fixtures kept "
        f"{manifest['kept_reason_counts']}, {manifest['linked_file_count']} linked "
        f"({manifest['linked_bytes'] / 2**20:.1f} MiB)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
