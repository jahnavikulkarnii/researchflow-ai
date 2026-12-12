from core.comparator import compare_papers

FIELDS = {"objective", "methodology", "findings", "limitations"}


def test_comparison_has_the_same_four_fields():
    assert set(compare_papers("Paper A text.", "Paper B text.")) == FIELDS


def test_two_papers_are_required():
    result = compare_papers("Paper A text.", "")
    assert all(value == "Two research papers are required." for value in result.values())
