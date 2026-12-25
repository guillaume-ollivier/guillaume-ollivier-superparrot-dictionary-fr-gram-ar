# Relecture R1, passe 4 (contre-relecture) — lot 33-40 (2026-12-25)

`diff-33-40.patch` : **65 hunks relus** (31 fiches, 32 fichiers de séries). **57 hunks maintenus** tels quels,
**8 retouchés** (9 corrections : 5 grilles complétées ou corrigées, 4 phrases de fiche nuancées), aucune
correction annulée.

Vérifié en particulier :
- **accord du verbe** dans toutes les formes SVO ajoutées (0145, 0159, 0160, 0161, 0172, 0173, 0176) :
  accord complet après le sujet (*الطلاب حضروا*, *المسافرون وصلوا*, *المسافرات وصلن*, *الرسالة أرسلت*,
  *الوزارة أعلنت*), féminin singulier pour un pluriel de choses (*الطائرات وصلت*) : juste partout ;
- **virgule facultative** (ch. 37 seulement ; les autres « ، » ajoutés sont ceux du vocatif 0177) : toute
  forme à virgule a sa forme sans virgule, contrôlé par script ;
- **0164-1#1** et l'exemple de 0164 : *فـ* obligatoire devant *سـ* — juste ; complété (voir plus bas) ;
- **0148-1#5** (*المعلم{?1§} مجتهدون*, indice « les instituteurs ») : juste, *المعلمون* usuel ; l'attribut
  *مجتهدون* montre la terminaison, mais c'était déjà le cas avant la réécriture — laissé ;
- **0180-1#4** (*a7ibba2* → *أحباء*, au vocabulaire de la leçon, cité par la fiche) : juste, sans ambiguïté ;
- **ch. 40** : attribution du futur par région juste (*رح* Levant, *حـ* Égypte, *غادي* Maroc, *باش*
  Tunisie), nuancée pour *حـ* (voir plus bas) ; _ismaʿū_ (la ligne porte *اِسْمَعُوا* après la virgule) et
  _llāhu_ (la ligne porte *اللّٰهُ*) lisent bien la ligne arabe.

Contrôle final (`/private/tmp/claude-501/s/843985928181/scratchpad/contrear-33-40/verifier.py`, 38 fichiers
du lot) : BOM, CRLF, 7 colonnes, accolades équilibrées, aucune voyelle ni lettre latine dans une réponse,
variante en *ا* de chaque *أ إ آ*, variante sans virgule de chaque « ، », pas de doublon — 0 problème.
Copies d'avant cette passe : `…/contrear-33-40/orig/`.

## Corrections changées

- `exercises/38-al-mansubat/02-0169-at-tamyiz.csv` (0169-1#2) — `{امتلأت الكأس ماء|امتلات الكاس ماء|امتلأ الكأس ماء|امتلا الكاس ماء}` → `{امتلأت الكأس ماء|امتلات الكاس ماء}` — le masculin gardé contredit la fiche corrigée (« *كَأْس* est féminin ») et la norme : *كأس* est féminin, son masculin est une faute courante (dialectal en Hijaz) — https://en.wiktionary.org/wiki/كأس (`{{ar-noun|كَأْس|f}}`, masculin seulement en arabe hijazi) ; https://www.al-jazirah.com/2016/20160130/sd8.htm (« والكأس مؤنثة », d'après le _Ṣiḥāḥ_ et le _Qāmūs_).
- `exercises/38-al-mansubat/05-0172-al-istithna.csv` (0172-1#4) — 20 formes (*ليس* × *لي / عندي* × *إلا / سوى / غير* avec *واحد*, *ما* seulement avec *إلا*, sans *واحد* seulement avec *ليس … إلا*) → les 24 combinaisons *ليس / ما* × *لي / عندي* × *إلا / سوى / غير* × avec / sans *واحد* (48 entrées) — la passe 1 refusait *ما لي إلا أخ*, *ليس لي سوى أخ*, *ما لي غير أخ واحد*… alors qu'elle acceptait leurs voisines ; mêmes tournures (fiche 38.5 § 2-3).
- `exercises/36-al-majhul/03-0161-majhul-al-mazid.csv` (0161-1#1) — `…|سترسل الرسالة غدا|الرسالة سترسل غدا}` → + `سوف ترسل الرسالة غدا|الرسالة سوف ترسل غدا` — futur en *سـ* ajouté sans son équivalent *سوف*, que le lot ajoute partout ailleurs (0162-1#2, 0166-1#3, 0176-1#1, #4) ; *سوف* enseigné (§23.1).
- `exercises/37-ash-shart/02-0164-idha.csv` (0164-1#1) — `{إذا جئت غدا فسنذهب معا|…}` → + `إذا جئت غدا فسوف نذهب معا` (avec / sans virgule, sans hamza) — même raison ; *فـ* + *سوف* enseigné (fiche 37.4).
- `exercises/37-ash-shart/02-0164-idha.csv` (0164-1#2) — `{إذا كان الجو جميلا نخرج|…|إذا كان الطقس جميلا، نخرج|…}` → + `إذا كان الجو / الطقس جميلا (،) فنخرج` (8 entrées) — la fiche corrigée dit désormais *فـ* « facultatif devant un simple inaccompli (*نَخْرُجُ*) » : la forme avec *فـ* qu'elle enseigne doit être acceptée — https://mawdoo3.com/اقتران_جواب_الشرط_بالفاء (source du lot : *فـ* permis devant un inaccompli affirmatif).
- `resources/cours/34-al-ism-al-mawsul/01-0150-alladhi-allati.md` § 1 — « il ne s'emploie qu'après un antécédent **défini** » → « son antécédent, qui doit être **défini** » — trop absolu : *الذي* s'emploie aussi sans antécédent (« celui qui », « ce qui ») — https://ar.wikipedia.org/wiki/اسم_موصول (*جاء الذي أكرمته*, *فرحت بالذي سررت به*).
- `resources/cours/34-al-ism-al-mawsul/03-0152-al-aid.md` § 2 — « « dont » (suffixe sur le nom, en annexion) » → « (suffixe sur le nom, en annexion, quand « dont » complète un nom ; sinon préposition + suffixe) » — la correction réservait « dont » au complément de nom ; « le livre dont je parle » se rend par préposition + suffixe (*… أَتَحَدَّثُ عَنْهُ*) — grammaire française (« dont » complément de nom, de verbe ou d'adjectif).
- `resources/cours/40-al-arabiyya-wa-lahajatuha/01-0178-al-fusha-wal-ammiyya.md` § 3 — « une particule propre à chaque région — … *حَـ* (Égypte) » → « qui varie selon la région — … *حَـ* (Égypte, aussi au Levant) » — *حـ* n'est pas propre à l'Égypte : le levantin a *رح* et *حـ* — https://en.wikipedia.org/wiki/Levantine_Arabic_grammar (« raḥ, or the prefixed particle ḥa- » : *رح شوفك* / *حشوفك*) ; le reste confirmé : https://en.wikipedia.org/wiki/Tunisian_Arabic_morphology (*باش* / *ماش* + verbe).
- `resources/cours/40-al-arabiyya-wa-lahajatuha/03-0180-al-khatt.md` § 3 — « une voyelle initiale se lit _أ_ » → « … _أ_ (_إ_ pour un _i_) » — règle ajoutée trop absolue : un _i_ initial note *إ* (_inshallah_ = *إن شاء الله*).

## Variantes non enseignées (`variantes-33-40.txt`, 29 candidats)

- **Bruit** (28) : variantes de saisie (*رايت*, *اباه*, *ارسلت*) ; formes fléchies de mots enseignés
  (*أبوها*, *أباها*, *أحبها*, *حضروا*, *وصلن* : accord complet, fiche 39.1 § 2 ; *بحثت* / *وجدت* :
  accompli après *إن*, fiche 37.1) ; futur *سترسل*, *سوف يتم*, *سوف تغلق*, *فسوف أنتظرك* (*سـ* / *سوف*
  §23.1, fiche 37.4 ; *تَمَّ* fiche 36.4) ; *إذا* (§37.2) ; *عادت* (*عَادَ* au vocabulaire de la leçon
  38.1) ; *رجعوا* (*رجعت* est la réponse principale de 0168-1#2, *رَجَعَ* au vocabulaire) ; *غير*, *سوى*
  (fiche 38.5 § 3) ; *لكني*, *ولكني* (§22.4, fiche 39.3 § 2) ; *اللهجة* (*لَهْجَة* au vocabulaire de la
  leçon 40.1).
- **Fiche complétée** : aucune.
- **Alternative retirée** : 0169-1#2 *امتلأ الكأس ماء* (voir plus haut).

## Questions du coordinateur (non tranchées)

Aucune correction du lot ne les tranche. À noter : la fiche 39.5 § 3 dit de *أَيُّهَا السَّيِّدَاتُ وَالسَّادَةُ*
« que les puristes reprennent » tout en la gardant dans la grille (0177-1#4) : à ajuster selon la décision.
*ابنة* (0152), *رخيص* (0156), *سن* (0154, 0155) entrent dans les fiches et les grilles par ce lot, hors du
vocabulaire. La fiche 36.2 cite *تُوجَدُ مُشْكِلَةٌ* sans juger *يوجد مشكلة*.
