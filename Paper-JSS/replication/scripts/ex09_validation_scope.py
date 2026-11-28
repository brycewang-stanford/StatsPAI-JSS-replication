r"""
StatsPAI JSS replication script -- Section 5.4, scope of the suite fits.

Fits each member of the twelve-estimator suite with its default call, and
a second configuration for some, and records what ``sp.validation_scope``
returns for the point estimate, the standard error and the coverage of the
interval. Nothing here is a parity or coverage result: the table shows
which evidence the package attaches to a fit, read from the fitted object.

Run with:
    python ex09_validation_scope.py            # writes JSON + table
    python ex09_validation_scope.py --pretty   # also prints JSON to stdout
"""
from __future__ import annotations

import argparse
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

import statspai as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
REPO = ROOT.parent
RESULTS_DIR = HERE.parent / "results"
TABLES_DIR = HERE.parent / "tables"

#: Wording of each status in the table.
STATUS_TEX = {
    "reference": "reference",
    "seed_equivalence": "seed equivalence",
    "stochastic_screen": "screen",
    "coverage_simulation": "simulation",
    "disclosure": "disclosure",
    "not_covered": "none",
    None: "---",
}

X = ["exper", "expersq", "black", "south", "smsa"]
COVS = ["age", "educ", "black", "hispanic", "married", "nodegree", "re74", "re75"]


def _data() -> dict[str, pd.DataFrame]:
    rng = np.random.default_rng(20261128)
    n_id, n_t = 60, 10
    panel = pd.DataFrame(
        {"id": np.repeat(np.arange(n_id), n_t), "t": np.tile(np.arange(n_t), n_id)}
    )
    panel["x"] = rng.normal(size=len(panel))
    panel["y"] = panel["x"] + rng.normal(size=len(panel))
    n = 600
    xb = rng.normal(size=(n, 3))
    d = (rng.uniform(size=n) < 1.0 / (1.0 + np.exp(-xb[:, 0]))).astype(int)
    binary = pd.DataFrame(xb, columns=["x1", "x2", "x3"])
    binary["d"] = d
    binary["y"] = d + xb[:, 0] + rng.normal(size=n)
    basque = pd.read_csv(REPO / "tests" / "r_parity" / "data" / "07_scm.csv")
    return {
        "card": sp.datasets.card_1995(),
        "mpdta": sp.datasets.mpdta(),
        "senate": sp.datasets.lee_2008_senate(simulated=False),
        "nsw": sp.datasets.nsw_lalonde(),
        "prop99": sp.datasets.california_prop99(),
        "basque": basque,
        "panel": panel,
        "binary": binary,
    }


def _fits(d: dict[str, pd.DataFrame]) -> list[tuple[str, str, object]]:
    """(estimator, configuration as printed, zero-argument fit)."""
    ols = "lwage ~ educ + " + " + ".join(X)
    iv = "lwage ~ " + " + ".join(X) + " + (educ ~ nearc4)"
    cs = dict(y="lemp", time="year", id="countyreal", g="first_treat")
    rd = dict(y="y", x="x", c=0)
    sdid = dict(
        outcome="cigsale",
        unit="state",
        time="year",
        treated_unit="California",
        treatment_time=1989,
    )
    basque = d["basque"]
    treated = basque.loc[basque["treated"] == 1, "region"].iloc[0]
    return [
        ("sp.regress", "default", lambda: sp.regress(ols, data=d["card"])),
        (
            "sp.regress",
            'vce="hc1"',
            lambda: sp.regress(ols, data=d["card"], vce="hc1"),
        ),
        ("sp.iv", "default", lambda: sp.iv(iv, data=d["card"])),
        (
            "sp.iv",
            'method="liml", vce="hc3"',
            lambda: sp.iv(iv, data=d["card"], method="liml", vce="hc3"),
        ),
        (
            "sp.fast.feols",
            "default",
            lambda: sp.fast.feols("y ~ x | id + t", data=d["panel"]),
        ),
        (
            "sp.callaway_santanna",
            "default",
            lambda: sp.callaway_santanna(d["mpdta"], **cs),
        ),
        (
            "sp.callaway_santanna",
            'estimator="reg"',
            lambda: sp.callaway_santanna(d["mpdta"], **cs, estimator="reg"),
        ),
        (
            "sp.sun_abraham",
            "default",
            lambda: sp.sun_abraham(
                d["mpdta"], y="lemp", g="first_treat", t="year", i="countyreal"
            ),
        ),
        ("sp.rdrobust", "default", lambda: sp.rdrobust(d["senate"], **rd)),
        (
            "sp.rdrobust",
            'kernel="uniform"',
            lambda: sp.rdrobust(d["senate"], **rd, kernel="uniform"),
        ),
        (
            "sp.rddensity",
            "default",
            lambda: sp.rddensity(d["senate"], x="x", c=0),
        ),
        (
            "sp.synth",
            "default",
            lambda: sp.synth(
                basque,
                outcome="gdppc",
                unit="region",
                time="year",
                treatment_time=1970,
                treated_unit=treated,
            ),
        ),
        ("sp.sdid", "default", lambda: sp.sdid(d["prop99"], **sdid)),
        (
            "sp.sdid",
            'se_method="jackknife"',
            lambda: sp.sdid(d["prop99"], **sdid, se_method="jackknife"),
        ),
        (
            "sp.dml",
            'model="plr"',
            lambda: sp.dml(
                d["card"],
                y="lwage",
                treat="educ",
                covariates=X,
                model="plr",
                random_state=42,
            ),
        ),
        (
            "sp.causal_forest",
            "default",
            lambda: sp.causal_forest(
                "y ~ d | x1 + x2 + x3", data=d["binary"], random_state=42
            ),
        ),
        (
            "sp.psm",
            'method="nn"',
            lambda: sp.psm(d["nsw"], y="re78", d="treat", X=COVS, method="nn"),
        ),
    ]


def run() -> list[dict]:
    rows = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for estimator, config, fit in _fits(_data()):
            scope = sp.validation_scope(fit())
            out = scope["outputs"]
            rows.append(
                {
                    "estimator": estimator,
                    "configuration": config,
                    "status": scope["status"],
                    "estimate": out.get("estimate", {}).get("status"),
                    "se": out.get("se", {}).get("status"),
                    "coverage": out.get("coverage", {}).get("status"),
                }
            )
    return rows


def _tex(rows: list[dict]) -> str:
    def code(text: str) -> str:
        return r"\code{" + text.replace("_", r"\_") + "}"

    lines = [
        "% AUTO-GENERATED by replication/scripts/ex09_validation_scope.py",
        r"\begin{tabular}{@{}llllll@{}}",
        r"\toprule",
        r"Fit & Configuration & Status & Estimate & SE & Coverage \\",
        r"\midrule",
    ]
    previous = None
    for row in rows:
        name = "" if row["estimator"] == previous else code(row["estimator"])
        previous = row["estimator"]
        config = (
            row["configuration"]
            if row["configuration"] == "default"
            else code(row["configuration"])
        )
        lines.append(
            f"{name} & {config} & {code(row['status'])} & "
            f"{STATUS_TEX[row['estimate']]} & {STATUS_TEX[row['se']]} & "
            f"{STATUS_TEX[row['coverage']]} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pretty", action="store_true")
    args = parser.parse_args()
    rows = run()
    RESULTS_DIR.mkdir(exist_ok=True)
    TABLES_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / "ex09_validation_scope.json").write_text(
        json.dumps({"statspai_version": sp.__version__, "rows": rows}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    (TABLES_DIR / "ex09_validation_scope.tex").write_text(
        _tex(rows), encoding="utf-8"
    )
    if args.pretty:
        print(json.dumps(rows, indent=2))
    print("OK -- wrote", RESULTS_DIR / "ex09_validation_scope.json")
    print("OK -- wrote", TABLES_DIR / "ex09_validation_scope.tex")


if __name__ == "__main__":
    main()
