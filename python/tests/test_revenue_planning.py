import unittest

from python.helpers.revenue_planning import build_revenue_plan


class TestRevenuePlanning(unittest.TestCase):
    def test_rejects_contact_list_resale(self):
        plan = build_revenue_plan(
            objective="Sell compiled email lists from Gmail exports",
            revenue_model="list brokerage",
            data_source="owner-authorized Gmail export",
            owner_authorized=True,
            consent_status="unknown",
            data_provenance="first_party",
            platform_risk="high",
        )

        self.assertEqual(plan["verdict"], "REJECT")
        self.assertTrue(plan["reasons"])

    def test_allows_negated_resale_language_for_internal_work(self):
        plan = build_revenue_plan(
            objective="Summarize an owner-authorized inbox for CRM hygiene",
            revenue_model="internal operations",
            data_source="owner-authorized Gmail export",
            owner_authorized=True,
            consent_status="explicit",
            data_provenance="first_party",
            platform_risk="low",
            notes="No resale and no unsolicited outreach. Only internal support analytics.",
        )

        self.assertEqual(plan["verdict"], "PASS")
        self.assertEqual(plan["reasons"], [])


if __name__ == "__main__":
    unittest.main()
