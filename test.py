import csv

# 1. Créer une liste contenant au moins 5 livres (liste de dictionnaires)
livres = [
 {"id": 1, "titre": "Python", "auteur": "John Doe", "catégorie": "Informatique", "prix": 100, "stock": 5, "emprunts": 0},
 {"id": 2, "titre": "Java", "auteur": "Jane Doe", "catégorie": "Informatique", "prix": 80, "stock": 3, "emprunts": 0},
 {"id": 3, "titre": "Le Seigneur des Anneaux", "auteur": "J.R.R. Tolkien", "catégorie": "Fiction", "prix": 120, "stock": 2, "emprunts": 0},
 {"id": 4, "titre": "L'Alchimiste", "auteur": "Paulo Coelho", "catégorie": "Fiction", "prix": 90, "stock": 4, "emprunts": 0},
 {"id": 5, "titre": "La Bible", "auteur": "Inconnu", "catégorie": "Religion", "prix": 150, "stock": 1, "emprunts": 0}
]

# 2. Afficher tous les livres avec une boucle
def afficher_livres():
 for livre in livres:
    print(livre)

# 3. Créer une fonction d'affichage formaté d'un livre
def afficher_livre(livre):
 print(f"Titre : {livre['titre']}")
 print(f"Auteur : {livre['auteur']}")
 print(f"Catégorie : {livre['catégorie']}")
 print(f"Prix : {livre['prix']}")
 print(f"Stock : {livre['stock']}")
 print(f"Emprunts : {livre['emprunts']}")

# 4. Écrire une fonction ajouter_livre()
def ajouter_livre(id, titre, auteur, catégorie, prix, stock):
    for livre in livres:
        if livre["id"] == id:
            print("L'id existe déjà. Veuillez choisir un autre id.")
            return
    livre = {
        "id": id,
        "titre": titre,
        "auteur": auteur,
        "catégorie": catégorie,
        "prix": prix,
        "stock": stock,
        "emprunts": 0
    }
    livres.append(livre)
    print("Livre ajouté avec succès !")

# 5. Vérifier que l'id est unique avant ajout
# 6. Ajouter un livre via saisie utilisateur
def ajouter_livre_utilisateur():
    id = int(input("Entrez l'id du livre : "))
    titre = input("Entrez le titre du livre : ")
    auteur = input("Entrez l'auteur du livre : ")
    catégorie = input("Entrez la catégorie du livre : ")
    prix = float(input("Entrez le prix du livre : "))
    stock = int(input("Entrez le stock du livre : "))
    ajouter_livre(id, titre, auteur, catégorie, prix, stock)

# 7. Rechercher un livre par id
def rechercher_livre_par_id(id):
    for livre in livres:
        if livre["id"] == id:
            return livre
    return None

# 8. Rechercher un livre par titre partiel
def rechercher_livre_par_titre(titre):
    resultats = []
    for livre in livres:
        if titre.lower() in livre["titre"].lower():
            resultats.append(livre)
    return resultats

# 9. Afficher les livres d'une catégorie
def afficher_livres_par_catégorie(catégorie):
    resultats = []
    for livre in livres:
        if livre["catégorie"] == catégorie:
            resultats.append(livre)
    return resultats

# 10. Modifier le prix d'un livre
def modifier_prix(id, nouveau_prix):
    for livre in livres:
        if livre["id"] == id:
            livre["prix"] = nouveau_prix
            print("Prix modifié avec succès !")
            return
    print("Livre non trouvé.")

# 11. Mettre à jour le stock
def mettre_a_jour_stock(id, nouveau_stock):
    for livre in livres:
        if livre["id"] == id:
            livre["stock"] = nouveau_stock
            print("Stock mis à jour avec succès !")
            return
    print("Livre non trouvé.")

# 12. Augmenter le nombre d'emprunts
def augmenter_emprunts(id):
    for livre in livres:
        if livre["id"] == id:
            livre["emprunts"] += 1
            print("Emprunts augmentés avec succès !")
            return
    print("Livre non trouvé.")

# 13. Supprimer un livre par id
def supprimer_livre(id):
    for livre in livres:
        if livre["id"] == id:
            livres.remove(livre)
            print("Livre supprimé avec succès !")
            return
    print("Livre non trouvé.")

# 14. Supprimer les livres avec stock nul
def supprimer_livres_stock_nul():
    livres[:] = [livre for livre in livres if livre["stock"] > 0]
    print("Livres avec stock nul supprimés avec succès !")

# 15. Calculer la valeur totale du stock
def calculer_valeur_stock():
    valeur = sum(livre["prix"] * livre["stock"] for livre in livres)
    return valeur

# 16. Trouver le livre le plus emprunté
def trouver_livre_plus_emprunte():
    livre_plus_emprunte = max(livres, key=lambda livre: livre["emprunts"])
    return livre_plus_emprunte

# 17. Calculer le prix moyen
def calculer_prix_moyen():
    prix_moyen = sum(livre["prix"] for livre in livres) / len(livres)
    return prix_moyen

# 18. Trier par prix avec tri à bulles
def trier_par_prix():
    n = len(livres)
    for i in range(n):
        for j in range(0, n - i - 1):
            if livres[j]["prix"] > livres[j + 1]["prix"]:
                livres[j], livres[j + 1] = livres[j + 1], livres[j]

# 19. Trier par emprunts avec tri à bulles
def trier_par_emprunts():
    n = len(livres)
    for i in range(n):
        for j in range(0, n - i - 1):
            if livres[j]["emprunts"] > livres[j + 1]["emprunts"]:
                livres[j], livres[j + 1] = livres[j + 1], livres[j]

# 20. Sauvegarder dans un fichier CSV
def sauvegarder_dans_csv():
    with open("livres.csv", "w", newline="") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=["id", "titre", "auteur", "catégorie", "prix", "stock", "emprunts"])
        writer.writeheader()
        for livre in livres:
            writer.writerow(livre)

# 21. Charger les données depuis fichier
def charger_depuis_csv():
    with open("livres.csv", "r") as fichier:
        reader = csv.DictReader(fichier)
        for ligne in reader:
            livres.append({
                "id": int(ligne["id"]),
                "titre": ligne["titre"],
                "auteur": ligne["auteur"],
                "catégorie": ligne["catégorie"],
                "prix": float(ligne["prix"]),
                "stock": int(ligne["stock"]),
                "emprunts": int(ligne["emprunts"])
            })

# 22. Exporter les livres chers dans un autre fichier
def exporter_livres_chers():
    livres_chers = [livre for livre in livres if livre["prix"] > 100]
    with open("livres_chers.csv", "w", newline="") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=["id", "titre", "auteur", "catégorie", "prix", "stock", "emprunts"])
        writer.writeheader()
        for livre in livres_chers:
            writer.writerow(livre)

# 23. Créer un menu interactif
def menu():
    while True:
        print("1. Ajouter un livre")
        print("2. Rechercher un livre")
        print("3. Modifier un livre")
        print("4. Supprimer un livre")
        print("5. Afficher les livres")
        print("6. Quitter")
        choix = input("Entrez votre choix : ")
        if choix == "1":
            ajouter_livre_utilisateur()
        elif choix == "2":
            # Rechercher un livre
            id = int(input("Entrez l'id du livre : "))
            livre = rechercher_livre_par_id(id)
            if livre:
                afficher_livre(livre)
            else:
                print("Livre non trouvé.")
        elif choix == "3":
            # Modifier un livre
            id = int(input("Entrez l'id du livre : "))