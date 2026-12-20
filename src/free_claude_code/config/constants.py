"""Shared defaults used by config models and provider adapters."""

DEFAULT_MODEL = "nvidia_nim/nvidia/nemotron-3-ultra-550b-a55b"

# Client context allocation when the provider reports no model limit.
DEFAULT_MODEL_CONTEXT_TOKENS = 200_000

# Proxy token shipped in the source; public, so it never protects anything.
DEFAULT_PROXY_AUTH_TOKEN = "freecc"

# Total upstream tries per model for one request, including the first.
PROVIDER_MAX_ATTEMPTS_DEFAULT = 5

# HTTP client connect timeout (seconds).
HTTP_CONNECT_TIMEOUT_DEFAULT = 30.0

# Anthropic Messages API default when the client omits max_tokens.
ANTHROPIC_DEFAULT_MAX_OUTPUT_TOKENS = 81920
