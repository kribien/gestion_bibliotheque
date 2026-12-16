"""Module livres : chargement du catalogue et recherches.

Structure de données : le catalogue est une LISTE de DICTIONNAIRES, un par livre :
    {'code': 'L001', 'titre': '...', 'auteur': '...',
     'exemplaires': 5, 'categories': ['roman', 'jeunesse']}
Les catégories sont découpées UNE SEULE FOIS, au chargement, et stockées dans une
liste : un livre peut ainsi avoir une ou plusieurs catégories.
Ce module ne fait aucun affichage et ne modifie jamais livres.csv.
"""
import csv
import unicodedata


def normaliser(texte):
    """Retourne le texte sans accents, en minuscules et sans espaces autour.

    Exemple : normaliser(' Molière ') donne 'moliere'.
    Permet de comparer deux textes sans tenir compte des accents ni des majuscules.

    Paramètre : texte (str)
    Retour    : (str) le texte normalisé
    """
    # NFD sépare chaque lettre accentuée en lettre + accent (é devient e + accent)
    decompose = unicodedata.normalize('NFD', texte)
    # On garde tout sauf les accents (catégorie Unicode 'Mn')
    sans_accents = ''.join(c for c in decompose if unicodedata.category(c) != 'Mn')
    return sans_accents.casefold().strip()


def lire_contenu_csv(chemin_csv):
    """Lit tout le fichier CSV en essayant l'UTF-8, puis le cp1252 (Windows).

    Le livres.csv fourni est en cp1252 : le lire en UTF-8 déclenche une
    UnicodeDecodeError, ce qui nous sert de signal pour essayer l'autre encodage.
    'utf-8-sig' ignore aussi un éventuel BOM ajouté par Excel.

    Paramètre : chemin_csv (Path ou str)
    Retour    : (str) le contenu du fichier
    Erreur    : FileNotFoundError si le fichier n'existe pas (gérée dans main)
    """
    try:
        with open(chemin_csv, 'r', encoding='utf-8-sig', newline='') as fichier:
            return fichier.read()
    except UnicodeDecodeError:
        with open(chemin_csv, 'r', encoding='cp1252', newline='') as fichier:
            return fichier.read()


def charger_livres(chemin_csv):
    """Charge le CSV et retourne la liste des livres (liste de dictionnaires).

    Une ligne invalide (code ou titre vide, nombre d'exemplaires non numérique,
    code déjà vu) est IGNORÉE : une seule mauvaise ligne ne doit pas empêcher
    d'utiliser tout le catalogue.

    Paramètre : chemin_csv (Path ou str)
    Retour    : (list) les livres chargés
    """
    contenu = lire_contenu_csv(chemin_csv)
    catalogue = []
    codes_vus = set()   # un ensemble permet de détecter rapidement un code en double

    # DictReader utilise la 1re ligne comme noms de colonnes : ligne['titre'], etc.
    for ligne in csv.DictReader(contenu.splitlines()):
        # 'or ""' protège contre une valeur absente (None) quand la ligne est trop courte
        code = (ligne.get('code') or '').strip().upper()
        titre = (ligne.get('titre') or '').strip()
        auteur = (ligne.get('auteur') or '').strip()
        if code == '' or titre == '' or code in codes_vus:
            continue
        try:
            exemplaires = int((ligne.get('exemplaires') or '').strip())
        except ValueError:      # texte non numérique : on ignore la ligne
            continue

        # 'roman;histoire' devient ['roman', 'histoire'] (on retire les vides)
        categories = []
        for categorie in (ligne.get('categories') or '').split(';'):
            if categorie.strip() != '':
                categories.append(categorie.strip())

        codes_vus.add(code)
        catalogue.append({'code': code, 'titre': titre, 'auteur': auteur,
                          'exemplaires': exemplaires, 'categories': categories})
    return catalogue


def trouver_livre_par_code(livres, code):
    """Retourne le livre ayant ce code, ou None s'il n'existe pas.

    Paramètres : livres (list), code (str) - la casse et les espaces sont ignorés
    Retour     : (dict ou None)
    """
    code = code.strip().upper()
    for livre in livres:
        if livre['code'] == code:
            return livre
    return None


def rechercher_par_categorie(livres, categorie):
    """Retourne les livres appartenant à la catégorie (comparaison exacte).

    Les accents et les majuscules sont ignorés : 'POESIE' trouve 'poésie'.

    Paramètres : livres (list), categorie (str)
    Retour     : (list) les livres trouvés (vide si aucun ou si saisie vide)
    """
    recherche = normaliser(categorie)
    resultats = []
    if recherche == '':
        return resultats
    for livre in livres:
        categories_normalisees = [normaliser(c) for c in livre['categories']]
        if recherche in categories_normalisees:   # 'in' sur une liste = égalité exacte
            resultats.append(livre)
    return resultats


def rechercher_par_auteur(livres, auteur):
    """Retourne les livres dont l'auteur CONTIENT la saisie (recherche partielle).

    'hugo' trouve 'Victor Hugo'. Accents et majuscules sont ignorés.

    Paramètres : livres (list), auteur (str)
    Retour     : (list) les livres trouvés (vide si aucun ou si saisie vide)
    """
    recherche = normaliser(auteur)
    resultats = []
    if recherche == '':     # '' est contenu dans tout texte : on l'écarte
        return resultats
    for livre in livres:
        if recherche in normaliser(livre['auteur']):
            resultats.append(livre)
    return resultats


def lister_categories(livres):
    """Retourne la liste triée des catégories, sans doublon (via un ensemble)."""
    categories = set()
    for livre in livres:
        for categorie in livre['categories']:
            categories.add(categorie)
    return sorted(categories)


def lister_auteurs(livres):
    """Retourne la liste triée des auteurs, sans doublon (via un ensemble)."""
    auteurs = set()
    for livre in livres:
        auteurs.add(livre['auteur'])
    return sorted(auteurs)
