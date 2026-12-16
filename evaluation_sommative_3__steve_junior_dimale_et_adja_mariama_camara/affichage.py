"""Module affichage : tout ce qui s'affiche dans la console (menu, listes de livres).

Ce module ne contient aucune règle métier : il reçoit des données et les affiche.
"""
import livres


def afficher_menu(nb_selection):
    """Affiche le menu principal et le nombre de livres déjà sélectionnés.

    Paramètre : nb_selection (int)
    """
    print('\n' + '=' * 50)
    print('           MENU DE LA BIBLIOTHÈQUE')
    print('=' * 50)
    print(f'Sélection courante : {nb_selection} livre(s)\n')
    print('1. Afficher tous les livres')
    print('2. Rechercher par catégorie')
    print('3. Rechercher par auteur')
    print('4. Ajouter un livre à la sélection')
    print('5. Retirer un livre de la sélection')
    print('6. Afficher la sélection courante')
    print('7. Valider l’emprunt')
    print('8. Afficher l’historique des emprunts')
    print('0. Quitter')
    print('=' * 50)


def attendre_entree():
    """Fait une pause pour laisser le temps de lire avant de réafficher le menu."""
    input('\nAppuyez sur Entrée pour continuer...')


def afficher_livres(liste_livres, disponibilite=True, titre='Liste des livres',
                    message_vide='Aucun livre à afficher.'):
    """Affiche les livres, un bloc par livre.

    Paramètres :
        liste_livres (list)   - les livres à afficher
        disponibilite (bool)  - True : afficher le nombre d'exemplaires
        titre (str)           - titre affiché au-dessus de la liste
        message_vide (str)    - message affiché si la liste est vide
    """
    if not liste_livres:
        print(message_vide)
        return
    print(f'\n=== {titre} ===\n')
    for livre in liste_livres:
        print(f"Code        : {livre['code']}")
        print(f"Titre       : {livre['titre']}")
        print(f"Auteur      : {livre['auteur']}")
        if disponibilite:
            nb = livre['exemplaires']
            dispo = str(nb) if nb > 0 else '0 (indisponible)'
            print(f'Exemplaires : {dispo}')
        # join transforme la liste ['roman', 'histoire'] en 'roman, histoire'
        print(f"Catégories  : {', '.join(livre['categories'])}")
        print('-' * 50)
    print(f'{len(liste_livres)} livre(s) affiché(s).')


def afficher_categories(catalogue):
    """Affiche les catégories existantes pour aider l'utilisateur à choisir."""
    print('Catégories disponibles : ' + ', '.join(livres.lister_categories(catalogue)))


def afficher_auteurs(catalogue):
    """Affiche les auteurs existants pour aider l'utilisateur à choisir."""
    print('Auteurs disponibles : ' + ', '.join(livres.lister_auteurs(catalogue)))
