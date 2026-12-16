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
    def test_rank_can_return_complete_24_customer_portfolio(self):
        rows=agent.rank_receivables(24)
        self.assertEqual(len(rows),24)
        self.assertEqual(len({x["id"] for x in rows}),24)
        self.assertTrue(all("sector" in x and "persona" in x and "context" in x for x in rows))

    def test_demo_summary_uses_current_portfolio_totals(self):
        result=agent.demo_response("analise a carteira")
        self.assertIn("24 PMEs sintéticas",result["assistant"])
        self.assertIn("R$ 291.900,00",result["assistant"])
        self.assertIn("R$ 14.595,00",result["assistant"])

    def test_simulation_is_deterministic(self):
        x=agent.simulate_cash_impact(15,5)
        self.assertEqual(x['overdue_exposure_brl'],291900)
        self.assertEqual(x['illustrative_incremental_regularization_brl'],14595)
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
        self.assertEqual(x['tool_results']['simulate_cash_impact']['illustrative_incremental_regularization_brl'],14595)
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
            with self.assertRaisesRegex(RuntimeError,'openai_insufficient_quota'):
                agent.run_agent('resuma')
        self.assertEqual(call.call_count,1)
        sleep.assert_not_called()

    def test_default_model_is_gpt_6_luna_and_responses_api(self):
        self.assertEqual(agent.MODEL, 'gpt-6-luna')
        self.assertTrue(all(item.get('type') == 'function' for item in agent.RESPONSES_TOOLS))
        self.assertTrue(all('name' in item and 'parameters' in item for item in agent.RESPONSES_TOOLS))

    def test_project_spend_limit_is_not_retried(self):
        err=__import__('urllib.error',fromlist=['HTTPError']).HTTPError(
            'https://api.openai.com/v1/responses',429,'limit',{},
            BytesIO(b'{"error":{"code":"project_spend_limit_exceeded"}}'))
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only-not-a-real-key'}), \
             patch.object(agent.urllib.request,'urlopen',side_effect=err) as call, \
             patch.object(agent.time,'sleep') as sleep:
            with self.assertRaisesRegex(RuntimeError,'openai_project_spend_limit_exceeded'):
                agent.run_agent('teste')
        self.assertEqual(call.call_count,1)
        sleep.assert_not_called()

    def test_retry_after_longer_than_sync_window_is_not_ignored(self):
        err=__import__('urllib.error',fromlist=['HTTPError']).HTTPError(
            'https://api.openai.com/v1/responses',429,'rate limit',{'Retry-After':'30'},
            BytesIO(b'{"error":{"code":"rate_limit_exceeded"}}'))
        with patch.dict(os.environ,{'OPENAI_API_KEY':'test-only-not-a-real-key'}), \
             patch.object(agent.urllib.request,'urlopen',side_effect=err) as call, \
             patch.object(agent.time,'sleep') as sleep:
            with self.assertRaisesRegex(RuntimeError,'openai_rate_limit_wait_required'):
                agent.run_agent('teste')
        self.assertEqual(call.call_count,1)
        sleep.assert_not_called()

    def test_public_error_payload_is_friendly_and_traceable(self):
        exc=agent.AgentFailure('openai_project_spend_limit_exceeded')
        payload=agent.public_error_payload(exc,'req-test-001')
        self.assertEqual(payload['code'],'openai_project_spend_limit_exceeded')
        self.assertEqual(payload['request_id'],'req-test-001')
        self.assertIn('limite de gastos',payload['message'])
        self.assertEqual(payload['fallback'],'deterministic-demo')
        self.assertTrue(payload['human_review_required'])

    def test_public_error_payload_includes_long_retry_after(self):
        exc=agent.AgentFailure('openai_rate_limit_wait_required',retry_after=30)
        payload=agent.public_error_payload(exc,'req-test-002')
        self.assertEqual(payload['retry_after_seconds'],30)
        self.assertIn('aguarde',payload['message'].lower())

    def test_demo_response_is_deterministic_and_never_executes_external_actions(self):
        result = agent.demo_response("Analise a carteira")
        self.assertEqual(result["mode"], "deterministic-demo")
        self.assertTrue(result["tool_results"])
        self.assertIn("modo demonstrativo", result["notice"].lower())

if __name__=='__main__': unittest.main()
