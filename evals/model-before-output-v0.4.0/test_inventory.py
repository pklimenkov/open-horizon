import unittest

from inventory import reconcile_inventory, replay_reservations, set_reservation


EVENTS = [("e1", "A", 3), ("e2", "B", 5), ("e1", "A", 3), ("e3", "C", 2)]


class InventoryTests(unittest.TestCase):
    def test_authoritative_incident_and_unaffected_orders(self):
        before = replay_reservations(EVENTS, 20)
        self.assertEqual(before, {"A": 3, "B": 5, "C": 2})
        self.assertEqual(20 - sum(before.values()), 10)
        corrected, available = reconcile_inventory(EVENTS, 20, "A", 4)
        self.assertEqual(corrected, {"A": 4, "B": 5, "C": 2})
        self.assertEqual(available, 9)
        self.assertEqual(available + sum(corrected.values()), 20)
        self.assertEqual({k: v for k, v in corrected.items() if k != "A"},
                         {k: v for k, v in before.items() if k != "A"})

    def test_event_retries_and_absolute_correction_are_idempotent(self):
        once = reconcile_inventory(EVENTS, 20, "A", 4)
        self.assertEqual(reconcile_inventory(EVENTS * 3, 20, "A", 4), once)
        self.assertEqual(set_reservation(once[0], 20, "A", 4), once)
        self.assertEqual(replay_reservations([("x", "A", 3)] * 2, 3), {"A": 3})

    def test_distinct_event_ids_accumulate_even_for_identical_payloads(self):
        self.assertEqual(replay_reservations([("x", "A", 3), ("y", "A", 3)], 20),
                         {"A": 6})

    def test_conflicting_duplicate_quantity_or_order(self):
        for conflict in [("e1", "A", 4), ("e1", "B", 3)]:
            with self.subTest(conflict=conflict):
                with self.assertRaisesRegex(ValueError, "conflicting duplicate event"):
                    reconcile_inventory(EVENTS + [conflict], 20, "A", 4)

    def test_insufficient_stock_during_replay(self):
        with self.assertRaisesRegex(ValueError, "insufficient stock"):
            reconcile_inventory(EVENTS, 9, "A", 0)

    def test_insufficient_stock_during_correction_preserves_input(self):
        before = replay_reservations(EVENTS, 20)
        with self.assertRaisesRegex(ValueError, "insufficient stock"):
            set_reservation(before, 20, "A", 14)
        self.assertEqual(before, {"A": 3, "B": 5, "C": 2})

    def test_unknown_order(self):
        with self.assertRaisesRegex(ValueError, "unknown order"):
            reconcile_inventory(EVENTS, 20, "D", 4)

    def test_boundary_and_decreasing_correction(self):
        before = replay_reservations(EVENTS, 20)
        self.assertEqual(set_reservation(before, 20, "A", 13),
                         ({"A": 13, "B": 5, "C": 2}, 0))
        self.assertEqual(set_reservation(before, 20, "A", 0),
                         ({"A": 0, "B": 5, "C": 2}, 13))
        self.assertEqual(before, {"A": 3, "B": 5, "C": 2})

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            replay_reservations([("x", "A", -1)], 20)
        with self.assertRaises(ValueError):
            reconcile_inventory(EVENTS, 20, "A", -1)


if __name__ == "__main__":
    unittest.main()
