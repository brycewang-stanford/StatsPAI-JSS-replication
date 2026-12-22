#!/usr/bin/env python3
"""Generate auditable LaTeX macros for live StatsPAI inventory claims."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:  # _paths.py sits beside this script; importlib loaders do not add the script dir
    sys.path.insert(0, _SCRIPTS_DIR)

from _paths import PAPER_ROOT, statspai_root
from _track_a_grades import is_stochastic_screen

REPO_ROOT = statspai_root()
OUTPUT = PAPER_ROOT / "manuscript" / "generated_claims.tex"


def _claims() -> dict[str, int | str]:
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import stability_audit  # noqa: PLC0415

    sys.path.insert(0, str(PAPER_ROOT / "replication" / "scripts"))
    import agent_interface_audit  # noqa: PLC0415

    sys.path.insert(0, str(REPO_ROOT / "src"))
    import statspai as sp  # noqa: PLC0415

    audit = stability_audit.collect()
    report = sp.validation_report()
    status = report.registry["per_validation_status"]
    breakdown = audit["auto_unbacked_breakdown"]
    schema = agent_interface_audit._schema_quality()
    # The evidence-kind split. `certified` + `validated` sums two claims that
    # answer different questions -- "does StatsPAI agree with R/Stata" and
    # "does StatsPAI recover the right answer" -- and only the first is a
    # parity claim. The manuscript quotes them separately so the smaller
    # claim cannot borrow the larger one's authority.
    parity = sp.parity_summary()
    kinds = parity["by_evidence_kind"]
    strata = parity["denominators"]
    r_modules = report.evidence["r_parity"]["matched_modules"]
    stata_modules = report.evidence["stata_parity"]["modules"]
    return {
        # Printed release number: the manuscript never hard-codes it, so a
        # version bump cannot leave one section naming an older release.
        "StatsPAIVersion": sp.__version__,
        "RegistryTotal": report.registry["total_functions"],
        "RegistryCertified": status["certified"],
        "RegistryValidated": status["validated"],
        "RegistryCertifiedValidated": status["certified"] + status["validated"],
        "RegistryApiStable": status["api_stable"],
        "RegistryExperimental": status["experimental"],
        "RegistryStableHandwritten": audit["totals"]["stable_handwritten"],
        "RegistryAutoUnbacked": audit["parity_coverage"]["unbacked_auto"],
        "RegistryAutoUnbackedClasslike": breakdown["classlike_symbol_count"],
        "RegistryAutoUnbackedFunctionlike": breakdown["functionlike_symbol_count"],
        "RegistryOtherApiEvidence": (
            status["api_stable"] - audit["parity_coverage"]["unbacked_auto"]
        ),
        "AgentCardCount": report.registry["agent_cards"],
        "AgentDefaultCardCount": report.registry["total_functions"] - report.registry["agent_cards"],
        "AgentCardPct": (
            f"{100 * report.registry['agent_cards'] / report.registry['total_functions']:.1f}\\%"
        ),
        "SchemaWithTypedParameter": schema["with_typed_parameter"],
        "SchemaParameterTotal": schema["parameter_total"],
        "SchemaParameterDescribed": schema["parameter_with_description"],
        "SchemaParameterDefault": schema["parameter_with_default"],
        "SchemaParameterEnum": schema["parameter_with_enum"],
        "SchemaParameterDescribedPct": (
            f"{100 * schema['parameter_with_description'] / schema['parameter_total']:.1f}\\%"
        ),
        "SchemaParameterDefaultPct": (
            f"{100 * schema['parameter_with_default'] / schema['parameter_total']:.1f}\\%"
        ),
        "SchemaParameterEnumPct": (
            f"{100 * schema['parameter_with_enum'] / schema['parameter_total']:.1f}\\%"
        ),
        "ParityCrossLanguage": kinds["cross_language"],
        "ParityInternalEvidence": kinds["internal_evidence"],
        "ParityEstimatorTotal": strata["estimator"]["total"],
        "ParityEstimatorCrossLanguage": strata["estimator"]["cross_language"],
        "ParityEstimatorCrossLanguagePct": (
            f"{100 * strata['estimator']['cross_language'] / strata['estimator']['total']:.1f}\\%"
        ),
        "ParityInfraTotal": strata["infrastructure"]["total"],
        "ParityClassTotal": strata["classes"]["total"],
        "RParityModuleCount": r_modules,
        "StataParityModuleCount": stata_modules,
        "NoStataModuleCount": r_modules - stata_modules,
        **_orig_parity_claims(),
        **_track_a_verdict_claims(),
        **_cross_not_certified_claims(),
        **_agent_card_strata_claims(),
        **_scoped_limitation_claims(),
        **_suite_schema_claims(),
        **_estimator_ledger_claims(parity),
    }


#: Ceiling-ledger kinds (scripts/parity_ceiling/*.json) quoted in Section 5,
#: mapped to the macro suffix. The set is closed by
#: tests/test_parity_ceiling_ledger.py; a kind missing here fails loudly below.
_CEILING_KIND_MACROS = {
    "no_reference": "NoReference",
    "not_numeric": "NotNumeric",
    "stochastic": "Stochastic",
    "different_estimand": "DifferentEstimand",
    "python_reference_only": "PythonOnly",
    "reference_unavailable": "Unavailable",
    "blocked": "Blocked",
}


def _estimator_ledger_claims(parity: dict) -> dict[str, int]:
    """Every estimator entry is either compared or carries a recorded reason.

    Section 5 quotes how the estimator entries without a cross-language
    grade split by recorded reason, and how many of the compared ones are a
    seed-replicated equivalence (T3) or use a composed reference. The
    reasons live in ``scripts/parity_ceiling/``; ``sp.parity_summary``
    counts them. The identity asserted below is the ledger's contract: the
    reasons account for exactly the estimator entries without a grade.
    """
    import inspect  # noqa: PLC0415

    sys.path.insert(0, str(REPO_ROOT / "src"))
    import statspai as sp  # noqa: PLC0415
    from statspai import registry as _registry  # noqa: PLC0415
    from statspai.parity import (  # noqa: PLC0415
        CROSS_LANGUAGE_STATUSES,
        INFRASTRUCTURE_CATEGORIES,
        NON_NUMERIC_CALLABLES,
    )

    strata = parity["denominators"]["estimator"]
    no_cross = strata["total"] - strata["cross_language"]
    kinds = parity["no_cross_language_by_kind"]
    unknown = set(kinds) - set(_CEILING_KIND_MACROS)
    assert not unknown, f"ceiling kinds without a macro: {sorted(unknown)}"
    assert sum(kinds.values()) == no_cross, (
        f"ceiling ledger lists {sum(kinds.values())} reasons for "
        f"{no_cross} estimator entries without a cross-language grade"
    )

    def _is_estimator(name: str) -> bool:
        spec = _registry._REGISTRY.get(name)
        if inspect.isclass(getattr(sp, name, None)):
            return False
        if spec is not None and spec.category in INFRASTRUCTURE_CATEGORIES:
            return False
        return name not in NON_NUMERIC_CALLABLES

    cross_rows = [
        r
        for r in sp.parity_matrix(fmt="records")
        if r.get("status") in CROSS_LANGUAGE_STATUSES and _is_estimator(r.get("function", ""))
    ]
    out = {
        "ParityEstimatorNoCross": no_cross,
        "ParityEstimatorSeedEquivalence": sum(
            r.get("evidence_grade") == "T3" for r in cross_rows
        ),
        "ParityEstimatorDisclosed": sum(r.get("evidence_grade") == "T4" for r in cross_rows),
        "ParityEstimatorComposed": sum(
            r.get("reference_kind") == "composed" for r in cross_rows
        ),
    }
    for kind, suffix in _CEILING_KIND_MACROS.items():
        out[f"ParityCeiling{suffix}"] = kinds.get(kind, 0)
    return out


#: Entry points of the twelve-estimator suite (Table 5 of the manuscript).
SUITE_ENTRY_POINTS = (
    "regress", "iv", "fast.feols", "callaway_santanna", "sun_abraham",
    "rdrobust", "rddensity", "synth", "sdid", "dml", "causal_forest", "psm",
)


def _suite_schema_claims() -> dict[str, int]:
    """Parameter-level schema quality for the validation suite.

    Section 7 quotes how many suite parameters declare an enum or a
    default. The figures were typed by hand and went stale; they are now
    computed from the same schemas the MCP server serves. A suite member
    without a registry entry (``sp.fast.feols`` lives in a sub-namespace)
    has no schema and is counted separately.
    """
    import statspai as sp

    registered = set(sp.list_functions())
    entries = [name for name in SUITE_ENTRY_POINTS if name in registered]
    params = enums = defaults = 0
    for name in entries:
        schema = sp.function_schema(name)
        props = (
            schema.get("parameters")
            or schema.get("function", {}).get("parameters", {})
        ).get("properties", {})
        params += len(props)
        enums += sum("enum" in spec for spec in props.values())
        defaults += sum("default" in spec for spec in props.values())
    return {
        "SuiteSchemaEntries": len(entries),
        "SuiteSchemaUnregistered": len(SUITE_ENTRY_POINTS) - len(entries),
        "SuiteSchemaParameters": params,
        "SuiteSchemaEnum": enums,
        "SuiteSchemaDefault": defaults,
    }


def _scoped_limitation_claims() -> dict[str, int]:
    """Certified or validated symbols whose spec lists a limitation.

    Discussion cites this count; it was typed by hand ("nine") and had
    drifted to less than half the live figure. Same rule as the
    "Symbols With Scoped Limitations" table of validation_evidence_audit.
    """
    from statspai import registry as _registry

    count = sum(
        1
        for spec in _registry._REGISTRY.values()
        if getattr(spec, "validation_status", None) in {"certified", "validated"}
        and list(getattr(spec, "limitations", []) or [])
    )
    return {"ScopedLimitationCount": count}


def _agent_card_strata_claims() -> dict[str, int]:
    """Where the schemas without curated agent metadata sit.

    The schema table reports how many registered symbols carry a curated or
    inherited agent card; this splits the rest into result/exception
    classes plus infrastructure (where planning metadata has little to say)
    and estimator entry points, using the same strata as
    ``sp.parity_summary()['denominators']``.
    """
    import inspect

    import statspai as sp
    from statspai import registry as _registry
    from statspai.parity import INFRASTRUCTURE_CATEGORIES

    curated = {c["name"] for c in sp.agent_cards()}
    class_infra = estimator = 0
    for name, spec in _registry._REGISTRY.items():
        if name in curated:
            continue
        obj = getattr(sp, name, None)
        if inspect.isclass(obj) or spec.category in INFRASTRUCTURE_CATEGORIES:
            class_infra += 1
        else:
            estimator += 1
    return {
        "AgentUncuratedClassInfra": class_infra,
        "AgentUncuratedEstimator": estimator,
    }


def _cross_not_certified_claims() -> dict[str, object]:
    """Symbols with cross-language evidence that the tier gate keeps out of
    ``certified`` (the tier also requires a stable API), named so the text
    can explain the difference between the two counts."""
    import statspai as sp
    from statspai.parity import CROSS_LANGUAGE_STATUSES, parity_matrix

    cross = {
        r["function"]
        for r in parity_matrix(fmt="records")
        if r.get("status") in CROSS_LANGUAGE_STATUSES
    }
    certified = set(sp.list_functions(validation_status="certified"))
    if certified - cross:
        raise ValueError(f"certified without cross-language evidence: {sorted(certified - cross)}")
    gap = sorted(cross - certified)
    return {
        "ParityCrossNotCertified": len(gap),
        "ParityCrossNotCertifiedNames": ", ".join(
            "\\code{" + g.replace("_", "\\_") + "}" for g in gap
        )
        or "none",
    }


def _track_a_verdict_claims() -> dict[str, int | str]:
    """Headline verdicts of the Track A table (``tests/r_parity/compare.py``).

    The manuscript used to type the pass count by hand, which went stale
    each time a module was added.
    """
    import importlib.util  # noqa: PLC0415

    path = REPO_ROOT / "tests" / "r_parity" / "compare.py"
    spec = importlib.util.spec_from_file_location("statspai_compare_for_claims", path)
    module = importlib.util.module_from_spec(spec)
    # compare.py declares dataclasses, which look their module up here.
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    verdicts = [meta["verdict"] for meta in module.HEADLINE.values()]
    passes = sum("PASS" in verdict for verdict in verdicts)
    # A PASS on a single draw per engine is a stochastic screen (S), not a
    # T2 parity fact; the appendix prints it as S and the abstract counts
    # only the strict rows. Same predicate as gen_appendix_parity.py.
    screens = sum(
        "PASS" in meta["verdict"] and is_stochastic_screen(meta.get("gap_note", ""))
        for meta in module.HEADLINE.values()
    )
    # What the StatsPAI side of each module executes (native algorithm,
    # official port, third-party Python library, or the reference itself).
    # Verified against a call trace by test_parity_implementation_provenance.
    census = module.implementation_census(sorted(module.TOLERANCES))
    tiers = module.tier_breakdown(sorted(module.TOLERANCES))
    # The row-level register: every joined row above 1e-6 has an entry.
    notes = [e for entries in module.ROW_GAP_NOTES.values() for e in entries]
    kinds = [e["kind"] for e in notes]

    def _gap(stem: str, statistics: tuple[str, ...], side: str = "R") -> str:
        attr = "rel_est" if side == "R" else "rel_est_st"
        worst = max(
            getattr(row, attr)
            for row in module.collect(stem)
            if row.statistic in statistics and getattr(row, attr) is not None
        )
        mantissa, exponent = f"{worst:.1e}".split("e")
        return f"\\({mantissa}\\times10^{{{int(exponent)}}}\\)"

    return {
        "RParityPassCount": passes,
        "RParityNonPassCount": len(verdicts) - passes,
        "RParityStrictCount": passes - screens,
        "RParityScreenCount": screens,
        "ParityNativeModuleCount": census["native"],
        "ParityPortModuleCount": census["official_python_port"],
        "ParityThirdPartyModuleCount": census["third_party_python"],
        "ParityBackendModuleCount": census["reference_backend"],
        "RParityMachineCount": tiers.get("machine", 0),
        "RParityIterativeCount": tiers.get("iterative", 0),
        "RowGapEntryCount": len(notes),
        "RowGapModuleCount": len(module.ROW_GAP_NOTES),
        "RowGapConventionCount": kinds.count("convention"),
        "RowGapNumericsCount": kinds.count("reference_numerics"),
        "RowGapStochasticCount": kinds.count("stochastic_reference"),
        "RowGapPinnedCount": sum(bool(e.get("pinned_by")) for e in notes),
        **_cross_language_source_split(),
        "TrackASdidGap": _gap("12_sdid", ("att_sdid",)),
        "TrackARddensityPGap": _gap("09_rddensity", ("test_pvalue",)),
        "TrackARdNativeGap": _gap(
            "06_rd", ("default_robust_est", "default_bandwidth_h")
        ),
    }


def _cross_language_source_split() -> dict[str, int]:
    """Where the cross-language symbols' evidence lives: the Track A modules
    (and tested aliases of them) versus frozen reference-parity fixtures."""
    sys.path.insert(0, str(REPO_ROOT / "src"))
    import statspai as sp  # noqa: PLC0415

    cross = [
        r for r in sp.parity_matrix() if r.get("status") in {"bit-exact", "aligned"}
    ]
    track_a = sum(r.get("source") in {"track_a", "track_a_alias"} for r in cross)
    frozen = sum(r.get("source") == "reference_parity_frozen" for r in cross)
    assert track_a + frozen == len(cross), "unexpected cross-language source"
    # A Track A module can back a symbol that is not ``certified`` (the tier
    # also needs a stable API), so "N of the certified functions" needs its
    # own count: the abstract once quoted the cross-language one.
    track_a_certified = sum(
        r.get("source") in {"track_a", "track_a_alias"}
        and sp.describe_function(r["function"])["validation_status"] == "certified"
        for r in cross
    )
    return {
        "ParityTrackACrossCount": track_a,
        "ParityTrackACertifiedCount": track_a_certified,
        "ParityFrozenCrossCount": frozen,
    }


def _orig_parity_claims() -> dict[str, int]:
    """Module and statistic-row counts of the original-data ledger."""
    import json  # noqa: PLC0415

    results = REPO_ROOT / "tests" / "orig_parity" / "results"
    modules = sorted(results.glob("*_py.json"))
    rows = 0
    for path in modules:
        payload = json.loads(path.read_text(encoding="utf-8"))
        rows += len(payload.get("rows", []))
    return {
        "OrigParityModuleCount": len(modules),
        "OrigParityRowCount": rows,
    }


def _render() -> str:
    lines = [
        "% AUTO-GENERATED by replication/scripts/generate_manuscript_claims.py",
        "% Do not edit by hand; run the generator or `make manuscript-claims`.",
    ]
    for name, value in _claims().items():
        formatted = f"{value:,}".replace(",", "{,}") if isinstance(value, int) else value
        lines.append(f"\\newcommand{{\\{name}}}{{{formatted}}}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the committed macro file differs from the live package",
    )
    args = parser.parse_args()
    expected = _render()
    if args.check:
        actual = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
        if actual != expected:
            print(f"FAIL -- generated manuscript claims are stale: {OUTPUT}")
            return 1
        print("OK -- generated manuscript claims match the live package")
        return 0
    OUTPUT.write_text(expected, encoding="utf-8")
    print(f"OK -- wrote {OUTPUT.relative_to(PAPER_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
