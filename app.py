from flask import Flask, render_template, request
from textblob import TextBlob


app = Flask(__name__)


def analyze_sentiment(text):
    sentiment = TextBlob(text).sentiment
    polarity = sentiment.polarity

    if polarity > 0:
        label = "Positive"
    elif polarity < 0:
        label = "Negative"
    else:
        label = "Neutral"

    return {
        "label": label,
        "polarity": polarity,
        "subjectivity": sentiment.subjectivity,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    text = ""
    result = None
    error = None

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        if text:
            result = analyze_sentiment(text)
        else:
            error = "Enter some text to analyze."

    return render_template("index.html", text=text, result=result, error=error)


if __name__ == "__main__":
    app.run()
