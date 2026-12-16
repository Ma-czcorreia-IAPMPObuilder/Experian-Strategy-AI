import json
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("node"), "Node.js is required to test the browser speech formatter")
class VoiceSpeechTests(unittest.TestCase):
    def run_formatter(self, samples):
        script = (
            "const voice = require('./assets/voice_text.js');"
            "const samples = " + json.dumps(samples, ensure_ascii=False) + ";"
            "process.stdout.write(JSON.stringify(samples.map(voice.normalizeSpeechText)));"
        )
        result = subprocess.run(
            ["node", "-e", script],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        return json.loads(result.stdout)

    def test_brl_and_percentage_points_are_spoken_as_words(self):
        spoken, = self.run_formatter([
            "Sou X. A exposição vencida é R$ 64.300. "
            "No cenário hipotético de +5 p.p., o impacto incremental é R$ 3.215."
        ])
        self.assertIn("Sou Équis.", spoken)
        self.assertIn("sessenta e quatro mil e trezentos reais", spoken)
        self.assertIn("mais cinco pontos percentuais", spoken)
        self.assertIn("três mil, duzentos e quinze reais", spoken)

    def test_currency_cents_are_preserved(self):
        spoken, = self.run_formatter(["O total é R$ 3.215,50."])
        self.assertIn("três mil, duzentos e quinze reais e cinquenta centavos", spoken)

    def test_x_in_other_context_is_not_changed(self):
        spoken, = self.run_formatter(["O eixo X permanece no gráfico."])
        self.assertEqual("O eixo X permanece no gráfico.", spoken)


if __name__ == "__main__":
    unittest.main()
