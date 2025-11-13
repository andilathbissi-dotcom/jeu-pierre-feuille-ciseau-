import tkinter as tk
import random
from tkinter import messagebox

fenetre=tk.Tk()
fenetre.title("jeu pierre feuille ciseau")
fenetre.geometry("500x500")
fenetre.resizable(False,False)
fenetre.configure(bg="#ADD8E6")

titre_label=tk.Label(fenetre,text="pierre feuille ciseau",font=("Arial",20,"bold"),bg="#ADD8E6",fg="#000000")
titre_label.pack(pady=30)
invite_label=tk.Label(fenetre,text="choisis ton choix:",font=("Arial",16),bg="#ADD8E6")
invite_label.pack(pady=10)



def jouer(user_pick):
    comp_pick = random.choice(["Pierre", "Feuille", "Ciseaux"])
    resultat = ""

    if user_pick == comp_pick:
        resultat = "Égalité ! "
    elif (user_pick == "Pierre" and  comp_pick == "Ciseaux") \
         or (user_pick == "Feuille" and  comp_pick== "Pierre") \
         or (user_pick == "Ciseaux" and  comp_pick == "Feuille"):
        resultat = "Tu gagnes ! "
    else:
        resultat = "Tu perds... "

    resultat_label.config(
        text=f"Ton choix : {user_pick}\nChoix de l'ordinateur : {comp_pick}\n{resultat}"
    )


bouton_pierre = tk.Button(fenetre, text="Pierre", font=("Arial", 12),
                          bg="#AED6F1", width=12, command=lambda: jouer("Pierre"))
bouton_pierre.pack(pady=5)

bouton_feuille = tk.Button(fenetre, text=" Feuille", font=("Arial", 12),
                           bg="#A9DFBF", width=12, command=lambda: jouer("Feuille"))
bouton_feuille.pack(pady=5)

bouton_ciseaux = tk.Button(fenetre, text=" Ciseaux", font=("Arial", 12),
                           bg="#F9E79F", width=12, command=lambda: jouer("Ciseaux"))
bouton_ciseaux.pack(pady=5)


resultat_label = tk.Label(fenetre, text="", font=("Arial", 12), bg="#D6EAF8", fg="#1B2631")
resultat_label.pack(pady=20)



fenetre.mainloop()


