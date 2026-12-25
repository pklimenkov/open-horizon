"""Deterministic replay of reservation events and absolute corrections."""

from collections.abc import Iterable, Mapping

Event = tuple[str, str, int]  # event_id, order_id, quantity to reserve


def _check_quantity(quantity: int) -> None:
    if type(quantity) is not int or quantity < 0:
        raise ValueError("quantity must be a nonnegative integer")


def replay_reservations(events: Iterable[Event], initial_inventory: int) -> dict[str, int]:
    """Sum incremental reservations, processing each event ID exactly once."""
    _check_quantity(initial_inventory)
    seen: dict[str, tuple[str, int]] = {}
    reservations: dict[str, int] = {}
    available = initial_inventory

    for event_id, order_id, quantity in events:
        _check_quantity(quantity)
        payload = (order_id, quantity)
        if event_id in seen:
            if seen[event_id] != payload:
                raise ValueError(f"conflicting duplicate event: {event_id}")
            continue
        if quantity > available:
            raise ValueError("insufficient stock during reservation replay")
        seen[event_id] = payload
        reservations[order_id] = reservations.get(order_id, 0) + quantity
        available -= quantity

    return reservations


def set_reservation(
    reservations: Mapping[str, int],
    initial_inventory: int,
    order_id: str,
    target_quantity: int,
) -> tuple[dict[str, int], int]:
    """Set one known order's reservation absolutely; leave the input unchanged."""
    _check_quantity(initial_inventory)
    _check_quantity(target_quantity)
    if order_id not in reservations:
        raise ValueError(f"unknown order: {order_id}")
    for quantity in reservations.values():
        _check_quantity(quantity)
    if sum(reservations.values()) > initial_inventory:
        raise ValueError("insufficient stock in current reservations")

    corrected = dict(reservations)
    corrected[order_id] = target_quantity
    available = initial_inventory - sum(corrected.values())
    if available < 0:
        raise ValueError("insufficient stock for reservation correction")
    return corrected, available


def reconcile_inventory(
    events: Iterable[Event],
    initial_inventory: int,
    order_id: str,
    target_quantity: int,
) -> tuple[dict[str, int], int]:
    """Replay the authoritative ledger, correct one order, return state and stock."""
    reservations = replay_reservations(events, initial_inventory)
    return set_reservation(reservations, initial_inventory, order_id, target_quantity)


if __name__ == "__main__":
    events = [("e1", "A", 3), ("e2", "B", 5), ("e1", "A", 3), ("e3", "C", 2)]
    print(reconcile_inventory(events, 20, "A", 4))
