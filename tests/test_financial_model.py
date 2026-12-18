import unittest
from src.financial_model import FinancialModel
class TestFinancialModel(unittest.TestCase):
    def setUp(self):
        self.model = FinancialModel('examples/example_config.yaml')

    def test_simulate(self):
        self.model.run('examples/example_input.csv', 'examples/example_output.csv')
        self.assertTrue(os.path.exists('examples/example_output.csv'))

    def tearDown(self):
        os.remove('examples/example_output.csv')

if __name__ == '__main__':
    unittest.main()
