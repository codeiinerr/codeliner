from flask import Flask, request, jsonify, send_from_directory
import openai
import os

app = Flask(__name__)

# Récupère la clé API OpenAI depuis les variables d'environnement
openai.api_key = os.environ.get("OPENAI_API_KEY")

# Route pour servir la page HTML
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

# Route pour analyser le code envoyé par l'utilisateur
@app.route('/analyze', methods=['POST'])
def analyze_code():
    data = request.get_json()
    code = data.get('code', '')

    # Appel à OpenAI pour expliquer le code
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=f"Explique ce code ligne par ligne de manière simple :\n\n{code}",
        max_tokens=500,
        temperature=0
    )

    result = response.choices[0].text.strip()
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
