"""Application configuration dataclass using fields, asdict, and replace."""

from __future__ import annotations

import json
import logging
from collections.abc import Mapping
from dataclasses import asdict, dataclass, field, fields, replace
from typing import Any

logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Application configuration with safe loading and JSON serialization."""

    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate configuration field values."""
        if not self.host or not self.host.strip():
            raise ValueError("host must not be empty")
        if isinstance(self.port, bool) or not 1 <= self.port <= 65535:
            raise ValueError("port must be between 1 and 65535")
        if not isinstance(self.debug, bool):
            raise TypeError("debug must be a boolean")

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Config:
        """Build a Config from a mapping, ignoring unknown keys with a warning."""
        valid_fields = {f.name for f in fields(cls) if f.init}
        unknown_keys = sorted(set(data) - valid_fields)
        if unknown_keys:
            logger.warning("ignoring unknown config keys: %s", ", ".join(unknown_keys))
        filtered = {key: value for key, value in data.items() if key in valid_fields}
        return cls(**filtered)

    def to_json(self) -> str:
        """Serialize the configuration to a JSON string using asdict."""
        return json.dumps(asdict(self))


def main() -> None:
    """Run the sample configuration loader scenario."""
    logging.basicConfig(format="%(levelname)s: %(message)s", level=logging.WARNING)
    text = '{"host": "prod.db", "port": 5432, "extra": 1}'
    cfg = Config.from_dict(json.loads(text))
    print(cfg)
    print(replace(cfg, debug=True).debug)


if __name__ == "__main__":
    main()
