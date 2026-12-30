"""Point-in-time checks that prevent future information from entering features."""

from __future__ import annotations


def validate_feature_timestamp(feature_timestamp: int, label_timestamp: int) -> None:
    """Raise when a feature becomes available after its prediction label."""
    if feature_timestamp > label_timestamp:
        raise ValueError("feature timestamp is after label timestamp")


def validate_interval(
    observation_timestamp: int, publication_timestamp: int, label_timestamp: int
) -> None:
    """Validate observation <= publication <= label."""
    if not observation_timestamp <= publication_timestamp <= label_timestamp:
        raise ValueError("point-in-time interval is invalid")
