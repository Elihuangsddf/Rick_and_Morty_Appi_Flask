from flask import Flask, render_template, request, flash
import requests
import random

app = Flask(__name__)
app.secret_key = "rick-and-morty-portal-secret"

API_BASE = "https://rickandmortyapi.com/api"
TIMEOUT = 10

session = requests.Session()
session.headers.update({"Accept": "application/json"})

ENDPOINTS = {
    "personajes": "character",
    "ubicaciones": "location",
    "episodios": "episode",
}


def get_total(endpoint):
    response = session.get(f"{API_BASE}/{endpoint}", timeout=TIMEOUT)
    response.raise_for_status()
    return response.json().get("info", {}).get("count") or 0


def fetch_item(endpoint, item_id):
    response = session.get(f"{API_BASE}/{endpoint}/{item_id}", timeout=TIMEOUT)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()


def get_random_item(endpoint):
    total = get_total(endpoint)
    if not total:
        return None
    return fetch_item(endpoint, random.randint(1, total))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/personajes", methods=["GET", "POST"])
def personajes():
    character = get_random_item(ENDPOINTS["personajes"])

    if request.method == "POST":
        char_id = request.form.get("id_personaje", "").strip()
        if char_id.isdigit():
            found = fetch_item(ENDPOINTS["personajes"], int(char_id))
            if found and "error" not in found:
                character = found
            else:
                flash(f"No existe un personaje con el ID {char_id}. Se muestra uno aleatorio.", "error")
        else:
            flash("Ingresa un ID numérico válido (ej. 12).", "error")

    if character is None:
        flash("No se pudo conectar con la API de Rick and Morty. Intenta de nuevo.", "error")
        character = {}

    return render_template("personajes.html", character=character)


@app.route("/ubicaciones")
def ubicaciones():
    location = get_random_item(ENDPOINTS["ubicaciones"])
    if location is None:
        flash("No se pudo conectar con la API de Rick and Morty. Intenta de nuevo.", "error")
        location = {}
    return render_template("ubicaciones.html", location=location)


@app.route("/episodios")
def episodios():
    episode = get_random_item(ENDPOINTS["episodios"])
    if episode is None:
        flash("No se pudo conectar con la API de Rick and Morty. Intenta de nuevo.", "error")
        episode = {}
    return render_template("episodios.html", episode=episode)


if __name__ == "__main__":
    app.run(debug=True)
