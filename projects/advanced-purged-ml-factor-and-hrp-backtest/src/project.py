import numpy as np

import quantxyz


def inverse_variance_weights(covariance):
    diagonal = np.diag(covariance)
    if np.any(diagonal <= 0):
        raise ValueError("variances must be positive")
    raw = 1.0 / diagonal
    return raw / raw.sum()


PACKAGE_NAME = quantxyz.__name__
