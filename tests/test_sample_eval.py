"""Sample eval for Vinitha demo, 14 Dec 2026. Synthetic data only.
Shape DeepEval will score later: input, actual output, expected output.
Today plain pytest asserts, no API key, runs anywhere."""

CASES = [
    {"input": "Capital of Sweden?", "actual": "Stockholm", "expected": "Stockholm"},
    {"input": "2 + 2?", "actual": "4", "expected": "4"},
]

def test_sample_cases():
    for case in CASES:
        assert case["actual"] == case["expected"], case
