"""Project-specific exception types."""


class SkeletonError(Exception):
    """Base exception for the repository skeleton."""


class InterfaceNotImplementedError(SkeletonError):
    """Raised when a placeholder implementation is executed."""

