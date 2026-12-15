import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
DASH = (ROOT / "assets/home_dashboard.js").read_text(encoding="utf-8")
ALL = HTML + "\n" + DASH

class HomeDashboardTests(unittest.TestCase):
    def test_home_is_the_default_landing_page(self):
        self.assertIn("let currentPage='home'", HTML)
        self.assertIn('<button class="nav active" data-page="home">', HTML)
        self.assertIn("if(p==='home')return renderDashboard();", HTML)

    def test_home_has_cross_product_decision_panels(self):
        for widget in ("cash", "customers", "risk", "credit", "actions", "decisions", "integrations", "metrics"):
            self.assertIn('"' + widget + '"', ALL)
        self.assertIn("function renderDashboard()", DASH)
        self.assertIn("function homeDashWidget(", DASH)
        self.assertIn('data-go="', DASH)

    def test_dashboard_customization_persists_and_reorders_locally(self):
        self.assertIn("experian_strategy_ai_dashboard_v1", DASH)
        self.assertIn("function homeDashLoad()", DASH)
        self.assertIn("function homeDashSave()", DASH)
        self.assertIn("data-home-visible", DASH)
        self.assertIn("homeDashReset", DASH)
        self.assertIn("data-home-move", DASH)

    def test_dashboard_derives_metrics_from_existing_product_state(self):
        self.assertIn("function financeSnapshot()", HTML)
        self.assertIn("portfolio.map(r=>({item:r,signal:riskSignal(r)}))", DASH)
        self.assertIn("actionPlans.reduce(", DASH)
        self.assertIn("insightRecommendations.filter(", DASH)

    def test_integration_status_can_be_refreshed_and_fallback_is_explained(self):
        self.assertIn("async function refreshHomeDashRuntime(", DASH)
        self.assertIn('fetch("/api/health")', DASH)
        self.assertIn('fetch("/api/selic")', DASH)
        self.assertIn("Indisponível · dado futuro bloqueado", DASH)
        self.assertIn('"integrations","Ver integrações"', DASH)

    def test_empty_custom_dashboard_has_recovery_guidance(self):
        self.assertIn("Todos os painéis estão ocultos", HTML + DASH)
        self.assertIn("Restaurar padrão", DASH)

if __name__ == "__main__":
    unittest.main()
