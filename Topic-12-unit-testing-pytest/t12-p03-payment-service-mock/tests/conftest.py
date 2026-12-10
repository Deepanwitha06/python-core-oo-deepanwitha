"""Pytest fixtures blocking real network sockets across all unit tests."""

import socket

import pytest


@pytest.fixture(autouse=True)
def block_sockets(monkeypatch: pytest.MonkeyPatch) -> None:
    """Prevent any real network socket creation during tests."""

    def _blocked_socket(*args: object, **kwargs: object) -> None:
        raise RuntimeError("Network sockets are blocked during unit tests")

    monkeypatch.setattr(socket, "socket", _blocked_socket)
    monkeypatch.setattr(socket, "create_connection", _blocked_socket)
