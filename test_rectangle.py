import unittest
#from rectangle import Rectangle
import rectangle

class TestRectangle (unittest.TestCase):

    def setUp(self):
        self.rect = rectangle.Rectangle(5, 10)
        self.rect2 = rectangle.Rectangle(5, 5)

    def test_area (self):
        self.assertEqual (self.rect.area(),50)

    def test_primeter (self):
        self.assertEqual (self.rect.primeter(),30)

    def test_isSquare_false (self):
        self.assertFalse (self.rect.isSquare())
        
    def test_isSquare_true (self):
        self.assertTrue (self.rect2.isSquare())


    if __name__ == '__main__':
        unittest.main()