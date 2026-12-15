import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..','api'))
import collections_strategy
import api.collections as vercel_collections_endpoint
class CollectionStrategyTests(unittest.TestCase):
 def test_known_receivable_returns_explainable_strategy(self):
  r=collections_strategy.build_collection_strategy("R-001")
  self.assertEqual(r["receivable_id"],"R-001");self.assertIn(r["criticality"],{"critica","alta","moderada","baixa"})
  self.assertGreater(len(r["collection_rule"]),0);self.assertGreater(r["total_sequence_cost_brl"],0)
  self.assertTrue(r["requires_human_approval"]);self.assertFalse(r["sent"])
 def test_profile_and_rating_are_simulated(self):
  r=collections_strategy.build_collection_strategy("R-002")
  self.assertIn("sintét",r["data_notice"].lower());self.assertIn("Serasa Score",r["data_notice"])
 def test_only_allowed_channels_are_recommended(self):
  for rid in ("R-001","R-002","R-003","R-004","R-005"):
   r=collections_strategy.build_collection_strategy(rid);allowed={x["channel"] for x in r["channel_options"]}
   self.assertIn(r["recommended_channel"],allowed);self.assertTrue(all(x["channel"] in allowed for x in r["collection_rule"]))
 def test_dispute_prioritizes_resolution_over_pressure(self):
  r=collections_strategy.build_collection_strategy("R-003")
  self.assertIn("contest",r["next_best_action"].lower());self.assertIn("contest",r["collection_rule"][0]["action"].lower())
 def test_vercel_entrypoint_imports_package_module(self):
  self.assertTrue(callable(vercel_collections_endpoint.handler))
  self.assertTrue(callable(vercel_collections_endpoint.build_collection_strategy))
 def test_invalid_receivable_is_rejected(self):
  with self.assertRaisesRegex(ValueError,"receivable_not_found"):collections_strategy.build_collection_strategy("R-999")
 def test_message_is_consultative_and_not_sent(self):
  r=collections_strategy.build_collection_strategy("R-004")
  self.assertTrue(r["message_draft"]);self.assertFalse(r["sent"]);self.assertTrue(r["requires_human_approval"])
if __name__=="__main__":unittest.main()
