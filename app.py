
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# Créer la table si elle n'existe pas
def init_db():
    connexion = sqlite3.connect("boutique.db")
    cursor = connexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT NOT NULL,
            prix REAL NOT NULL,
            marque TEXT NOT NULL
        )
    """)

    connexion.commit()
    connexion.close()


init_db()


# Page principale
@app.route("/", methods=["GET", "POST"])
def accueil():
    connexion = sqlite3.connect("boutique.db")
    cursor = connexion.cursor()

    # Ajouter un produit
    if request.method == "POST":
        nom = request.form["nom"]
        prix = request.form["prix"]
        marque = request.form["marque"]

        cursor.execute(
            "INSERT INTO produits (nom, prix, marque) VALUES (?, ?, ?)",
            (nom, prix, marque)
        )

        connexion.commit()
        connexion.close()

        return redirect("/")

    # Afficher les produits
    cursor.execute("SELECT * FROM produits ORDER BY id DESC")
    produits = cursor.fetchall()

    connexion.close()

    return render_template("index.html", produits=produits)


# Supprimer un produit
@app.route("/supprimer/<int:id>")
def supprimer(id):
    connexion = sqlite3.connect("boutique.db")
    cursor = connexion.cursor()

    cursor.execute(
        "DELETE FROM produits WHERE id = ?",
        (id,)
    )

    connexion.commit()
    connexion.close()

    return redirect("/")


if __name__ == "__main__":
    app.run()
