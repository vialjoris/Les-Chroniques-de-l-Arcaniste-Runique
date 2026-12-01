# Intégration de la fin du livre II — contrôle local

## Mandat et état de départ

Demande directe de l’auteur : **« ajoute les chapitres »**, après réception de
la conversation actualisée et précision DEC-246 sur les donjons académiques.
Le mandat porte sur l’intégration locale des derniers chapitres reçus et les
raccords ciblés, pas une rédaction nouvelle, un commit/push ou une publication.

État de départ : **13 chapitres, 207 sections, 199 fenêtres / 398 SVG** au II.
Le lot DEC-246 est déjà appliqué et ses **148 tests** ont réussi avant ce lot.
Les modifications locales existantes sont conservées, notamment les retouches
du I, ses dérivés, les tests et le document éditorial du I extérieur à ce lot.

Source : `conversation/30_11_2026_2.txt`, **26 230 lignes** ; empreinte contrôlée :
`991944e45e7da9024522a369a70f564fa6115770d1fb0e73e0d932267e0ea64f`.
Lecture intégrale effectuée lors de la réception, répartie sans omission sur
1–7046, 7047–13500, 13501–20000, 20001–26230 ; raccords croisés et décisions
explicites distinguées des propositions de ChatGPT.

## Sauvegarde

Instantané hors `.git` :
`/tmp/opencode/import-fin-livre2-cs7he3e_/avant.tar`.
Cette sauvegarde n’implique aucune restauration globale autorisée ; un éventuel
retour arrière doit rester limité aux seuls fichiers de cette intervention.

Empreintes avant import :

- I : `8febe76fe28a2adc8bfc63ec5b720e4f1db3733e1df69967829c5aa25d576e2f` ;
- II : `b66b35fc04b08be15305a8fe5705c5fce3c1a91010b0e08ea16411215c70647c` ;
- document éditorial extérieur `revision_editoriale_livre_1_2026_12_01.md` :
  `888c1d47bc7be04d6381d941d35811c4ff818f9b21bd5b2c6ddd5ec5ad830fde`.

## Critères de recette

- Un seul chapitre de chaque numéro 14–16, selon les dernières versions du
  manifeste, sans variantes, instructions ou notes de conversation.
- Chapitres 1–12 inchangés par rapport à l’instantané DEC-246 ; retouches du 13
  bornées aux corrections explicitement validées et journalisées.
- Dernières décisions sur Samia et le rétablissement de Zio respectées, sans
  inventer chiffres, équipements ni scènes futures.
- Notifications transformées en fenêtres locales accessibles, avec le seul
  texte établi ; anciennes fenêtres préservées, nouveaux identifiants uniques.
- Références personnages/runes/système/chronologie et plans synchronisées,
  faits racontés séparés des futurs et mécanismes non expliqués.
- Tests historiques conservés au moyen d’une projection inverse bornée ;
  nouvelles preuves de fidélité et de refus de mutations hors périmètre.
- Archives, manuscrit et dérivés du I, illustrations, fixtures et document
  éditorial extérieur non modifiés par les agents de ce lot ; tout changement
  extérieur pendant l’intervention doit être distingué et conservé.

## Sécurité et limites

Recherche préparatoire dans l’archive : aucun élément HTML `script`, `iframe`,
`object` ou `embed`, attribut événementiel HTML cité ou en-tête de clé privée
détecté par les motifs utilisés. Ce contrôle n’est pas une garantie exhaustive
d’absence de données personnelles ; aucune autorisation de publication déduite.
Pas de ressource distante, dépendance, secret ou accès de production nécessaire.
Le manuscrit II stabilisé après raccords pèse **1 042 926 octets** ; les huit
nouveaux SVG représentent **24 014 octets**. Il s’agit de tailles mesurées,
pas d’une garantie de rendu ou de temps de chargement sur GitHub.

## Résultats

Première livraison : **16 chapitres / 258 sections / 203 fenêtres / 406 SVG**.
Les quatre nouvelles fenêtres sont celles de la conclusion au 16. Comparaison
indépendante à l’instantané : les **398 anciens SVG du II sont inchangés**.

Raccord technique supplémentaire au récapitulatif du 16 : **« Son bras perdu. »
devient « Sa jambe perdue. »** pour Elric. Le chapitre 9 décrit explicitement sa
blessure à la jambe puis son amputation après le venin de wyvern ; il ne s’agit
ni d’une blessure nouvelle ni d’une réécriture de cette scène validée. Même
principe pour le séisme des monts de Valdren, conservé plutôt que la tempête de
sable erronée du récapitulatif. Aucune autre retouche narrative déduite.

Cette première étape précédait les raccords du 13 et la recette finale,
désormais achevés ci-dessous.
Une révision extérieure des tests du I est apparue pendant le travail
(`revision_livre_i_support.py`, `test_revision_livre_i.py`) ; ses changements
sont préservés, pas incorporés arbitrairement aux corrections du II. La recette
globale doit en tenir compte sans créer ou remplacer ses fixtures à sa place.
Comparaison indépendante : le manuscrit du I et son document éditorial ont
effectivement changé depuis l’instantané pendant cette révision extérieure ;
aucun agent de l’import II ne les a édités. L’archive, `lecture.html` et
`style.css` étaient encore identiques à l’instantané lors de ce contrôle.

## Revues indépendantes sur manuscrit stabilisé

**GO fidélité** : comparaison brute aux trois dernières versions, inversion des
seules transformations autorisées, vérification des quatre notifications et
des 398 anciens SVG ; 1–12 inchangés, trois seules entrées ajoutées au sommaire.
Le 13 conserve 18 sections après l’ajout sentimental et les deux corrections
retirant les cauchemars de Ténébria. Aucun HTML masquant un changement de prose
accepté par une simple normalisation du texte.

**GO QA narratif et documentaire** : source et quatre références de lore
concordantes, vies 10/11/12 et carillons 12+10 / 12+11 / 12+12 confirmés.
Pas de nouveau mécanisme de Vision ou de transmission de Mémoire parfaite
inventé, ni omniscience, guérison de Samia ou équipement chiffré par ellipse.
Les rêves symboliques sable/enlèvement du 12 restent distincts du séisme mortel
des monts de Valdren rappelé au 16.

SHA-256 du II constaté stable par les deux revues :
`b2bd15581116d37ae12d0d658f5422d7a17e8e0ca639c8d1e363953d3e10e01d`.
Générateur II contrôlé sans écriture par la revue : **203 fenêtres / 406 SVG
à jour**. Ces GO couvrent fidélité et continuité ; la recette des tests est
consignée séparément ci-dessous.

Comparaison supplémentaire à `avant.tar` : **757 fichiers préexistants protégés
inchangés**, parmi les archives de conversation, références visuelles, assets
et fixtures de tests. Les huit nouveaux SVG s’ajoutent sans remplacement.
Les trois contrôles sans écriture ont également réussi dans la session
coordinatrice : I **153/306**, II **203/406**, lecteur du I à jour à cet instant.

**Coquille mineure héritée de la source, non bloquante et non retouchée dans
ce lot :** au 15 X, Zio dit « tu m’avais oubliée » (archive 18559) ; accord
attendu « oublié ». Signalée pour une correction éditoriale distincte, sans
élargir silencieusement les substitutions d’import.

## Recette finale sur sources stables

Test-writer a livré la projection inverse bornée des raccords du 13 et du lot
14–16 : restitution exacte du SHA-256 préimport **b66b35fc…**, sans remplacer
les anciennes empreintes ou fixtures. Sélection sémantique des trois finales
avec empreintes de blocs ; comparaison brute intégrale hors seuls titres,
quatre notifications et substitutions autorisées. Le contrat documentaire du
13 exige les cauchemars d’Hasol seule. Mutations couvrant mauvaises variantes,
troncatures, duplications, notes, HTML masqué, données de fenêtres, runes,
classe de Ray, séquelles de Zio et souvenirs erronés refusées.

La fixture de révision extérieure du I est désormais présente : **aucun blocage
résiduel**. Ses sources et fixtures ont été préservées, pas réécrites par les
agents de l’import II.

Suite complète réexécutée par l’orchestrateur :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

**168 tests réussis en 31,459 secondes.** Empreintes des deux manuscrits, de
l’archive et des quatre références de lore identiques avant/après la recette.
Les trois contrôles sans écriture ont ensuite réussi de nouveau : **I 153
fenêtres / 306 SVG**, **II 203 fenêtres / 406 SVG**, lecteur du I à jour.
`git diff --check` réussi sur les fichiers du lot et les tests ; l’archive
utilisateur n’est ni normalisée ni retouchée pour nettoyer sa mise en forme.

**Revue indépendante des tests : GO**, sans point bloquant ni amélioration
nécessaire avant réception. Restitution inverse comparée octet pour octet au
manuscrit avant import, attendus d’archive indépendants du manuscrit courant,
huit fixtures historiques vérifiées intactes, mutations effectivement rejetées
et contrat documentaire Hasol seule confirmés. **72 tests ciblés réussis** dans
cette revue ; ils complètent, sans remplacer, les 168 tests de la coordination.
Le SHA-256 du II est resté identique à l’issue du contrôle.

**Livraison locale : complète, 16 chapitres / 258 sections / 203 fenêtres /
406 SVG.** Import et corrections bornées contrôlés indépendamment ; références
synchronisées, données manquantes laissées ouvertes. Aucune nouvelle validation
littéraire globale des versions finales du 15/16 déduite des tests. Aucun
chapitre du III écrit, commit/push ou publication exécuté. HEAD observé inchangé
à `3af99f1` pendant cette intervention ; les changements parallèles du I restent
présents, sans annulation ni attribution au lot II.
