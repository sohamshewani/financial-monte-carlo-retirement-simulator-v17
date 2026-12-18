import unittest
from src.reporting_tool import ReportingTool
class TestReportingTool(unittest.TestCase):
    def test_generate(self):
        tool = ReportingTool()
        results = [1000, 2000, 3000, 4000]
        tool.generate(results)
        self.assertTrue(os.path.exists('output.csv'))

    def test_save_results(self):
        tool = ReportingTool()
        results = [['Year', 'Portfolio Value'], [1, 1000], [2, 2000], [3, 3000], [4, 4000]]
        tool.save_results('output.csv', results)
        self.assertTrue(os.path.exists('output.csv'))

if __name__ == '__main__':
    unittest.main()
