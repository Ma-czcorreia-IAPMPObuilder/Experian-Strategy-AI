import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
VOICE = (ROOT / "assets/voice_text.js").read_text(encoding="utf-8")

class ActionPlansUiTests(unittest.TestCase):
    def test_multiple_seed_cases_exist(self):
        self.assertIn("PME · Distribuição", HTML)
        self.assertIn("PME · Varejo", HTML)
        self.assertIn("PME · Serviços", HTML)

    def test_seed_plans_are_derived_from_shared_portfolio(self):
        self.assertIn("function buildSeedPlansFromPortfolio()", HTML)
        self.assertIn("portfolio.filter(r=>r.dispute)", HTML)
        self.assertIn("portfolio.filter(r=>r.days===0)", HTML)
        self.assertIn("receivableId:r.id", HTML)
        self.assertIn("experian_strategy_ai_action_plans_v2", HTML)

    def test_editable_action_fields_exist(self):
        for field in ("title", "owner", "due", "amount", "channel", "status"):
            self.assertIn(f'data-action-field="{field}"', HTML)

    def test_human_decision_and_counterproposal_flow_exist(self):
        self.assertIn("approveActionPlan", HTML)
        self.assertIn("rejectActionPlan", HTML)
        self.assertIn("rejectReason", HTML)
        self.assertIn("alternativeProposal", HTML)
        self.assertIn("submitCounterproposal", HTML)
        self.assertIn("fetch('/api/agent'", HTML)
        self.assertIn("demo:true", HTML)
        self.assertIn("Nova sugestão disponível", HTML)

    def test_local_persistence_and_export_exist(self):
        self.assertIn("experian_strategy_ai_action_plans_v2", HTML)
        self.assertIn("persistPlans", HTML)
        self.assertIn("exportPlans", HTML)

    def test_demo_never_executes_external_actions(self):
        self.assertIn("Nenhuma ação externa foi executada", HTML)
        self.assertIn("Não dispara mensagens, pagamentos", HTML)

    def test_integrations_page_checks_real_tool_calling_and_sample_values(self):
        self.assertIn("function testToolCalling", HTML)
        self.assertIn("openai-responses-tool-calling", HTML)
        self.assertIn("sample_values", HTML)
        self.assertIn("latency_ms", HTML)

    def test_voice_pronunciation_and_avatar_animation_are_present(self):
        self.assertIn('/assets/voice_text.js', HTML)
        self.assertIn("normalizeSpeechText", HTML)
        self.assertIn("Équis", VOICE)
        self.assertIn("Avatar_X_Anexo_Gemeos.webp", HTML)
        self.assertIn("experian_x_auto_speak", HTML)
        self.assertIn("voice-orb.speaking", HTML)
        self.assertIn("splitSpeechChunks", HTML)
        self.assertIn("function stopSpeechPlayback", HTML)
        self.assertIn("utterance.rate=tone==='grave-neutral'?1.04:1.02", HTML)
        self.assertIn("utterance.pitch=tone==='grave-neutral'?0.78:0.92", HTML)
        self.assertIn("setTimeout(next,70)", HTML)
        self.assertIn("voiceTone", HTML)
        self.assertIn("voiceChoice", HTML)
        self.assertIn("speechSynthesis", HTML)

if __name__ == "__main__":
    unittest.main()
