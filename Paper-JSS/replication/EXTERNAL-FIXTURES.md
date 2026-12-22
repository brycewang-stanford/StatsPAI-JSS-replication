# Reference-parity fixtures not included in this archive

JSS accepts uploads of at most 50 MB. This archive therefore leaves out
952 data files of the test suite, 43.2 MiB
uncompressed. The reproduction steps of the article need none of them:

- 942 of the 3,020 files under
  `tests/reference_parity/_fixtures/`, inputs and reference outputs of parity
  tests that nothing in the article's evidence chain runs;
- 2 Stata `.dta` inputs there, a format the archive
  does not carry (the staggered SDID tests read them);
- 8 data files the suite reads from elsewhere under `tests/`.

We traced file access while running Tier 1, `--recompute parity-py`,
`--recompute provenance`, the tests the manuscript cites, and the
172 tests that `sp.validation_scope` cites as configuration-level
evidence. The trace is in `replication/results/fixture_read_trace.json`.
The archive includes every CSV, JSON or gzip fixture that any of these runs
opened, matched by a glob or listed. It also includes every fixture whose
name appears in another file of the archive.

`replication/external_fixtures.json` lists each omitted file with its size and
SHA-256. They are restored from the source of release
1.61.0 (commit `3845f06a4`, included in tag
`v1.61.0`). Run

```bash
cd Paper-JSS
../.venv/bin/python replication/fetch_external_fixtures.py
```

The script downloads `https://github.com/brycewang-stanford/StatsPAI/archive/3845f06a4c94b8bdbe4046a11a094cb4b59699a1.tar.gz`,
writes only the listed files, and fails if any hash differs. With a local
copy of the release, pass `--tarball FILE` (the tarball above) or
`--source DIR` (a checkout of the release) instead. Afterwards the whole
reference-parity suite runs from the archive with
`python -m pytest tests/reference_parity -q`. One of its tests,
`test_hdfe_fit_stats_reghdfe.py::test_unicode_column_names_parse`, fails
there by construction: the archive transliterates its source files to ASCII,
so the Unicode column names that test parses are no longer in it.
