# Bibliothèque – gestion des emprunts (Évaluation 03)

Application console en Python 3, sans dépendance externe.

**Lancer :** `python main.py` (dans le dossier du projet).

## Modules
| Fichier | Rôle |
|---|---|
| `main.py` | Menu en boucle, point d'entrée |
| `livres.py` | Chargement de `livres.csv`, recherches (catégorie, auteur, code) |
| `affichage.py` | Menu et affichage des livres |
| `selection.py` | Ajout, retrait et affichage de la sélection courante |
| `emprunts.py` | Validation et historique (`emprunts.txt`) |

## Structures de données
- **Catalogue** : liste de dictionnaires (`code`, `titre`, `auteur`, `exemplaires`, `categories` = liste).
- **Sélection courante** : liste de livres, sans doublon.
- **Catégories / auteurs affichés** : ensembles (`set`) pour éliminer les doublons.

## Fichiers
- `livres.csv` est seulement **lu** (jamais modifié) ; l'UTF-8 et le cp1252 sont acceptés.
- `emprunts.txt` est créé automatiquement et complété (mode ajout) à chaque emprunt validé.
