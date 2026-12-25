# Relecture R1, passe 4 — contre-relecture du lot 01-06 (2026-12-25)

`diff-01-06.patch` : **46 hunks relus** (28 fiches, 15 séries). **42 corrections maintenues** telles
quelles, **4 changées** (3 fiches). Aucune série modifiée. Contrôle par script des 30 CSV
(`scratchpad/contrear-01-06/check.py`) : BOM, CRLF, 7 colonnes, accolades équilibrées, aucune voyelle
ni lettre latine dans une réponse, variante en ا de chaque branche avec أ إ آ, variante sans virgule :
rien à signaler. Les groupes ajoutés (0015-1#4, 0018-1#4–6, 0019-1#2, 0023-1#4, 0024-1#3)
correspondent à ce que rend `arabe.py`.

## Corrections changées

- `resources/cours/02-al-harakat/05-0010-ta-marbuta-alif-maqsura.md` — _ʿAlī_ → _ʿalī_ — la passe 1
  avait mis une majuscule, alors que le chantier écrit les noms propres en minuscules dans la
  translittération (_sāratu_ 4.3, _miṣru_ 6.3, _ʾaḥmadu_ 17.1). La _šadda_ de *عَلِيّ* est maintenue.
  — https://en.wiktionary.org/wiki/علي (`ar-noun|عَلِيّ|m`)
- `resources/cours/03-al-tarif/01-0011-al-tarif.md` § 2 — « le nom suivi d'un complément de nom ou
  d'un pronom suffixe, définis sans article » → « les noms propres, définis sans article, et le nom
  suivi d'un pronom suffixe ou d'un complément de nom : il perd le _tanwīn_, et il est défini si son
  complément l'est » — un nom suivi d'un complément indéfini reste indéfini (*بَيْتُ مُدِيرٍ*).
  — https://en.wikipedia.org/wiki/Iḍāfa (« The construction is indefinite if the second noun is
  indefinite »)
- `resources/cours/03-al-tarif/01-0011-al-tarif.md` § 4 — « Seule exception : après la préposition
  _لِـ_ » → « Exception courante : … » — l'alif de ال tombe aussi après le _lām_ d'insistance
  (_lām al-ibtidāʾ_, _lām muzaḥlaqa_). — https://dorar.net/arabia/2596
- `resources/cours/05-al-jumla-al-ismiyya/05-0024-al-mudhakkar-wal-muannath.md` § 1 — ajout de « ou,
  plus littéraire, par _ʾa-_ : *أَأَنْتِ طَالِبَةٌ؟* _ʾa-ʾanti ṭālibatun?_ » avant le renvoi (§14.1) —
  l'alternative *أأنت طالبة* de 0024-1#3 n'était pas mentionnée par la fiche, qui ne citait que
  *هَلْ*. Formulation reprise de la fiche 14.1, qui donne *أَ* « plus littéraire ».

## Corrections vérifiées et maintenues (sources)

- Tête de *ع* / *غ* ouverte isolée ou initiale, fermée au milieu et à la fin (1.5) : source écrite
  trouvée. https://human.libretexts.org/Bookshelves/Languages/Arabic/Arabic_Level_One/08%3A_Chapter_Eight-_Where_do_you_live/8.03%3A_Letter_Aein
  dit que la tête initiale a la forme d'un « c » minuscule et qu'au milieu et en fin de mot « the body
  of the letter becomes a closed loop ».
- *وَرْدَة* en quatre morceaux (1.5) : *و ر د* ne se lient pas à gauche, donc *ة* reste isolé. Exact.
- Ordre _hiǧāʾī_ (dictionnaires) et ordre _ʾabǧadī_ (numération) (1.4) :
  https://en.wikipedia.org/wiki/Arabic_alphabet (« Modern dictionaries … use the hijāʾī order » ; la
  numération repose sur l'ordre abjadī).
- *ج* lunaire (3.2) : https://en.wikipedia.org/wiki/Sun_and_moon_letters (anciennement /ɡʲ/ ou /ɟ/).
  « Au fond de la bouche » reste une approximation acceptable.
- Genre : *حَاجِب* masculin, https://en.wiktionary.org/wiki/حاجب (`m`) ; *المَغْرِب*, *الأُرْدُنّ* et
  *السُّودَان* masculins, Wiktionary (`m`) ; *سُوق* `f,m`, https://en.wiktionary.org/wiki/سوق.
- Comparaisons avec le _h_ français, _ḫāʾ_ (ch de *Bach*), _tanwīn_ après _ـاء_, pause _-an_ → _-ā_,
  support de la _hamza_ médiane, _hamzat al-waṣl_ de *اِسْم* / *اِبْن*, voyelles longues non écrites
  (*هٰذَا*), « vous » de politesse : sources de la passe 2 relues, affirmations exactes.
- Translittérations : chaque ligne corrigée a été relue contre son arabe vocalisé (4.1 _s-salāmu_,
  _s-salāmati_, _l-liqāʾi_ ; 4.2 _l-ḫayri_, _n-nūri_ ; 4.3 _sāratu_ (diptote) ; 4.4 _ʾanā ʾāsifun_ ;
  4.5 _li-llāhi_, _ḥālukunna_ ; 5.4 ; 5.5 ; 6.4). Toutes correspondent.
- 54 indices ajoutés dans le diff (ch. 2-5) : 53 sont d'anciennes parenthèses, 1 est nouveau
  (0018-1#6, « à un serveur »). Balisage valide. Aucun indice ne donne la réponse : ce
  sont des gloses françaises d'une question translittérée, ou des précisions sur le destinataire et le
  moment. Titre 0021-1 *ضمائر الجمع* : correct.

## Variantes (`variantes-01-06.txt`, 12 candidats)

- Bruit (11) : 0015-1/3 *أهلا* et 0015-1/4 *اهلا* (4.1), 0015-1/5 *إلى اللقاء* (4.1), 0018-1/3 et /6
  *لو سمحت* (tableau 4.4), 0018-1/4–5 *انا اسف(ة)* (4.4), 0019-1/2 *حالكن* (4.5), 0023-1/4 et
  0025-2/4 *كبيرة* (5.4 § 4, 6.1, 6.3), 0024-1/3 *هل انت* (5.5). Chacune est déjà enseignée sous sa
  forme vocalisée.
- Fiche complétée (1) : 0024-1/3 *أأنت طالبة* → mention de _ʾa-_ dans la fiche 5.5 (voir ci-dessus).
- Alternative retirée : aucune.

## Hors périmètre / doutes restants

- Fiche 11.2 (autre lot) : « il est défini par son complément » est trop absolu, puisqu'un complément
  indéfini laisse le premier terme indéfini.
- 2.3 : « les diptotes n'en prennent jamais » est gardé. C'est cohérent avec 33.2, à l'exception
  savante près du _tanwīn_ de compensation de *جَوَارٍ*.
- 0018-1#4–5 : *أنا آسف(ة)* est accepté pour « Désolé(e). », qui n'a pas de pronom en français.
  C'est un choix propre à cet item, pas une décision de chantier. Il est maintenu.
