# Relecture R1, passe 4 — contre-relecture des corrections — fr_gram_ar (2026-12-25)

Chantier : `/Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar` (grammaire de l'arabe
standard moderne pour francophones, **réponses tapées sans voyelles** avec leurs variantes de saisie,
exemples des fiches entièrement vocalisés et translittérés). Les passes 1 à 3 de la relecture
linguistique ont corrigé les fiches et les séries sur place. Une correction peut elle-même introduire une
erreur (forme fausse, voyelle ou désinence fausse, phrase grammaticale mais non naturelle, alternative
injustifiée ou dialectale, variante de saisie oubliée, voyelle restée dans une réponse, translittération
qui ne lit plus la ligne arabe, indice qui donne la réponse, balisage cassé, remplacement qui a touché un
autre mot, ligne CSV cassée). Tu relis **chaque correction** de ton lot, et seulement elles. Tu es un
relecteur arabisant exigeant (grammaire normative, _iʿrāb_, morphologie) et francophone, qui n'a pas
fait les passes précédentes.

## À lire d'abord

- `generation/brief-relecture.md` (ce qu'une fiche et une série doivent respecter, **décisions déjà
  prises pour tout le chantier** — standard moderne, pronom sujet omis ou exprimé, ordre VSO / SVO et
  accord, genre de l'interlocuteur par indice, nombres —, variantes de saisie et l'outil
  `generation/relecture-20261225/arabe.py`, règle des champs, sources admises) ;
- `/Users/guillaume/Developpement/SuperParrot/Documentation/procedure_generation_cours.md` § D2 et § E1 ;
- la trace des passes précédentes de ton lot : `generation/relecture-20261225/lot-<lot>.md`.

## 1. Ce que tu relis : le diff des corrections

Le diff unifié `generation/relecture-20261225/diff-<lot>.patch` : les changements des fiches et des
séries de tes chapitres depuis la copie prise avant la relecture (`avant/`). Pour chaque hunk, ouvre le
fichier actuel et juge :
- la correction est juste et ne casse rien → rien à faire ;
- elle est fausse, inutile ou incomplète → corrige le fichier actuel (rétablir l'ancienne forme, ou
  mieux), en vérifiant sur une source externe dès que tu n'es pas certain (Wiktionary, dictionnaires et
  grammaires en ligne cités par URL ; Larousse ou TLFi pour le français) ;
- une alternative ajoutée doit être réellement juste **et naturelle** en arabe standard pour cet item
  (consigne, indices et propositions compris), enseignée par la fiche ou une leçon antérieure, figurer
  dans les propositions s'il y en a, être **sans voyelles** et porter **toutes ses variantes de saisie**
  (vérifie-les avec `arabe.py`) ; une alternative juste qui manque encore à côté d'elle (pronom omis /
  exprimé, autre ordre, autre accord admis) s'ajoute ;
- une question réécrite ou un indice ajouté (genre, nombre) ne doit pas donner la réponse ;
- un ajout à une fiche doit être exact, ne pas rendre une règle trop absolue, et un exemple ajouté suit
  le format trois lignes (`> *arabe vocalisé*` / `> _translittération_` / `> traduction`), entièrement
  vocalisé, les trois lignes se correspondant exactement ;
- le balisage doit rester valide (accolades, `§`, `{lang=…§« … »}`, `*…*` seulement sur de l'arabe
  prononçable, `_…_` pour la translittération, une proposition par ligne, rien hors des champs `{?n§…}`
  d'une réponse, ponctuation finale en affixe), le CSV à 7 colonnes.

Tu ne relis pas ce qui n'a pas changé et tu n'ajoutes pas d'amélioration de goût : seules les erreurs
comptent.

## 2. Variantes non enseignées

`generation/relecture-20261225/variantes-<lot>.txt` liste, pour les séries de ton lot, les alternatives
acceptées dont un mot n'apparaît ni dans la réponse principale ni dans la fiche
(`tools/dictionnaire/variantes_non_enseignees.py`, heuristique bruyante : une variante de saisie (sans
hamza, sans virgule), une forme fléchie d'un mot enseigné, un pronom sujet omis ou exprimé ne comptent
pas ; la fiche cite l'arabe vocalisé, donc un mot nu peut y figurer sous sa forme vocalisée). Règle :
toute réponse acceptée relève d'une tournure enseignée par la fiche ou par une leçon antérieure ; sinon
la fiche la mentionne, en une phrase ou par un renvoi `(§C.L)` vers la leçon qui l'enseigne. Pour chaque
candidat : bruit → rien ; vraie tournure non enseignée → complète la fiche (ou, si l'alternative est
injustifiée, retire-la).

## Règles

- Corrections ciblées dans les fichiers de tes chapitres seulement. UTF-8 avec BOM, CRLF, format `;` à
  7 colonnes ; vérifie-les par script avant de rendre la main (accolades équilibrées, aucune voyelle ni
  lettre latine dans une réponse, variantes de saisie complètes).
- Fichiers temporaires : dans `/private/tmp/claude-501/s/843985928181/scratchpad/contrear-<lot>/`.
- Ne touche pas à `vocabulary/`, `lessons/`, `tags/`, `categories/`, `relations/`, `references.txt`,
  aux plans, à `generation/` (hors ta trace), ni aux autres chapitres, ni à
  `generation/relecture-20261225/avant/` ni `aveugle/`. Ne lance ni `git` ni `parrotdict`. Commandes
  shell : chemins littéraux, pas de boucles ni de variables dans les chemins, pas de `sed -i`.
- Les décisions qui valent pour tout le chantier sont tranchées par le coordinateur : ne les tranche
  pas ; signale seulement une correction qui en aurait décidé une.

## Trace (obligatoire)

`generation/relecture-20261225/contre-<lot>.md` : nombre de hunks relus, nombre de corrections
maintenues, puis une ligne par correction **changée** (`fichier — avant → après — raison — source`) ;
ensuite les variantes triées (bruit / fiche complétée / alternative retirée, une ligne par cas retenu).
Si tu ne changes rien, écris-le.

Rends un compte rendu bref (moins de 200 mots) : hunks relus, corrections changées (liste), variantes
retenues, doutes restants.
