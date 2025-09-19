from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Tuple

import yaml
from pydantic_settings import BaseSettings, PydanticBaseSettingsSource


class YamlConfigSettingsSource(PydanticBaseSettingsSource):

    def __init__(self, settings_cls: type[BaseSettings], yaml_path: str | Path):
        super().__init__(settings_cls)
        self.yaml_path = Path(yaml_path)
        self.data = None

    def _read(self) -> Dict[str, Any]:
        if self.data is not None:
            return self.data

        if not self.yaml_path.exists():
            raise FileNotFoundError(f"YAML config file not found: {self.yaml_path}")

        with self.yaml_path.open("r", encoding="utf-8") as f:
            self.data = yaml.safe_load(f) or {}

        if not isinstance(self.data, dict):
            raise ValueError(f"Invalid YAML structure in file: {self.yaml_path}")

        return self.data

    def get_field_value(self, field, field_name: str) -> Tuple[Any, str, bool]:
        data = self._read()
        if field_name in data:
            return data[field_name], field_name, True
        return None, field_name, False

    def __call__(self) -> Dict[str, Any]:
        return self._read()
