from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

RETROSPECTIVE_FILES = (
    "retrospective/EVIDENCE_INDEX.md",
    "retrospective/W_BLOCK_PROJECT_CHRONOLOGY.md",
    "retrospective/MATSUMOTO_PROJECT_CHRONOLOGY.md",
    "retrospective/DECISIVE_RESEARCH_MOMENTS.md",
    "retrospective/FAILURES_AND_NEAR_MISSES.md",
    "retrospective/HIGH_LEVERAGE_TECHNIQUES.md",
    "retrospective/TECHNIQUE_SCOPE_MAP.md",
    "retrospective/WHAT_ACTUALLY_MADE_THE_RESEARCH_WORK.md",
    "retrospective/COMPLETION_AUDIT.md",
    "retrospective/README.md",
)

TEMPLATE_FILES = (
    "templates/PROJECT_START.md",
    "templates/LITERATURE_MAP.md",
    "templates/CATEGORY_AND_EQUIVALENCE.md",
    "templates/REPRESENTATION_LADDER.md",
    "templates/CLAIM_LEDGER.md",
    "templates/COMPUTATIONAL_ARTIFACT_SPEC.md",
    "templates/HOSTILE_AUDIT.md",
    "templates/NOVELTY_AUDIT.md",
    "templates/EXPERT_BRIEF.md",
    "templates/PROJECT_RETROSPECTIVE.md",
)

METHOD_FILES = (
    "RESEARCH_PLAYBOOK.md",
    "RESEARCH_HEURISTICS.md",
    "templates/README.md",
    *RETROSPECTIVE_FILES,
    *TEMPLATE_FILES,
)


def _read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def test_all_required_method_files_exist_and_are_substantive() -> None:
    for relative in METHOD_FILES:
        path = ROOT / relative
        assert path.is_file(), relative
        assert len(path.read_text(encoding="utf-8")) >= 500, relative


def test_chronologies_cover_the_requested_stages_and_corrections() -> None:
    w_text = _read("retrospective/W_BLOCK_PROJECT_CHRONOLOGY.md")
    for marker in (
        "## A. Initial problem",
        "## B. Early computational approach",
        "## C. Compression breakthrough",
        "## D. From one relation to a complete classification",
        "## E. From algebra to embedded geometry",
        "## F. The individual-neck theorem and its correction",
        "## G. Literature interaction",
        "(a,b,r)",
        "(k,n,s)",
    ):
        assert marker in w_text

    matsumoto_text = _read("retrospective/MATSUMOTO_PROJECT_CHRONOLOGY.md")
    for marker in (
        "## A. Why Matsumoto was selected",
        "## B. The gluing problem became a double-coset problem",
        "## C. The quotient-and-obstruction ladder",
        "## D. The model disagreement",
        "## E. Separating-curve orbit refinement",
        "## F. Bounded search was replaced by a move-local invariant",
        "## G. Recognizing point pushes",
        "## H. Why the branch stopped",
        "does **not** imply",
    ):
        assert marker in matsumoto_text


def test_audits_have_empirical_controls_not_only_generic_advice() -> None:
    failures = _read("retrospective/FAILURES_AND_NEAR_MISSES.md")
    assert failures.count("**Preventive rule.**") >= 15
    for concrete_episode in (
        "W_3^3",
        "216-state",
        "class-three",
        "pointed group",
        "outreach",
    ):
        assert concrete_episode in failures

    techniques = _read("retrospective/HIGH_LEVERAGE_TECHNIQUES.md")
    assert len(re.findall(r"^## \d+\.", techniques, flags=re.MULTILINE)) >= 13
    assert techniques.count("### What happened") >= 13
    assert techniques.count("### Why it worked") >= 13
    assert techniques.count("### Reusable form") >= 13


def test_playbook_has_all_ten_lifecycle_stages_and_empirical_basis() -> None:
    text = _read("RESEARCH_PLAYBOOK.md")
    stages = re.findall(r"^# Stage (\d+) —", text, flags=re.MULTILINE)
    assert stages == [str(number) for number in range(1, 11)]
    assert text.count("## Empirical basis") == 10
    assert text.count("## Exit gate") == 10


def test_synthesis_answers_all_questions_and_has_ten_core_principles() -> None:
    text = _read("retrospective/WHAT_ACTUALLY_MADE_THE_RESEARCH_WORK.md")
    for number in range(1, 13):
        assert re.search(rf"^## {number}\. ", text, flags=re.MULTILINE)

    core = text.split("## Core principles", 1)[1]
    principles = re.findall(r"^\d+\. \*\*", core, flags=re.MULTILINE)
    assert len(principles) == 10


def test_templates_are_domain_neutral() -> None:
    forbidden = ("Matsumoto", "Baykur", "Huang", "W_1", "W_i")
    for relative in TEMPLATE_FILES:
        text = _read(relative)
        for term in forbidden:
            assert term not in text, (relative, term)


def test_method_markdown_relative_links_resolve() -> None:
    pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for relative in METHOD_FILES:
        path = ROOT / relative
        for target in pattern.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean_target = target.split("#", 1)[0]
            assert (path.parent / clean_target).resolve().exists(), (
                relative,
                target,
            )


def test_root_readme_indexes_the_method_package() -> None:
    text = _read("README.md")
    for target in (
        "retrospective/README.md",
        "RESEARCH_PLAYBOOK.md",
        "RESEARCH_HEURISTICS.md",
        "templates/",
    ):
        assert target in text
