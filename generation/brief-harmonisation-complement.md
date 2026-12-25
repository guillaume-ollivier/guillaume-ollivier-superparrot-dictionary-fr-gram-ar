# Harmonisation du complément — fr_gram_ar (2026-12-25)

Chantier : `/Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar` (grammaire de l'arabe standard moderne
pour francophones, réponses en arabe sans voyelles). 988 items viennent d'être ajoutés à 127 séries, par six rédacteurs
puis six relecteurs qui n'ont vu chacun que leur lot. Tu harmonises l'ensemble (2015 items) : une même tournure doit être
acceptée ou refusée partout de la même façon, et tu relis les décisions prises. Arabisant exigeant et francophone, tu
tranches selon la norme ; les questions linguistiques ne remontent pas à l'utilisateur.

## À lire

- `generation/relecture-20261225/harmonisation.md` (décisions antérieures, à respecter sauf erreur prouvée) ;
- `generation/complement-20261225/relecture-A.md` à `relecture-F.md` et `redaction-A.md` à `redaction-F.md` ;
- la liste à plat des items : `python3 -I generation/complement-20261225/items.py '<regex>'` (sans argument : tout ;
  formes dédoublonnées à la saisie près). Lis-la **en entier**, en parties : c'est ta matière principale.

## Points laissés ouverts

1. Synonymes acceptés dans certains lots seulement : *فتاة* (0079-1#4, 0102-2#12, 0126-1#11, 0142-2#5 et #12 ;
   *الفتاتان*), *كوب* / *كأس* (0143-2#3, « Le verre s'est rempli d'eau »), *شاهد* / *رأى* (0149-1#4, 0152-1#5),
   *استخدم* / *استعمل* (0161-1#2), *تحدث* / *تكلم*, *المصرف* / *البنك*, *محطة القطار*, et tous ceux que tu repères.
2. Heure sans *في* : règle à trancher sur source, puis à appliquer partout (0126-1#3, items du passif…).
3. Anciens items sans indice qui refusent une réponse juste : 0112-1#3 (*إن درست نجحت*), 0126-1#2 (*التقينا*), 0126-1#3
   (*نتغدى*), 0093-1#1 et #2 (*مستحيل*, *غير دقيق*), 0090-1#1 (*لا أعلم*, *لا أدري*), 0153-1#3 (*الذي*).
4. 0081-1#1 et #5 recopient la question : changer le verbe ou la personne.
5. Ordinal antéposé (0073-1) : l'accord au masculin devant un nom féminin est accepté ; vérifie, retire ce qui n'est pas
   sûr, et complète la fiche 16.4 en une ou deux phrases avec un exemple vocalisé, translittéré et traduit.
6. *لولا* sans *لـ* : accepté mais absent de la fiche 37.5 ; ajouter une phrase à la fiche ou retirer.
7. *هل … أم*, *وأنت من أهل الخير*, *أكثر زحاما*, *لأن أحدا لم يخرج*, *كيلا* : garder ou retirer, avec une raison.
8. Virgule : dans 0163-1 à 0167-1 la forme sans virgule est passée en tête de grille. La première réponse est celle que
   l'app montre comme solution : choisis une règle unique pour tout le chantier et applique-la.
9. Toute réponse nouvelle contraire à une fiche ; toute fiche qui ne prépare pas une réponse désormais acceptée partout.

## Règles

Une réponse ajoutée doit être enseignée à ce stade ou d'usage évident ; si elle contourne le point de la leçon, un indice
l'écarte sans donner la réponse. N'alourdis pas les grilles : pas de combinaisons rares. Vérifie sur source ce qui n'est
pas évident (URL dans la trace ; ne cite une page que si tu l'as lue, sinon dis « extrait de recherche »).

Écriture : items via `generation/complement-20261225/corrections-harmonisation.tsv` et `corrige.py` (lis son en-tête ;
contrôle à blanc, puis `--ecrire` une seule fois ; pour un second passage, un second fichier). Il modifie questions et
réponses ; pour une consigne ou un item qu'il refuse, édite le CSV avec l'outil Edit (UTF-8 avec BOM, CRLF, 7 colonnes).
Fiches `.md` : outil Edit, conventions de `PLAN.md` § 3, corrections courtes. Ne lance ni `git` ni `parrotdict`. Commandes
shell à chemins littéraux, sans `sed -i`. Aucune question.

Trace : `generation/complement-20261225/harmonisation.md` (tableau point / décision / où, non retenu, sources, doutes).
Compte rendu final : moins de 200 mots.
