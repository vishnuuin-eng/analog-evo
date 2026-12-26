import sys, unittest
sys.path.insert(0, __file__.rsplit("/tests/",1)[0]+"/src")
from analog_evo.pilot import STARTS
from analog_evo.evolve import evolve
class Pilot(unittest.TestCase):
    def test_blocks_evolve_within_budget(self):
        for b,(s,st) in STARTS.items():
            r=evolve(b,s,st,budget=80)
            self.assertLessEqual(r["evals"],80)
            self.assertIn(r["status"],("PASS_ANALYTIC","FAIL"))
            self.assertTrue(r["playbook"])
if __name__=="__main__": unittest.main()
