import numpy as np
import pytest

from quantxyz.stochastic import brownian_motion, geometric_brownian_motion


def test_brownian_motion_seed_replays_identically() -> None:
    first = brownian_motion(n_steps=32, horizon=2.0, n_paths=3, seed=17)
    second = brownian_motion(n_steps=32, horizon=2.0, n_paths=3, seed=17)

    assert np.array_equal(first[0], second[0])
    assert np.array_equal(first[1], second[1])
    assert np.all(first[1][0] == 0.0)


def test_brownian_motion_has_expected_increment_scale() -> None:
    _, paths = brownian_motion(n_steps=200, horizon=1.0, n_paths=4000, seed=23)
    increments = np.diff(paths, axis=0).ravel()

    assert np.mean(increments) == pytest.approx(0.0, abs=0.003)
    assert np.var(increments) == pytest.approx(1.0 / 200.0, rel=0.03)


def test_brownian_terminal_variance_matches_horizon() -> None:
    _, paths = brownian_motion(n_steps=100, horizon=2.0, n_paths=10_000, seed=29)

    terminal = paths[-1]
    assert np.mean(terminal) == pytest.approx(0.0, abs=0.03)
    assert np.var(terminal) == pytest.approx(2.0, rel=0.03)


def test_geometric_brownian_motion_seed_replays_identically() -> None:
    first = geometric_brownian_motion(
        initial_value=100.0,
        drift=0.04,
        volatility=0.2,
        n_steps=24,
        horizon=1.0,
        n_paths=4,
        seed=31,
    )
    second = geometric_brownian_motion(
        initial_value=100.0,
        drift=0.04,
        volatility=0.2,
        n_steps=24,
        horizon=1.0,
        n_paths=4,
        seed=31,
    )

    assert np.array_equal(first[1], second[1])
    assert np.all(first[1][0] == 100.0)
    assert np.all(first[1] > 0.0)


def test_gbm_exact_transition_matches_the_worked_decimal_example() -> None:
    times, paths = geometric_brownian_motion(
        initial_value=100.0,
        drift=0.05,
        volatility=0.20,
        n_steps=1,
        horizon=0.25,
        n_paths=1,
        rng=np.random.default_rng(0),
    )
    # The implementation consumes a standard-normal draw; use the closed form
    # independently to verify the transition contract rather than copying code.
    z = np.random.default_rng(0).standard_normal()
    expected = 100.0 * np.exp((0.05 - 0.5 * 0.20**2) * 0.25 + 0.20 * np.sqrt(0.25) * z)
    assert times[-1] == pytest.approx(0.25)
    assert paths[-1, 0] == pytest.approx(expected)


def test_geometric_brownian_moment_sanity() -> None:
    initial_value = 100.0
    drift = 0.05
    volatility = 0.3
    horizon = 1.5
    _, paths = geometric_brownian_motion(
        initial_value=initial_value,
        drift=drift,
        volatility=volatility,
        n_steps=150,
        horizon=horizon,
        n_paths=20_000,
        seed=37,
    )

    terminal = paths[-1]
    expected_mean = initial_value * np.exp(drift * horizon)
    expected_variance = (
        initial_value**2 * np.exp(2.0 * drift * horizon) * (np.exp(volatility**2 * horizon) - 1.0)
    )

    assert np.mean(terminal) == pytest.approx(expected_mean, rel=0.015)
    assert np.var(terminal) == pytest.approx(expected_variance, rel=0.06)


@pytest.mark.parametrize(
    ("function", "kwargs"),
    [
        (brownian_motion, {"n_steps": 0, "horizon": 1.0}),
        (brownian_motion, {"n_steps": 4, "horizon": 0.0}),
        (
            geometric_brownian_motion,
            {"initial_value": 0.0, "drift": 0.0, "volatility": 0.1, "n_steps": 4, "horizon": 1.0},
        ),
        (
            geometric_brownian_motion,
            {"initial_value": 1.0, "drift": 0.0, "volatility": -0.1, "n_steps": 4, "horizon": 1.0},
        ),
    ],
)
def test_invalid_process_parameters_are_rejected(function, kwargs) -> None:
    with pytest.raises(ValueError):
        function(**kwargs)
