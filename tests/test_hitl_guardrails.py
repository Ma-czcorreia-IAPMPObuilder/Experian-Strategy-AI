import json
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("node"), "Node.js is required to test HITL domain transitions")
class HitlGovernanceTests(unittest.TestCase):
    def run_js(self, code):
        script = "const hitl = require('./assets/hitl_guardrails.js');" + code
        result = subprocess.run(["node", "-e", script], cwd=ROOT, check=True, capture_output=True, text=True)
        return json.loads(result.stdout)

    def test_default_baseline_is_complete_and_mandatory(self):
        result = self.run_js("""
          const s=hitl.createDefaultState();
          process.stdout.write(JSON.stringify({ruleIds:s.rules.map(x=>x.id),mandatoryEnabled:s.rules.filter(x=>x.mandatory).every(x=>x.enabled),summary:hitl.summarize(s)}));
        """)
        self.assertEqual(len(result["ruleIds"]), 6)
        self.assertTrue(result["mandatoryEnabled"])
        self.assertEqual(result["summary"]["resolvedWithHuman"], 1)
        self.assertEqual(result["summary"]["resolvedWithoutHuman"], 1)
        self.assertEqual(result["summary"]["blocked"], 1)

    def test_mandatory_rule_cannot_be_disabled(self):
        result = self.run_js("""
          const s=hitl.createDefaultState();let message='';
          try{hitl.toggleCustomRule(s,'GR-001',false,'2026-12-16T00:00:00Z')}catch(e){message=e.message}
          process.stdout.write(JSON.stringify({message,enabled:s.rules.find(x=>x.id==='GR-001').enabled}));
        """)
        self.assertIn("não podem ser desativados", result["message"])
        self.assertTrue(result["enabled"])

    def test_human_required_case_cannot_be_resolved_without_human(self):
        result = self.run_js("""
          const s=hitl.createDefaultState();let message='';
          try{hitl.resolveCase(s,'HITL-DEMO-001',{mode:'without_human',reason:'Condição foi corrigida',evidence:'EV-001'})}catch(e){message=e.message}
          process.stdout.write(JSON.stringify({message,status:s.cases.find(x=>x.id==='HITL-DEMO-001').status}));
        """)
        self.assertIn("exige ação humana", result["message"])
        self.assertEqual(result["status"], "blocked")

    def test_monitoring_case_can_be_resolved_without_human_with_evidence(self):
        result = self.run_js("""
          const s=hitl.createDefaultState();
          const c=hitl.createCase(s,{id:'CASE-MONITOR-01',title:'Alerta sem divergência',ruleId:'GR-006',description:'Conferência local da atualização de dados.'},'2026-12-16T10:00:00Z');
          hitl.resolveCase(s,c.id,{mode:'without_human',reason:'A condição foi conciliada localmente.',evidence:'EVIDENCE-01',at:'2026-12-16T10:05:00Z'});
          process.stdout.write(JSON.stringify({status:c.status,mode:c.resolution.mode,summary:hitl.summarize(s)}));
        """)
        self.assertEqual(result["status"], "resolved_without_human")
        self.assertEqual(result["mode"], "without_human")
        self.assertEqual(result["summary"]["resolvedWithoutHuman"], 2)

    def test_human_decision_requires_role_reason_and_evidence(self):
        result = self.run_js("""
          const s=hitl.createDefaultState();
          const c=hitl.createCase(s,{id:'CASE-FIN-01',title:'Revisar pagamento simulado',ruleId:'GR-003',description:'Solicitação sintética de etapa financeira.'},'2026-12-16T10:00:00Z');
          let failed=false;try{hitl.resolveCase(s,c.id,{mode:'with_human',role:'Financeiro',decision:'approved',reason:'curto',evidence:'E1'})}catch(e){failed=true}
          hitl.resolveCase(s,c.id,{mode:'with_human',role:'Financeiro',decision:'approved',reason:'Premissas revisadas pela área responsável.',evidence:'FINANCE-REVIEW-01',at:'2026-12-16T10:10:00Z'});
          process.stdout.write(JSON.stringify({failed,status:c.status,role:c.resolution.role}));
        """)
        self.assertTrue(result["failed"])
        self.assertEqual(result["status"], "resolved_with_human")
        self.assertEqual(result["role"], "Financeiro")

    def test_custom_rule_can_be_created_edited_and_paused(self):
        result = self.run_js("""
          const s=hitl.createDefaultState(),draft={title:'Divergência bancária',category:'Financeiro',mode:'require_human',ownerRole:'Financeiro',description:'Revisar divergência antes de qualquer instrução de pagamento.'};
          const created=hitl.upsertCustomRule(s,draft,'2026-12-16T10:00:00Z');
          hitl.upsertCustomRule(s,{...draft,id:created.id,title:'Divergência bancária material'},'2026-12-16T10:01:00Z');
          hitl.toggleCustomRule(s,created.id,false,'2026-12-16T10:02:00Z');
          const updated=s.rules.find(x=>x.id===created.id);
          process.stdout.write(JSON.stringify({title:updated.title,enabled:updated.enabled}));
        """)
        self.assertEqual(result["title"], "Divergência bancária material")
        self.assertFalse(result["enabled"])

    def test_responsibility_requires_distinct_valid_primary_and_backup_roles(self):
        result = self.run_js("""
          const s=hitl.createDefaultState();let rejected=false;
          try{hitl.updateResponsibility(s,'privacy','Financeiro','Financeiro','2026-12-16T00:00:00Z')}catch(e){rejected=true}
          hitl.updateResponsibility(s,'privacy','Jurídico / Privacidade','Gestão executiva','2026-12-16T00:01:00Z');
          process.stdout.write(JSON.stringify({rejected,row:s.responsibilities.find(x=>x.id==='privacy')}));
        """)
        self.assertTrue(result["rejected"])
        self.assertEqual(result["row"]["backup"], "Gestão executiva")


if __name__ == "__main__":
    unittest.main()
