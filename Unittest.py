
import unittest
from testedcode import datatable
from testedcode import showchart
from testedcode import showchart2
from testedcode import showchart3
from testedcode import showchart4
from testedcode import checkstr
from testedcode import checksint

class Test(unittest.TestCase):
    def testthecode(self):
        print("1")
        self.assertGreater(len(datatable("2013", "2014")), len(datatable("2014", "2015")))
  
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("2")
        self.assertLess(len(datatable("2013", "2014")), len(datatable("2018", "2019")))
  
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("3")
        self.assertEqual(len(datatable("2014", "2015")), len(datatable("2016", "2017")))
  
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("4")
        self.assertIsNone(datatable("2000", "2001"))
  
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("5")
        self.assertIsNotNone(datatable("2055", "2056"))
  
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("6")
        self.assertIsNot(datatable("2014", "2015"), datatable("2016", "2017"))
  
unittest.main()
    
class Test(unittest.TestCase):
    def testthecode(self):
        print("7")
        self.assertIsNone(showchart("2013", "2014"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("8")
        self.assertIsNotNone(showchart("2018", "2019"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("9")
        self.assertIs(showchart("2018", "2019"), showchart("2018", "2019"))
        
unittest.main()

class Test(unittest.TestCase):   
    def testthecode(self):
        print("10")
        self.assertIsNone(showchart2("2014", "2015"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("11")
        self.assertIsNotNone(showchart2("2017", "2018"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("12")
        self.assertIs(showchart2("2018", "2019"), showchart2("2018", "2019"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("13")
        self.assertIsNone(showchart3("2013", "2015"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("14")
        self.assertIsNotNone(showchart3("2017", "2019"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("15")
        self.assertIs(showchart3("2014", "2017"), showchart3("2014", "2017"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("16")
        self.assertIsNone(showchart4("2013", "2014"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("17")
        self.assertIsNotNone(showchart4("2016", "2018"))
        
unittest.main()

class Test(unittest.TestCase):
    def testthecode(self):
        print("18")
        self.assertIs(showchart4("2015", "2016"), showchart4("2015", "2016"))
        
unittest.main()

class Test1(unittest.TestCase):
    def test_checkstr(self):
        print("19")
        self.assertTrue(checkstr(['a','b']))


class Test(unittest.TestCase):
    def test_checkint(self):
        print("20")
        self.assertTrue(checksint([1,2]))

if __name__ == '__main__':
    unittest.main()
    