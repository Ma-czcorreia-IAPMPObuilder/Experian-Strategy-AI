import json, os, sys, unittest
from unittest.mock import patch
from io import BytesIO
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))
import brasilapi

class BrasilApiTests(unittest.TestCase):
    def test_returns_minimal_sample_values_and_latency(self):
        payload={"razao_social":"Banco do Brasil S.A.","descricao_situacao_cadastral":"ATIVA","municipio":"BRASILIA","uf":"DF","cnpj":"00000000000191"}
        class FakeResponse:
            status=200
            def __enter__(self): return self
            def __exit__(self,*args): return False
            def read(self): return json.dumps(payload).encode()
        with patch.object(brasilapi, "urlopen", return_value=FakeResponse()):
            result=brasilapi.check_brasilapi()
        self.assertTrue(result["available"])
        self.assertEqual(result["sample_values"]["razao_social"], "Banco do Brasil S.A.")
        self.assertEqual(result["test_cnpj_masked"], "00.000.000/0001-91")
        self.assertIn("latency_ms", result)

    def test_failure_is_safe_and_does_not_raise(self):
        with patch.object(brasilapi, "urlopen", side_effect=TimeoutError()):
            result=brasilapi.check_brasilapi()
        self.assertFalse(result["available"])
        self.assertEqual(result["error"], "public_api_unavailable")

if __name__ == "__main__": unittest.main()
