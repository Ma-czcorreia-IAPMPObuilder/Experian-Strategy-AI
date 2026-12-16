import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = (ROOT / "index.html").read_text(encoding="utf-8")


class TestReportsAndClientSettings(unittest.TestCase):
    def test_reports_reuses_shared_finance_and_portfolio_sources(self):
        self.assertIn("function renderReports()", INDEX)
        self.assertIn("financeSnapshot()", INDEX)
        self.assertIn("portfolio", INDEX)
        self.assertIn("actionPlans", INDEX)
        self.assertIn("reportScenarioRows", INDEX)

    def test_reports_includes_aging_exposure_and_export(self):
        for marker in [
            "Envelhecimento da carteira vencida",
            "Exposição por cliente e prioridade de cobrança",
            "exportFullReportCsv",
            "printFullReport",
            "riskSignal(r)",
            "Risco operacional por cliente",
        ]:
            self.assertIn(marker, INDEX)

    def test_csv_import_is_preview_then_confirm(self):
        for marker in [
            "FileReader",
            "prepareClientCsv",
            "clientImportPreview",
            "confirmClientImport",
            "commitClientCsv",
        ]:
            self.assertIn(marker, INDEX)
        self.assertIn("2*1024*1024", INDEX)
        self.assertIn("10001", INDEX)

    def test_dedup_uses_multiple_identity_keys_and_review_queue(self):
        for marker in [
            "normalizeRegistryDocument",
            "externalcustomerid",
            "findRegistryMatches",
            "sameEmail",
            "sameName",
            "stats.review++",
        ]:
            self.assertIn(marker, INDEX)

    def test_registry_merge_is_conservative_and_idempotent_demo(self):
        self.assertIn("if(!item[k]&&customer[k])item[k]=customer[k]", INDEX)
        self.assertIn("simulateErpCustomerSync", INDEX)
        self.assertIn("ERP-DEMO-001", INDEX)
        self.assertIn("ERP PME Demo", INDEX)

    def test_external_connectors_are_explicitly_not_real(self):
        self.assertIn("não é armazenamento corporativo", INDEX)
        self.assertIn("Planejado", INDEX)
        self.assertIn("Nenhum sistema externo foi acessado", INDEX)
        self.assertIn("localStorage", INDEX)


if __name__ == "__main__":
    unittest.main()
