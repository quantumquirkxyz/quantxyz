import numpy as np
from project import inverse_variance_weights


def test_weights_sum_to_one():
    weights = inverse_variance_weights(np.diag([0.04, 0.09, 0.16]))
    assert np.isclose(weights.sum(), 1.0)
