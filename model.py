from transformers import pipeline
import pandas as pd

class TrendAnalyzer:
    def __init__(self):
        # Use a lightweight model for sentiment and trend analysis
        # Note: In a real Hugging Face Space, this model will be loaded on startup
        self.classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
        self.candidate_labels = ["Emerging Tech", "Gig Economy", "Sustainability", "Traditional", "Remote Work"]

    def analyze_trends(self, job_data):
        """
        Analyzes job descriptions to categorize them into emerging trends.
        """
        df = pd.DataFrame(job_data)
        if df.empty:
            return df

        # Classify each job description
        descriptions = df['description'].tolist()
        results = self.classifier(descriptions, self.candidate_labels)
        
        # Extract the top label for each job
        df['trend_category'] = [res['labels'][0] for res in results]
        df['confidence'] = [res['scores'][0] for res in results]
        
        return df

if __name__ == "__main__":
    # Test with sample data
    from data_fetcher import JobDataFetcher
    fetcher = JobDataFetcher()
    data = fetcher.fetch_real_time_data()
    analyzer = TrendAnalyzer()
    analyzed_df = analyzer.analyze_trends(data)
    print(analyzed_df[['title', 'trend_category', 'confidence']])
