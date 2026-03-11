# 🏹 Jeu des Amazones - Python GUI

Une implémentation complète du jeu de stratégie **Les Amazones** avec une interface graphique moderne développée en Python.

## 📝 Présentation
Ce projet est un jeu de plateau tactique se jouant à deux joueurs. Chaque joueur contrôle des pions (les Amazones) qui se déplacent sur une grille. La particularité du jeu réside dans la phase de tir : après chaque mouvement, l'Amazone doit tirer une flèche qui bloque définitivement une case du plateau.

Le but est d'être le dernier joueur capable d'effectuer un mouvement.

## ✨ Fonctionnalités
- **Interface Graphique (GUI)** : Développée avec `Tkinter`.
- **Plateaux Dynamiques** : Support de plusieurs tailles de grille (6x6, 8x8, 10x10, 12x12, 14x14).
- **Chargement de Configuration** : Les positions initiales sont lues depuis des fichiers externes (`.txt`).
- **Gestion d'États** : Système de sélection -> déplacement -> tir avec retour visuel immédiat.
- **Détection de Victoire** : Calcul automatique des mouvements possibles pour déterminer la fin de partie.

## 🛠️ Technologies Utilisées
- **Python 3** : Langage principal.
- **Tkinter** : Bibliothèque pour l'interface utilisateur.
- **Algorithmique de Graphe/Matrice** : Pour la validation des trajectoires (lignes, colonnes et diagonales).

## 🕹️ Règles du Jeu
1. **Déplacement** : Une Amazone se déplace comme une Reine aux échecs (toutes directions, tant que le chemin est libre).
2. **Tir** : Après le déplacement, l'Amazone tire une flèche depuis sa nouvelle position. La flèche se déplace aussi comme une Reine.
3. **Obstacles** : Les pions adverses, ses propres pions et les flèches déjà tirées (`x`) sont des obstacles infranchissables.
4. **Fin de partie** : Un joueur perd s'il ne peut plus déplacer aucun de ses pions.

