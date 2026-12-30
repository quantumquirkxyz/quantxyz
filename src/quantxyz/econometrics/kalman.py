"""Linear-Gaussian state-space and Kalman filtering primitives."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True, slots=True)
class KalmanState:
    """Posterior state mean and covariance after an observation update."""

    mean: np.ndarray
    covariance: np.ndarray


def predict(
    state: KalmanState,
    transition: np.ndarray,
    process_covariance: np.ndarray,
    control: np.ndarray | None = None,
    control_matrix: np.ndarray | None = None,
) -> KalmanState:
    """Apply ``x_t=F x_{t-1}+B u_t+η_t`` before observing ``y_t``."""
    mean = np.asarray(state.mean, dtype=float)
    covariance = np.asarray(state.covariance, dtype=float)
    transition = np.asarray(transition, dtype=float)
    process_covariance = np.asarray(process_covariance, dtype=float)
    if mean.ndim != 1 or transition.shape != (mean.size, mean.size):
        raise ValueError("transition must be square and match the state dimension")
    if covariance.shape != transition.shape or process_covariance.shape != transition.shape:
        raise ValueError("covariances must match transition shape")
    predicted_mean = transition @ mean
    if control is not None:
        if control_matrix is None:
            raise ValueError("control_matrix is required when control is supplied")
        predicted_mean = predicted_mean + np.asarray(control_matrix) @ np.asarray(control)
    predicted_covariance = transition @ covariance @ transition.T + process_covariance
    return KalmanState(predicted_mean, predicted_covariance)


def update(
    prior: KalmanState,
    observation: np.ndarray | float,
    observation_matrix: np.ndarray,
    observation_covariance: np.ndarray,
) -> KalmanState:
    """Perform the Bayesian Gaussian measurement update."""
    mean = np.asarray(prior.mean, dtype=float)
    covariance = np.asarray(prior.covariance, dtype=float)
    matrix = np.atleast_2d(np.asarray(observation_matrix, dtype=float))
    noise = np.atleast_2d(np.asarray(observation_covariance, dtype=float))
    value = np.atleast_1d(np.asarray(observation, dtype=float))
    if matrix.shape[1] != mean.size or noise.shape != (matrix.shape[0], matrix.shape[0]):
        raise ValueError("observation dimensions do not match state dimensions")
    innovation_covariance = matrix @ covariance @ matrix.T + noise
    gain = covariance @ matrix.T @ np.linalg.inv(innovation_covariance)
    innovation = value - matrix @ mean
    posterior_mean = mean + gain @ innovation
    posterior_covariance = (np.eye(mean.size) - gain @ matrix) @ covariance
    return KalmanState(posterior_mean, posterior_covariance)


def filter_linear_gaussian(
    observations: np.ndarray,
    transition: np.ndarray,
    process_covariance: np.ndarray,
    observation_matrix: np.ndarray,
    observation_covariance: np.ndarray,
    initial: KalmanState,
) -> tuple[KalmanState, ...]:
    """Return posterior states for a chronological observation matrix."""
    values = np.asarray(observations, dtype=float)
    if values.ndim == 1:
        values = values[:, None]
    states: list[KalmanState] = []
    state = initial
    for observation in values:
        state = update(
            predict(state, transition, process_covariance),
            observation,
            observation_matrix,
            observation_covariance,
        )
        states.append(state)
    return tuple(states)
