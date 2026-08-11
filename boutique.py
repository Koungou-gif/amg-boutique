import sqlite3

#connexion a la base de donne

connexion = sqlite3.connect("boutique.db")
cursor = connexion.cursor()

# creation de la table

cursor.execute("""
CREATE TABLE IF NOT EXISTS produits(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        PRIX REAL NOT NULL,
        marque TEXT NOT NULL
)
""")
connexion.commit()

# ajouter un produit

def ajouter_produit():
    nom = input("Nom : ")
    prix = float(input(" Prix : "))
    marque = input("Marque : ")

    cursor.execute(
        "INSERT INTO produits(nom, prix, marque) VALUES(?,?,?)",(nom, prix,marque)
    )

    connexion.commit()
    print("produit ajouter !!!")

    # afficher produit

def afficher_produit():
    cursor.execute("SELECT * FROM produits")
    produits = cursor.fetchall()
    print("\n=== LISTE DES PRODUITS === ")

    for produit in produits :
        print(produit);

# supprimer un moduit

def supprimer_produit():
    id_produit = int(input("Entre ID du produit a supprimer : "))
    cursor.execute("DELETE FROM produits WHERE id = ?", (id_produit,))
    connexion.commit()

    if cursor.rowcount > 0 :
        print("produit supprimer")
    else:
        print("produit introuvable")

# mise a jour (UPDATE)

def mofifier_prix():
    id_produit = int(input("Entrer l'ID du produit a modifier : "))
    nouveau_prix = float(input("Entrer le nouveau prix"))

    cursor.execute("UPDATE produits SET prix = ? WHERE id = ?", (nouveau_prix, id_produit))

    connexion.commit()

    if cursor.rowcount > 0:
        print("Prix modifier avec succes")
    else:
        print("produit introuvable")
# recherche produit

def recherche_p():
    nom = input("Entrer le nom du produit : ")

    cursor.execute("SELECT * FROM produits WHERE nom LIKE ?",(f"%{nom}%",) )
    resultats = cursor.fetchall()

    if resultats:
        print("\n === RESULTATS ===")
        for produit in resultats :
            print(produit)
        else:
            print("!!!")

#menu principal

while True:
    print("\n1. Ajouter un produit")
    print("\n2. Afficher les produits")
    print("\n3. Supprimer un produit")
    print("\n4. Modifier un prix")
    print("\n5. Chercher un produit")
    print("\n0. Quitter")

    choix = input("Choix : ")
    if choix == "1":
        ajouter_produit()
    elif choix == "2":
        afficher_produit()
    elif choix =="3":
        supprimer_produit()
    elif choix =="4":
        mofifier_prix()
    elif choix == "5":
        recherche_p()
    elif choix =="0":
        break
    else:
        print("Choix invalide")

