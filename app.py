from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Hola mundo desde mi API"

@app.route("/noticias")
def noticias():
    ids = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json").json()[:3]

    resultado = []
    for id in ids:
        noticia = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{id}.json").json()
        resultado.append({"titulo": noticia["title"], "url": noticia.get("url", "sin link")})
    return jsonify(resultado)

if __name__ == "__main__":
    app.run(debug=True)