# Initial development – Allbau Software GmbH, http://www.allplan-tools.de

import unittest
import ConvertToFeetInches

class ConvertToFeetInchesTest(unittest.TestCase):
    """ ConvertToFeetInches tests """
    @classmethod
    def setUpClass(cls):
       """Set up for class"""
       print("setUpClass")
       print("==========")

    @classmethod
    def tearDownClass(cls):
        """Tear down for class"""
        print("==========")
        print("tearDownClass")

    def setUp(self):
        """Set up for test"""
        print("Set up for [" + self.shortDescription() + "]")

    def tearDown(self):
        """Tear down for test"""
        print("Tear down for [" + self.shortDescription() + "]")
        print("")

    def test_1(self):
        """operation test 1"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(304.8, 0), "1\'")
    
    def test_2(self):
        """operation test 2"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(304.8, 1), "1\'")

    def test_3(self):
        """operation test 3"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(304.8, 2), "1\'")

    def test_4(self):
        """operation test 4"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(304.8*3, 0), "3\'")

    def test_5(self):
        """operation test 5"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(304.8*4, 1), "4\'")

    def test_6(self):
        """operation test 6"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(1, 0), "0\"")

    def test_7(self):
        """operation test 7"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(-1000, 4), "-3\' 3.3701\"")

    def test_8(self):
        """operation test 8"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(10001, 5), "32\' 9.74016\"")

    def test_9(self):
        """operation test 9"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(0, 10), "0\"")

    def test_10(self):
        """operation test 10"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(16, 10), "0.6299212598\"")
        
    def test_11(self):
        """operation test 11"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(106, 5), "4.17323\"")
    
    def test_12(self):
        """operation test 12"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(16, 0), "1\"")
        
    def test_13(self):
        """operation test 13"""
        print("id: " + self.id())
        self.assertRaises(Exception, ConvertToFeetInches.ConvertToFeetInches, 106, 15)

    def test_14(self):
        """operation test 14"""
        print("id: " + self.id())
        self.assertRaises(Exception, ConvertToFeetInches.ConvertToFeetInches, 10623, -10)

    def test_15(self):
        """operation test 15"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(-304.8, 1), "-1\'")
    
    def test_16(self):
        """operation test 16"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(-304.8*3, 1), "-3\'")

    def test_17(self):
        """operation test 17"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(-500, 6), "-1\' 7.685039\"")

    def test_18(self):
        """operation test 18"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(457.2, 10), "1\' 6\"")

    def test_19(self):
        """operation test 19"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(457.2, 1), "1\' 6\"")

    def test_20(self):
        """operation test 20"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(457.2, 0), "1\' 6\"")

    def test_21(self):
        """operation test 21"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(-457.2, 0), "-1\' 6\"")

    def test_22(self):
        """operation test 22"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(99999, 9), "328\' 0.968503937\"")

    def test_23(self):
        """operation test 23"""
        print("id: " + self.id())
        self.assertEqual(ConvertToFeetInches.ConvertToFeetInches(0, 10), "0\"")