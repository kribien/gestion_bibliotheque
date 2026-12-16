"""Point d'entrée : charge le catalogue et pilote le menu en boucle.

Répartition des responsabilités entre les modules :
    livres.py     : chargement du CSV et recherches (aucun affichage)
    affichage.py  : menu et affichage des livres (aucune règle métier)
    selection.py  : ajout / retrait / affichage de la sélection courante
    emprunts.py   : validation (écriture) et consultation de emprunts.txt

Lancer avec :  python main.py
"""
from pathlib import Path

import livres
import affichage
import emprunts
import selection


def rechercher_par_categorie(catalogue):
    """Demande une catégorie à l'utilisateur et affiche les livres trouvés."""
    affichage.afficher_categories(catalogue)
    categorie = input('Entrez la catégorie : ').strip()
    if categorie == '':
        print('Erreur : aucune catégorie saisie.')
        return
    resultats = livres.rechercher_par_categorie(catalogue, categorie)
    affichage.afficher_livres(
        resultats, titre=f'Catégorie : {categorie}',
        message_vide=f'Aucun livre ne correspond à la catégorie « {categorie} ».')


def rechercher_par_auteur(catalogue):
    """Demande un auteur à l'utilisateur et affiche les livres trouvés."""
    affichage.afficher_auteurs(catalogue)
    auteur = input("Entrez l'auteur (nom complet ou partiel) : ").strip()
    if auteur == '':
        print("Erreur : aucun auteur saisi.")
        return
    resultats = livres.rechercher_par_auteur(catalogue, auteur)
    affichage.afficher_livres(
        resultats, titre=f'Auteur : {auteur}',
        message_vide=f"Aucun livre ne correspond à l'auteur « {auteur} ».")


def confirmer_sortie(selection_courante):
    """Retourne True si l'utilisateur peut quitter le programme.

    Si la sélection n'est pas vide, on demande confirmation pour éviter de
    perdre par erreur un emprunt non validé.
    """
    if not selection_courante:
        return True
    reponse = input('Votre sélection n’est pas validée. Quitter quand même ? (o/n) : ')
    return reponse.strip().lower() in ('o', 'oui')


def main():
    """Charge le catalogue, puis affiche le menu en boucle jusqu'à « Quitter »."""
    # Les chemins partent de l'emplacement de main.py : le programme fonctionne
    # peu importe le dossier depuis lequel il est lancé.
    dossier = Path(__file__).resolve().parent
    chemin_csv = dossier / 'livres.csv'
    chemin_txt = dossier / 'emprunts.txt'

    try:
        mes_livres = livres.charger_livres(chemin_csv)
    except FileNotFoundError:       # à tester AVANT OSError, dont elle est un cas particulier
        print(f'Erreur : le fichier {chemin_csv.name} est introuvable.')
        return
    except OSError:
        print(f'Erreur : impossible de lire {chemin_csv.name}.')
        return
    if not mes_livres:
        print('Erreur : le catalogue est vide ou illisible.')
        return

    selection_courante = []         # variable locale, passée en paramètre aux fonctions

    while True:
        affichage.afficher_menu(len(selection_courante))
        choix = input('Entrez votre choix : ').strip()

        if choix == '0':
            if confirmer_sortie(selection_courante):
                print('Au revoir !')
                break
            continue                # l'utilisateur reste : on réaffiche le menu
        elif choix == '1':
            affichage.afficher_livres(mes_livres, titre='Tous les livres')
        elif choix == '2':
            rechercher_par_categorie(mes_livres)
        elif choix == '3':
            rechercher_par_auteur(mes_livres)
        elif choix == '4':
            code = input('Entrez le code du livre à ajouter : ')
            selection.ajouter_livre(mes_livres, selection_courante, code)
        elif choix == '5':
            code = input('Entrez le code du livre à retirer : ')
            selection.retirer_livre(selection_courante, code)
        elif choix == '6':
            selection.afficher_selection(selection_courante)
        elif choix == '7':
            emprunts.valider_emprunt(selection_courante, chemin_txt)
        elif choix == '8':
            emprunts.afficher_historique(chemin_txt)
        else:
            print('Choix invalide. Veuillez entrer un chiffre de 0 à 8.')

        affichage.attendre_entree()


# Ce bloc ne s'exécute que si main.py est lancé directement (pas s'il est importé).
if __name__ == '__main__':
    main()
