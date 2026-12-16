"""Module selection : gestion de la sélection courante (le « panier » de l'emprunt).

Structure de données : une LISTE de livres (les dictionnaires du catalogue).
- elle garde l'ordre dans lequel l'utilisateur choisit ses livres ;
- on y retrouve facilement un livre par son code (doublons interdits) ;
- on ne copie pas les livres : on garde des références vers ceux du catalogue.
Le catalogue n'est jamais modifié : le nombre d'exemplaires sert seulement à
vérifier la disponibilité.
"""
import livres
import affichage


def ajouter_livre(catalogue, selection, code):
    """Ajoute un livre à la sélection si toutes les conditions sont respectées.

    Vérifications dans l'ordre : code saisi, code existant, exemplaire
    disponible, livre pas déjà sélectionné. Sinon, un message d'erreur s'affiche.

    Paramètres :
        catalogue (list)  - tous les livres
        selection (list)  - la sélection courante (modifiée par la fonction)
        code (str)        - le code saisi par l'utilisateur
    """
    code = code.strip().upper()          # 'l001 ' devient 'L001'
    if code == '':
        print('Erreur : aucun code saisi.')
        return
    livre = livres.trouver_livre_par_code(catalogue, code)
    if livre is None:
        print(f"Erreur : le code « {code} » n'existe pas.")
        return
    if livre['exemplaires'] <= 0:
        print(f"Erreur : « {livre['titre']} » n'a plus d'exemplaire disponible.")
        return
    for element in selection:            # on refuse les doublons
        if element['code'] == code:
            print(f"Erreur : « {livre['titre']} » est déjà dans la sélection.")
            return
    selection.append(livre)
    print(f"« {livre['titre']} » a été ajouté à la sélection.")


def retirer_livre(selection, code):
    """Retire un livre de la sélection s'il y est, sinon affiche une erreur.

    Paramètres :
        selection (list)  - la sélection courante (modifiée par la fonction)
        code (str)        - le code saisi par l'utilisateur
    """
    code = code.strip().upper()
    if code == '':
        print('Erreur : aucun code saisi.')
        return
    for element in selection:
        if element['code'] == code:
            selection.remove(element)
            print(f"« {element['titre']} » a été retiré de la sélection.")
            return                       # on sort dès que le livre est retiré
    print(f"Erreur : le code « {code} » n'est pas dans la sélection.")


def afficher_selection(selection):
    """Affiche code, titre, auteur et catégories de chaque livre sélectionné.

    Paramètre : selection (list)
    """
    # disponibilite=False : on n'affiche pas le nombre d'exemplaires ici
    affichage.afficher_livres(selection, disponibilite=False,
                              titre='Sélection courante',
                              message_vide='Votre sélection est vide.')
