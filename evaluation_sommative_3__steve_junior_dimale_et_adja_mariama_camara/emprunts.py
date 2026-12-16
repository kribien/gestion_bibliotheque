"""Module emprunts : enregistrement et consultation des emprunts (emprunts.txt).

Format d'un emprunt dans le fichier (cohérent et lisible) :

    EMPRUNT #1 - 2026-12-09 14:30
    L001 | Le Petit Prince | Antoine de Saint-Exupéry | roman, jeunesse
    L002 | Les Misérables | Victor Hugo | roman, histoire
    Total : 2 livre(s)
    ----------------------------------------

Chaque emprunt est numéroté, daté et terminé par une ligne de tirets.
Le fichier est ouvert en mode 'a' (append) : on AJOUTE à la fin, sans écraser
les emprunts précédents, et le fichier est créé s'il n'existe pas.
"""
from datetime import datetime

PREFIXE_ENTETE = 'EMPRUNT #'     # chaque emprunt commence par cette séparation
SEPARATEUR = '-' * 40


def compter_emprunts(chemin_txt):
    """Compte les emprunts déjà enregistrés (lignes commençant par 'EMPRUNT #').

    Paramètre : chemin_txt (Path ou str)
    Retour    : (int) le nombre d'emprunts (0 si le fichier n'existe pas encore)
    """
    try:
        with open(chemin_txt, 'r', encoding='utf-8') as fichier:
            compteur = 0
            for ligne in fichier:
                if ligne.startswith(PREFIXE_ENTETE):
                    compteur += 1
            return compteur
    except FileNotFoundError:
        return 0        # premier emprunt : le fichier n'a pas encore été créé


def valider_emprunt(selection_courante, chemin_txt):
    """Enregistre la sélection courante dans emprunts.txt puis la vide.

    - Refuse une sélection vide.
    - La sélection n'est vidée QU'APRÈS une sauvegarde réussie : en cas d'erreur
      d'écriture, l'utilisateur ne perd pas ses choix.

    Paramètres :
        selection_courante (list)  - livres sélectionnés (vidée si succès)
        chemin_txt (Path ou str)   - fichier des emprunts
    """
    if not selection_courante:
        print("Erreur : la sélection est vide, il n'y a aucun emprunt à valider.")
        return
    try:
        numero = compter_emprunts(chemin_txt) + 1
        date = datetime.now().strftime('%Y-%m-%d %H:%M')
        lignes = [f'{PREFIXE_ENTETE}{numero} - {date}']
        for livre in selection_courante:
            lignes.append(f"{livre['code']} | {livre['titre']} | "
                          f"{livre['auteur']} | {', '.join(livre['categories'])}")
        lignes.append(f'Total : {len(selection_courante)} livre(s)')
        lignes.append(SEPARATEUR)
        # Mode 'a' : conserve les emprunts précédents. newline='\n' garde des
        # fins de ligne identiques sur tous les systèmes.
        with open(chemin_txt, 'a', encoding='utf-8', newline='\n') as fichier:
            fichier.write('\n'.join(lignes) + '\n')
    except (OSError, UnicodeError):
        print('Erreur de sauvegarde : votre sélection est conservée.')
        return
    selection_courante.clear()      # réinitialisation, seulement après le succès
    print(f'Emprunt #{numero} enregistré avec succès.')


def afficher_historique(chemin_txt):
    """Lit emprunts.txt et l'affiche, ou affiche un message s'il n'y a rien.

    Paramètre : chemin_txt (Path ou str)
    """
    try:
        with open(chemin_txt, 'r', encoding='utf-8') as fichier:
            contenu = fichier.read()
    except FileNotFoundError:           # aucun emprunt n'a jamais été validé
        print('Aucun emprunt enregistré.')
        return
    except (OSError, UnicodeError):     # fichier illisible
        print("Erreur : l'historique est illisible.")
        return
    if not contenu.strip():             # fichier présent mais vide
        print('Aucun emprunt enregistré.')
    else:
        print('\n=== Historique des emprunts ===\n')
        print(contenu)
