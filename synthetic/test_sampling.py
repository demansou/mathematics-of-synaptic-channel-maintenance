import unittest
import numpy as np
from sampling import exact_pvalues,trial

class SamplingTests(unittest.TestCase):
    def test_exact_three_by_three_minimum(self):
        y=np.array([[0,1,2,10,11,12]],dtype=float)
        self.assertAlmostEqual(exact_pvalues(y,3)[0],2/20)
    def test_exact_invariant_under_translation(self):
        y=np.array([[1,6,2,9,3,4]],dtype=float)
        self.assertAlmostEqual(exact_pvalues(y,3)[0],exact_pvalues(y+4,3)[0])
    def test_equal_observations(self):
        self.assertEqual(exact_pvalues(np.ones((1,6)),3)[0],1)
    def test_seed_reproducibility(self):
        self.assertEqual(trial(icc=.25,runs=100),trial(icc=.25,runs=100))
    def test_design_effect(self):
        self.assertEqual(trial(icc=.5,runs=100)["design_effect"],10.5)
    def test_exact_cannot_reject_at_five_percent(self):
        self.assertEqual(trial(icc=.75,runs=300)["exact_animal_permutation_reject"],0)

if __name__=="__main__": unittest.main()
