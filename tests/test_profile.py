from src.profile import build_profile


def test_formats_summary():
    assert build_profile("Alex", "Python Foundations", 3) == "Alex (Python Foundations): 3 completed"


def test_handles_zero_lessons():
    assert build_profile("Sam", "Python Foundations", 0) == "Sam (Python Foundations): 0 completed"


def test_trims_name():
    assert build_profile("  Maya  ", "Python Foundations", 5) == "Maya (Python Foundations): 5 completed"
