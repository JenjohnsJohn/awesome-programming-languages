import unittest,app
class T(unittest.TestCase):
 def test_language(self):
  self.assertEqual(app.evaluate("2 + 3 + 5"),10)
  with self.assertRaises(ValueError):app.evaluate("2 * 3")
if __name__=="__main__":unittest.main()
