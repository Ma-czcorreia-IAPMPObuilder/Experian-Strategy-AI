import os, sys, unittest, json
from unittest.mock import patch
from io import BytesIO
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','api'))
import agent
class AgentTests(unittest.TestCase):
    def test_rank_returns_five_ordered(self):
        rows=agent.rank_receivables(5)
        self.assertEqual(len(rows),5)
        self.assertEqual(rows,sorted(rows,key=lambda x:(-x['priority_score'],-x['amount'])))
    def test_simulation_is_deterministic(self):
        x=agent.simulate_cash_impact(15,5)
        self.assertEqual(x['overdue_exposure_brl'],64300)
        self.assertEqual(x['illustrative_incremental_regularization_brl'],3215)
    def test_draft_never_sends(self):
        x=agent.draft_collection_action()
        self.assertFalse(x['sent']); self.assertTrue(x['requires_human_approval'])
    def test_followup_is_local(self):
        x=agent.create_followup_plan()
        self.assertFalse(x['created_externally']); self.assertTrue(x['requires_human_approval'])
    def test_demo_mode_explicit(self):
        with patch.dict(os.environ,{},clear=True):
            x=agent.run_agent('analise a carteira')
        self.assertEqual(x['mode'],'deterministic-demo'); self.assertIn('tool_results',x)
    def test_openai_tool_calling_roundtrip_mocked(self):
        class FakeResponse:
            def __init__(self,payload): self.payload=json.dumps(payload).encode()
            def __enter__(self): return self
            def __exit__(self,*args): return False
            def read(self): return self.payload
        first={'choices':[{'message':{'role':'assistant','content':None,'tool_calls':[{'id':'call_1','type':'function','function':{'name':'simulate_cash_impact','arguments':'{\"horizon_days\":15,\"scenario_pp\":5}'}}]}}]}
        second={'choices':[{'message':{'role':'assistant','content':'Sou X. O cenário foi calculado com sucesso.'}}]}
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only-not-a-real-key'}), patch.object(agent.urllib.request,'urlopen',side_effect=[FakeResponse(first),FakeResponse(second)]):
            x=agent.run_agent('simule o caixa')
        self.assertEqual(x['mode'],'openai-tool-calling')
        self.assertEqual(x['tool_results']['simulate_cash_impact']['illustrative_incremental_regularization_brl'],3215)
if __name__=='__main__': unittest.main()
