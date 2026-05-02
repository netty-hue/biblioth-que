import tkinter as tk

fenetre = tk.Tk()

fenetre.title("Netty")

fenetre.geometry("400x500")

label = tk.Label(fenetre, text='Entrez votre prénom:', font=('Arial', 12))
label.pack(pady=5)

champ_titre = tk.Entry(fenetre, width=30)
champ_titre.pack(pady=5)

## Pour effacer le contenu du champ
champ_titre.delete(0, tk.END)


# Deuxième label (vide)
label2 = tk.Label(fenetre, text="", font=('Arial', 12))
label2.pack(pady=5)

def ma_fonction():
    valeur = champ_titre.get()  # déplacé ici
    label2.config(text=f"Bonjour {valeur}")  

boutton = tk.Button(
    fenetre,
    text='Cliquez ici',
    command=ma_fonction,
    bg='blue',
    fg='white'
)

boutton.pack(pady=10)

fenetre.mainloop()