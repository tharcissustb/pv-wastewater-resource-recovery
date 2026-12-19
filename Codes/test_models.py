import unittest, math
from Codes.models import *
class EngineeringTests(unittest.TestCase):
    def test_donor_bounds(self):
        for M in (0,50,100):
            for B in (0,50,100,150):
                for i in range(101):
                    x=i/100; d0,dx,dd=donor(M,B,x)
                    self.assertAlmostEqual(dx-d0,dd); self.assertGreaterEqual(dd,0); self.assertLessEqual(dd,x*M+1e-10)
    def test_reference(self):
        self.assertEqual(allocation(100,100,0,.8)['value'],0)
        with self.assertRaises(ValueError): allocation(100,100,0,.8,aux=10)
    def test_baseline(self):
        r=allocation(100,100,1,.8,q=.8,h=20,aux=10)
        self.assertAlmostEqual(r['methane'],28); self.assertAlmostEqual(r['energy'],87.72756); self.assertAlmostEqual(r['value'],-12.27244)
        self.assertAlmostEqual(allocation(100,50,1,.8,q=.8,h=20,aux=10)['value'],27.72756)
    def test_thresholds(self):
        for B in (50,100,150):
            r=allocation(100,B,1,.8,h=20,aux=10)
            self.assertAlmostEqual(allocation(100,B,1,.8,q=r['q_star'],h=20,aux=10)['value'],0)
            f=allocation(100,B,1,.8,q=.8,h=20,aux=10)['f_star']
            if 0<=f<=1: self.assertAlmostEqual(allocation(100,B,1,f,q=.8,h=20,aux=10)['value'],0)
        self.assertIsNone(allocation(100,0,1,.8)['q_star'])
    def test_fluoride(self):
        r=fluoride(180,.9,100,10,5,5)
        self.assertAlmostEqual(r['phase_f']+r['other_outlets']+5,115)
        self.assertAlmostEqual(r['upper']-r['lower'],15)
        self.assertIsNone(fluoride(0,0,0,1,0,0)['recovery_lower'])
        with self.assertRaises(ValueError): fluoride(180,1,1,0,0,0)
    def test_water_and_load(self):
        self.assertAlmostEqual(sum(water(100,.85,.7).values()),100)
        self.assertAlmostEqual(water(100,.85,.7)['ro_permeate'],59.5)
        self.assertAlmostEqual(concentration_factor(.95,1),20)
        self.assertAlmostEqual(concentration_factor(.7,0),1)
        self.assertAlmostEqual(sum(load(q,c) for q,c in zip((700,900,3000),(45,6000,70))),5641.5)
    def test_invalid(self):
        for x in (-.1,1.1,float('nan')):
            with self.assertRaises(ValueError): donor(100,100,x)
        with self.assertRaises(ValueError): concentration_factor(1,1)
        with self.assertRaises(ValueError): allocation(100,100,1,.8,e=0)
if __name__=='__main__': unittest.main()
