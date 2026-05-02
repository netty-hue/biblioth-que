import tkinter as tk
from tkinter import messagebox
# Importez vos fonctions depuis main.py
try:
    from main import ajouter_livre, afficher_livres
except ImportError:
    print("Erreur : Impossible de trouver main.py")

def btn_ajouter():
    titre = champ_titre.get()
    auteur = champ_auteur.get()
    annee = champ_annee.get()

    if titre == '' or auteur == '' or annee == '':
        messagebox.showwarning("Erreur", "Remplissez tous les champs !")
        return

    # Appel de la fonction SQL
    ajouter_livre(titre, auteur, annee)

    # Nettoyage
    champ_titre.delete(0, tk.END)
    champ_auteur.delete(0, tk.END)
    champ_annee.delete(0, tk.END)
    
    btn_afficher()

def btn_afficher():
    liste_livres.delete(0, tk.END)
    livres = afficher_livres()
    if livres:
        for livre in livres:
            # livre est (id, titre, auteur, annee)
            texte = f"{livre[1]} — {livre[2]} ({livre[3]})"
            liste_livres.insert(tk.END, texte)

# --- Interface Graphique ---
fenetre = tk.Tk()
fenetre.title("Library")
fenetre.geometry("400x600")

# Zone Titre
tk.Label(fenetre, text="Titre du livre").pack(pady=5)
champ_titre = tk.Entry(fenetre, width=30)
champ_titre.pack(pady=5)

# Zone Auteur
tk.Label(fenetre, text="Auteur du livre").pack(pady=5)
champ_auteur = tk.Entry(fenetre, width=30)
champ_auteur.pack(pady=5)

# Zone Année
tk.Label(fenetre, text="Année du livre").pack(pady=5)
champ_annee = tk.Entry(fenetre, width=30)
champ_annee.pack(pady=5)

# Boutons (On utilise les fonctions btn_...)
tk.Button(fenetre, text="Ajouter un livre", command=btn_ajouter, bg="lightblue").pack(pady=10)
tk.Button(fenetre, text="Afficher les livres", command=btn_afficher).pack(pady=5)

# Liste et Scrollbar
cadre_liste = tk.Frame(fenetre)
cadre_liste.pack(pady=10, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(cadre_liste)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

liste_livres = tk.Listbox(cadre_liste, width=50, height=10, yscrollcommand=scrollbar.set)
liste_livres.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
scrollbar.config(command=liste_livres.yview)

fenetre.mainloop()