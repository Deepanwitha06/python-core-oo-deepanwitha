"""
Custom exceptions for the payments package.
"""


class ProviderNotFoundError(Exception):
    """Raised when a requested payment provider is unavailable."""