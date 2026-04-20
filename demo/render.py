from __future__ import annotations


def render_item_count(count: int, external_names: bool = False) -> dict[str, int]:
    """Return a small payload used by an API route."""
    if external_names:
        # BUG: should return itemCount when external_names=True.
        return {"count": count}
    return {"count": count}
