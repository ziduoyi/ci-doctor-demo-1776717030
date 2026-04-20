from __future__ import annotations


def render_item_count(count: int, external_names: bool = False) -> dict[str, int]:
    """Return a small payload used by an API route."""
    if external_names:
        return {"itemCount": count}
    return {"count": count}
