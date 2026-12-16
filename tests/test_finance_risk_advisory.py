import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")

class FinanceRiskAdvisoryTests(unittest.TestCase):
    def test_finance_dashboard_and_cash_flow_scenarios(self):
        self.assertIn("function renderFinanceAdvisory()", HTML)
        self.assertIn("Cenários de saldo final", HTML)
        self.assertIn("Conservador", HTML)
        self.assertIn("Favorável", HTML)
        self.assertIn("cobertura de obrigações", HTML.lower())

    def test_credit_comparison_discloses_total_cost_limits(self):
        self.assertIn("function financePriceInstallment(", HTML)
        self.assertIn("function runCreditComparison()", HTML)
        self.assertIn("CET", HTML)
        self.assertIn("IOF", HTML)
        self.assertIn("Ofertas, taxas e valores inteiramente sintéticos", HTML)

    def test_credit_denial_is_educational_not_authoritative(self):
        self.assertIn("function explainCreditDenial()", HTML)
        self.assertIn("Não identifica a razão real", HTML)
        self.assertIn("nem garante aprovação", HTML)

    def test_risk_explanation_and_mitigation_are_visible(self):
        self.assertIn("function riskSignal(r)", HTML)
        self.assertIn("function renderRiskAdvisory()", HTML)
        self.assertIn("Cenário favorável", HTML)
        self.assertIn("Cenário adverso", HTML)
        self.assertIn("Não é Serasa Score", HTML)

    def test_bcb_failure_guides_user_to_integrations(self):
        self.assertIn("function showSelicUnavailable(message)", HTML)
        self.assertIn("action.onclick=()=>setPage('integrations')", HTML)
        self.assertIn("temporariamente indisponível", HTML)

    def test_x_voice_uses_deeper_pitch_and_faster_natural_rate(self):
        self.assertIn("utterance.rate=tone==='grave-neutral'?1.04:1.02", HTML)
        self.assertIn("utterance.pitch=tone==='grave-neutral'?0.78:0.92", HTML)
        self.assertIn("setTimeout(next,70)", HTML)
        self.assertIn("grave-neutral", HTML)

if __name__ == "__main__":
    unittest.main()
