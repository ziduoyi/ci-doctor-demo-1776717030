from __future__ import annotations

from demo.api import get_payload


def test_external_names_uses_itemCount() -> None:
    assert get_payload(external_names=True) == {"itemCount": 11}
