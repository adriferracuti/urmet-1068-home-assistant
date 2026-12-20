"""Urmet-specific ADM-CID framing support."""

import re
from typing import Any

from pysiaalarm import SIAEvent

_URMET_ROUTE = re.compile(
    r'^(?P<prefix>[A-Fa-f0-9]{8}"ADM-CID"[0-9]{4})'
    r'(?P<line>L[A-Fa-f0-9]{1,6})(?P<receiver>R[A-Fa-f0-9]{1,6})'
    r'(?P<rest>.*)$'
)


def install_urmet_parser() -> None:
    """Teach pysiaalarm to accept the route order sent by Urmet 1068."""
    if getattr(SIAEvent.from_line, "_urmet_1068", False):
        return

    original_from_line = SIAEvent.from_line.__func__

    def from_line(
        cls: type[SIAEvent],
        incoming: str,
        accounts: dict[str, Any] | None = None,
    ) -> SIAEvent:
        route_order = _URMET_ROUTE.match(incoming)
        if route_order is None:
            return original_from_line(cls, incoming, accounts)

        canonical = (
            route_order["prefix"]
            + route_order["receiver"]
            + route_order["line"]
            + route_order["rest"]
        )
        event = original_from_line(cls, canonical, accounts)
        if event.partition is not None:
            event.id, event.ri = event.ri, event.partition
        event.full_message = incoming[8:]
        event.msg_crc = incoming[:4]
        event.length = incoming[4:8]
        event.calc_crc = event._crc_calc(event.full_message)
        return event

    from_line._urmet_1068 = True  # type: ignore[attr-defined]
    SIAEvent.from_line = classmethod(from_line)
