# QSkill Sentiment Analysis

A simple, responsive Flask web application that classifies user-entered text as **positive, negative, or neutral** using TextBlob. It also displays polarity and subjectivity scores.

## Run Locally

1. Create a virtual environment:

```bash
python -m venv .venv
```

2. Activate the environment:

```bash
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open http://127.0.0.1:5000 in your browser.

## Deploy to Render

1. Sign in to Render using GitHub.
2. Choose **New → Blueprint**.
3. Select this repository and apply the `render.yaml` configuration.
4. Use the public URL provided by Render.

## Run Tests

```bash
python -m unittest discover -s tests
```

## How It Works

- **Polarity:** Ranges from -1 (negative) to +1 (positive).
- **Subjectivity:** Ranges from 0 (objective) to 1 (subjective).
- TextBlob analyzes the entered text and determines its sentiment.
- Text is analyzed in memory and is not stored by the application.

## Development Note

Due to time constraints, AI assistance was used in developing this project. The project is part of the QSkill Python Development Internship.

## Technologies Used

- Python
- Flask
- TextBlob
- HTML
- CSS
