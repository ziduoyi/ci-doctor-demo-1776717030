from __future__ import annotations

from demo.render import render_item_count


def get_payload(external_names: bool = False) -> dict[str, int]:
    return render_item_count(11, external_names=external_names)
