# Qskill Sentiment Analysis

A simple, responsive Flask web app that classifies user-entered text as **positive**, **negative**, or **neutral** using TextBlob. It also displays TextBlob's polarity and subjectivity scores.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Run tests

```bash
python -m unittest discover -s tests
```

## How it works

- **Polarity** ranges from -1 (negative) to +1 (positive); a score of 0 is neutral.
- **Subjectivity** ranges from 0 (objective) to 1 (subjective).
- Text is analyzed in memory and is not stored by the application.
