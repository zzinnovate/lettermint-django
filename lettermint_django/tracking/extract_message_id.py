"""``extract_message_id()``: the ``message_id`` in Lettermint's answer to a send."""

from __future__ import annotations

from collections.abc import Mapping


def extract_message_id(response: object) -> str | None:
    """Return the message id of a send response, or ``None`` when it holds none."""
    if not isinstance(response, Mapping):
        return None
    message_id = response.get("message_id")
    if isinstance(message_id, str) and message_id.strip():
        return message_id.strip()
    return None
