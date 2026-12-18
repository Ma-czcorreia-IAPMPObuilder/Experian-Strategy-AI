import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
JS = (ROOT / "assets" / "product_performance.js").read_text(encoding="utf-8")
DOC = (ROOT / "docs" / "commercial" / "GO_TO_MARKET_BILLING_MLOPS_LLMOPS.md").read_text(encoding="utf-8")
HTML = (ROOT / "index.html").read_text(encoding="utf-8")

class CommercialProductTests(unittest.TestCase):
    def test_commercial_and_ai_operations_tabs_are_registered(self):
        self.assertIn('{id:"commercial",label:"Comercial & billing"}', JS)
        self.assertIn('{id:"opsai",label:"MLOps & LLMOps"}', JS)
        self.assertIn('pmPerfTab==="commercial"?pmPerfCommercial()', JS)
        self.assertIn('pmPerfTab==="opsai"?pmPerfOpsAI()', JS)

    def test_serasa_is_seller_and_sme_is_customer(self):
        self.assertIn("B2B2SMB", DOC)
        self.assertIn("Serasa Experian", DOC)
        self.assertIn("PME é a cliente", DOC)
        self.assertIn("add-on integrado", DOC)

    def test_billing_is_not_enabled_from_demo_frontend(self):
        self.assertIn("Não faturar clientes a partir do protótipo", DOC)
        self.assertIn("usage ledger", DOC)
        self.assertIn("idempotency_key", DOC)
        self.assertIn("invoice preview", DOC.lower())
        self.assertIn("não existe integração de faturamento", DOC.lower())

    def test_commercial_unit_economics_calculator_is_local(self):
        self.assertIn("function pmPerfUnitEconomics()", JS)
        self.assertIn("Gross Margin", DOC)
        self.assertIn("CAC Payback", DOC)
        self.assertIn("não são enviados nem persistidos", JS.lower())
        self.assertIn("function pmPerfCommercial()", JS)

    def test_revenue_and_ai_quality_metrics_are_documented(self):
        for term in ("MRR", "CAC", "GRR", "NRR", "Billing Accuracy", "Revenue Leakage", "Cost per Successful TQX"):
            self.assertIn(term, DOC)
        for term in ("gen_ai.client", "OpenTelemetry", "MLflow", "drift", "canary", "rollback"):
            self.assertIn(term, DOC)

if __name__ == "__main__":
    unittest.main()
