from core.qa import answer_question


def test_empty_question():
    assert answer_question("This is a research paper.", "") == "Please enter a question."


def test_whitespace_question_counts_as_empty():
    assert answer_question("This is a research paper.", "   ") == "Please enter a question."


def test_no_paper_uploaded():
    assert answer_question("", "What was the objective?") == "No research paper has been uploaded."


def test_valid_question_returns_text():
    answer = answer_question("This is a research paper.", "What was the objective?")
    assert isinstance(answer, str) and answer
