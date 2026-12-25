# Relecture R1, passe 4 — contre-relecture du lot 13-18 (2026-12-25)

`diff-13-18.patch` : **39 hunks relus** (19 dans 17 fiches, 20 dans 19 fichiers de séries). **37 corrections maintenues** telles
quelles, **2 changées** : une phrase de fiche et une grille complétée. Contrôle par script des 31 CSV
du lot (`scratchpad/contrear-13-18/check.py`) : BOM, CRLF, 7 colonnes, accolades équilibrées, aucune
voyelle ni lettre latine dans une réponse, variante en ا de chaque branche avec أ إ آ, variante sans
virgule. **0 problème.** Tous les groupes ajoutés correspondent à ce que rend `arabe.py`.

## Corrections changées

- `resources/cours/14-al-istifham/03-0063-ayna-mata-kayfa.md` — « L'interrogatif se place **en
  tête** de la phrase, précédé seulement de sa préposition (…) ; le reste garde son ordre, sans
  inversion du sujet comme en français. » → « …, avec sa préposition s'il en a une (…) ; le reste
  garde son ordre, sans l'inversion du sujet que fait le français. » — Deux raisons. « seulement »
  rendait la règle trop absolue : un nom dont l'interrogatif est le complément peut aussi le précéder
  (*كِتَابُ مَنْ هٰذَا؟*). Et « comme en français » se lisait aussi « comme le fait le français ».
  — https://mawdoo3.com/أدوات_الاستفهام (« لها حق الصدارة … إلا إذا تقدمها حرف جر أو مضاف »)
- `exercises/18-al-mudari/06-0086-maani-al-mudari.csv` 0086-1#3 — `{دخل يضحك|دخل وهو يضحك|دخل ضاحكا}`
  → `+ هو دخل يضحك|هو دخل ضاحكا` — La passe 1 avait ajouté le pronom sujet exprimé aux items 1, 2 et 4
  de la série, comme le veut la décision de chantier (« Il » en français, rien ne l'exclut), mais pas
  à l'item 3. Je n'ai pas ajouté *هو دخل وهو يضحك*, qui répète le pronom et n'est pas naturel.
  — décision de chantier, `brief-relecture.md`

## Corrections vérifiées et maintenues (points sûrs ou vérifiés)

- 13.3 *بِجَانِبِ* seul en _-i_ : conforme au tableau. 13.4 : règle de l'indéfini nuancée ;
  *هُنَاكَ سَرِيرٌ فِي الغُرْفَةِ* naturel ; *سُوق* f, m (https://en.wiktionary.org/wiki/سوق). 13.5 :
  *عِنْدِي أَخٌ* courant.
- 14.1 : *هَلْ* ne précède pas une négation. C'est la règle normative (dorar.net/arabia/1489, cité en
  passe 2). *أَلَيْسَ كَذٰلِكَ؟* / _ʾa-laysa kaḏālika?_ : la translittération lit bien la ligne arabe.
- 14.2 : le renvoi (§19.1) pointe bien vers la leçon *مَا* + accompli. *مَنِ المُدِيرُ* : voyelle de
  liaison juste.
- 14.3 : *الاِمْتِحَانُ* suit la graphie de *الاِثْنَيْن* (16.4). *أَيْنَ تَذْهَبُ* est attesté.
- 14.4 : génitif admis après *بِكَمْ* (règle classique du tamyīz de *كم* précédé d'une préposition).
- 14.5 : *أَيَّ كِتَابٍ تُرِيدُ* (complément antéposé, donc accusatif) est juste.
- 16.1 : déclinaison de 12 juste. _ḫamastāšar_ confirmé :
  https://en.wiktionary.org/wiki/خمستاشر (`ḵamastāšaṛ`, /χɑmɑsˈtɑːʃɑɾˤ/, /t/ non emphatique).
- 16.2 : comparaison avec l'allemand juste. L'accord de l'unité dans 21-99 est juste (1-2 s'accordent,
  3-9 suivent la polarité).
- 16.4 : *سَادِس* sur la racine س د س (https://en.wiktionary.org/wiki/سادس ; *سِتَّة* < *šidṯ-,
  https://en.wiktionary.org/wiki/ستة) : « racine ancienne » est défendable. *أَوَّلُ مَرَّةٍ* et
  *يَوْمُ / يَوْمَ الأَحَدِ* sont justes.
- 17.3 (exemple scindé), 17.4, 17.6 (traduction), 18.1, 18.3 (le _-na_ du féminin pluriel ne tombe
  jamais), 18.6 (renvoi §38.1, qui donne bien *دَخَلَ وَهُوَ يَضْحَكُ*) : justes.
- Séries : les indices (0056-1#1/#4, 0062-1#4, 0063-1#5, 0065-1#2, 0082-2#2, 0083-2#3) ne donnent
  pas la réponse, et les parenthèses sont devenues des indices. Les alternatives ajoutées sont justes,
  enseignées et complètes en variantes : *أ* interrogatif (§14.1), *هناك … في*, *من/كيف هو/هي*,
  *أين* seul, *أية*, *اثنان/اثنتان* d'insistance, *أول مرة*, *يوم + jour*, *اللغة العربية* (§9.3),
  pronoms sujets, *لقد*, *القطار قد وصل*. Les consignes `ar-SA` et le titre 0081-1 (*حروف المضارعة*)
  sont justes.
- Décisions ouvertes du coordinateur : aucune correction du lot n'en tranche une. Aucune forme par
  seule intonation n'a été ajoutée : celles de 0076-2#4 et 0083-2#3 existaient avant la relecture.
  Aucun indéfini n'a été ajouté pour le partitif. *لِلـ* (13.2) n'a pas été touché.

## Variantes (`variantes-13-18.txt`, 31 candidats)

L'heuristique coupe les mots vocalisés des fiches à chaque haraka : tous les mots arabes sortent
« nulle part ». Vérification faite à la main :

- Bruit (31) :
  - forme vocalisée déjà dans la fiche : 0058-1/3 *وراء* (13.3), 0060-1/3 *عندي* (13.5),
    0063-1/5 *اين* (14.3), 0065-1/3–4 *أية* (14.5 § 3), 0072-1/1 *مئة* et 0072-1/4 *مئتان* (16.3,
    « aussi écrit *مِئَة* »), 0080-1/1–4 *لقد* (17.6 § 2) ;
  - forme ou tournure enseignée ailleurs : 0060-1/6 *لها* (*لِـ* + suffixe, 13.5), 0064-1/2 *عندك*
    (§13.5) ; *أ* interrogatif (§14.1) pour 0061-1/1, /3, /4, /5, 0076-2/4 *أذهبت*,
    0082-2/2 *أتشربين* et 0083-2/3 *أتخرجون* ;
  - fiche déjà complétée par la passe 1 : 0059-1/5 *كبير* ×2 (13.4), 0073-1/4 *أول مرة* (16.4),
    0086-1/3 *ضاحكا* (18.6) ;
  - simple variante de saisie sans hamza : 0073-2/1 *الاحد*, 0073-2/4 *الاربعاء*, 0076-2/4 *الى*,
    0082-2/1 *اكتب*, 0082-2/3 *الى*, 0086-1/1 *اشرب*, 0086-1/2 *الى*.
- Fiche complétée : aucune.
- Alternative retirée : aucune.

## Hors périmètre / doutes restants

- Graphie de la _hamzat al-waṣl_ après l'article : *الاِمْتِحَانُ* en 14.3 (et *الاِثْنَيْن* en 16.4),
  mais *الامْتِحَانَ* en 22.2 (autre lot). À harmoniser dans tout le chantier, par le coordinateur.
- 16.1 : « invariables (toujours en _-a_) ». Le *إِحْدَى* de 11 au féminin finit en _-ā_ (lui aussi
  invariable). L'imprécision existait avant la relecture ; je ne l'ai pas corrigée.
- Pronom sujet dans une question par intonation (*أنت ذهبت إلى السوق*, 0076-2#4 ; *أنتم تخرجون*,
  0083-2#3) : je ne l'ai pas ajouté, car cela dépend de la décision ouverte sur l'intonation.
