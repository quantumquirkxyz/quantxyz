from project import sliced_cost


def test_execution_cost_is_nonnegative():
    assert sliced_cost([100.0, 100.0]) >= 0.0
