import numpy as np

import quantxyz


def estimate_probability(seed=7, samples=20000):
    draws = np.random.default_rng(seed).normal(size=samples)
    return float(np.mean(draws > 0.0))


PACKAGE_NAME = quantxyz.__name__
