__all__ = (
    "get_attr_or_item",
)

get_attr_or_item = lambda target, attr_or_key: (target.get(attr_or_key) if isinstance(target, dict) else getattr(target, attr_or_key, None))
