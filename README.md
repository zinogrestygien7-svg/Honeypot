# Honeypot
# Contrôle d'intégrité de fichier

Petit script Python qui détecte si un fichier a été modifié, en comparant son empreinte **SHA-256** à une empreinte de référence. Chaque vérification est enregistrée dans un journal.

## Fonctionnement

1. Le script relève la date de dernier accès (`atime`) du fichier surveillé.
2. Au premier lancement, il calcule l'empreinte du fichier et l'enregistre comme référence.
3. À chaque lancement, il recalcule l'empreinte et la compare à la référence.
4. Il affiche le résultat (`OK` ou `ALERTE`) et l'ajoute au journal.

Le script effectue une vérification par exécution : il ne surveille pas le fichier en continu.

## Prérequis

- Python 3.6 ou plus récent
- Aucune dépendance externe (`datetime`, `hashlib` et `os` font partie de la bibliothèque standard)

## Configuration

Adapte les trois variables au début du script :

| Variable | Rôle | Valeur par défaut |
|---|---|---|
| `fichier_cible` | Fichier à surveiller | `path/fichier` |
| `fichier_reference` | Fichier contenant l'empreinte de référence | `path/reference.txt` |
| `fichier_log` | Journal des vérifications | `acces.log` |

Le fichier cible doit exister, ainsi que le dossier du fichier de référence. Les chemins relatifs partent du dossier depuis lequel le script est lancé.

## Utilisation

Remplace `integrite.py` par le nom de ton script :

```bash
python3 integrite.py
```

Sortie si le fichier est intact :

```
OK : path/fichier inchangé (atime=2026-12-23T16:56:00)
```

Sortie si son contenu a changé :

```
ALERTE : path/fichier modifié (atime=2026-12-23T17:10:42)
```

Exemple de journal après le premier lancement :

```
[2026-12-23T16:56:00] INIT référence pour path/fichier
[2026-12-23T16:56:00] OK : path/fichier inchangé (atime=2026-12-23T16:55:12)
```

## Réinitialiser la référence

Après une modification volontaire, supprime le fichier de référence puis relance le script :

```bash
rm path/reference.txt
python3 integrite.py
```

## Limites

- **Date affichée :** `atime` est la date du dernier accès, pas de la dernière modification. Selon les options de montage du système (`relatime`, `noatime`), elle peut ne pas être à jour.
- **Référence non protégée :** une personne pouvant modifier le fichier cible et la référence peut masquer le changement. L'idéal est de stocker la référence dans un emplacement protégé.
- **Gros fichiers :** le fichier est chargé entièrement en mémoire pour calculer l'empreinte.
- **Fichier absent :** si le fichier cible est supprimé ou introuvable, le script s'arrête avec une erreur `FileNotFoundError`, sans l'inscrire au journal.
