import unittest
from main import biaya_operasional
class T(unittest.TestCase):
    def test_biaya(self): self.assertEqual(biaya_operasional([2600000,1300000],26),(3900000,150000))
if __name__=="__main__": unittest.main()
