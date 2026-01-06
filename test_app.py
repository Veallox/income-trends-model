import unittest
from data_fetcher import JobDataFetcher
from model import TrendAnalyzer

class TestIncomeTrends(unittest.TestCase):
    def setUp(self):
        self.fetcher = JobDataFetcher()
        self.analyzer = TrendAnalyzer()

    def test_data_fetching(self):
        data = self.fetcher.fetch_real_time_data()
        self.assertTrue(len(data) > 0)
        self.assertIn('title', data[0])
        self.assertIn('description', data[0])

    def test_trend_analysis(self):
        data = self.fetcher.fetch_real_time_data()
        df = self.analyzer.analyze_trends(data)
        self.assertFalse(df.empty)
        self.assertIn('trend_category', df.columns)
        self.assertIn('confidence', df.columns)

if __name__ == '__main__':
    unittest.main()
