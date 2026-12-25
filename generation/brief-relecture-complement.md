# Relecture à l'aveugle du complément — fr_gram_ar (2026-12-25)

Chantier : `/Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar` (grammaire de l'arabe standard moderne
pour francophones, **réponses en arabe sans voyelles**). Un rédacteur a porté des séries courtes à 12 items
(`generation/brief-complement.md`). Tu relis ses **nouveaux items** : tu es un autre agent, arabisant exigeant (grammaire
normative, _iʿrāb_, morphologie) et francophone. Dossier de travail : `generation/complement-20261225/`.

À lire d'abord : `generation/relecture-20261225/harmonisation.md` (décisions sur les réponses acceptées).

## Étape 1 — faire les items sans la grille

Ouvre `aveugle-<lot>.md` (consigne, question, indices ; réponses masquées) et les fiches des leçons
(`resources/cours/<chapitre>/`). **N'ouvre ni `exercises/`, ni `items-*`, ni `grille-*`, ni `redaction-*` avant d'avoir
fini.** Écris `solutions-<lot>.md`, une ligne par item : `<série>#<item> : réponse 1 | réponse 2` (+ ` — ambigu : …`),
avec toutes les réponses justes et naturelles, sans variantes de saisie.

## Étape 2 — comparer et corriger

Ouvre `grille-<lot>.tsv` (mêmes items, avec leurs réponses), puis au besoin `exercises/` et `redaction-<lot>.md`.
- Réponse juste refusée → ajoutée. Elle doit être enseignée à ce stade ou d'usage évident ; si elle contourne le
  point de la leçon, un indice l'écarte.
- Réponse acceptée fausse, peu naturelle, dialectale (hors ch. 40) ou contraire à une fiche → retirée.
- Item ambigu (genre, duel, nombre de « tu / vous / ils ») → indice qui ne donne pas la réponse, ou réécriture. Arabe
  non naturel, traduction française fausse ou lourde, doublon dans la leçon → réécrit.
- Faute de graphie : hamza mal portée ou posée sur un alif de liaison, *ى* / *ي*, *ة* / *ه*, alif du _tanwīn_ oublié.
- Anciens items de la série plus stricts que les nouveaux pour la même tournure → grille alignée (seule
  modification permise sur eux).
- Ta réponse fausse → rien à faire.

Vérifie sur source (Wiktionary, dictionnaires, grammaires en ligne), et cite l'URL, pour : tout écart qui n'est pas
évident ; tout pluriel brisé, masdar, forme dérivée ou verbe faible dont le rédacteur ou toi doutez ; toute préposition
régie ; tout proverbe ou citation.

## Écriture

Corrections dans `corrections-<lot>.tsv`, au format décrit en tête de `corrige.py` (lis-le) : contrôle à blanc, puis
`--ecrire` **une seule fois**. N'édite pas les CSV à la main. Les variantes sans hamza et sans virgule sont ajoutées par
l'outil : n'en tiens pas compte.

Ne lance ni `git` ni `parrotdict` ; ne touche ni aux fiches ni aux autres lots. Commandes shell à chemins littéraux,
sans `sed -i`. Aucune question : tranche, et note les doutes.

Trace : `relecture-<lot>.md` (items relus, écarts, une ligne par correction avec raison et source, doutes).
Compte rendu final : moins de 150 mots.
