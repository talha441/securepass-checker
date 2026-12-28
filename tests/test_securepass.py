import unittest, sys, os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from securepass import analyze
class T(unittest.TestCase):
    def test_weak(self): self.assertLess(analyze('password')['score'],40)
    def test_strong(self): self.assertGreaterEqual(analyze('X9!mQ2#vL8$pR4&z')['score'],80)
    def test_sequence_penalised(self): self.assertLess(analyze('abcd1234ABCD')['score'],analyze('aX9!mQ2#vL8$')['score'])
if __name__=='__main__': unittest.main()
