import numpy as np
from project import garch_path


def test_seeded_path_is_finite():
    path = garch_path()
    assert path.shape == (500,)
    assert all(np.isfinite(path))
