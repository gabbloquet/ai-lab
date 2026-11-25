import json
from pathlib import Path

from consommation_withdrawal_build import SplitConfig, build, build_items, load_split_verdicts
from consommation_withdrawal_facts import facts_to_json
from consommation_withdrawal_plan import plan_cases
from consommation_withdrawal_rules import Outcome

PLANS = plan_cases(6, seed=11)


def draft(case_id: str, text: str = "Texte du cas.") -> dict:
    return {
        "case_id": case_id,
        "prompt_sha256": "a" * 64,
        "output": {"case_text": text, "doubt": ""},
    }


def check(case_id: str, mismatches: list[str] | None = None) -> dict:
    return {
        "case_id": case_id,
        "mismatches": [] if mismatches is None else mismatches,
        "banned_terms": [],
    }


def all_good() -> tuple[dict, dict, dict]:
    drafts = {p.case_id: draft(p.case_id) for p in PLANS}
    checks = {p.case_id: check(p.case_id) for p in PLANS}
    verdicts = {p.case_id: {"verdict": "ok", "reason": ""} for p in PLANS}
    return drafts, checks, verdicts


def test_items_carry_text_facts_dates_and_expected_outcome() -> None:
    items, blockers = build_items("dev", PLANS, *all_good())

    assert blockers == {}
    first, plan = items[0], PLANS[0]
    assert first["id"] == f"wd-dev-{plan.case_id}"
    assert first["split"] == "dev"
    assert first["case_text"] == "Texte du cas."
    assert first["facts"] == facts_to_json(plan.facts)
    assert first["dates"]["conclusion_date"] == plan.dates.conclusion_date.isoformat()
    assert first["expected"]["outcome"] == plan.outcome.value
    assert set(first["dates"]) == {
        "conclusion_date",
        "receipt_dates",
        "withdrawal_date",
        "withdrawal_info_late_date",
        "service_fully_performed_date",
        "performance_start_date",
    }


def test_expired_and_yes_items_carry_a_deadline() -> None:
    items, _ = build_items("dev", PLANS, *all_good())
    for item in items:
        if item["expected"]["outcome"] in {Outcome.EXCLUDED.value, Outcome.OUT_OF_SCOPE.value}:
            assert item["expected"]["deadline"] is None


def test_every_missing_step_blocks_the_case() -> None:
    drafts, checks, verdicts = all_good()
    a, b, c, d, e = (p.case_id for p in PLANS[:5])
    del drafts[a]
    checks[b] = check(b, ["perishable"])
    del checks[c]
    verdicts[d] = {"verdict": "rewrite", "reason": "Date manquante."}
    del verdicts[e]

    items, blockers = build_items("dev", PLANS, drafts, checks, verdicts)

    assert items == []
    assert blockers == {
        a: ["pas de texte rédigé"],
        b: ["écarts à l'extraction : perishable"],
        c: ["pas de contrôle"],
        d: ["relecture : rewrite (Date manquante.)"],
        e: ["pas de verdict de relecture"],
    }


def test_load_split_verdicts_merges_review_parts(tmp_path: Path) -> None:
    (tmp_path / "dev-1-verdicts.jsonl").write_text(
        '{"case_id": "W0000", "verdict": "ok", "reason": ""}\n'
    )
    (tmp_path / "dev-2-verdicts.jsonl").write_text(
        '{"case_id": "W0001", "verdict": "ok", "reason": ""}\n'
    )
    (tmp_path / "test-1-verdicts.jsonl").write_text(
        '{"case_id": "W0002", "verdict": "ok", "reason": ""}\n'
    )

    assert set(load_split_verdicts(tmp_path, "dev")) == {"W0000", "W0001"}


def test_build_writes_items_and_manifest_only_without_blockers(tmp_path: Path) -> None:
    golden = tmp_path / "golden"
    config = SplitConfig("dev", 6, 11)
    for sub in ("drafts/v1/dev", "checks/v1/dev", "review/v1"):
        (golden / sub).mkdir(parents=True)
    drafts, checks, verdicts = all_good()
    for p in PLANS:
        (golden / "drafts/v1/dev" / f"{p.case_id}.json").write_text(json.dumps(drafts[p.case_id]))
        (golden / "checks/v1/dev" / f"{p.case_id}.json").write_text(json.dumps(checks[p.case_id]))
    lines = "".join(json.dumps({"case_id": k, **v}) + "\n" for k, v in verdicts.items())
    (golden / "review/v1/dev-1-verdicts.jsonl").write_text(lines)

    report = build(golden, "v1", [config])

    assert report["blockers"] == {}
    out = golden / "v1"
    items = [json.loads(line) for line in (out / "items.jsonl").read_text().splitlines()]
    assert len(items) == 6
    manifest = json.loads((out / "MANIFEST.json").read_text())
    assert manifest["splits"] == {"dev": {"n": 6, "seed": 11}}
    assert manifest["prompt_sha256"] == ["a" * 64]
    assert sum(manifest["counts"]["outcome"]["dev"].values()) == 6

    (golden / "review/v1/dev-1-verdicts.jsonl").write_text("")
    (out / "items.jsonl").unlink()
    report = build(golden, "v1", [config])
    assert len(report["blockers"]) == 6
    assert not (out / "items.jsonl").exists()
    assert (out / "build_report.json").exists()
