# Relecture R1, passe 4 — contre-relecture du lot 19-26 (2026-12-25)

`diff-19-26.patch` : **50 hunks relus**. **40 maintenus** tels quels, **10 changés** (6 dans des fiches,
4 dans des séries). 2 fiches complétées pour les variantes non enseignées. Contrôle par script des
30 CSV (33 séries) et des 30 fiches du lot (`scratchpad/contrear-19-26/verifier.py`, 160 items, 436 alternatives) :
BOM, CRLF, 7 colonnes, accolades, numérotation des items, aucune voyelle ni lettre latine dans une
réponse, variantes d'`arabe.py` présentes, aucune réponse égale à sa question, renvois valides,
astérisques des fiches : 0 problème après correction.

## Corrections changées

### Fiches

- `19-nafy-al-madi/02-0088-lam.md` § 3 — « Les verbes faibles perdent en plus leur voyelle longue » →
  « Les verbes « concaves » et « défectueux » perdent en plus leur voyelle longue quand aucune
  terminaison ne suit […] ; mais *لَمْ يَكُونُوا* » — règle fausse telle quelle : elle donnait
  _lam yakunū_, et les assimilés (*لَمْ يَصِلْ*, 19.3) sont aussi des verbes faibles — fiches 30.4 § 2 et
  31.2 § 2 ; https://en.wikipedia.org/wiki/Arabic_verbs (« The longer stem is consistently used whenever
  the ending begins with a vowel »).
- `25-al-majzum/01-0109-sighat-al-majzum.md` § 1 — « les verbes faibles perdent leur voyelle longue » →
  « les verbes concaves et défectueux perdent leur voyelle longue quand aucune terminaison ne suit […] ;
  mais *يَكُونُوا*, *تَكُونِي* » — même raison, mêmes sources.
- `19-nafy-al-madi/03-0089-lam-bad-qatt.md` § 2 — « « Jamais » au futur : *لَنْ … أَبَدًا* » →
  « « Jamais » au futur ou en général : *أَبَدًا*, avec *لَنْ* (§23.2) ou *لَا* (*لَا … أَبَدًا*) » — la passe 1
  avait supprimé la valeur générale, juste dans la version d'avant — vocabulaire du chantier (*أَبَدًا* :
  « au présent ou au futur ») ; https://arabic-for-nerds.com/never-in-arabic/ (« لا أَفْعَلُهُ أَبَدًا » donné
  comme correct, lu dans l'extrait de recherche : page refusée au téléchargement).
- `22-inna/01-0098-inna.md` § 4 — « ne se voit qu'avec un nom indéfini, un duel ou un pluriel masculin
  sain » → + « qui prend l'alif du _tanwīn_ » et « ou l'un des « cinq noms » (§33.3) » ; traduction des
  deux exemples ajoutée — règle trop absolue (*إِنَّ أَبَاكَ…* se voit ; un indéfini en *ة* ne se voit pas) —
  fiche 33.3 § 2 (« les cas se voient, même sans voyelles »).
- `22-inna/04-0101-inna-mal-damair.md` § 2 — « Quand le sujet n'est pas une personne déjà nommée, on
  suffixe *ـهُ*, pronom « de la situation » » → « Quand il n'y a rien de déjà nommé à reprendre — le sujet
  vient après le verbe, ou la tournure est impersonnelle —, on suffixe *ـهُ* […], qui annonce la phrase
  suivante » ; et « on leur suffixe le pronom du sujet » → « il leur faut un nom (§22.1) ou un pronom
  suffixe, celui du sujet » — la notion est juste, mais le critère excluait les choses déjà nommées, qui
  se reprennent par leur propre pronom (*لِأَنَّهَا* pour *السَّيَّارَةُ*) —
  https://ar.wikipedia.org/wiki/ضمير_الشأن (« عوده على ما بعده لزوما » ; « مفسره لا يكون إلا جملة » ;
  toujours au singulier) ; https://nqcm.github.io/pathway-to-arabic-study-group/topics/dameer-al-shan/
  (« The pronoun itself has no referent before it »). L'exemple *لِأَنَّهُ لَمْ يَأْتِ أَحَدٌ* est gardé.
- `26-al-amr/01-0113-sighat-al-amr.md` § 4 — « les verbes dérivés dont le radical commence par deux
  consonnes » → « les verbes dérivés des formes VII à X, toujours avec _i_ » — la forme IV (*تُرْسِلُ*)
  répondait aussi au critère, et aurait donné _irsil_ au lieu de *أَرْسِلْ* —
  https://en.wikipedia.org/wiki/Arabic_verbs (« The exception to the above rule is the form IV verbs »).

### Séries

- `24-al-mansub/01-0105-sighat-al-mansub.csv` (0105-1#1–8) — `{أن يكتب|ان يكتب|يكتب}` → `{أن يكتب|ان يكتب}`
  (de même aux 7 autres) ; consigne « Mettez au subjonctif après أن » → « Donnez le subjonctif, précédé
  de أن », ar *انصب بأن* → *اكتب المضارع المنصوب مسبوقًا بأن* — la forme sans *أن*, ajoutée par la passe 1,
  était la question recopiée aux items 1, 5 et 6 : l'item se validait sans rien faire. L'ambiguïté était
  dans la consigne, c'est elle qui est corrigée.
- `25-al-majzum/01-0109-sighat-al-majzum.csv` (0109-1#1–7) — `{لم يكتب|يكتب}` → `لم يكتب` (de même aux
  6 autres) ; consigne → « Donnez l'apocopé, précédé de لم », ar *اكتب المضارع المجزوم مسبوقًا بلم* — même
  raison (items 1 et 4).
- `24-al-mansub/03-0107-li-kay-hatta.csv` (0107-1#1, #2) — + *حتى أدرس العربية*, *حتى أدرس اللغة العربية* ;
  + *جئت / أتيت حتى أدرس* (et avec *أنا*) — tournure juste, enseignée par la fiche même (§ 3 : « afin
  que »), refusée alors que *كي* et *لكي* étaient acceptés — https://en.wiktionary.org/wiki/حتى (« in order
  to, so that », synonymes *كي*, *لـ*, *لكي*).
- `26-al-amr/04-0116-at-talab-al-muhadhdhab.csv` (0116-1#2, #4) — + *من فضلك* / *لو سمحت* en tête au #2,
  + *لو سمحت* en tête au #4, avec et sans virgule — la passe 1 n'avait ajouté l'ordre inverse que pour
  *من فضلك* au #4.

## Points demandés, vérifiés et maintenus

- **Items ajoutés** : 0098-1#5–6, 0105-1#7–8, 0109-1#6–7 sont justes et naturels, numérotés à la suite, sans
  décalage ; à chacun, le changement se voit à l'écrit nu (*المعلمون* → *المعلمين*, *الطالبان* → *الطالبين*,
  *تذهبون* → *تذهبوا*, *تكتبان* → *تكتبا*, *تدرسون* → *تدرسوا*, *يكون* → *يكن*).
- **0097-1#3** « Le temps est devenu froid » : https://en.wiktionary.org/wiki/صار donne la même phrase,
  « صَارَ الطَّقْسُ بَارِدًا — The weather became cold ». Les 12 formes sont justes.
- ***صار* / *أصبح*** : https://en.wiktionary.org/wiki/صار et https://en.wiktionary.org/wiki/أصبح (copules
  « to become », synonymes) ; https://elon.io/grammar/arabic-modern-standard/complex/kana-sisters (« In
  modern formal prose, أصبح and صار commonly mean “became” »). Critère maintenu.
- ***ما زال* / *لا يزال*** : https://en.wiktionary.org/wiki/زال (« مَا زَالَ هُنَاكَ » et « لَا يَزالُ هُنَاكَ » :
  toutes deux « He's still here ») ; elon.io, même page (« neutral contemporary prose most often chooses
  ما زال / لا يزال »). Critère maintenu.
- ***لم … أبدًا*** (0089-1#3) : https://usul.ai/t/dictionary-of-linguistic-correctness/16 relu : « لم أفعل
  هذا قط » *faṣīḥa*, « لم أفعل هذا أبدًا » *ṣaḥīḥa*, « فضلا عن إجازة مجمع اللغة المصري لهذا الاستعمال ».
  Alternative et formulation (« admis […] mais moins soutenu ») maintenues.
- **§ 25.4** *لَا تَكْسَلْ تَنْجَحْ* : satisfait la condition classique (« إن لا تكسل تنجح ») ; *وَإِلَّا نَدِمْتَ* juste —
  https://sozai.app/transcript/explaining-ibn-malik-alfiya-232-jazm-mudari-after-fa/index.md. Seul
  al-Kisāʾī dispense de cette condition : « doit » convient.
- **Accord et mode** des formes avec pronom sujet (0088-2, 0089-1, 0090-1, 0102-2, 0104-1, 0106-1…) :
  tous justes (*هم لم يذهبوا*, *هن لا يخرجن*, *هي تريد أن تشرب*, *نحن لما نفهم*, *أنا أريد أن تذهب*).
- Indices : aucun ne donne la réponse. Vocalisation et renvois des ajouts de fiches : justes.

## Variantes (`variantes-19-26.txt`, 14 candidats)

- **Bruit** (6) : 0104-1/2 *سوف أكون* (×2 ; *سَوْفَ* 23.1, *يَكُونُ* 21.1), *ساكون* (saisie sans hamza) ;
  0108-1/1 *خروجنا* et /4 *سفره* (24.4 : *خُرُوجِهِ*, *السَّفَرَ*, formes fléchies) ; 0114-1/6 *استمعا* (26.1 § 4,
  *اِسْتَمِعْ*).
- **Fiche complétée** (8) :
  - 0107-1/2 *أتيت* (6 lignes) : fiche 24.3, « « Venir » se dit *جَاءَ* ou, plus soutenu, *أَتَى* :
    *أَتَيْتُ لِأَدْرُسَ* (§31.5) » (le mot n'était qu'au vocabulaire ; *كي*, *لكي* sont dans la fiche) ;
  - 0116-1/1 *يمكنك*, *تستطيع* : fiche 26.4, + *هَلْ يُمْكِنُكَ أَنْ…* avec un suffixe (§12.5), ou
    *هَلْ تَسْتَطِيعُ أَنْ…* (§24.2) ; la même fiche dit maintenant que *من فضلك* et *لو سمحت* se placent en fin
    ou en tête.
- **Alternative retirée** : aucune.

## Signalé au coordinateur (non tranché)

- **Intonation** : 0090-1#5 accepte *أنت لا تلعب؟*, ajouté par la passe 1 à côté de *لا تلعب؟* (d'avant la
  relecture). Même question que 0076-2#4 et 0083-2#3 (`contre-13-18.md`), où la forme n'a pas été ajoutée.
- ***ما* + accompli / *لم*** : non décidé. La consigne de 0089-1 impose seulement *لم* ou *لمّا*.
- **Place des adverbes** : *لم أسافر قط إلى مصر* (0089-1#3) et *لم يصل بعد القطار* (0089-1#1) relèvent de la
  même question que la place de *غدا* ; non ajoutés.
- **Nom verbal** : *لدراسة العربية* (0107-1#1) et *قبل الخروج* (0108-1#1) sont justes en arabe, mais
  n'expriment pas la personne que l'indice demande (« je », « nous ») ; non ajoutés.
- dorar.net, cité par la passe 2 pour *ضمير الشأن*, refuse le téléchargement : sa citation n'a pas été relue ;
  la notion est confirmée par les sources ci-dessus.
