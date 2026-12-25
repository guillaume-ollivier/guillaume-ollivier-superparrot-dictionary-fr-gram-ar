# Relecture R1, passe 4 — contre-relecture du lot 07-12 (2026-12-25)

`diff-07-12.patch` : **34 hunks relus** (25 dans 19 fiches, 9 dans 8 fichiers de séries). **33 hunks
maintenus** tels quels. Dans le 34ᵉ (fiche 11.3), **1 correction changée** sur les deux qu'il contient (§ 2 ;
le § 3, *وَسَطُ المَدِينَةِ*, est maintenu). S'y ajoute **1 correction hors diff** demandée par le
coordinateur (fiche 11.2). Aucune série modifiée. Contrôle des 27 CSV des ch. 07-12 par script
(`/private/tmp/claude-501/s/843985928181/scratchpad/contrear-07-12/check.py`) : BOM, CRLF, 7 colonnes,
accolades équilibrées, aucune voyelle ni lettre latine dans une réponse, variante en ا pour chaque branche
en أ إ آ, pas de doublon. Rien à signaler. Les groupes ajoutés (0029-2#2-3, 0036-1#4, 0037-1#2-4, 0044-1#1,
0055-1#1-5) sont identiques à ce que rend `arabe.py`. Fiches : en-tête `lang: ar`, LF, sans BOM, comme
avant la relecture.

## Corrections changées

- `resources/cours/11-al-idafa/03-0048-at-ta-fil-idafa.md` § 2 — « Seul un pronom suffixe la fait écrire
  _ت_ (§12.3) » → « Seuls un pronom suffixe (§12.3) et la terminaison du duel (§7.1) la font écrire _ت_ » —
  l'ajout de la passe 1 était trop absolu. La fiche 7.1 § 2 enseigne déjà *مَدْرَسَةٌ* → *مَدْرَسَتَانِ*
  (« La _ة_ redevient _ت_ »), et un duel en premier terme d'annexion s'écrit aussi en _ت_. — source
  interne : fiche 7.1 ; https://en.wiktionary.org/wiki/مدرسة (tableau de déclinaison, duel
  *مَدْرَسَتَانِ*).

## Correction hors diff (relevée par la contre-relecture 01-06)

- `resources/cours/11-al-idafa/02-0047-al-mudaf.md` § 1 — « il est défini par son complément » → « il
  est défini si son complément l'est, indéfini sinon » — la phrase était trop absolue : *بَيْتُ مُدِيرٍ*
  reste indéfini. La nouvelle phrase annonce le § 2 (« Si le second terme est indéfini, tout le groupe
  l'est ») sans le contredire. Elle suit aussi la fiche 11.4 (« le premier nom prend la définition du
  dernier ») et la fiche 3.1 corrigée en 01-06. — https://en.wikipedia.org/wiki/Iḍāfa (« The construction
  is indefinite if the second noun is indefinite »)

## Corrections vérifiées et maintenues (sources ou contrôle)

- 8.1 § 1 (0034), « environ quatre sur dix parmi les plus fréquents » :
  https://en.wikipedia.org/wiki/Broken_plural (Boudelaa & Gaskell : 692 des 1670 formes nominales les plus
  fréquentes, soit 41 %, ont un pluriel brisé). Exact.
- 12.5 § 2 (0055), *إِيَّا* « quand le pronom ne peut pas se coller à son verbe — placé avant lui pour
  insister, ou second complément » : https://en.wiktionary.org/wiki/إيا (usage notes : objet avancé pour
  insister ; « to introduce a second object pronoun, when the other object pronoun is already attached ») :
  conforme. La double suffixation classique (*أَعْطَيْتُكَهُ*) est hors du standard moderne enseigné.
- 8.1 § 3 (0034), « le vocabulaire donne chaque pluriel comme un mot à part, relié à son singulier » :
  `relations/relations.csv`, relations `INFLECTION` singulier → pluriel. Exact.
- 9.3 § 2 (0040), *سُورِيَا* → *سُورِيّ* : https://en.wiktionary.org/wiki/سوريا (`سُورِيَا, سُورِيَّا`)
  et …/سوري (`سُورِيّ`). Exact.
- Renvois ajoutés, tous valides et pertinents : §13.5 (لِـ de parenté, fiche 0060 : *لِي أَخٌ*), §40.1
  (pas de déclinaison dans les dialectes), §33.4, §8.4, §8.3 (*مَدْرَسَةٌ* → *مَدَارِسُ*), §17.5 (verbe en
  tête au singulier), §7.4, §10.4 (*هٰذَا الكِتَابُ* « ce livre »), §33.2 (diptotes : *أَفْعَل* et noms
  en *ـَاء*), §11.2, §11.3 (*مَدِينَةُ بَيْرُوتَ*), §13.2 (*لِـ* « pour »), §12.3, §12.4, §12.5.
- Translittérations ajoutées ou touchées, relues contre l'arabe vocalisé : _ʾaḫawāni_, _lī ʾuḫtāni_,
  _muslimūna_ / _muslimīna_, _ṭalabatun_, _sayyāratun ǧadīdatun_ / _as-sayyāratu l-ǧadīdatu_. Elles
  correspondent toutes. La vocalisation *كِتَابَيِ الطَّالِبِ* (kasra de liaison) et *مُعَلِّمِي المَدْرَسَةِ*
  est juste. *وَسَطُ المَدِينَةِ* est un nom au nominatif (« le centre-ville »), juste.
- Séries : les alternatives ajoutées sont justes et naturelles en arabe standard : *لي أختان / لي أخوان*,
  *طلبة*, *الرجال طوال / طويلون*, *البنات صغار*, et le pronom sujet exprimé en 0055-1. Elles sont enseignées
  par la fiche ou une leçon antérieure et sans voyelles, avec leurs variantes de saisie. Les indices
  (0051-1, 0052-1, 0055-1#3) ne donnent pas la réponse et leur balisage est valide.
- 0042-1#6, *C'est la mer* sans « (bien) » : la fiche 9.2 corrigée enseigne que *هٰذَا البَحْرُ* serait
  « cette mer ». La réponse *هذا هو البحر* reste la seule juste.
- 9.1, « J'ai une vieille petite voiture » : la traduction est naturelle. L'ancienne ne l'était pas moins,
  mais le changement n'introduit pas d'erreur. Maintenu.

## Variantes (`variantes-07-12.txt`, 9 candidats)

- Bruit (9) : 0029-2/2 et /3 *لي* (fiche 7.1, *لِي أُخْتَانِ*), 0036-1/4 *طلبة* (fiche 8.3), 0037-1/2
  *طوال* et *طويلون* (fiche 8.4 § 2), 0037-1/3 *الطلبة* (8.3, leçon antérieure), 0037-1/4 *صغار* (fiche
  8.4 § 3), 0044-1/1 *طلبة* (8.3, leçon antérieure), 0055-1/4 *انا احبك* (variante sans hamza de
  *أنا أحبك*, pronom exprimé ; *أُحِبُّكِ* dans la fiche). Un contrôle sans voyelles des fiches confirme
  que chaque mot y figure.
- Fiche complétée : aucune.
- Alternative retirée : aucune.

## Questions du coordinateur

Aucune correction du lot ne tranche *منزل* / *لدى* (non ajoutés), le genre de *طريق* (la fiche 9.2 garde le
masculin déjà présent : *هٰذَا هُوَ الطَّرِيقُ*), le partitif *فنجان من القهوة*, ni les gloses entre
parenthèses des autres chapitres. *طلبة* est accepté dans les seules séries du lot (0036-1#4, 0037-1#3,
0044-1#1), ce qui est à l'origine de la question « *طلبة* à accepter ailleurs », sans la trancher.

## Doutes restants

- 7.3 § 1 (0031) : « sert aux noms de femmes en _ة_ » ne signale pas *اِمْرَأَةٌ* → *نِسَاءٌ* (enseignés en
  6.2 et dans le vocabulaire). « mais pas à tous » couvre ce cas. La correction rend la règle moins absolue
  qu'avant, elle est maintenue.
