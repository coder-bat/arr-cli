"""Configuration management for Sonarr CLI."""
import os
import json
from pathlib import Path
from typing import Optional


class SonarrConfig:
    """Configuration manager for Sonarr CLI."""

    CONFIG_DIR = Path.home() / ".config" / "cli-anything" / "sonarr"
    CONFIG_FILE = CONFIG_DIR / "config.json"

    @classmethod
    def ensure_config_dir(cls) -> None:
        """Ensure config directory exists."""
        cls.CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    @classmethod
    def load_config(cls) -> dict:
        """Load configuration from file."""
        cls.ensure_config_dir()
        if cls.CONFIG_FILE.exists():
            with open(cls.CONFIG_FILE, "r") as f:
                return json.load(f)
        return {}

    @classmethod
    def save_config(cls, config: dict) -> None:
        """Save configuration to file."""
        cls.ensure_config_dir()
        with open(cls.CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=2)

    @classmethod
    def get_setting(cls, key: str, default: Optional[str] = None) -> Optional[str]:
        """Get a configuration setting."""
        config = cls.load_config()
        return config.get(key, default)

    @classmethod
    def set_setting(cls, key: str, value: str) -> None:
        """Set a configuration setting."""
        config = cls.load_config()
        config[key] = value
        cls.save_config(config)

    @classmethod
    def delete_setting(cls, key: str) -> None:
        """Delete a configuration setting."""
        config = cls.load_config()
        config.pop(key, None)
        cls.save_config(config)

    @classmethod
    def get_host(cls, default: str = "localhost") -> str:
        """Get Sonarr host from config or env."""
        return os.getenv("SONARR_HOST") or cls.get_setting("host", default)

    @classmethod
    def get_port(cls, default: int = 8989) -> int:
        """Get Sonarr port from config or env."""
        port_str = os.getenv("SONARR_PORT") or cls.get_setting("port", str(default))
        return int(port_str) if port_str else default

    @classmethod
    def get_api_key(cls) -> Optional[str]:
        """Get Sonarr API key from config or env."""
        return os.getenv("SONARR_API_KEY") or cls.get_setting("api_key")

    @classmethod
    def get_use_ssl(cls, default: bool = False) -> bool:
        """Get SSL preference from config or env."""
        use_ssl_str = os.getenv("SONARR_USE_SSL") or cls.get_setting("use_ssl", str(default))
        return use_ssl_str.lower() in ("true", "1", "yes")
