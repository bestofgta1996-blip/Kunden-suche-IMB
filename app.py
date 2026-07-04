from flask import Flask, render_template, request

from database import init_db, search_kunden, add_kunde

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    query = request.args.get("q", "").strip()
    ergebnisse = search_kunden(query) if query else []
    return render_template("index.html", query=query, ergebnisse=ergebnisse)


@app.route("/kunde/neu", methods=["POST"])
def neuer_kunde():
    add_kunde(
        request.form.get("vorname", ""),
        request.form.get("nachname", ""),
        request.form.get("email", ""),
        request.form.get("telefon", ""),
        request.form.get("adresse", ""),
    )
    return index()


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
