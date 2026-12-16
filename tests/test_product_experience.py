import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")

class ProductExperienceTests(unittest.TestCase):
    def test_product_metrics_navigation_and_dashboard(self):
        self.assertIn('data-page="metrics"', HTML)
        self.assertIn("function renderProductMetrics()", HTML)
        self.assertIn("North Star", HTML)
        self.assertIn("Economia e ROI", HTML)
        self.assertIn("métricas de adoção e resultado comercial ainda não instrumentadas", HTML)

    def test_insights_tab_has_three_human_review_recommendations(self):
        self.assertIn('data-tab="insights"', HTML)
        self.assertIn("INS-01", HTML)
        self.assertIn("INS-02", HTML)
        self.assertIn("INS-03", HTML)
        self.assertIn("data-insight-approve", HTML)
        self.assertIn("data-insight-reject", HTML)
        self.assertIn("data-insight-reproposal", HTML)

    def test_insights_and_product_metrics_reuse_canonical_portfolio(self):
        self.assertIn("const snap=financeSnapshot()", HTML)
        self.assertIn("function buildInitialInsights()", HTML)
        self.assertIn("portfolio.length", HTML)
        self.assertIn("North Star · Plano aprovado e resultado conciliado", HTML)
        self.assertIn("ROI", HTML)
        self.assertIn("Não há telemetria real", HTML)

    def test_vector_brand_assets_are_referenced(self):
        self.assertIn("/assets/branding/Serasa_Experian_Logo_Horizontal.svg", HTML)
        self.assertIn("/assets/avatar_x/Avatar_X_2D_Principal.png", HTML)
        self.assertIn("/assets/avatar_x/Avatar_X_3D_Principal.png", HTML)

    def test_help_center_and_human_handoff_are_available(self):
        self.assertIn('data-page="help"', HTML)
        self.assertIn("function renderHelpBody()", HTML)
        self.assertIn("HELP_FAQS", HTML)
        self.assertIn("/api/handoff", HTML)
        self.assertIn("supportConsent", HTML)
        self.assertIn("addResolutionCheck(message)", HTML)

    def test_marketing_and_support_documents_exist(self):
        self.assertTrue((ROOT / "docs/gtm/GO_TO_MARKET_EXPERIAN_STRATEGY_AI.md").exists())
        self.assertTrue((ROOT / "docs/product/JORNADA_COMPLETA_USUARIO_X.md").exists())
        self.assertTrue((ROOT / "docs/product/ONE_PAGE_EXECUTIVO.html").exists())
        self.assertTrue((ROOT / "docs/support/FAQ_FALLBACK_HITL_X.md").exists())
        self.assertTrue((ROOT / "docs/support/CENTRAL_AJUDA_HITL_X.md").exists())
        self.assertTrue((ROOT / "api/handoff.py").exists())
        self.assertTrue((ROOT / "api/collections.py").exists())
        self.assertTrue((ROOT / "tests/test_collections.py").exists())
        self.assertTrue((ROOT / "tests/test_handoff.py").exists())

if __name__ == "__main__":
    unittest.main()
