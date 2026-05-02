import tkinter as tk
fenetre = tk.Tk() ## on initialise la fenetre 

fenetre.title("Library") # titre de l'appli
    
fenetre.geometry("400x500") ## la taille de la fenetre 

##Creer un label
label = tk.Label(fenetre, text='Titre du livre:', font=('Arial', 12))
label.pack(pady=5) ## pack() place le widget dans la fenetre 

##Creer un champ de saisie
champ_titre = tk.Entry(fenetre, width=30)
champ_titre.pack(pady=5, padx=5)

##Defninir la fonction a appeler lors du clic
def ma_fonction():
    valeur = champ_titre.get()
    print(f"Titre saisi: {valeur}")
    champ_titre.delete(0, tk.END)

## Creer le bouton
bouton = tk.Button(
    fenetre,
    text='Ajouter livre',
    command=ma_fonction,  #Fonction appelee au clic
    bg='blue', ## Couleur de fond 
    fg='white'  ## Couleur du texte 
)
bouton.pack(pady=10)

fenetre.mainloop() ## boucle d'evenement qui fait tourner l'appli 