from tkinter import *
import tkinter as tk
from PIL import Image,ImageTk
import random

#création de la fenêtre 
fenetre = tk.Tk()
fenetre.geometry("500x500")
fenetre.title("Combat")

canvas = tk.Canvas(fenetre, width=500, height=500)
canvas.pack()

#liste de variables utilisé dans le programme
valeur_victoire=0

coordonne_y_poke1=380
coordonne_x_poke2=280

vie_max_poke1 = 200
vie_max_poke2 = 450

poke1_longueur1 = 50
poke1_longueur2 = 200

poke2_longueur1 = 300
poke2_longueur2 = 450

precision_poke1 = 100
precision_poke2 = 100

coordonne_ecran_defaite1=0
coordonne_ecran_defaite2=500

Valeur_txt=""

#supprime le bouton attaque présent lors de l'éxécution du programme pour faire apparaitre 4 autres actions
def attaque():
    global attaque1, attaque2, attaque3, attaque4
    attaque_poke.place_forget()
    info_poke_button.place_forget()
    

    attaque1 = Button(fenetre, text="Atk rapide", width=10, height=3, command=atk_rapide)
    attaque1.place(x=300, y=380)

    attaque2 = Button(fenetre, text="Atk lourde", width=10, height=3, command=atk_lourde)
    attaque2.place(x=400, y=380)

    attaque3 = Button(fenetre, text="Soin", width=10, height=3, command=soin)
    attaque3.place(x=300, y=450)

    attaque4 = Button(fenetre, text="Precision", width=10, height=3, command=precision)
    attaque4.place(x=400, y=450)

# attaque faible sur l'adversaire
def atk_rapide():
    global poke2_longueur2,Valeur_txt,valeur_victoire
    Valeur_txt="atk_rapide"
    info_poke_button.place_forget()

    #verifie si le pokémon a rater ou non l'attaque 
    if random.randint(1,100) <= precision_poke1-5:
        degat = (vie_max_poke2 - poke2_longueur1)
        poke2_longueur2 -= degat
        canvas.coords(pv_actuelle_2, poke2_longueur1, 150, poke2_longueur2, 175)
    else:
        Valeur_txt="atk_rapide_rate"

    #permet au point de vie de ne jamais descendre à 0 
    if poke2_longueur2<=poke2_longueur1:
        poke2_longueur2=poke2_longueur1
        canvas.coords(pv_actuelle_2, poke2_longueur1, 150, poke2_longueur2, 175)
        valeur_victoire=1
        fin_combat_poke2()
    else:
        txt_combat()
        retour_menu()
        tour_adversaire()

#attaque puissante sur l'adversaire
def atk_lourde():
    global poke2_longueur2,Valeur_txt,valeur_victoire
    Valeur_txt="atk_lourde"
    info_poke_button.place_forget()

    #verifie si le pokémon a rater ou non l'attaque 
    if random.randint(1,100) <= precision_poke1-15:
        degat = (vie_max_poke2 - poke2_longueur1)/5
        poke2_longueur2 -= degat
        canvas.coords(pv_actuelle_2, poke2_longueur1, 150, poke2_longueur2, 175)
    else:
        Valeur_txt="atk_lourde_rate"

    #permet au point de vie de ne jamais descendre à 0 
    if poke2_longueur2<=poke2_longueur1:
        poke2_longueur2=poke2_longueur1
        canvas.coords(pv_actuelle_2, poke2_longueur1, 150, poke2_longueur2, 175)
        valeur_victoire=1
        fin_combat_poke2()
    else:
        txt_combat()
        retour_menu()
        tour_adversaire()

#soigne le pokémon
def soin():
    global poke1_longueur2,Valeur_txt
    Valeur_txt="soin"
    info_poke_button.place_forget()

    #soigne le pokémon en fonction de ces pv maximale
    soin_val = (vie_max_poke1 - poke1_longueur1) / 6
    poke1_longueur2 += soin_val
    max_longueur = poke1_longueur1 + (vie_max_poke1 - poke1_longueur1)

    #empeche le pokémon de se soigner quand les pv sont au maximum
    if poke1_longueur2 > max_longueur:
        poke1_longueur2 = max_longueur
    canvas.coords(pv_actuelle_1, poke1_longueur1, 360, poke1_longueur2, 385)
    txt_combat()
    retour_menu()
    tour_adversaire()

#affecte la précision de l'adversaire
def precision():
    global precision_poke2,Valeur_txt
    Valeur_txt="precision"
    info_poke_button.place_forget()
    precision_poke2 -=5
    txt_combat()
    retour_menu()
    tour_adversaire()


#permet a l'adversaire de lui aussi attaquer
def action_adverse():

    #empeche l'adversaire de choisir la compétences soin si la vie est au max
    if poke2_longueur2==vie_max_poke2:
        choix = random.choice(["rapide", "lourde","precision"])
        if choix == "rapide":
            atk_rapide_adverse()
        elif choix == "lourde":
            atk_lourde_adverse()
        else:
            precision_adverse()
    else:
        choix = random.choice(["rapide", "lourde","precision","soin"])
        if choix == "rapide":
            atk_rapide_adverse()
        elif choix == "lourde":
            atk_lourde_adverse()
        elif choix=="precision":
            precision_adverse()
        else:
            soin_adverse()
    
            

#attaque rapide sur le joueur 
def atk_rapide_adverse():
    global poke1_longueur2,Valeur_txt,valeur_victoire
    Valeur_txt="atk_rapide_adverse"

    #verifie si le pokémon a rater ou non l'attaque 
    if random.randint(1,100) <= precision_poke2:
        degat = (vie_max_poke1 - poke1_longueur1)/7
        poke1_longueur2 -= degat
        canvas.coords(pv_actuelle_1, poke1_longueur1, 360, poke1_longueur2, 385)
    else:
        Valeur_txt="atk_rapide_adverse_rate"

    #permet au point de vie de ne jamais descendre à 0 
    if poke1_longueur2<=poke1_longueur1:
        poke1_longueur2=poke1_longueur1
        canvas.coords(pv_actuelle_1, poke1_longueur1, 360, poke1_longueur2, 385)
        valeur_victoire=2
        fin_combat_poke1()
        attaque_poke.destroy()
        info_poke_button.destroy()
    else:
        txt_combat()

def atk_lourde_adverse():
    global poke1_longueur2,Valeur_txt,valeur_victoire
    Valeur_txt="atk_lourde_adverse"

    #verifie si le pokémon a rater ou non l'attaque 
    if random.randint(1,100) <= precision_poke2 - 15:
        degat = (vie_max_poke1 - poke1_longueur1)/5
        poke1_longueur2 -= degat
        canvas.coords(pv_actuelle_1, poke1_longueur1, 360, poke1_longueur2, 385)
    else:
        Valeur_txt="atk_lourde_adverse_rate"
    
    #permet au point de vie de ne jamais descendre à 0 
    if poke1_longueur2<=poke1_longueur1:
        poke1_longueur2=poke1_longueur1
        canvas.coords(pv_actuelle_1, poke1_longueur1, 360, poke1_longueur2, 385)
        valeur_victoire=2
        fin_combat_poke1()
        attaque_poke.destroy()
        info_poke_button.destroy()
    else:
        txt_combat()

#soigne l'adversaire
def soin_adverse():
    global poke2_longueur2,Valeur_txt
    Valeur_txt="soin_adverse"

    #soigne le pokémon en fonction de ces pv maximale
    soin_val = (vie_max_poke2 - poke2_longueur1) / 6
    poke2_longueur2 += soin_val
    max_longueur = poke2_longueur1 + (vie_max_poke2 - poke2_longueur1)

    #empeche le pokémon de se soigner quand les pv sont au maximum
    if poke2_longueur2 > max_longueur:
        poke2_longueur2 = max_longueur
    canvas.coords(pv_actuelle_2, poke2_longueur1, 150, poke2_longueur2, 175)
    txt_combat()

#affecte la précision du joueur
def precision_adverse():
    global precision_poke1,Valeur_txt
    Valeur_txt="precision_adverse"
    precision_poke1 -= 5
    txt_combat()

#permet d'afficher le bouton d'attaque
def afficher_bouton_attaque():
    attaque_poke.place(x=300, y=380)

#permet d'afficher le bouton des infos des pokémon
def afficher_bouton_info():
    info_poke_button.place(x=300,y=440)

#cache les 4 compétences du joueur
def retour_menu():
    global attaque1, attaque2, attaque3, attaque4
    attaque1.place_forget()
    attaque2.place_forget()
    attaque3.place_forget()
    attaque4.place_forget()

#permet après un certain temps de faire jouer l'adversaire et de réaficher le bouton d'attaque et d'information
def tour_adversaire():
    fenetre.after(1900, action_adverse)
    fenetre.after(2800,afficher_bouton_attaque)
    fenetre.after(2800,afficher_bouton_info)


#affiche la page d'information du joueur
def info_poke1():

    #enleve les boutons présente et mettre les boutons pour changer de page et revenir au combat
    info_poke_button.place_forget()
    attaque_poke.place_forget()
    info_poke3_button.place_forget()
    info_poke2_button.place(x=400,y=5)
    revenir_combat.place(x=5,y=5)

    #création du fond et de l'image 
    fond=Image.open("c:/Users/Bakar/Downloads/infopoke.png")
    fond=fond.resize((500,500))
    Fond=ImageTk.PhotoImage(fond)
    canvas.create_image(0,0,anchor="nw",image=Fond)

    info_poke1=Image.open("c:/Users/Bakar/Downloads/infopoke1.png")
    info_poke1=info_poke1.resize((150,150))
    Info_poke1=ImageTk.PhotoImage(info_poke1)
    canvas.create_image(50,200,anchor="nw",image=Info_poke1)
    
    #présentation du pokémon controlé par le joueur
    canvas.create_text(260,80,text="Rattatac",anchor="center",font=("Arial",30))
    canvas.create_text(290,160,text="Type :Normale",anchor="nw",font=("Arial",20))
    canvas.create_text(290,200,text=f"Vie :{int(poke1_longueur2-50) } / {vie_max_poke1-50}",anchor="nw",font=("Arial",20))
    canvas.create_text(290,240,text=f"Précision :{precision_poke1}%",anchor="nw",font=("Arial",20))
    canvas.create_text(290,290,text="Taille :0,7 m",anchor="nw",font=("Arial",20))
    canvas.create_text(290,330,text="Poids :18,5 kg",anchor="nw",font=("Arial",20))
    canvas.create_text(50,430,text="Ses pattes arrière sont palmées. Il peut donc poursuivre sa proie dans",anchor="nw",font=("Arial",10))
    canvas.create_text(50,450,text="les cours d’eau et les rivières",anchor="nw",font=("Arial",10))

#affiche la page d'information de l'adversaire
def info_poke2():

    #enleve tout les boutons présent et mettre le bouton pour aller à la page précédente
    info_poke_button.place_forget()
    attaque_poke.place_forget()
    info_poke2_button.place_forget()
    revenir_combat.place_forget()
    info_poke3_button.place(x=5,y=5)

    #création du fond et de l'image 
    fond=Image.open("images/infopoke.png")
    fond=fond.resize((500,500))
    Fond=ImageTk.PhotoImage(fond)
    canvas.create_image(0,0,anchor="nw",image=Fond)

    info_poke1=Image.open("images/pokemon2.png")
    info_poke1=info_poke1.resize((150,150))
    Info_poke1=ImageTk.PhotoImage(info_poke1)
    canvas.create_image(50,200,anchor="nw",image=Info_poke1)
    
    #présentation du pokémon controlé par l'adversaire
    canvas.create_text(260,80,text="Dardargnan",anchor="center",font=("Arial",30))
    canvas.create_text(290,160,text="Type :Insecte",anchor="nw",font=("Arial",20))
    canvas.create_text(290,200,text=f"Vie :{int(poke2_longueur2-300) } / {vie_max_poke2-300}",anchor="nw",font=("Arial",20))
    canvas.create_text(290,240,text=f"Précision :{precision_poke2}%",anchor="nw",font=("Arial",20))
    canvas.create_text(290,290,text="Taille :1 m",anchor="nw",font=("Arial",20))
    canvas.create_text(290,330,text="Poids :29,5 kg",anchor="nw",font=("Arial",20))
    canvas.create_text(50,430,text="Il se sert de ses trois aiguillons empoisonnés situés sur les pattes",anchor="nw",font=("Arial",10))
    canvas.create_text(50,450,text="avant et l’abdomen pour attaquer sans relâche ses adversaires.",anchor="nw",font=("Arial",10))


#enleve les boutons présents, place le bouton pour changer de page et éxécute la fonction info_poke1
def info_poke3():
    info_poke_button.place_forget()
    attaque_poke.place_forget()
    info_poke3_button.place_forget()
    info_poke2_button.place(x=500,y=5)
    info_poke1()

#revenir au combat  
def revenir_au_combat():
    
    #enleve les boutons présent pour afficher le bouton attaque et information
    global pv_actuelle_1, pv_actuelle_2
    info_poke2_button.place_forget()
    info_poke3_button.place_forget()
    revenir_combat.place_forget()
    info_poke_button.place(x=300, y=440)
    attaque_poke.place(x=300, y=380)

    #recréation de l'arène et des pokémons
    canvas.create_image(0, 0, anchor="nw", image=arene)
    canvas.create_image(50, 380, anchor="nw", image=Pokemon1)
    canvas.create_image(280, 170, anchor="nw", image=pokemon2)

    #recréation des barres de vie en gardant leurs état avant d'avoir été dans les informations
    canvas.create_rectangle(50, 360, 200, 385, fill="white")
    pv_actuelle_1 = canvas.create_rectangle(poke1_longueur1, 360, poke1_longueur2, 385, fill="green")
    canvas.create_rectangle(300, 150, 450, 175, fill="white")
    pv_actuelle_2 = canvas.create_rectangle(poke2_longueur1, 150, poke2_longueur2, 175, fill="green")


#affiche du texte en fonction de l'action du joueur et de l'adversaire
def txt_combat():
    global Valeur_txt
    
    #création d'une zone pour mettre du texte
    canvas.create_rectangle(2, 2, 497, 100, fill="white", outline="black", tags="txt")

    if Valeur_txt == "atk_rapide":
        canvas.create_text(10,30,text="le pokémon 1 a utilisé attaque rapide",anchor="nw",font=("Arial",22),tags="txt")
    if Valeur_txt == "atk_lourde":
        canvas.create_text(10,30,text="le pokémon 1 a utilisé attaque lourde",anchor="nw",font=("Arial",22),tags="txt")
    if Valeur_txt == "soin":
        canvas.create_text(10,30,text="le pokémon 1 a utilisé soin",anchor="nw",font=("Arial",22),tags="txt")
    if Valeur_txt == "precision":
        canvas.create_text(10,30,text="le pokémon 1 a baissé la precision adverse",anchor="nw",font=("Arial",19),tags="txt")
    if Valeur_txt == "atk_rapide_adverse":
        canvas.create_text(10,30,text="le pokemon 2 a utilisé attaque rapide",anchor="nw",font=("Arial",22),tags="txt")
    if Valeur_txt == "atk_lourde_adverse":
        canvas.create_text(10,30,text="le pokemon 2 a utilisé attaque lourde",anchor="nw",font=("Arial",22),tags="txt")
    if Valeur_txt == "soin_adverse":
        canvas.create_text(10,30,text="le pokemon 2 a utilisé soin",anchor="nw",font=("Arial",22),tags="txt")
    if Valeur_txt == "precision_adverse":
        canvas.create_text(10,30,text="le pokemon 2 a baissé la precision adverse",anchor="nw",font=("Arial",19),tags="txt")
    if Valeur_txt=="atk_rapide_adverse_rate":
        canvas.create_text(10,30,text="l'attaque rapide du pokemon 2 a échouer",anchor="nw",font=("Arial",19),tags="txt")
    if Valeur_txt=="atk_lourde_adverse_rate":
        canvas.create_text(10,30,text="l'attaque lourde du pokemon 2 a échouer",anchor="nw",font=("Arial",19),tags="txt")
    if Valeur_txt=="atk_rapide_rate":
        canvas.create_text(10,30,text="l'attaque rapide du pokemon 1 a échouer",anchor="nw",font=("Arial",19),tags="txt")
    if Valeur_txt=="atk_lourde_rate":
        canvas.create_text(10,30,text="l'attaque lourde du pokemon 1 a échouer",anchor="nw",font=("Arial",19),tags="txt")
    
    fenetre.after(1100, cacher_txt_combat)

#supprime le texte qui a été afficher et la zone de texte
def cacher_txt_combat():
    canvas.delete("txt")

#provoque la défaite du joueur et affiche l'écran de défaite après un certain temps
def fin_combat_poke1():
    defaite_poke1()
    fenetre.after(1200,ecran_defaite)

#fais glisser le pokémon verticalement pour le faire sortir du champ de vision du joueur
def defaite_poke1():
    global coordonne_y_poke1
    if coordonne_y_poke1 > 0:
        coordonne_y_poke1 += 1
        canvas.coords(id_poke1, 50, coordonne_y_poke1)
        fenetre.after(10, defaite_poke1)

#provoque la défaite de l'adversaire et affiche l'écran de défaite après un certain temps
def fin_combat_poke2():
    defaite_poke2()
    fenetre.after(1200,ecran_defaite)

#fais glisser le pokémon horizontalement pour le faire sortir du champ de vision du joueur
def defaite_poke2():
    global coordonne_x_poke2
    if coordonne_x_poke2 < 500:
        coordonne_x_poke2 += 2
        canvas.coords(id_poke2, coordonne_x_poke2, 170)
        fenetre.after(10, defaite_poke2)

# fait apparaitre l'ecran de défaite 
def ecran_defaite():
    global coordonne_ecran_defaite1, coordonne_ecran_defaite2
    retour_menu()
    canvas.delete(pv_actuelle_1,pv_actuelle_2,pv,pv2)
    if coordonne_ecran_defaite1 < 250:
        coordonne_ecran_defaite1 += 5
        coordonne_ecran_defaite2 -= 5
        canvas.coords(fin1, 0, 0, 500, coordonne_ecran_defaite1)
        canvas.coords(fin2, 0,500, 500, coordonne_ecran_defaite2)
        fenetre.after(20,ecran_defaite)
    else:
        texte_defaite()

#affiche sur l'écran de défaite un texte en fonction du résultat du combat
def texte_defaite():
    
    # si le joueur gagne on affiche victoire
    if valeur_victoire==1:
        canvas.create_text(250,150,text="VICTOIRE",fill="white",font=("Arial", 40),tags="fin")
        fenetre.after(600,apres_combat)
    #si le joueur perd on affiche défaite 
    else:
        canvas.create_text(250, 100,text="DÉFAITE",fill="white",font=("Arial", 40),tags="fin")
        fenetre.after(600,apres_combat)

#fais apparaitre un bouton après que le texte final soit écrit
def apres_combat():
    global poke1_longueur1,poke1_longueur2,poke2_longueur1,poke2_longueur2,precision_poke1,precision_poke2
    fenetre.after(500,bouton_apres_combat)

#place le bouton au centre de l'écran
def bouton_apres_combat():
    quitter.place(x=200,y=250)    

#arrête le programme
def quitter_combat():
    fenetre.destroy()

#création du bouton attaque
attaque_poke = Button(fenetre, text="Attaque", width=10, height=3, command=attaque,bg="red")
attaque_poke.place(x=300, y=380)

#création du bouton information pokémon
info_poke_button=Button(fenetre,text="info pokemon",width=10,height=3,command=info_poke1,bg="yellow")
info_poke_button.place(x=300,y=440)

#création du bouton page suivante dans information pokémon
info_poke2_button=Button(fenetre,text="page suivante",width=10,height=3,command=info_poke2)
info_poke2_button.place(x=500,y=0)
info_poke2_button.place_forget()

#création du bouton page précedente dans information pokémon
info_poke3_button=Button(fenetre,text="page précédente",width=13,height=3,command=info_poke3)
info_poke3_button.place(x=5,y=5)
info_poke3_button.place_forget()

#création du bouton pour revenir dans le combat
revenir_combat=Button(fenetre,text="revenir au combat",width=13,height=3,command=revenir_au_combat)
info_poke3_button.place(x=5,y=5)
info_poke3_button.place_forget()

#création du bouton pour quitter le jeu
quitter=Button(fenetre,text="quitter",width=10,height=3,command=quitter_combat)

#création de l'arene et des pokémons
Arene = Image.open("images/arene.png")
Arene = Arene.resize((500, 500))
arene = ImageTk.PhotoImage(Arene)
canvas.create_image(0, 0, anchor="nw", image=arene)

pokemon1 = Image.open("images/pokemon1.png")
pokemon1 = pokemon1.resize((150, 150))
Pokemon1 = ImageTk.PhotoImage(pokemon1)
id_poke1=canvas.create_image(50, coordonne_y_poke1, anchor="nw", image=Pokemon1)

pokemon2 = Image.open("images/pokemon2.png")
pokemon2 = pokemon2.resize((150, 150))
pokemon2 = ImageTk.PhotoImage(pokemon2)
id_poke2=canvas.create_image(coordonne_x_poke2, 170, anchor="nw", image=pokemon2)

#création des 2 zones qui font glisser pour créer l'écran de défaite
fin1=canvas.create_rectangle(0,0,500,0,fill="black")
fin2=canvas.create_rectangle(0,500,500,500,fill="black")

#création de la barre de vie des pokémons
pv=canvas.create_rectangle(50, 360, 200, 385, fill="white")
pv_actuelle_1 = canvas.create_rectangle(poke1_longueur1, 360, poke1_longueur2, 385, fill="green")

pv2=canvas.create_rectangle(300, 150, 450, 175, fill="white")
pv_actuelle_2 = canvas.create_rectangle(poke2_longueur1, 150, poke2_longueur2, 175, fill="green")

fenetre.mainloop()
