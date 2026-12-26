import unittest

class Check(unittest.TestCase):
    def test_filter(self):
        flags = [True, False, True]
        self.assertEqual(sum(flags), 2)

result = Check("test_filter").run()
print(result.testsRun, result.wasSuccessful())
