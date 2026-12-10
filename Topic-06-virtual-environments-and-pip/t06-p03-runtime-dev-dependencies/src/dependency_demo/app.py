"""
Application demonstrating runtime dependencies.
"""

import requests


def get_status(url: str) -> int:
    """Return the HTTP status code for a URL."""
    response = requests.get(url, timeout=10)
    return response.status_code


if __name__ == "__main__":
    print(get_status("https://httpbin.org/get"))