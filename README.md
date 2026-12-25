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

## Deploy to Render

1. Sign in to [Render](https://dashboard.render.com/) with GitHub.
2. Choose **New > Blueprint**.
3. Select this repository and apply the `render.yaml` configuration.
4. Use the public `*.onrender.com` URL Render gives the service.
5. Add that URL to the repository's **About** section or set it as the homepage URL in repository settings.

## Run tests

```bash
python -m unittest discover -s tests
```

## How it works

- **Polarity** ranges from -1 (negative) to +1 (positive); a score of 0 is neutral.
- **Subjectivity** ranges from 0 (objective) to 1 (subjective).
- Text is analyzed in memory and is not stored by the application.
