import tkinter as tk
from tkinter import messagebox
from Algorithme_Classique import algorithmes

class Jeu:
    def __init__(self):
        self.__fenetre=tk.Tk()
        self.__fenetre.title("Jeu trop cool !")
        self.__taille_case=36
        self.__algo=None
        self.__etat="Selection"
        self.__case_selectionnee=None
        self.__case_deplacement=None
        self.__c_clair="#F0D9B5"
        self.__c_fonce="#B58863"
        self.__c_select="#2ECC71"
        self.__c_cible="#F1C40F"
        self.__c_texte="#6F4F34"
        self.__c_fond="#8E6543"
        self.__fenetre.configure(bg=self.__c_fond)

        barre_menu=tk.Menu(self.__fenetre)
        menu_jeu=tk.Menu(barre_menu, tearoff=0)
        menu_jeu.add_command(label="Nouvelle Partie (6x6)", command=lambda:self.__lancer(6))
        menu_jeu.add_command(label="Nouvelle Partie (8x8)", command=lambda:self.__lancer(8))
        menu_jeu.add_command(label="Nouvelle Partie (10x10)", command=lambda:self.__lancer(10))
        menu_jeu.add_command(label="Nouvelle Partie (12x12)", command=lambda:self.__lancer(12))
        menu_jeu.add_command(label="Nouvelle Partie (14x14)", command=lambda:self.__lancer(14))
        menu_jeu.add_separator()
        menu_jeu.add_command(label="Quitter", command=self.__fenetre.quit)
        barre_menu.add_cascade(label="Fichier", menu=menu_jeu)
        self.__fenetre.config(menu=barre_menu)

        self.__frame_info=tk.Frame(self.__fenetre, bg=self.__c_clair, pady=10)
        self.__frame_info.pack(fill=tk.X)

        self.__label_titre=tk.Label(self.__frame_info, text="Bienvenue", font=("Helvetica", 16, "bold"), bg=self.__c_clair, fg=self.__c_texte)
        self.__label_titre.pack()

        self.__label_info=tk.Label(self.__frame_info, text="Choisissez une taille dans le menu", font=("Helvetica", 12, "bold"), bg=self.__c_clair, fg=self.__c_texte)
        self.__label_info.pack()

        self.__canvas=tk.Canvas(self.__fenetre, bg=self.__c_fond, highlightthickness=0)
        self.__canvas.pack(padx=20, pady=20)

        self.__canvas.bind("<Button-1>", self.__clic)

    def __lancer(self, taille):
        self.__algo=algorithmes(taille)
        self.__algo.plateau()

        pixels=taille*self.__taille_case
        self.__canvas.config(width=pixels, height=pixels)

        self.__etat="Selection"
        self.__case_selectionnee=None
        self.__case_deplacement=None
        self.__algo.setjoueur(1)

        self.__afficher()

    def __clic(self, event):
        if self.__algo is None or self.__etat=="Fin":
            return
        j=event.x//self.__taille_case
        i=event.y//self.__taille_case
        n=self.__algo.gettaille()
        if i<0 or i>=n or j<0 or j>=n:
            return

        if self.__etat=="Selection":
            if self.__algo.selection_pion(i, j):
                self.__case_selectionnee=(i, j)
                self.__etat="Deplacement"
                self.__afficher()

        elif self.__etat=="Deplacement":
            i_dep,j_dep=self.__case_selectionnee
            if (i, j)==(i_dep, j_dep):
                self.__etat="Selection"
                self.__case_selectionnee=None
                self.__afficher()
                return
            if self.__algo.deplacement(i_dep,j_dep, i, j):
                self.__case_deplacement=(i, j)
                self.__case_selectionnee=None
                self.__etat="Tir"
                self.__afficher()
            else:
                messagebox.showwarning("Erreur", "Le déplacement est invalide")

        elif self.__etat=="Tir":
            i_src,j_src=self.__case_deplacement
            if self.__algo.tir(i_src, j_src, i, j):
                self.__algo.changer_joueur()
                gagnant=self.__algo.winner()
                if gagnant is not None:
                    self.__etat="Fin"
                    self.__afficher()

                    messagebox.showinfo("Partie Terminée", gagnant)
                    reponse=messagebox.askyesno("Rejouer", "Voulez-vous refaire une partie ?")
                    if reponse:
                        self.__lancer(self.__algo.gettaille())
                else:
                    self.__etat="Selection"
                    self.__case_deplacement=None
                    self.__afficher()
            else:
                messagebox.showwarning("Erreur", "Tir impossible ici")

    def __afficher(self):
        self.__canvas.delete("all")
        n = self.__algo.gettaille()
        grille = self.__algo.getgrille()

        for i in range(n):
            for j in range(n):
                x1 = j * self.__taille_case
                y1 = i * self.__taille_case
                x2 = x1 + self.__taille_case
                y2 = y1 + self.__taille_case

                if (i + j) % 2 == 0:
                    c = self.__c_clair
                else:
                    c = self.__c_fonce

                if self.__etat == "Deplacement" and self.__case_selectionnee == (i, j):
                    c = self.__c_select
                if self.__etat == "Tir" and self.__case_deplacement == (i, j):
                    c = self.__c_cible

                self.__canvas.create_rectangle(x1, y1, x2, y2, fill=c, width=0)

        pad = 4
        hl_off = 4
        hl_size = self.__taille_case // 5

        c_croix = "#C0392B"
        w_croix = 7
        pad_croix = 10

        for i in range(n):
            for j in range(n):
                val = grille[i][j]
                x = j * self.__taille_case
                y = i * self.__taille_case
                x_p1 = x + pad
                y_p1 = y + pad
                x_p2 = x + self.__taille_case - pad
                y_p2 = y + self.__taille_case - pad

                if val == 1:
                    self.__canvas.create_oval(x_p1, y_p1, x_p2, y_p2, fill="#E74C3C", outline="#C0392B", width=2)
                    self.__canvas.create_oval(x_p1 + hl_off, y_p1 + hl_off, x_p1 + hl_off + hl_size,y_p1 + hl_off + hl_size, fill="#F1948A", outline="")

                elif val == 2:
                    self.__canvas.create_oval(x_p1, y_p1, x_p2, y_p2, fill="#3498DB", outline="#2980B9", width=2)
                    self.__canvas.create_oval(x_p1 + hl_off, y_p1 + hl_off, x_p1 + hl_off + hl_size,y_p1 + hl_off + hl_size, fill="#85C1E9", outline="")

                elif val == 3:
                    self.__canvas.create_line(x + pad_croix, y + pad_croix, x + self.__taille_case - pad_croix,y + self.__taille_case - pad_croix, fill=c_croix, width=w_croix,capstyle=tk.ROUND)
                    self.__canvas.create_line(x + self.__taille_case - pad_croix, y + pad_croix, x + pad_croix,y + self.__taille_case - pad_croix, fill=c_croix, width=w_croix,capstyle=tk.ROUND)

        joueur = self.__algo.getjoueur()
        if self.__etat == "Fin":
            if joueur == 1:
                texte_titre = "Le Joueur 2 a gagné !"
                couleur_titre = "#3498DB"
            else:
                texte_titre = "Le Joueur 1 a gagné !"
                couleur_titre = "#E74C3C"

            msg = "Partie terminée"
        else:
            if joueur == 1:
                texte_titre = "Tour : Joueur 1 (Rouge)"
                couleur_titre = "#E74C3C"
            else:
                texte_titre = "Tour : Joueur 2 (Bleu)"
                couleur_titre = "#3498DB"

            msg = ""
            if self.__etat == "Selection":
                msg = "Sélectionnez un de vos pions"
            elif self.__etat == "Deplacement":
                msg = "Où voulez vous placer votre pion ?"
            elif self.__etat == "Tir":
                msg = "Tirez une flèche"
        self.__label_titre.config(text=texte_titre, fg=couleur_titre)
        self.__label_info.config(text=msg)

    def demarrer(self):
        self.__fenetre.mainloop()


if __name__=="__main__":
    jeu=Jeu()
    jeu.demarrer()