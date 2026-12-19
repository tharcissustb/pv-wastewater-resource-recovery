import unittest
from dataclasses import replace
from Codes.decision_gates import *
from Codes.archetypes import examples
class GateTests(unittest.TestCase):
    def setUp(self): self.base=[Requirement(g,g,True,'satisfied','Hypothetical verified record') for g in GATES]
    def test_pass(self): self.assertEqual(screen(self.base)['disposition'],'admissible_for_comparison')
    def test_failure_dominates(self):
        a=self.base.copy(); a[0]=replace(a[0],status='unresolved'); a[4]=replace(a[4],status='unmet'); a.append(Requirement('G5','credit',False,'satisfied','Hypothetical credit')); self.assertEqual(screen(a)['disposition'],'excluded')
    def test_optional(self):
        a=self.base+[Requirement('G5','credit',False,'unresolved','Missing acceptance')]; r=screen(a); self.assertEqual(r['disposition'],'admissible_for_comparison'); self.assertEqual(r['withheld_optional_claims'],['credit'])
    def test_unresolved(self):
        a=self.base.copy(); a[2]=replace(a[2],status='unresolved'); self.assertEqual(screen(a)['disposition'],'unresolved')
    def test_na_and_validation(self):
        a=self.base.copy(); a[3]=replace(a[3],status='not_applicable',reason='No competing resource use in this hypothetical boundary'); self.assertEqual(screen(a)['disposition'],'admissible_for_comparison')
        for bad in (a[:-1],a+[a[0]],a[:3]+[replace(a[3],reason='')]+a[4:]):
            with self.assertRaises(ValueError): screen(bad)
    def test_comparison(self):
        self.assertEqual(supplementary_supply(100,59.5),40.5); self.assertEqual(incremental_impact(10,12,2,1,2),0); self.assertAlmostEqual(net_present_cost(100,[11],.1,0),110); self.assertEqual(operating_screen(1e-10),'indifferent')
        with self.assertRaises(ValueError): supplementary_supply(10,11)
    def test_examples(self):
        r=examples(); self.assertAlmostEqual(r['fluoride']['polishing'],1.7); self.assertEqual([x['disposition'] for x in r['cases']],['unresolved','excluded','unresolved','unresolved','excluded']); self.assertEqual(r['operating_screen'],'unfavorable'); self.assertEqual(r['lower_duty_screen'],'favorable')
