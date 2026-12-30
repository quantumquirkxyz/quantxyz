from project import estimate_probability


def test_seeded_probability_is_reproducible():
    assert estimate_probability(7, 10000) == estimate_probability(7, 10000)
