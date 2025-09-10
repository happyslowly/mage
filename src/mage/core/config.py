import os
import tomllib
from pathlib import Path

from mage.schemas import Config


def load_config() -> Config:
    if "XDG_CONFIG_HOME" in os.environ:
        config_dir = Path(os.environ["XDG_CONFIG_HOME"])
    else:
        config_dir = Path.home() / ".config"
    config_file = config_dir / "mage" / "config.toml"
    try:
        with open(config_file, "rb") as f:
            config = tomllib.load(f)
        return Config(
            base_url=config["base_url"],
            api_key=config.get("api_key"),
            model=config["model"],
        )
    except FileNotFoundError:
        raise FileNotFoundError(f"Config file not found: {config_file}")
