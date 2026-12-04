import unittest
import sla


class SLATests(unittest.TestCase):
    def ticket(self, **changes):
        return dict({"id": "T1", "priority": "P1", "opened": "2026-11-02T08:00:00+00:00",
                     "closed": "2026-11-02T12:00:00+00:00"}, **changes)

    def test_exact_boundary(self):
        self.assertEqual(sla.report([self.ticket()])["closed_ticket_compliance"], 1)

    def test_open_at_risk(self):
        self.assertEqual(sla.report([self.ticket(closed="")])["tickets"][0]["status"], "at_risk")

    def test_overdue(self):
        self.assertEqual(sla.report([self.ticket(opened="2026-11-02T07:00:00+00:00", closed="")])["tickets"][0]["status"], "overdue")

    def test_invalid_priority_and_duplicate(self):
        result = sla.report([self.ticket(), self.ticket(), self.ticket(id="T2", priority="P0")])
        self.assertEqual(len(result["rejected"]), 2)

    def test_future_date(self):
        self.assertEqual(len(sla.report([self.ticket(closed="2026-11-03T12:00:00+00:00")])["rejected"]), 1)



if __name__ == "__main__":
    unittest.main()
