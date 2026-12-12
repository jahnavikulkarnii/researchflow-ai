from core.summarizer import create_research_summary

SECTIONS = {"executive_summary", "key_findings", "methodology", "limitations", "future_work"}


def test_summary_always_has_the_same_five_sections():
    assert set(create_research_summary("Some paper text.")) == SECTIONS
    assert set(create_research_summary("")) == SECTIONS


def test_empty_text_is_reported():
    assert create_research_summary("   ")["executive_summary"] == "No research text was provided."
