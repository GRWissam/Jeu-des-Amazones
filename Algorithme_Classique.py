class algorithmes:
    def __init__(self, taille):
        self.__taille = taille
        self.__grille = []
        self.__joueur=1


    def gettaille(self):
        return self.__taille

    def getgrille(self):
        return self.__grille

    def getjoueur(self):
        return self.__joueur

    def settaille(self, taille):
        self.__taille = taille

    def setgrille(self, grille):
        self.__grille = grille

    def setjoueur(self, joueur):
        self.__joueur = joueur


    def plateau(self):
        if self.__taille == 6:
            nom_fichier = "six.txt"
        elif self.__taille == 8:
            nom_fichier = "huit.txt"
        elif self.__taille == 10:
            nom_fichier = "dix.txt"
        elif self.__taille == 12:
            nom_fichier = "douze.txt"
        elif self.__taille == 14:
            nom_fichier = "quatorze.txt"
        else:
            print("Taille du plateau invalide!")

        with open(nom_fichier, "r") as fichier:
            for ligne in fichier:
                liner = []
                for x in ligne.split():
                    liner.append(int(x))
                self.__grille.append(liner)

    def changer_joueur(self):
        if self.__joueur == 1:
            self.__joueur = 2
        else:
            self.__joueur = 1

    def est_dans_la_grille(self, i, j):
        if i < 0 or i >= self.__taille:
            return False
        if j < 0 or j >= self.__taille:
            return False

        return True

    def case_libre(self, i, j):
        if not self.est_dans_la_grille(i, j):
            return False

        elif self.__grille[i][j] == 0:
            return True

        return False

    def selection_pion(self, i, j):
        if not (self.est_dans_la_grille(i, j)):
            return False
        elif self.__grille[i][j] == 1 and self.__joueur == 1:
            return True
        elif self.__grille[i][j] == 2 and self.__joueur == 2:
            return True

        return False

    def deplacement_valide(self, i1, j1, i2, j2):
        dx = i2 - i1
        dy = j2 - j1

        if not (dx == 0 or dy == 0 or abs(dx) == abs(dy)):
            return False

        if not (self.est_dans_la_grille(i1, j1)) or not (self.est_dans_la_grille(i2, j2)):
            return False

        if not self.selection_pion(i1, j1):
            return False
        if self.__grille[i2][j2] != 0:
            return False

        if dx == 0:
            pas_x = 0
        elif dx > 0:
            pas_x = 1
        else:
            pas_x = -1

        if dy == 0:
            pas_y = 0
        elif dy > 0:
            pas_y = 1
        else:
            pas_y = -1

        (x, y) = (i1 + pas_x, j1 + pas_y)
        while (x, y) != (i2, j2):
            if self.__grille[x][y] != 0:
                return False
            x += pas_x
            y += pas_y
        return True

    def deplacement(self, i1, j1, i2, j2):
        if not self.deplacement_valide(i1, j1, i2, j2):
            return False

        self.__grille[i1][j1] = 0
        self.__grille[i2][j2] = self.__joueur

        return True

    def tir(self, i1, j1, i2, j2):
        dx = i2 - i1
        dy = j2 - j1

        if not (dx == 0 or dy == 0 or abs(dx) == abs(dy)):
            return False

        if not self.est_dans_la_grille(i2, j2):
            return False

        if self.__grille[i2][j2] != 0:
            return False

        if dx == 0:
            pas_x = 0
        elif dx > 0:
            pas_x = 1
        else:
            pas_x = -1

        if dy == 0:
            pas_y = 0
        elif dy > 0:
            pas_y = 1
        else:
            pas_y = -1

        (x, y) = (i1 + pas_x, j1 + pas_y)
        while (x, y) != (i2, j2):
            if self.__grille[x][y] != 0:
                return False
            x += pas_x
            y += pas_y
        self.__grille[i2][j2] = 3
        return True

    def winner(self):
        for i1 in range(self.__taille):
            for j1 in range(self.__taille):
                if self.__grille[i1][j1] == self.__joueur:
                    for i2 in range(self.__taille):
                        for j2 in range(self.__taille):
                            if self.deplacement_valide(i1, j1, i2, j2):
                                return None
        if self.__joueur == 1:
            return "Le joueur 2 a gagné !"
        else:
            return "Le joueur 1 a gagné !"


