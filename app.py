from flask import Flask, render_template, request

from summarizer import summarize_text

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():

    text = request.form['text']

    summary = summarize_text(text)

    original_words = len(text.split())
    summary_words = len(summary.split())

    compression = round(
        (summary_words / original_words) * 100,
        2
    )

    return render_template(
        'index.html',
        summary=summary,
        compression=compression,
        original=text
    )

if __name__ == '__main__':
    app.run(debug=True)