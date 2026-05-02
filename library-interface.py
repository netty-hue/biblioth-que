import tkinter as tk 
from main import *

# Creer la fenetre principale 
fenetre = tk.Tk() 
fenetre.title("Library") 
fenetre.geometry("600x700") 

# -------- Zone de saisie -------- 
# Label et champ pour le titre 
label_titre = tk.Label(fenetre, text="Titre du livre") 
label_titre.pack(pady=5) 
champ_titre = tk.Entry(fenetre, width=25) 
champ_titre.pack(pady=5) 

# A vous de faire pareil pour auteur et annee... 

# auteur
label_auteur = tk.Label(fenetre, text="Auteur du livre") 
label_auteur.pack(pady=5) 
champ_auteur = tk.Entry(fenetre, width=25) 
champ_auteur.pack(pady=5) 

# annee
label_annee = tk.Label(fenetre, text="Année du livre") 
label_annee.pack(pady=5) 
champ_annee = tk.Entry(fenetre, width=25) 
champ_annee.pack(pady=5) 

# ====================== () ===============
def btn_ajouter(): 
    # 1. Lire les valeurs saisies dans les champs 
    titre  = champ_titre.get()     # Recupere le texte du champ 
    auteur = champ_auteur.get()  # A vous de completer 
    annee  = champ_annee.get() 

    # 2. Verifier que les champs ne sont pas vides 
    if titre == '' or auteur == '' or annee == '': 
        print('Erreur : remplissez tous les champs !') 
        return   # Stopper la fonction si champs vides 

    # 3. Appeler la fonction Python qui insere dans la BDD 
    ajouter_livre(titre, auteur, annee) 

    # 4. Effacer les champs apres l'ajout 
    champ_titre.delete(0, tk.END) 
    champ_auteur.delete(0, tk.END) 
    champ_annee.delete(0, tk.END) 

    # 5. Rafraichir la liste affichee 
    btn_afficher()

def btn_afficher(): 
    # 1. Effacer le contenu actuel de la Listbox 
    liste_livres.delete(0, tk.END) 

    # 2. Recuperer tous les livres de la base 
    livres = afficher_livres()   # Quelle fonction avez-vous ecrite ? 

    # 3. Ajouter chaque livre dans la Listbox 
    for livre in livres: 
        # livre est un tuple : (id, titre, auteur, annee) 
        texte = f'{livre[1]} — {livre[2]} ({livre[3]})' 
        liste_livres.insert(tk.END, texte)

# -------- Boutons -------- 
bouton_ajouter = tk.Button(fenetre, text="Ajouter un livre", command=btn_ajouter) 
bouton_ajouter.pack(pady=5) 

bouton_afficher = tk.Button(fenetre, text="Afficher les livres", command=btn_afficher) 
bouton_afficher.pack(pady=5) 

# Creer un cadre (Frame) pour grouper Listbox + Scrollbar 
cadre_liste = tk.Frame(fenetre) 
cadre_liste.pack(pady=10, fill=tk.BOTH, expand=True) 

# Creer la barre de defilement 
scrollbar = tk.Scrollbar(cadre_liste) 
scrollbar.pack(side=tk.RIGHT, fill=tk.Y) 

# Creer la liste 
liste_livres = tk.Listbox( 
    cadre_liste, 
    width=50, 
    height=10, 
    yscrollcommand=scrollbar.set   # Lier au scrollbar 
) 
liste_livres.pack(side=tk.LEFT, fill=tk.BOTH) 
scrollbar.config(command=liste_livres.yview)



fenetre.mainloop()