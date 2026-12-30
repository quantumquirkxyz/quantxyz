import numpy as np

import quantxyz


def garch_path(seed=11, steps=500):
    rng = np.random.default_rng(seed)
    variance = np.empty(steps)
    returns = np.empty(steps)
    variance[0] = 0.0001 / (1 - 0.10 - 0.85)
    returns[0] = rng.normal(scale=np.sqrt(variance[0]))
    for index in range(1, steps):
        variance[index] = 0.0001 + 0.10 * returns[index - 1] ** 2 + 0.85 * variance[index - 1]
        returns[index] = rng.normal(scale=np.sqrt(variance[index]))
    return returns


PACKAGE_NAME = quantxyz.__name__
