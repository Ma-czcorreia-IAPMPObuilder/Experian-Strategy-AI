import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/"data/demo_portfolio.json").read_text(encoding="utf-8"))
HTML=(ROOT/"index.html").read_text(encoding="utf-8")
DASH=(ROOT/"assets/home_dashboard.js").read_text(encoding="utf-8")


class DemoPortfolioTests(unittest.TestCase):
    def test_dataset_has_at_least_20_unique_synthetic_pmes(self):
        customers=DATA["customers"]
        self.assertEqual(len(customers),24)
        self.assertEqual(len({x["id"] for x in customers}),24)
        self.assertEqual(len({x["client"] for x in customers}),24)
        self.assertIn("sintético",DATA["metadata"]["classification"].lower())

    def test_each_customer_has_context_persona_behavior_and_segment(self):
        for customer in DATA["customers"]:
            for key in ["client","sector","company_size","persona","region","context","payment_behavior","profile_summary","risk_profile"]:
                self.assertTrue(customer.get(key),f"{customer.get('id')} missing {key}")
            self.assertIn(customer["synthetic_rating"],["A","B","C","D","E"])

    def test_receivable_totals_reconcile_to_customer_rows(self):
        customers=DATA["customers"]
        overdue=[x for x in customers if x["receivable"]["days_overdue"]>0]
        current=[x for x in customers if x["receivable"]["days_overdue"]==0]
        self.assertEqual(len(overdue),18)
        self.assertEqual(len(current),6)
        self.assertEqual(sum(x["receivable"]["amount_brl"] for x in overdue),DATA["totals"]["overdue_brl"])
        self.assertEqual(sum(x["receivable"]["amount_brl"] for x in current),DATA["totals"]["current_brl"])
        self.assertEqual(sum(x["receivable"]["amount_brl"] for x in customers),DATA["totals"]["total_brl"])
        self.assertEqual(DATA["totals"]["total_brl"],352400.0)

    def test_contact_channels_are_limited_to_explicit_consent(self):
        for customer in DATA["customers"]:
            for channel in customer["allowed_channels"]:
                self.assertIs(customer["consent"].get(channel),True,f"{customer['id']} has a channel without consent")
            self.assertTrue(set(customer["allowed_channels"]).issubset(DATA["channels"]))

    def test_dataset_does_not_contain_direct_contact_or_national_ids(self):
        forbidden={"email","phone","telephone","cnpj","cpf","document","address","mobile"}
        for customer in DATA["customers"]:
            self.assertFalse(forbidden.intersection({k.lower() for k in customer.keys()}))
        self.assertFalse(forbidden.intersection({k.lower() for k in DATA["metadata"].keys()}))

    def test_frontend_fetches_one_versioned_dataset_before_render(self):
        self.assertIn("fetch('/data/demo_portfolio.json'",HTML)
        self.assertIn("function normalizeCustomerRecord",HTML)
        self.assertIn("function financeSnapshot()",HTML)
        self.assertIn("function riskSignal(r)",HTML)
        self.assertIn("function renderReceivables()",HTML)
        self.assertIn("function renderReports()",HTML)
        self.assertIn("initializePortfolio();",HTML)
        self.assertIn("portfolio.length",DASH)
        self.assertIn("portfolioTimingLabel(r)",DASH)


if __name__=="__main__":
    unittest.main()
