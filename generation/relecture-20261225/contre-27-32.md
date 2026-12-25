# Relecture R1, passe 4 (contre-relecture) — lot 27-32 (2026-12-25)

`diff-27-32.patch` : **37 hunks relus** (33 fichiers : 65 items et 22 points de fiches corrigés aux passes
1-3). **85 corrections maintenues** telles quelles, **2 complétées**, aucune annulée.

Vérifié en particulier : accord du verbe dans les 26 séries où le pronom sujet et l'ordre SVO ont été
ajoutés (singulier devant un sujet pluriel exprimé après lui : *تعاون الطلاب*, *اجتمع الوزراء* ; accord
complet quand le sujet le précède : *الطلاب تعاونوا*, *الوزراء اجتمعوا*, *الكأس انكسرت*, *السيارة اصطدمت*,
*الكهرباء انقطعت*) : juste partout. Variantes de saisie contrôlées par script avec `arabe.py`
(`scratchpad/contrear-27-32/verifier.py`, 362 alternatives des 33 séries du lot) : BOM, CRLF,
7 colonnes, accolades équilibrées, aucune voyelle ni lettre latine, toute forme en أ إ آ doublée de sa
forme en ا — 0 problème après correction.

## Corrections changées

- `exercises/31-al-afal-al-mutalla-2/05-0139-al-lafif.csv` (0139-1#4) — `…|هو لم يأت بعد|هو لم يات بعد|هو لم يجئ بعد}` → + `هو لما يأت|هو لما يات|هو لما يجئ` — la passe 1 avait ajouté *لَمَّا يَأْتِ* / *لَمَّا يَجِئْ* et le pronom exprimé devant *لَمْ*, pas devant *لَمَّا* ; alternative manquante à côté d'elle (décision « pronom sujet ») — fiche 19.3 (*لَمَّا يَصِلْ*), fiche 31.5.
- `resources/cours/32-al-masdar-wal-ism-al-fail/03-0142-ism-al-fail.md` § 1 — « avec _i_ devant la dernière consonne (même aux formes V et VI : …) » → + « ; mais _a_ à la forme IX : *مُحْمَرّ* rouge » — la règle corrigée restait fausse pour la forme IX, enseignée en 29.6 (*اِحْمَرَّ يَحْمَرُّ*) — https://en.wikipedia.org/wiki/Arabic_verbs (tableau des voyelles du radical, participe actif devant la 3ᵉ consonne : « _i_ except in Form IX, where it is _a_ » ; confirme aussi _i_ aux formes V et VI).

## Variantes non enseignées (`variantes-27-32.txt`, 23 candidats)

- **Bruit** (18) : variantes sans _hamza_ (*الكاس*, *ارسلت*, *اغلقت*, *اكملنا*, *سياتي*) ; formes fléchies
  de mots enseignés (*سنسافر* : *سَـ* §23.1 ; *تعاونوا*, *اجتمعوا* ; *سيجيء* : *يَجِيءُ* 31.5 ;
  *للراديو* : *اِسْتَمَعَ … لِـ* fiche 29.4) ; *نستخدم* (*اِسْتَخْدَمَ*, fiche 29.5) ; *الكمبيوتر*
  (*كُمْبِيُوتَر*, fiche 27.4).
- **Fiche complétée** : aucune.
- **Alternative retirée** : aucune.
- **Laissés au coordinateur** (questions déjà ouvertes, non tranchées) : *المذياع* / *للمذياع* (0128-1#2, 4 lignes ;
  alternative d'avant la relecture, ni *رَادِيُو* ni *مِذْيَاع* dans aucune fiche ni au vocabulaire : question
  « radio ») ; *يقرأون* (0138-1#6 : question de graphie).

## Signalé (non changé)

- **0125-1#2** *هل أنت تتكلمين (اللغة) الفرنسية* (ajouté en passe 1) : la grammaire normative juge faible
  *هل* + nom + verbe (*هل زيدٌ قام* ; Ibn Hišām, _Muġnī_, rapporté par la recherche
  https://dorar.net/arabia/1420, page refusée au téléchargement), alors que *أَ* l'admet (*أَأَنْتَ قُلْتَ*,
  Coran 5:116) ; tour courant en arabe moderne. Gardé : relève de la décision « pronom sujet » pour tout le
  chantier (même tour possible dans d'autres lots). *أأنت تتكلمين* non ajouté (met l'accent sur le sujet).
- **0138-1#6** : *هم يقرؤون* ajouté, mais pas *هم يقرأون* / *هم يقراون*, alors que *يقرأون* seul est
  accepté — incohérence voulue en attendant la décision sur la graphie ; à aligner quand elle sera prise.
- **0140-1#2** : l'alternative *درس* (juste : _maṣdar_ attesté, fiche 32.1) rend l'item trivial (réponse =
  question) — rejoint la question ouverte des items triviaux de 0140-1 et 0141-1 ; aucune décision prise.
- Renvois non actionnables « (texte, §C.L) » ajoutés en 27.3 (`(_šadda_ de la forme II, §28.1)`) et 28.3
  (`(… nous avons terminé, §31.1)`) : affichés en clair, sans lien ; même usage déjà présent en 01.2, 02.3,
  03.1, 06.1 : laissés.
- Aucune correction du lot ne tranche les autres questions ouvertes (intonation : 0125-1#2 sans forme
  intonative, 0142-2#3 l'avait déjà ; *فلم* / *فيلم* et format `{?1§أنا (قال)}` non touchés ; *أنهى* : ajouté
  à la fiche 28.3 et à 0123-1#4 par la passe 1, toujours absent du vocabulaire).
