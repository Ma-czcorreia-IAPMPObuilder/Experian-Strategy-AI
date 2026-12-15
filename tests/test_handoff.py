import os,sys,unittest
from unittest.mock import patch
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','api'))
import handoff
class HandoffTests(unittest.TestCase):
 def payload(self):
  return {"request_id":"d4091f3d-ff81-42ec-b4e5-d626587e6b28","name":"Pessoa","email":"pessoa@example.com","question":"Não encontrei como revisar uma recomendação.","category":"Planos e aprovações","page":"help","consent":True}
 def test_consent_is_required(self):
  p=self.payload();p["consent"]=False
  with self.assertRaisesRegex(ValueError,"consent_required"):handoff.validate_submission(p)
 def test_email_and_question_are_validated(self):
  p=self.payload();p["email"]="invalido"
  with self.assertRaisesRegex(ValueError,"invalid_email"):handoff.validate_submission(p)
  p=self.payload();p["question"]="não"
  with self.assertRaisesRegex(ValueError,"invalid_question"):handoff.validate_submission(p)
 def test_missing_webhook_is_local_only(self):
  status,result=handoff.forward_to_human(handoff.validate_submission(self.payload()),{})
  self.assertEqual(status,503);self.assertEqual(result["code"],"human_support_not_configured");self.assertFalse(result["ok"])
 def test_http_webhook_is_rejected(self):
  env={"HUMAN_SUPPORT_WEBHOOK_URL":"http://localhost/hook","HUMAN_SUPPORT_WEBHOOK_TOKEN":"test"}
  status,result=handoff.forward_to_human(handoff.validate_submission(self.payload()),env)
  self.assertEqual(status,503);self.assertEqual(result["code"],"human_support_configuration_invalid")
 def test_https_webhook_success_uses_idempotency(self):
  class Resp:
   status=202
   def __enter__(self):return self
   def __exit__(self,*args):return False
   def read(self):return b'{"ticket_id":"SUP-123"}'
  env={"HUMAN_SUPPORT_WEBHOOK_URL":"https://support.example.com/hook","HUMAN_SUPPORT_WEBHOOK_TOKEN":"test-only"}
  with patch.object(handoff.urllib.request,"urlopen",return_value=Resp()) as mocked:
   status,result=handoff.forward_to_human(handoff.validate_submission(self.payload()),env)
  self.assertEqual(status,202);self.assertTrue(result["ok"]);self.assertEqual(result["ticket_id"],"SUP-123")
  req=mocked.call_args.args[0]
  self.assertEqual(req.get_header("Idempotency-key"),self.payload()["request_id"])
  self.assertEqual(req.get_header("Authorization"),"Bearer test-only")
if __name__=="__main__":unittest.main()
