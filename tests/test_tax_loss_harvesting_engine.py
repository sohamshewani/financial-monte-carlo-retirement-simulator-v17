import unittest
from src.tax_loss_harvesting_engine import TaxLossHarvestingEngine
class TestTaxLossHarvestingEngine(unittest.TestCase):
    def test_apply(self):
        engine = TaxLossHarvestingEngine()
        portfolio_values = [1000, 2000, 3000, 4000]
        result = engine.apply(portfolio_values)
        self.assertEqual(result, portfolio_values)

    def test_calculate_loss(self):
        engine = TaxLossHarvestingEngine()
        portfolio_values = [1000, 2000, 3000, 4000]
        loss = engine.calculate_loss(portfolio_values)
        self.assertEqual(loss, 0.0)

    def test_harvest_loss(self):
        engine = TaxLossHarvestingEngine()
        portfolio_values = [1000, 2000, 3000, 4000]
        loss = 1000
        result = engine.harvest_loss(portfolio_values, loss)
        self.assertEqual(result, portfolio_values)

if __name__ == '__main__':
    unittest.main()
