from datetime import datetime
import hashlib
import os

fichier_cible = "path/fichier"
fichier_reference = "path/reference.txt"
fichier_log = "acces.log"
#métadonnées système
stat_info = os.stat(fichier_cible)
atime_iso = datetime.fromtimestamp(stat_info.st_atime).isoformat(timespec="seconds")

def obtenir_hash(chemin):
    with open(chemin, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()
def journaliser(message):
    horodatage = datetime.now().isoformat(timespec="seconds")
    with open(fichier_log, "a", encoding="utf-8") as log:
        log.write(f"[{horodatage}] {message}\n")
#init/read de la reference
if not os.path.exists(fichier_reference):
    hash_initial = obtenir_hash(fichier_cible)
    with open(fichier_reference, "w", encoding="utf-8") as f:
        f.write(hash_initial)
    reference = hash_initial
    journaliser(f"INIT référence pour {fichier_cible}")
else:
    with open(fichier_reference, "r", encoding="utf-8") as f:
        reference = f.read().strip()
#Comparaison
hash_actuel = obtenir_hash(fichier_cible)
if hash_actuel != reference:
    msg = f"ALERTE : {fichier_cible} modifié (atime={atime_iso})"
    print(msg)
    journaliser(msg)
else:
    msg = f"OK : {fichier_cible} inchangé (atime={atime_iso})"
    print(msg)
    journaliser(msg)
