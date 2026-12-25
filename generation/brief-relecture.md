# Relecture R1, passes 3, 1 et 2 — fr_gram_ar (2026-12-25)

Chantier : `/Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar` — grammaire de l'**arabe
standard moderne** (_fuṣḥā_) pour francophones (A1 → B2), fiches rédigées en français ; les dialectes ne
sont présentés qu'au ch. 40. **Les réponses se tapent en arabe sans voyelles** (écriture usuelle, clavier
arabe) ; les exemples des fiches sont **entièrement vocalisés**, désinences casuelles comprises, suivis
de leur translittération (DIN 31635 / Arabica) et de leur traduction (`PLAN.md` § 0 et § 3). Contenu
rédigé par IA ; seul le **vocabulaire** a été vérifié (octobre 2026) : la grammaire, les fiches et les
exercices n'ont jamais été relus linguistiquement. Tu es le premier relecteur. Tu es un relecteur
arabisant exigeant (grammaire normative, _iʿrāb_, morphologie des schèmes) et francophone, qui connaît
les pièges des manuels pour étrangers.

Ton danger principal n'est pas seulement de laisser passer une faute (voyelle, _šadda_, _hamza_,
désinence casuelle, accord, pluriel brisé, polarité des nombres) : c'est d'accepter une phrase
grammaticale mais **non naturelle** en arabe standard (calque du français, pronom sujet superflu partout,
article ou _iḍāfa_ mal employés, registre dialectal hors du ch. 40), ou une règle de manuel trop absolue
(« toujours », « jamais »).

Tu fais, sur les chapitres de ton lot, dans cet ordre strict :
1. **passe 3** — faire les exercices **sans la grille** (avant d'avoir vu une seule réponse) ;
2. **passe 1** — lecture intégrale des fiches et des séries, ligne par ligne, et comparaison avec ta passe 3 ;
3. **passe 2** — vérification sur sources de chaque doute et de chaque règle absolue.

Une contre-relecture de tes corrections (passe 4) suivra, par un autre agent : **trace tout**.

## À lire d'abord

- `/Users/guillaume/Developpement/SuperParrot/Documentation/procedure_generation_cours.md` : § D2
  (fiches, Markdown, en-tête, balisage `*…*` / `_…_`, IPA), § E1 (séries : format CSV, trous `{?n§…}`,
  indices `{type=clue§…}`, affixes `{type=affix§…}`, alternatives, propositions, balisage de langue) et
  § R1 (méthode de la relecture) ;
- `PLAN.md` du chantier : § 0 cadrage (réponses sans voyelles, pourquoi), § 1 codes de langue (`ar` pour
  les fiches, `ar-SA` pour les exercices), § 3 **conventions de balisage, de vocalisation et de
  translittération** (elles font foi), § 4 exercices (modes `trad`, `transfo`, `trou`), § 6 limites
  connues et points à faire relire ; `PLAN-leçons-ar-fr.md` (plan figé ; renvois `(§C.L)` = rang du
  chapitre . rang de la leçon) ;
- les fichiers `lessons/<chapitre>.csv` de tes chapitres (fiche, vocabulaire et séries de chaque leçon).

Les fiches sont dans `resources/cours/<chapitre>/*.md`, les séries dans `exercises/<chapitre>/*.csv`.
**Ces CSV et ces `.md` sont les sources** : `generation/sources/`, `generation/gen.py` et le README de
`generation/` sont des restes d'avant la migration en CSV, n'y touche pas et ne lance pas `gen.py`.

**Règle des champs (impérative)** : une réponse découpée en champs `{?n§…}` ne doit rien avoir hors
de ses champs, pas même une espace : `{?1§في}{?2§ال}`, jamais `{?1§في} {?2§ال}` ; un champ dont la
réponse a plusieurs éléments est entouré : `{?1§{{a|b} c}}`. Un affixe hors champ suivi d'un champ est
le préfixe de ce champ. La ponctuation finale (y compris *؟*) est un affixe (`{type=affix§.}`), hors du
texte à taper.

## Variantes de saisie de l'arabe (impératif)

Chaque réponse est écrite **sans voyelles** (ni harakat, ni _šadda_, ni _tanwīn_, ni alif suscrit, ni
tatweel ; l'alif du _tanwīn_ _-an_ s'écrit : *شكرا*) et **avec ses variantes de saisie** : la forme nue,
puis la même où *أ إ آ* deviennent *ا* (saisie courante) ; une virgule arabe interne (*،*) se décline
avec et sans virgule. Ex. `{?1§{أنا طالب|انا طالب}}`. Toute réponse ou alternative que tu ajoutes ou
corriges se décline ainsi : obtiens le groupe avec
`python3 -I /Users/guillaume/Developpement/SuperParrot/repositories/fr_gram_ar/generation/relecture-20261225/arabe.py "<réponse, vocalisée ou non>"`.
Une réponse qui combine plusieurs tournures : décline chacune et réunis les groupes, sans doublon.
Vérifie aussi que les grilles existantes sont **complètes et justes** sur ce point. Restent des fautes
(jamais des variantes) : *ى* / *ي* final confondus, *ة* / *ه*, hamza sur un alif de liaison
(*إمتحان*, *إسم*), hamza mal portée (*ؤ*, *ئ*, *ء*), lettre latine.

## Décisions déjà prises pour tout le chantier

- **Variété** : arabe standard moderne. Une forme dialectale n'est acceptée qu'au ch. 40, et seulement
  si la consigne l'admet.
- **Pronom sujet** omis ou exprimé (*أدرس* / *أنا أدرس*), accepté quand le français a un pronom sujet et
  que rien (consigne, indice, point de la série) ne l'exclut ; la forme sans pronom est la plus
  naturelle, elle doit toujours figurer.
- **Ordre des mots** : phrase verbale (VSO) et phrase nominale (SVO) toutes deux acceptées en traduction
  quand le français ne marque rien et que la consigne n'impose pas l'ordre (« en commençant par le
  verbe ») ; avec un verbe en tête, **accord au singulier** devant un sujet pluriel exprimé
  (*ذهب الطلاب*), au pluriel après lui (*الطلاب ذهبوا*).
- **Genre et nombre de l'interlocuteur** : « tu », « vous », « votre »… ne se traduisent pas sans
  précision ; la question précise le destinataire (homme / femme, singulier / duel / pluriel) par un
  **indice** `{type=clue§…}`, jamais entre parenthèses dans la question (une parenthèse existante devient
  un indice). Sans précision possible, toutes les formes justes sont acceptées.
- **Variantes justes, acceptées si elles sont enseignées** (fiche ou leçon antérieure, sinon ajoute une
  phrase ou un renvoi `(§C.L)` à la fiche) : synonymes courants, ordre des compléments, négations
  équivalentes dans le contexte (*لم يذهب* / *ما ذهب* : seulement si la fiche les donne pour
  équivalentes), pluriels multiples attestés, _iḍāfa_ ou adjectif quand les deux sont naturels.
- **Nombres** : écrits en lettres, chiffres **refusés** (sauf consigne « en chiffres ») ; accord, polarité
  (3–10), cas et nombre du nom compté sont exigés à l'écrit nu quand ils se voient (*ثلاثة كتب* /
  *ثلاث طالبات*).
- **Pas de voyelle exigée** : les exercices ne testent pas les voyelles brèves (cadrage) ; une série qui
  ne pourrait se corriger qu'à la voyelle est à réécrire (passer par une traduction où le squelette
  diffère) ou à signaler.
- **Fiches** : arabe prononçable en `*…*` (lu par la voix arabe), **toujours vocalisé** dans un exemple ;
  translittération en `_…_`, jamais prononcée, qui lit exactement la ligne arabe (mêmes voyelles, même
  désinence, article assimilé *aš-šams*, élidé après voyelle *fī l-bayti*, _tāʾ marbūṭa_ en *-a* /
  *-at-*). Une lettre seulement mentionnée (racine *ك ت ب*, forme positionnelle) est muette : `_…_` ou
  texte simple. Une forme nue citée comme « ce qu'on tape » peut rester en `_…_`.
- **IPA** (`*[ar] ب /baːʔ/*`) : seulement pour une lettre citée pour son nom ou son son, une paire
  minimale, un exemple de lettres solaires (PLAN § 3). Pas d'IPA ailleurs.
- **Médias** : `answer_media` / `question_media` existants (17 séries au clavier, 4 à question visuelle) :
  n'y touche pas.

## Étape 1 — faire les exercices sans la grille (passe 3)

**Avant d'ouvrir `exercises/`** de tes chapitres, ouvre leurs copies sans réponses :
`generation/relecture-20261225/aveugle/<chapitre>/*.csv` (chaque réponse remplacée par `???`). Tu peux
lire les fiches (`resources/cours/<chapitre>/`) comme le ferait l'apprenant. Pour **chaque item**, écris
**toutes** les réponses que tu tiens pour justes, en arabe (vocalisé si cela t'aide ; pas besoin des
variantes de saisie à cette étape), en respectant la consigne, les indices et les propositions. Pense
notamment à :
- pronom sujet omis ou exprimé ; ordre VSO / SVO et accord du verbe ; genre et nombre (duel compris) ;
- article, _iḍāfa_, accord de l'adjectif (genre, nombre, détermination ; pluriel non humain → féminin
  singulier) ;
- pluriels brisés et pluriels multiples ; féminins irréguliers ;
- nombres (polarité, cas et nombre du compté, ordinaux) ;
- conjugaison (accompli, inaccompli, modes _manṣūb_ / _maǧzūm_, impératif, verbes faibles, assimilés,
  sourds, hamzés), schèmes dérivés, _maṣdar_, participes ;
- négations (*لا*, *لم*, *لن*, *ما*, *ليس*) et particules (*إنّ* et ses sœurs, *كان* et ses sœurs) ;
- un mot ou une tournure que la fiche n'a pas enseigné mais que l'apprenant pourrait tenter.

Note « ambigu » quand l'item admet des réponses que rien ne départage (genre, nombre, temps, registre),
« impossible » quand il n'a pas de réponse juste, `à vérifier : …` pour une forme dont tu n'es pas sûr.

Écris au fur et à mesure `generation/relecture-20261225/solutions-<lot>.md`, une ligne par item :
`<série>#<item> : réponse 1 | réponse 2` (+ ` — à vérifier : …` / ` — ambigu : …` /
` — impossible : …`). Ce fichier doit être **complet** avant l'étape 2.

## Étape 2 — lecture intégrale et comparaison (passe 1)

Ouvre ensuite `exercises/<chapitre>/*.csv` et relis, pour CHACUN de tes chapitres, TOUTES les fiches et
TOUTES les séries, ligne par ligne. Vérifie :

1. **Exactitude de l'arabe** : chaque forme (conjugaison, schèmes, pluriels, accords, nombres,
   _iʿrāb_), **la vocalisation complète des exemples** (désinences casuelles et modales, _šadda_,
   _tanwīn_, _hamza_ et son support, alif de liaison, _sukūn_), l'orthographe (*ى* / *ي*, *ة*, alif
   final des verbes au pluriel *ذهبوا*), la ponctuation arabe (*،* *؛* *؟*), le **naturel** de chaque
   phrase en arabe standard. L'**arabe vocalisé**, la **translittération** et la **traduction** d'un même
   exemple doivent se correspondre exactement (une translittération qui ne lit pas la ligne arabe est
   une erreur).
2. **Règles** de la fiche : ni fausses ni trop absolues, exceptions importantes signalées, **et
   utilisables** : quand la fiche présente plusieurs moyens d'exprimer la même chose (négations, phrase
   verbale / nominale, _iḍāfa_ / adjectif, pluriel sain / brisé, *أنْ* / *أنّ*, conditionnels *إن* /
   *إذا* / *لو*), elle doit dire **quand employer lequel**. Une fiche qui énumère sans critère de choix
   est à compléter. Cohérence règle / exemples / exercices. Les comparaisons avec le français doivent
   être justes.
3. **Traductions françaises** justes et naturelles ; consignes arabes (`ar-SA`) naturelles et correctes.
4. **Exercices** : la réponse attendue est la seule juste OU toutes les réponses justes sont listées en
   alternatives, chacune déclinée en ses variantes de saisie ; chaque écart avec ta passe 3 est tranché :
   - réponse juste refusée par la grille → ajoutée en alternative (et dans les propositions s'il y en
     a), **et enseignée** : si ni la fiche ni une leçon antérieure n'enseigne la tournure, ajoute à la
     fiche une phrase ou un renvoi `(§C.L)` vers la leçon qui l'enseigne ;
   - item ambigu → indice `{type=clue§…}` qui ne donne pas la réponse, précision de la consigne, ou
     réécriture ;
   - grille fausse → corrigée ;
   - ta réponse fausse → rien à faire (note-le d'un mot) ;
   - forme incertaine → **ne l'ajoute pas** : note-la pour le coordinateur.
   Et aussi : si une ligne `proposal` existe, la réponse en fait partie, une proposition par ligne ; la
   réponse ne contient que ce qui va dans le trou ; le français d'une question arabe et l'arabe d'une
   question française sont balisés (`{lang=fr-FR§…}` / `{lang=ar-SA§…}`), guillemets dans la balise ;
   pas d'indice entre parenthèses ; niveau `niv-…` cohérent avec le plan.
5. **Forme des fiches** : en-tête `lang:` du chantier ; H1 = titre du plan (le H1 de la fiche fait foi
   s'ils divergent : note-le) ; `*…*` seulement sur de l'arabe prononçable (jamais de translittération
   ni de français) ; exemple cité = trois lignes `> *arabe vocalisé*` / `> _translittération_` /
   `> traduction` ; renvois `(§C.L)` valides ; IPA selon la règle ci-dessus.

Corrige **sur place** toute erreur avérée ; note chaque doute pour l'étape 3.

## Étape 3 — vérifier sur sources (passe 2)

Vérifie sur une source externe chaque doute de l'étape 2, toute règle absolue (« toujours »,
« jamais », « seul », « uniquement »…), toute forme incertaine (vocalisation, pluriel, conjugaison,
_maṣdar_, accord, registre), toute comparaison avec le français, et en priorité les points de `PLAN.md`
§ 6 qui tombent dans ton lot (vocalisation des exemples, pluriels brisés, formules du ch. 40). Sources :

- **Wiktionary** : en.wiktionary.org (entrées *Arabic* : vocalisation, pluriels, tableaux de
  conjugaison et de déclinaison), ar.wiktionary.org ; en texte brut par
  `curl -s "https://en.wiktionary.org/w/index.php?title=<mot>&action=raw"` (mot nu, encodé pour l'URL) ;
- dictionnaires arabes en ligne par `curl -sL` ou recherche web (Almaany, Living Arabic, lexiques
  classiques en ligne) : cite l'URL ;
- grammaires : Wikipédia (en / ar / fr) pour les articles de grammaire arabe, grammaires de référence
  numérisées (Wright, *A Grammar of the Arabic Language*, sur archive.org), sites d'enseignement
  sérieux trouvés par recherche web : cite l'URL ;
- pour le français, Larousse ou le TLFi.

Une règle que rien ne confirme est nuancée ou retirée ; une forme non confirmée est remplacée par une
forme sûre, ou laissée et notée si aucune forme n'est plus sûre. N'invente pas de problème.

## Règles

- Corrections ciblées, dans les fichiers de tes chapitres seulement (`resources/cours/<chapitre>/`,
  `exercises/<chapitre>/`). Garde l'UTF-8 **avec BOM** des CSV, leurs fins de ligne **CRLF**, le format
  `;` à 7 colonnes (un `;` dans un texte casse la ligne ; le point-virgule arabe *؛* aussi est à éviter
  dans une cellule s'il n'est pas déjà là), une proposition par ligne ; les fiches gardent leur encodage
  et leurs fins de ligne.
- Ne touche **pas** à `vocabulary/`, `lessons/`, `tags/`, `categories/`, `relations/`,
  `references.txt`, aux plans, à `generation/` (hors tes fichiers de trace), ni aux autres chapitres, ni à
  `generation/relecture-20261225/avant/` ni `aveugle/`. Ne renomme ni ne supprime de série ni d'item :
  corrige-les (un nouvel item peut s'ajouter en fin de série, numéro suivant).
- Ne lance ni `git` ni `parrotdict`. Commandes shell : chemins littéraux, pas de boucles ni de
  variables dans les chemins, pas de `sed -i`. Fichiers temporaires : dans
  `/private/tmp/claude-501/s/843985928181/scratchpad/r1ar-<lot>/`, jamais à la racine du scratchpad
  (partagé entre agents).
- Une décision qui vaudrait pour tout le chantier et qui n'est pas déjà prise plus haut (une variante
  à accepter partout, une convention de translittération, un registre…) : ne la tranche pas seul,
  note-la dans « Pour le coordinateur », avec les items concernés.
- Ce qui sort de ton périmètre (vocabulaire, autre chapitre, plan) : note-le, ne le corrige pas.
- Avant de rendre la main, vérifie par script que chaque CSV touché garde le BOM, ses fins de ligne
  CRLF, 7 colonnes sur chaque ligne et des accolades équilibrées, qu'aucune réponse ne porte de voyelle
  ni de lettre latine, et que chaque réponse avec *أ إ آ* a sa variante en *ا*.

## Trace (obligatoire)

`generation/relecture-20261225/lot-<lot>.md` :
1. **Exercices** : items faits, écarts, puis une ligne par écart retenu
   (`<série>#<item> : avant → après — raison`), et les écarts non retenus ;
2. **Fiches** : une ligne par correction de fond (`fichier : avant → après — raison`) ;
3. **Sources** : une ligne par doute vérifié (`point — URL — constat — décision`) ;
4. **Non corrigé / Pour le coordinateur** : ce qui reste ouvert, avec la raison ; les variantes
   `à vérifier` relevées, regroupées.

Rends un compte rendu bref (moins de 300 mots) : items faits, écarts, corrections (exercices / fiches),
doutes vérifiés, points pour le coordinateur.

## Remarques de `controler`

Au départ de la relecture (2026-12-25), `python3 -m parrotdict controler` rendait quatre remarques : deux
sur les étiquettes (*frequence*, *food and drink*), corrigées par le coordinateur, et deux sur le
vocabulaire (*أنت*, *أن*), qu'il traite : ne t'en occupe pas. Si une remarque apparaît après tes
corrections, le coordinateur te la renverra : elle se **ferme** (corrigée, ou validée dans le source par
un balisage explicite), elle ne se reporte pas.
