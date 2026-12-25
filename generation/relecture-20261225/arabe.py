"""Variantes de saisie d'une réponse arabe, comme les déclinait generation/gen.py : forme nue (harakat,
šadda, tanwīn, alif suscrit et tatweel retirés), puis la même avec أ إ آ → ا ; pour une virgule arabe
interne (،), les mêmes formes sans virgule.

usage : python3 -I arabe.py "أَنَا طَالِبٌ" ["autre réponse" …]
Imprime pour chaque réponse le groupe {a|b|…} à écrire dans le champ (une seule forme : telle quelle).
Une réponse qui combine plusieurs tournures : appeler le script sur chaque tournure et réunir les
groupes, sans doublon.
"""
import re
import sys
import unicodedata

HARAKAT = re.compile("[ً-ٰٟـ]")


def nu(t):
    return HARAKAT.sub("", t)


def sans_hamza(t):
    return t.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا")


def variantes(texte):
    base = nu(unicodedata.normalize("NFC", texte).strip())
    formes = [base, sans_hamza(base)]
    if "،" in base:
        formes += [re.sub(r"\s*،\s*", " ", f).strip() for f in formes]
    return list(dict.fromkeys(formes))


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        if re.search(r"[A-Za-zÀ-ž]", arg):
            sys.exit(f"lettre latine dans une réponse arabe : {arg!r}")
        v = variantes(arg)
        print(v[0] if len(v) == 1 else "{" + "|".join(v) + "}")
