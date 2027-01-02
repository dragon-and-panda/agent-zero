import unittest

from python.helpers.revenue_planning import build_revenue_plan


class TestRevenuePlanning(unittest.TestCase):
    def test_rejects_contact_list_resale_even_when_authorized(self):
        plan = build_revenue_plan(
            objective="Sell compiled email lists from a founder CRM archive",
            revenue_model="list brokerage",
            data_source="owner-authorized first-party export",
            owner_authorized=True,
            consent_status="explicit",
            data_provenance="first_party",
            platform_risk="low",
        )

        self.assertEqual(plan["verdict"], "REJECT")
        self.assertTrue(
            any("list brokerage" in reason.lower() for reason in plan["reasons"])
        )

    def test_passes_owner_authorized_inbox_hygiene(self):
        plan = build_revenue_plan(
            objective="Clean and segment a support inbox for internal CRM hygiene",
            revenue_model="internal operations improvement",
            data_source="owner-authorized first-party Gmail export",
            owner_authorized=True,
            consent_status="explicit",
            data_provenance="first_party",
            platform_risk="low",
            notes="Use Orange for churn clustering after consent filtering.",
        )

        self.assertEqual(plan["verdict"], "PASS")
        self.assertTrue(plan["personal_data_scope"])

    def test_holds_personal_data_workflow_with_unknown_consent(self):
        plan = build_revenue_plan(
            objective="Analyze inbox contacts for CRM cleanup",
            revenue_model="productized service",
            data_source="owner-authorized first-party inbox export",
            owner_authorized=True,
            consent_status="unknown",
            data_provenance="first_party",
            platform_risk="low",
        )

        self.assertEqual(plan["verdict"], "HOLD")
        self.assertIn(
            "Verify and document consent status.", plan["required_controls"]
        )


if __name__ == "__main__":
    unittest.main()
