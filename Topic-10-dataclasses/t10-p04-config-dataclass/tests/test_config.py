"""Tests for Config dataclass loader, serialization, and replace."""

import json
import logging
from dataclasses import replace

import pytest

from config_loader.config import Config


def test_sample_from_dict_warns_on_unknown_key_and_replace(
    caplog: pytest.LogCaptureFixture,
) -> None:
    text = '{"host": "prod.db", "port": 5432, "extra": 1}'
    with caplog.at_level(logging.WARNING):
        cfg = Config.from_dict(json.loads(text))

    assert "ignoring unknown config keys: extra" in caplog.text
    assert repr(cfg) == "Config(host='prod.db', port=5432, debug=False, tags=[])"
    updated = replace(cfg, debug=True)
    assert updated.debug is True
    assert cfg.debug is False


def test_multiple_unknown_keys_logged_sorted(
    caplog: pytest.LogCaptureFixture,
) -> None:
    with caplog.at_level(logging.WARNING):
        cfg = Config.from_dict({"zeta": 1, "alpha": 2})

    assert "ignoring unknown config keys: alpha, zeta" in caplog.text
    assert cfg == Config()


def test_to_json_round_trip() -> None:
    cfg = Config(host="staging.db", port=5433, debug=True, tags=["api", "v2"])
    serialized = cfg.to_json()
    reloaded = Config.from_dict(json.loads(serialized))
    assert reloaded == cfg


def test_tags_default_factory_prevents_shared_lists() -> None:
    c1 = Config()
    c2 = Config()
    c1.tags.append("primary")
    assert c2.tags == []


def test_replace_creates_independent_copy() -> None:
    original = Config(host="db1", port=5432)
    cloned = replace(original, host="db2")
    assert original.host == "db1"
    assert cloned.host == "db2"
    assert cloned.port == 5432


def test_rejects_invalid_host_and_port() -> None:
    with pytest.raises(ValueError):
        Config(host="   ")
    with pytest.raises(ValueError):
        Config(port=0)
    with pytest.raises(ValueError):
        Config(port=70000)
