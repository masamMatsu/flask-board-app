from flask import Flask, render_template, request, redirect, url_for
from transformers import pipeline
from sentiment_db import SentimentDB  # ← クラスを別ファイルに分けた

app = Flask(__name__)
db = SentimentDB()

classifier = pipeline(
    "sentiment-analysis",
    model="koheiduck/bert-japanese-finetuned-sentiment",
    tokenizer="koheiduck/bert-japanese-finetuned-sentiment"
)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        text = request.form["text"]
        analysis = classifier(text)[0]
        result = {
            "text": text,
            "label": analysis["label"],
            "score": round(analysis["score"], 2)
        }
        db.save(text, result["label"], result["score"])
    history = db.fetch_all()
    return render_template("index.html", result=result, history=history)

@app.route("/delete", methods=["POST"])
def delete_all():
    db.delete_all()
    return redirect(url_for("index"))

@app.route("/delete/<int:entry_id>", methods=["POST"])
def delete_entry(entry_id):
    db.delete_by_id(entry_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
#    app.run(debug=True)
    app.run(host="0.0.0.0", port=5000)
