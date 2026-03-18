# tests/test_logic.py
def test_basic_math():
    # This simulates a test checking if your ML model outputs the right shape/value
    expected_output = 10
    actual_output = 5 + 5
    assert actual_output == expected_output, "Math is broken, alert the servers!"
