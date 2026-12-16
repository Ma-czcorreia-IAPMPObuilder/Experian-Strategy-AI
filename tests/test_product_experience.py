import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
HITL = (ROOT / "assets/hitl_guardrails.js").read_text(encoding="utf-8")


class ProductExperienceTests(unittest.TestCase):
    def test_hitl_guardrails_navigation_and_workspace(self):
        self.assertIn('data-page="hitl"', HTML)
        self.assertIn("Guardrails HITL", HTML)
        self.assertIn("function renderHitlGuardrails()", HTML)
        self.assertIn("Catálogo de guardrails", HTML)
        self.assertIn("Matriz de responsabilidades e aprovação", HTML)
        self.assertIn("Administração da ação humana e encerramento", HTML)
        self.assertIn("Resoluções com ação humana", HTML)
        self.assertIn("Resoluções sem ação humana", HTML)
        self.assertIn("experian_strategy_ai_hitl_governance_v1", HTML)
        self.assertIn("Exportar governança (JSON)", HTML)
        self.assertNotIn("function renderProductMetrics()", HTML)

    def test_hitl_governance_module_protects_baseline_and_requires_evidence(self):
        self.assertIn("GR-001", HITL)
        self.assertIn("GR-006", HITL)
        self.assertIn("Guardrails obrigatórios não podem ser desativados", HITL)
        self.assertIn("A resolução sem intervenção está bloqueada", HITL)
        self.assertIn("referência de evidência", HITL.lower())
        self.assertIn("without_human", HITL)
        self.assertIn("with_human", HITL)

    def test_risk_page_renders_only_specific_risk_hero(self):
        self.assertIn("if(p==='risk')return renderRiskAdvisory();", HTML)
        self.assertIn("Risco por cliente: sinais, impacto e mitigação", HTML)
        self.assertEqual(HTML.count("Risco por cliente: sinais, impacto e mitigação"), 1)
        self.assertIn("Agente X analisando risco", HTML)

    def test_insights_tab_has_human_review_recommendations(self):
        self.assertIn('data-tab="insights"', HTML)
        self.assertIn("INS-01", HTML)
        self.assertIn("INS-02", HTML)
        self.assertIn("INS-03", HTML)
        self.assertIn("data-insight-approve", HTML)
        self.assertIn("data-insight-reject", HTML)
        self.assertIn("data-insight-reproposal", HTML)

    def test_insights_reuse_the_canonical_portfolio(self):
        self.assertIn("function buildInitialInsights()", HTML)
        self.assertIn("portfolio.length", HTML)
        self.assertIn("financeSnapshot()", HTML)
        self.assertIn("Aguardando aprovação humana", HTML)

    def test_vector_brand_and_avatar_assets_are_preserved(self):
        self.assertIn("/assets/branding/Serasa_Experian_Logo_Horizontal.svg", HTML)
        self.assertIn("/assets/avatar_x/Avatar_X_2D_Principal.png", HTML)
        self.assertIn("/assets/avatar_x/Avatar_X_3D_Principal.png", HTML)
        self.assertIn("/assets/voice_text.js", HTML)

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
        self.assertTrue((ROOT / "docs/product/GUARDRAILS_HITL_GOVERNANCA.md").exists())
        self.assertTrue((ROOT / "api/handoff.py").exists())
        self.assertTrue((ROOT / "api/collections.py").exists())
        self.assertTrue((ROOT / "tests/test_collections.py").exists())
        self.assertTrue((ROOT / "tests/test_handoff.py").exists())
        self.assertTrue((ROOT / "tests/test_hitl_guardrails.py").exists())


if __name__ == "__main__":
    unittest.main()
