import unittest
from unittest.mock import patch

from app import app, analyze_sentiment


class SentimentAppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Read between", response.data)

    def test_post_shows_scores_and_positive_label(self):
        response = self.client.post("/", data={"text": "I love this wonderful day!"})

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Positive", response.data)
        self.assertIn(b"Polarity", response.data)
        self.assertIn(b"Subjectivity", response.data)

    def test_empty_submission_shows_validation_message(self):
        response = self.client.post("/", data={"text": "   "})

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Enter some text to analyze.", response.data)

    @patch("app.TextBlob")
    def test_zero_polarity_is_neutral(self, text_blob):
        text_blob.return_value.sentiment.polarity = 0
        text_blob.return_value.sentiment.subjectivity = 0.25

        result = analyze_sentiment("A factual statement.")

        self.assertEqual(result["label"], "Neutral")
        self.assertEqual(result["polarity"], 0)
        self.assertEqual(result["subjectivity"], 0.25)


if __name__ == "__main__":
    unittest.main()
