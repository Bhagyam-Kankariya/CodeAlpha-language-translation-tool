
from flask import Flask, render_template, request, jsonify
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    result = translator.translate(data['text'], src=data['source'], dest=data['target'])
    return jsonify({'translated_text': result.text})

if __name__ == '__main__':
    app.run(debug=True)
