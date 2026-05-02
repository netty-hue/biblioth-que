import sqlite3
#...(execution de requetes)

#initialisation de la base de donnee
def initialiser_base():
    # Creer/ouvrir le fichier de base de donnees
    connexion = sqlite3.connect('library.db')
    #Creer un curceur (l'outil qui exécute les requetes)
    curseur = connexion.cursor()
    curseur.execute('''
        CREATE TABLE IF NOT EXISTS livres(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titre TEXT NOT NULL,
            auteur TEXT NOT NULL, 
            annee INTEGER
        )
    ''')    
    connexion.commit()
    connexion.close()
    print("base de donnée créee!!!")

def ajouter_livre(titre, auteur, annee):
    #1 creer la connexion 
    connexion = sqlite3.connect('library.db')
    #2 creer le curseur
    curseur = connexion.cursor()
    #3 Executer la requete INSERT
    curseur.execute('''
                INSERT INTO livres (titre, auteur, annee)
                VALUES (?, ?, ?)''', (titre, auteur, annee))
    #4 Valider les changements
    connexion.commit()
    #5 Fermer les changements 
    connexion.close()
    print("livre ajouté!")

def afficher_livres():
    connexion = sqlite3.connect('library.db')
    curseur = connexion.cursor()

    #Executer la requete SELECT
    curseur.execute('SELECT * FROM livres')

    # Recuperer Tous les resultats
    livres = curseur.fetchall() #fecthall() ou fetchone()
    connexion.close()
    
    #Retourner la liste des livres 
    return livres
    

def supprimer_livre(livre_id):
    connexion = sqlite3.connect('library.db')
    curseur = connexion.cursor()
    curseur.execute('DELETE FROM livres WHERE id = ?',
                    (livre_id,) 
                    )
    connexion.commit()
    connexion.close()
    print(f"livre{livre_id} supprimé")

