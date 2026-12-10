"""
Payments package with dynamic provider loading.
"""

from importlib import import_module

from payments.exceptions import ProviderNotFoundError


AVAILABLE_PROVIDERS = ("razorpay", "stripe")


def get_provider(name: str):
    """
    Dynamically load and return the requested payment provider.

    Args:
        name: Name of the payment provider.

    Returns:
        The imported provider module.

    Raises:
        ProviderNotFoundError: If the provider is unavailable.
    """

    if name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)

        raise ProviderNotFoundError(
            f"'{name}' not found. Available: {available}"
        )

    return import_module(f".providers.{name}", package=__name__)