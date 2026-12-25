# Complément des séries courtes — fr_gram_ar (2026-12-25)

Chantier : `/Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar`, grammaire de l'**arabe standard
moderne** pour francophones (A1 → B2), **réponses tapées en arabe sans voyelles**. La relecture R1 et l'harmonisation
sont faites. 127 séries n'ont que 2 à 5 items ; la procédure (§ E1) en demande 10 à 20. Tu es un rédacteur arabisant
exigeant et francophone : tu portes chaque série de ton lot (`generation/complement-20261225/lots.md`) à **12 items**.

## À lire d'abord (rien d'autre n'est nécessaire)

- `generation/relecture-20261225/harmonisation.md` : décisions sur les réponses acceptées, à appliquer telles quelles ;
- pour chaque série : la fiche de la leçon (`resources/cours/<chapitre>/*-<nº leçon>-*.md`) et la série entière
  (`exercises/<chapitre>/*-<nº leçon>-*.csv`, avec les autres séries de la leçon pour éviter les doublons).

## Ce que tu fais

1. Repère les cas de la fiche que la série ne couvre pas (genre, duel, pluriels, personnes, négation, verbes
   faibles, lettres solaires et lunaires…), et écris des items du plus simple au plus délicat, au **même style** que la
   série : même type de question, mêmes trous, mêmes indices, même niveau.
2. Chaque item doit faire employer le **point de la leçon**. Si une autre tournure serait juste aussi, accepte-la, ou
   écarte-la par un indice qui ne donne pas la réponse.
3. Mets **toutes** les réponses justes et naturelles : pronom sujet omis ou exprimé, ordre verbe-sujet et sujet-verbe,
   place des repères de temps, synonymes déjà enseignés (*بيت* / *منزل*, *رجع* / *عاد*), *سـ* / *سوف*, accord des
   pluriels de personnes, article générique ou indéfini, selon l'usage des items existants. Préfère une phrase courte,
   qui a peu de réponses possibles, à une phrase riche : **vise moins de 12 réponses par item**.
4. « Tu », « vous », « ils / elles », duel : le français est souvent ambigu en genre et en nombre. Mets un indice
   (« à un homme », « à deux personnes », « des femmes »…) ou accepte toutes les formes, comme les items existants.
5. Vocabulaire et grammaire déjà enseignés à ce stade du cours, ou courants à ce niveau. Un mot rare reçoit un indice
   en français. Arabe standard naturel (ni calque, ni dialecte hors ch. 40), traductions françaises naturelles.
   Pas de deux points de difficulté nouveaux dans un même item.
6. Série fermée ou de transformation : varie les mots et les personnes ; un seul résultat juste par item. Une série que
   son format limite reste sous 12 : dis-le.
7. Vérifie sur source (Wiktionary, dictionnaires, grammaires en ligne) toute forme dont tu doutes : pluriels brisés,
   masdars, formes dérivées, verbes faibles, prépositions régies, proverbes et citations. Sinon choisis une phrase sûre.
   Ne modifie ni les items existants ni les fiches.

## Écriture

Arabe **sans aucune voyelle** ni šadda ni tanwīn (l'alif de *-an* s'écrit : *شكرا*), hamzas écrites (*أ إ آ ؤ ئ ء*), pas de
hamza sur un alif de liaison (*اسم*, *امتحان*). Écris tes items dans `generation/complement-20261225/items-<lot>.tsv` au
format décrit en tête de `generation/complement-20261225/ajoute.py` (lis-le). L'outil numérote, décline les variantes de
saisie (sans hamza, sans virgule) et écrit le CSV : n'édite jamais les CSV à la main, n'écris pas ces variantes.
Contrôle d'abord à blanc (`python3 -I …/ajoute.py …/items-<lot>.tsv`), puis lance **une seule fois** avec `--ecrire`.

Ne lance ni `git` ni `parrotdict` ; ne touche à rien d'autre. Commandes shell à chemins littéraux, sans `sed -i`.
Aucune question : tranche, et note les doutes.

Trace courte : `generation/complement-20261225/redaction-<lot>.md` (séries sous 12 et pourquoi, sources, doutes).
Compte rendu final : moins de 120 mots.
