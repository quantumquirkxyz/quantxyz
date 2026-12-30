from project import estimate_probability


def test_seeded_probability_is_reproducible():
    first = estimate_probability(7, 10000)
    second = estimate_probability(7, 10000)
    assert first == second
