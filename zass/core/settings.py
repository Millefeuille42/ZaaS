import os

from pydantic import Field
from pydantic_settings import (
    BaseSettings,
    EnvSettingsSource,
    PydanticBaseSettingsSource,
    TomlConfigSettingsSource,
    YamlConfigSettingsSource,
)

TOML_FILE_PATH = os.environ.get("TOML_FILE_PATH", "config.toml")
YAML_FILE_PATH = os.environ.get("YAML_FILE_PATH", "config.yaml")


class Settings(BaseSettings):
    bind: str = Field(default="127.0.0.1")
    port: int = Field(default=8080)
    access_url: str = Field(default="http://127.0.0.1:8080")
    allowed_origins: str = Field(default="*")

    @classmethod
    def settings_customise_sources(  # type: ignore[override]
        cls, settings_cls: type[BaseSettings], **kwargs
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        global TOML_FILE_PATH

        return (
            EnvSettingsSource(
                settings_cls,
                env_prefix="ZASS__",
                env_nested_delimiter="__",
                case_sensitive=False,
            ),
            TomlConfigSettingsSource(settings_cls, toml_file=TOML_FILE_PATH),
            YamlConfigSettingsSource(settings_cls, yaml_file=YAML_FILE_PATH),
        )
