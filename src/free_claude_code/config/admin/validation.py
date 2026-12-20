"""Settings-backed Admin config validation."""

from collections.abc import Mapping

from pydantic import ValidationError

from free_claude_code.config.constants import DEFAULT_PROXY_AUTH_TOKEN
from free_claude_code.config.loader import (
    compose_settings_snapshot,
    format_validation_errors,
)
from free_claude_code.config.settings import Settings

MISSING_MESSAGING_DIR_ERROR = (
    "Set an Allowed Directory before turning on messaging. Phone prompts run "
    "Claude Code without permission prompts in that folder."
)
PUBLIC_PROXY_TOKEN_ERROR = (
    f"API/CLI Auth Token is still the public default {DEFAULT_PROXY_AUTH_TOKEN!r}. "
    "Set your own token before turning on Require API Authentication."
)


def settings_from_values(
    values: Mapping[str, str],
    process: Mapping[str, str],
) -> tuple[Settings | None, list[str]]:
    """Build the prospective Settings snapshot without reading dotenv files."""

    try:
        settings = compose_settings_snapshot(values, process).settings
    except ValidationError as exc:
        return None, format_validation_errors(exc)
    if (
        settings.proxy_auth_enabled
        and settings.proxy_auth_token == DEFAULT_PROXY_AUTH_TOKEN
    ):
        return None, [PUBLIC_PROXY_TOKEN_ERROR]
    if settings.messaging_bot_configured and settings.allowed_dir is None:
        return None, [MISSING_MESSAGING_DIR_ERROR]
    return settings, []
