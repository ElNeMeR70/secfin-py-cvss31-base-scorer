import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(core.score_high_network_rce(), 9.8)
if __name__=='__main__': unittest.main()
