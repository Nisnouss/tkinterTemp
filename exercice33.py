import tkinter as tk

fenetre = tk.Tk()
fenetre.title("Exercice 33")
fenetre.geometry("720x480")

title = tk.Label(fenetre, text="Veuillez entrez la température à convertir en °C ou en F : ")
title.pack()
entre_convert = tk.Entry(fenetre)
entre_convert.pack()
resultat = tk.Label(fenetre)
resultat.pack()

def convert_in_C():
    valeurF = entre_convert.get()
    try:
        valeurC = (float(valeurF) - 32) * 5/9
        resultat.config(text=f"La température convertie en degré Celsius est de : {valeurC} °C")
    except ValueError:
        resultat.config(text="Veuillez entrer des nombres.")

def convert_in_F():
    valeurC = entre_convert.get()
    try:
        valeurF = (float(valeurC) * 9/5) + 32
        resultat.config(text=f"La température convertie en degré Farenheit est de : {valeurF} °F")
    except ValueError:
        resultat.config(text="Veuillez entrer des nombres.")

btnC = tk.Button(fenetre, text="Convertir en degré Celsius", command=convert_in_C)
btnC.pack()
btnF = tk.Button(fenetre, text="Convertir en degré Farenheit", command=convert_in_F)
btnF.pack()


fenetre.mainloop()