"""Utility helpers for the project."""

def json_serializer(o):
    """Serialize objects that aren't JSON serializable by default.

    - Use `model_dump()` when available (pydantic/LangChain objects).
    - Fall back to `__dict__` for plain objects (exclude private attrs).
    - Last resort: `str(o)`.
    """
    if hasattr(o, "model_dump"):
        return o.model_dump()
    if hasattr(o, "__dict__"):
        return {k: v for k, v in o.__dict__.items() if not k.startswith("_")}
    return str(o)
