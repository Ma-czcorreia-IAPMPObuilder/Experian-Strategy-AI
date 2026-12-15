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
        first={'output':[{'type':'function_call','call_id':'call_1','name':'simulate_cash_impact','arguments':'{\"horizon_days\":15,\"scenario_pp\":5}'}]}
        second={'output_text':'Sou X. O cenário foi calculado com sucesso.','output':[{'type':'message','content':[{'type':'output_text','text':'Sou X. O cenário foi calculado com sucesso.'}]}]}
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only-not-a-real-key'}), patch.object(agent.urllib.request,'urlopen',side_effect=[FakeResponse(first),FakeResponse(second)]) as mocked:
            x=agent.run_agent('simule o caixa')
        self.assertEqual(x['mode'],'openai-responses-tool-calling')
        self.assertEqual(x['tool_results']['simulate_cash_impact']['illustrative_incremental_regularization_brl'],3215)
        self.assertEqual(mocked.call_count,2)
        first_req=mocked.call_args_list[0].args[0]
        second_req=mocked.call_args_list[1].args[0]
        self.assertTrue(first_req.full_url.endswith('/responses'))
        second_payload=json.loads(second_req.data.decode())
        self.assertTrue(any(item.get('type')=='function_call_output' and item.get('call_id')=='call_1' for item in second_payload['input']))

    def test_rate_limit_retries_then_succeeds(self):
        class FakeResponse:
            def __init__(self,payload): self.payload=json.dumps(payload).encode()
            def __enter__(self): return self
            def __exit__(self,*args): return False
            def read(self): return self.payload
        first={'output_text':'Resposta após retry.','output':[{'type':'message','content':[{'type':'output_text','text':'Resposta após retry.'}]}]}
        err=__import__('urllib.error',fromlist=['HTTPError']).HTTPError('https://api.openai.com/v1/chat/completions',429,'rate limit',{'Retry-After':'0'},BytesIO(b'{"error":{"code":"rate_limit_exceeded"}}'))
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only-not-a-real-key'}), patch.object(agent.urllib.request,'urlopen',side_effect=[err,FakeResponse(first)]), patch.object(agent.time,'sleep') as sleep:
            result=agent.run_agent('resuma')
        self.assertEqual(result['mode'],'openai-responses-tool-calling')
        sleep.assert_called_once()

    def test_quota_error_is_not_retried(self):
        err=__import__('urllib.error',fromlist=['HTTPError']).HTTPError('https://api.openai.com/v1/chat/completions',429,'quota',{},BytesIO(b'{"error":{"code":"insufficient_quota"}}'))
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only-not-a-real-key'}), patch.object(agent.urllib.request,'urlopen',side_effect=err) as call, patch.object(agent.time,'sleep') as sleep:
            with self.assertRaisesRegex(RuntimeError,'openai_quota_exceeded'):
                agent.run_agent('resuma')
        self.assertEqual(call.call_count,1)
        sleep.assert_not_called()

if __name__=='__main__': unittest.main()
