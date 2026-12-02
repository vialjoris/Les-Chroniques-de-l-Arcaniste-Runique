# Tests de la refonte de lecture

## Révision éditoriale du livre II — 37 propositions validées

`fixtures/revision_livre2_20261201.json` conserve les **38 substitutions** des
37 propositions A01–A11, B01–B07, C01–C09 et D01–D10 validées par l'auteur.
Le périmètre est fermé : B06 comporte deux extraits ; B05 ne touche que le
7 XVI, pas sa reprise identique au 8 I.

- SHA-256 avant :
  `b2bd15581116d37ae12d0d658f5422d7a17e8e0ca639c8d1e363953d3e10e01d`.
- SHA-256 après :
  `565db7341027917b28012c1cccd25576042b5fcfc91339a9efe0ce5a01f39d7e`.
- SHA-256 du document approuvé avant mise à jour des statuts :
  `83362c6f4697ad26d9af2bee1181b12a95a740f0300a2fffc2cdeae5418f6191`.
- SHA-256 de la nouvelle fixture :
  `1c39eb1995e8568f5703156f57e8cc1b69a2d9f8c430b84b6a57004e920b7207`.

La provenance vient de
`/tmp/opencode/application-propositions-livre2-2026-12-01/avant.tar` ; ce tar
n'est pas nécessaire aux tests permanents. Les neuf fixtures antérieures,
y compris celle de la révision du I, restent inchangées.

`revision_livre_ii_support.py` réutilise le moteur strict d'éditions Unicode,
verrouille les empreintes complètes et vérifie les identifiants/provenances.
Son inverse intervient avant les seules comparaisons historiques d'import,
notamment dans `import_fin_livre_ii_support.py`. Les contrats de données métier
continuent de contrôler la source courante ; aucune lecture globale de fichier
ni `Document` n'est remplacé par une source historique.

`test_revision_livre_ii.py` contrôle l'aller-retour exact, les paires du journal
humain, B05/B06, chaque substitution altérée/supprimée/dupliquée/déplacée, les
changements hors journal et de fin de ligne, le schéma/ordre/chevauchement/bornes,
la corruption coordonnée source-journal et l'absence de fixture. Les 203 fenêtres,
`picture` et `details`, les titres, ancres, carillons et la clôture restent
indépendamment comparés. Les mutations doivent réellement changer la source.

Commande de recette complète :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

Le résultat de clôture est consigné dans
`docs/revision_editoriale_livre_2_2026_12_01.md` ; la preuve technique n'autorise
aucune nouvelle retouche de prose ou publication. L'auteur gère lui-même ses
commits ; les agents ne modifient pas l'index Git.

**Recette finale après application : 181 tests réussis en 32,016 s**, suite
complète exécutée par l'orchestrateur. Les 11 nouveaux tests du relevé s'ajoutent
aux 170 existants, sans désactivation. Trace :
`/tmp/opencode/application-propositions-livre2-2026-12-01/tests-cloture-finale.log`.
Inverse et rejeu également comparés directement à la sauvegarde ; neuf fixtures
antérieures vérifiées intactes. Les générateurs signalent I **153/306**, II
**203/406** et lecteur du I à jour. Aucun manuscrit ni index Git modifié pendant
cette clôture technique ; les modifications locales postérieures au commit
`9073645` restent à publier par l'auteur s'il le décide.

## Complément E07 validé — contrôle borné du 1er décembre 2026

`E07_COMPLEMENT` dans `revision_livre_i_support.py` décrit une seule édition,
à la position Unicode 92020 du chapitre 1 XII : ajout de « Mana, Puissance
arcanique, Résistance et Précision » dans l'énumération, sans autre retouche.
Le SHA complet avant est
`63266c370bc5b2ed16cf566510661aa232a02065fff8b4a02cffa513be76679d`
(vérifié dans `/tmp/opencode/validation-e07-2026-12-01/avant.tar`) ; après :
`14cc1840dbaac2910617237510e2add2d7439ddbb7911a5c70d3e63b8f5f2ea8`.
Le tar n'est pas nécessaire aux tests permanents.

L'inverse réutilise `apply_revision` et précède la projection historique des
97 groupes, dont la fixture et l'empreinte ci-dessous restent intactes. Aucune
nouvelle preuve globale ne les remplace. Les assertions métier et `Document`
continuent de lire la source courante. Deux tests supplémentaires contrôlent
la phrase exacte, unique et localisée, l'aller-retour des fichiers complets,
les fenêtres/titres/épilogue inchangés et le refus des altérations, suppressions,
duplications, déplacements et ajouts hors périmètre, dans les deux sens.
Les omissions de chacune des quatre caractéristiques et l'inversion de
Résistance/Précision sont également refusées. Le complément conserve
une seule édition, sans étage intermédiaire.
Cette preuve technique ne valide pas les retouches M/F encore à relire.
Recette précédente avant l'ajout de Résistance/Précision : **170 tests réussis**, avec
`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q` ; journal
local : `/tmp/opencode/tests-validation-e07.log`. Aucun fichier de production
ni fixture historique modifié par ce complément de tests.
Recette finale après ajout de Résistance/Précision et régénération du lecteur :
**170 tests réussis en 32,293 s**, réexécution par l'orchestrateur avec la même
commande ; trace `/tmp/opencode/validation-e07-resistance-precision/tests-finaux.log`.
La phrase finale et ses quatre ajouts sont couverts par les 14 tests dédiés.

## Révision autorisée du livre I — preuve fermée du 1er décembre 2026

`fixtures/revision_livre1_20261201.json` conserve **103 éditions machine**,
issues d'un diff par lignes des 97 groupes éditoriaux approuvés. Les lignes
gardent leur LF ; les offsets cumulés sont des positions de **caractères Unicode**,
pas des octets. Chaque entrée donne `before_start`, `after_start`, `before`, `after`.
Le schéma est fermé : aucune normalisation, recherche approximative ou exemption
de prose ne remplace la comparaison exacte des tranches et des fichiers complets.

- Avant : `17ad1c8042a744ca4d5221ea05d09ccd9cdd0332477fe2057e0c551e953abc3e`,
  membre I de `/tmp/opencode/revision-livre1-2026-12-01/avant.tar`.
- Après stabilisation et GO explicite :
  `63266c370bc5b2ed16cf566510661aa232a02065fff8b4a02cffa513be76679d`.
- SHA-256 du journal :
  `f215faa09d4966755a793a19487f4c0728c948652947803ee2ca5a5c46cb1d73`.

Le tar a servi uniquement à produire la fixture ; **aucun test permanent ne le lit**.
Les huit fixtures historiques présentes dans l'instantané des tests sont inchangées.
`revision_livre_i_support.py` exige le SHA complet d'entrée, valide ordre,
non-chevauchement et décalages, applique les remplacements en ordre décroissant,
puis exige le SHA complet de sortie. L'aller-retour reconstruit chaque octet UTF-8.
Une future révision nécessite un nouveau mandat et une nouvelle preuve, pas un
renouvellement automatique de ce journal ni des anciennes empreintes.

La projection est réservée aux comparaisons historiques : **révision → DEC-246 →
Rempart → bulles → identifiants/DEC-181 → DEC-179**. La comparaison de la source
mobile de XI du chapitre 13 et l'aller-retour DEC-246 utilisent l'état pré-révision.
Les lectures de fichiers, `Document`, les contrats métier courants et la génération
du lecteur continuent de recevoir la source actuelle, jamais la source historique.

`test_revision_livre_i.py` couvre corruption/troncature, ordre/chevauchement/bornes,
suppression/duplication/déplacement, mutations hors journal, préfixes/suffixes/LF,
ainsi que les mutations de fenêtres, titres, ancres, commentaires et épilogue.
Indépendamment du journal, les **153 fenêtres complètes** (avec 153 `picture` et
153 `details`), **195 titres**, ancres/sommaire, **5 commentaires** et l'épilogue
entier restent identiques à l'avant. Les douze tests dédiés réussissent.

Recette ciblée exécutée : **88 tests réussis**, sans écriture dans les sources :

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tests python3 -m unittest test_revision_livre_i test_import_livre_i test_runes_livre_i test_lecture test_fenetres_github test_donjons_academiques test_securite_documents -v
```

Ces preuves ne remplacent ni la relecture stylistique de l'auteur ni une validation
visuelle. Aucun commit/push et aucune modification du journal humain central.
Recette globale finale : **168 tests réussis** (`python3 -m unittest discover
-s tests -v`), après les adaptations II livrées par la session concurrente ;
aucune correction de ce lot II n'a été effectuée dans le lot révision I.

## Fin du livre II — contrat courant du 1er décembre 2026

**168 tests réussis** après intégration des dernières versions 14–16 et des
raccords ciblés du 13 : **16 chapitres / 258 sections / 203 fenêtres / 406 SVG**.
Les bilans datés ci-dessous restent historiques, y compris les anciens minima
universels d’effectif et l’attribution de cauchemars aux deux sœurs.

`test_import_fin_livre_ii.py` et `import_fin_livre_ii_support.py` sélectionnent les
finales par bornes sémantiques et empreintes des blocs ; l’archive mobile peut
être étendue sans figer son empreinte globale. La prose entière est comparée
strictement après les seules transformations autorisées : titres, quatre
notifications HTML, raccords du 13 et substitutions Zio/Elric/Armin journalisées.
La projection inverse retrouve exactement l’empreinte préimport **b66b35fc…**,
sans modifier les fixtures ou preuves historiques. Les 199 anciennes fenêtres
restent identiques ; les quatre nouvelles ne reprennent que le contenu reçu.

Mutations refusées : mauvaise variante, troncature ou duplication, notes de
conversation, HTML masquant une phrase hors fenêtres, rune ou notification
altérée, classe de Ray remplacée, incapacité irréversible de Zio réintroduite,
bras d’Elric ou tempête au rappel du 16. Le sable symbolique du 12 n’est pas
supprimé. Le contrat documentaire du 13 exige désormais les cauchemars
d’**Hasol seule**, sans Vision pour Ténébria.

DEC-246 reste couverte par `test_donjons_academiques.py` : quatre retouches
bornées aux passages autorisés, minimum de trois académique, maximum cinq
membres et cinquante points inchangé. Les projections historiques s’enchaînent
sans accepter d’autres changements de prose. La révision parallèle du I et ses
fixtures demeurent séparées de ce lot.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

Preuves et limites : [`../docs/controle_fin_livre_2_2026_12_01.md`](../docs/controle_fin_livre_2_2026_12_01.md).
Ces tests ne constituent pas une nouvelle validation littéraire ni une
autorisation de commit/push ou publication.

## Suite du 30 novembre — chapitre 13 et continuité documentaire

`test_import_chapitre13.py` compare le **corps brut entier** à la finale validée
5656–7010 de `docs/conversation/30_11_2026_2.txt` : seules les trois appellations
de Ray deviennent Mage/mage et les dix-neuf titres changent de présentation.
Le dernier LF est conservé ; aucun HTML, commentaire ou suffixe n'est normalisé.
Une mutation enveloppant une phrase dans `<span hidden>` est refusée, même si
l'extraction textuelle conserve les mêmes mots. Dix-huit sections, fin exacte,
absence de retour, de chapitre 14, de nouvelle fenêtre et secrets réservés sont
contrôlés. La comparaison textuelle complémentaire ne remplace pas ce contrat brut.

`import_chapitre13_support.py` inverse uniquement le sommaire/chapitre 13 et
les trois phrases de rire autorisées du 12. Tous les octets antérieurs retrouvent
le SHA-256 **ed58cc39…**, relevé dans le tar préimport
`/tmp/opencode/import-suite-30-11/avant.tar`, jamais depuis le résultat.
Le tar n'est pas requis à l'exécution permanente. Les empreintes et fixtures
historiques sont inchangées ; DEC-239 et la recette 8–12 s'appliquent à cette
projection. L'ajout narratif illicite de la mutation historique reste placé
avant la frontière du nouveau chapitre, pas dans son corps projeté séparément.
Les contrats courants exigent treize chapitres et 207 sections ; les interdictions
du 13 et effectifs des rubriques ci-dessous décrivent leurs lots historiques.

`test_continuite_chapitre13.py` contrôle indépendamment les premières sections
actives des quatre référentiels : accessoires ACC001 retiré/conservé et ACC002
porté, liens avec les états d'Hasol, absence de statistiques et d'emplacement
runique inventés ; Yoon connaît les cauchemars des deux sœurs sans explication
de Vision ni transfert déduit à Steve/Ray/Zio ; procès en attente au 13 et verdict
réservé au futur 14 ; préparatifs sans gains, raid nouveau ni groupe admissible
créé avec Ray et deux Astrales. Assertions sur lignes/sections bornées et marqueurs
sémantiques, pas empreinte intégrale des documents. Les mutations en mémoire
doivent échouer sans toucher au manuscrit, aux références ou aux dérivés.

Exécution ciblée après stabilisation des sources :

```sh
PYTHONPATH=tests python3 -m unittest test_import_chapitre13 test_continuite_chapitre13 test_import_20261130 test_import_livre_ii -v
```

La recette globale reste à exécuter par l'orchestrateur ; ces contrats ne
constituent ni une validation visuelle ni une autorisation de publication.

## Harmonisation Griffon d'Argent — DEC-239

`test_import_20261130.py` conserve les preuves historiques et ajoute quatre
contrats : nom canonique dans les deux manuscrits (apostrophes droite/courbe
admises), absence de la seule expression « Griffon ardent », provenance locale
de DEC-239 et priorité explicite dans `AGENTS.md`, conservation complète du II.
Les autres emplois d'« ardent », notamment les compétences, ne sont pas filtrés.

L'empreinte **45fc2524…** est celle du membre
`livre_2_le_vertige_des_vies_oubliees.md` dans l'instantané **avant correction**
`/tmp/opencode/griffon-argent-nvm5vh36/avant.tar`. L'inversion exige les trois
paragraphes exacts, uniques et situés au chapitre 12, puis retrouve ce SHA-256
sur tous les octets du fichier. Les mutations retour à l'ancien nom, déplacement,
duplication, modification d'un autre mot et ajout de prose sont refusées.
Ni ce tar ni son chemin ne sont requis pendant les tests permanents.

La sélection de la transmission du 12 conserve la correction XI antérieure ;
elle exige exactement trois « Griffon ardent » et remplace seulement les trois
paragraphes explicitement autorisés avant comparaison ordonnée. Aucune
normalisation générale de nom n'est ajoutée aux narrations. Le SHA-256 existant
de l'archive mobile reste inchangé et contrôlé ; aucune fixture historique
n'est remplacée. Les contrôles ne modifient ni manuscrit, ni archive, ni dérivé.
La réception finale de ce sous-lot reste à réexécuter par l'orchestrateur sur
sources stables ; le bilan de 130 tests ci-dessous décrit le lot précédent.
Exécution test-writer : **22 tests ciblés réussis**, puis **134 tests réussis**
avec `python3 -m unittest discover -s tests -v` ; journal local
`/tmp/opencode/tests-griffon-argent.log`. Les contrôles des générateurs restent
à confirmer par l'orchestrateur pour cette livraison.

## Import du 30 novembre — contrats 1–12

**Réception finale après stabilisation : 130 tests réussis**, dont sécurité des
documents complets/SVG, conservation historique, version composée du 12,
122 fiches et raretés DEC-238. Contrôles des générateurs : I **153/306**, II
**199/398**, lecteur du I à jour. L’orchestrateur a réexécuté la suite et les
contrôles sans écriture, avec empreintes des manuscrits et des deux référentiels
identiques avant/après. Les bilans intermédiaires ci-dessous restent historiques.
Voir `docs/controle_integration_30_11_2026.md` pour les limites de rendu.

Priorité de lecture : les bilans datés ci-dessous restent des preuves historiques,
pas les effectifs du lot actuel. Le point de départ est **112 tests**, I **153/306**,
II **36/72**. L'ajout 8–12 est autorisé ; le 13 ne l'est pas.

`test_import_livre_ii.py` exige désormais douze chapitres, leurs liens et ancres
uniques, et les sections romaines dans l'ordre exact : **9/12/18/12/13/13/16/
15/20/20/27/14**. La découverte des fenêtres et la bijection SVG bureau/mobile
restent dynamiques : aucun nouveau total de fenêtres n'est fixé dans le test.
IDs invisibles, alternatives, génération en mémoire et passivité restent contrôlés
sur toutes les fenêtres, y compris celles nouvellement intégrées.

`test_import_20261130.py` ajoute :

- SHA-256 de l'archive mobile reçue ; plages composées selon le manifeste validé,
  V2 du 11 et remplacement exact de XI du 12 par 42702–42750 ;
- ancres de prose d'au moins cent caractères, conservées dans leur ordre, sans
  les tableaux/chiffres ; l'annonce astrale de Samia 12370–12378 est retirée
  conformément à l'arbitrage local, et les trois mentions du Griffon au 12 sont
  harmonisées littéralement selon DEC-239 (contrat supplémentaire ci-dessus) ;
- corps **1–7 octet-identiques**, d'après l'instantané préimport
  `/tmp/opencode/integration-30-11-yjSbU2/worktree.tar`, jamais d'après le résultat ;
  seule l'insertion exacte de deux répliques de l'impôt, devant « Et te laisser
  seule… » au 7 XIII, est inversée. Ces répliques viennent du rêve validé du 8,
  3009–3011. Altération, déplacement et duplication sont refusés ;
- contrôle du suffixe après chaque formule de fin : seulement des espacements,
  le séparateur puis l'ancre du chapitre **suivant exact**. La mutation ajoutant
  une phrase après la fin du 7 est refusée avant le calcul de l'empreinte ;
- retours de vies 6/7/8/9 puis aucun carillon au 12, fin « Bonne nuit, petite
  sœur… », absence des notes/illustrations et du 13 ;
- secrets réservés, grossesse de Yoon cachée au 10 et révélée au 11, Samia
  commune, Déchirure 10 %, tentative de Rempart à **3 % conservés / 97 %
  sacrifiés**, échec faute de Mana sans sacrifice exécuté ;
- **122 fiches complètes** des 10–11, identifiées par métadonnées, comparées
  intégralement au ledger : ensemble, rareté, étoiles, amélioration, principale
  et secondaires ordonnées ; composition des 44 pièces d'Hasol et des 22 de
  Ténébria. Les 28 anciennes pièces des compagnons et leurs 28 remplaçantes
  restent distinctes. Chaque ID figure exactement une fois dans les inventaires
  10–11, sans imposer l'unicité globale de ses apparitions dans le roman. Une
  duplication identique, au sein d'une fenêtre ou entre deux fenêtres, est testée.
  Le test n'impose pas le nombre de fenêtres d'inventaire ;
- arbitrage local **DEC-238** : les anciennes Samia R001–008 gardent les données
  reçues ; **cinq épiques violettes**, et seulement R003/R006/R008 légendaires
  orange. Le contrat explicite de rareté contrôle ledger et HTML, indépendamment
  de leur concordance mutuelle, en rappelant la source 9025. Les nouvelles
  Samia R009–016 ne sont pas incluses dans cette exception.

La fixture nouvelle `import_20261130_preimport.json` contient exclusivement
empreintes et provenance ; aucun manuscrit concurrent. Le chapitre 1 n'a pas de
formule de fin : sa borne est le séparateur avant l'ancre du 2, dernier LF narratif
inclus. Les 2–7 sont bornés par leur formule de fin explicite incluse.
**Aucune fixture ni empreinte historique n'a été remplacée.**
`historical_book_ii` retire seulement les liens 4–12 réellement présents ; il
accepte les lots complets 1–7 et 1–12, refuse le 13, et conserve sa borne de
250472 caractères et son SHA-256 d'origine pour les 1–3.

Lot explicatif séparé du I : `before_rempart_explanation` inverse uniquement
les trois lignes ajoutées dans **C16-F04** (taux de sacrifice 100 % et avertissement
fatal), puis exige le SHA-256 préimport complet **a8b862d0…**. Les anciens journaux
de bulles/DEC-179 s'appliquent ensuite sans modification. Un test indépendant exige
les nouvelles lignes et refuse leurs mutations ; aucune exemption de fenêtre.

Premier bilan intermédiaire pendant l'intégration : **127 tests exécutés, 124 réussis,
3 échecs attendus tant que les nouvelles fenêtres ne sont pas intégrées** :
Déchirure, métadonnées de classe de Samia au 10, 122 fiches machine. Les contrôles
de prose, conservation, versions, secrets et lot Rempart I passent. Rapport local :
`/tmp/opencode/tests-import-30nov-3.log`. Ce bilan n'atteste pas l'achèvement des
générations encore déléguées. Relancer la suite et les trois `--check` du plan
après leur livraison.

Après correction des gaps reviewer **P2/P3** et ajout de DEC-238 : **130 tests
exécutés**, deux méthodes encore en échec avec **six assertions signalées** :
les cinq anciennes Samia devant être épiques sont encore rares dans le HTML,
et la comparaison générale au ledger signale la même divergence dès R001.
Le ledger porte déjà les nouvelles raretés lors de cette exécution ; les deux
tests de mutation P2/P3 réussissent. Rapport :
`/tmp/opencode/tests-import-30nov-review.log`. Ce résultat reste **intermédiaire**,
pas une réception finale des fenêtres et dérivés encore en cours de conversion.

Limites : les ancres ne prouvent pas l'identité de tous les fragments courts ou
chiffrés des nouveaux chapitres ; revue éditoriale et contrôle visuel mobile/bureau
restent nécessaires. Les inventaires comparent le manuscrit au ledger ; ils ne
prouvent pas, seuls, la conformité de chaque valeur à la transmission mobile.

## Bulles runes/classes — 27 novembre 2026

`test_bulles_fenetres.py` contrôle les deux manuscrits actuels sans écrire les
dérivés : segments hors fenêtres octet-identiques et ordonnés, compte/ordre des
fenêtres et associations `data-rune-id`, nombres/étoiles/améliorations, affixes
ordonnés et bonus chiffrés. Les deux étoiles décoratives entourant la rareté de
classe de la première Révélation ne sont pas un rang de rune ; leur seul libellé
exact est exclu du relevé numérique. Les anciens bonus de grade sans chiffre ne
sont pas des valeurs d'équipement et sont remplacés par la bulle de nom.

`fixtures/fenetres_avant_bulles_20261127.json` provient exclusivement des copies
avant intervention, dont les SHA-256 sont consignés. Les empreintes sont calculées
par famille de données sur des listes ordonnées, jamais sur des ensembles. La
suite permanente ne lit pas ces copies temporaires et ne renouvelle aucune preuve.

La nouvelle fixture `bulles_20261127_inverse.json` est un journal fermé de
présentation, pas un second inventaire : 253 éditions au I, 37 au II. Pour éviter
de recopier 179 fenêtres, les triplets `[début après, fin après, texte avant]`
en caractères Unicode sont du JSON compact UTF-8 compressé zlib/base64. Le helper
`before_bubble_presentation` exige le SHA-256 complet après, inverse les éditions
dans l'ordre décroissant et exige le SHA-256 avant. Valeur, rareté, préfixe ou
prose altérés sont refusés. Les anciennes fixtures DEC-179 et les empreintes
historiques sont inchangées et continuent de s'appliquer à cette restauration.
Les assertions textuelles historiques du I et les preuves d'import utilisent
cette seule restauration bornée, pas une normalisation générale des raretés.

Indépendamment du journal, le DOM actuel est contrôlé avec ses métadonnées : noms,
raretés, étoiles, paliers, principales et secondaires des inventaires sont
comparés au lore, notamment les 32 pièces de la vie 2. Les mutations de nom,
rareté machine, étoiles, amélioration, valeur et ordre d'affixes doivent échouer.
Les IDs sont découverts dans les métadonnées ; seuls les cas synthétiques ont des
IDs explicites. Les archives mobiles ont été déplacées vers
`docs/conversation/archive_2.txt` ; les recherches par ancres restent inchangées.

Les neuf variantes fermées (cinq runes, quatre classes) passent par le générateur
en mémoire, en mobile et bureau. Les contrastes CSS et SVG doivent atteindre
4,5:1 ; la bordure commune doit aussi contraster avec le blanc. Le violet astral
est celui de l'épique runique, pas la palette légendaire. Chaque nom possède un
complément de rareté en texte HTML réel dans la transcription, sans rôle ou
tabindex interactif. Les alternatives orientent vers le volet complet. Les SVG
conservent le texte compact dans `text/tspan`, toute la transcription dans `desc`,
et le vocabulaire fermé de primitives passives ; aucun assouplissement des tests
de sécurité. Iseria ne reçoit pas de classe astrale dans les fenêtres/alternatives.

Le lecteur conserve chaque fenêtre et ajoute un seul volet textuel explicite
pour celles ayant des raretés compactées ; les tables et icônes de ces volets
sont des duplications intentionnelles vérifiées séparément. Une fenêtre simple
sans ID reste acceptée ; une enveloppe GitHub sans ID reste refusée. Le contrat
CSS d'impression exige les raretés visibles et masque les volets redondants.
Ces tests structurels ne remplacent pas une vérification visuelle/lecteur d'écran,
ni un contrôle du filtre GitHub distant ou d'un PDF rendu.

## Corrections runiques DEC-178/179/180 — état actuel

Les deux manuscrits stabilisés sont contrôlés séparément : **153 fenêtres et
306 SVG au I**, **26 fenêtres et 52 SVG au II**. Les mentions 138/276 ou 110
ci-dessous décrivent des étapes historiques, pas les effectifs actuels.

`test_runes_livre_i.py` ajoute les contrats de rareté fixe et de fiches complètes.
Les deux nouveaux journaux copiés intégralement sont des preuves fermées de
conservation, **pas un second inventaire canonique** :

- `fixtures/corrections_runes_livre1_dec179.json` : 126 remplacements,
  de `9d27a766…` à `1e4221ee…` ;
- `fixtures/corrections_runes_livre1_dec179_complements.json` : 11 remplacements,
  de `1e4221ee…` à `a26785c2…`.

Le helper `before_approved_rune_corrections` inverse le deuxième journal puis le
premier, en ordre décroissant des positions **en caractères Unicode**, après
vérification de l'empreinte source et du texte exact de chaque tranche. Chaque
étape doit retrouver son empreinte antérieure ; un aller-retour testé doit aussi
reconstruire exactement la source actuelle. Les empreintes des journaux eux-mêmes
sont protégées. Aucun fichier temporaire n'est requis à l'exécution.

Cette inversion intervient **avant** DEC-168, les descriptions historiques et la
recherche du préfixe historique. Pour le contrat GitHub, elle intervient également
avant le retrait des enveloppes, afin de respecter les positions documentées.
Les 138 anciennes fenêtres, les anciens segments narratifs, cellules, textes,
sommaires et SHA-256 restent vérifiés sans nouvelle baseline ni exemption générale.
Les tests DEC-168 conservent leurs mutations propres sur l'état restauré.
Les identifiants historiques sont comparés sur cette restauration ; unicité,
types, sécurité, enveloppes et texte de **tous** les SVG restent vérifiés sur la
source actuelle, y compris les quinze nouvelles fenêtres.

Les attendus métier sont lus indépendamment dans `lore/runes.md` : toutes les
lignes des tableaux d'inventaire sont comparées par ID et palier, en conservant
l'ordre des affixes. Les cadeaux initiaux et la première Fatal à +0, documentés
en prose, ont des attendus explicites. Les fiches individuelles, les états réels
et projections, les paliers de secondaires, les affixes interdits, la composition
des équipements, le don à Yoon et le stockage de ses anciennes pierres sont
contrôlés séparément. Les seize finales restent HAS-R001/002 et HAS-R016 à 029,
rares bleues 6★ +15 ; aucune ancienne 2★/3★ n'est transformée en 6★.
Le suivi des porteurs renvoie aussi à `lore/personnages.md`, sans calculer de
caractéristiques naturelles ni figer un inventaire après une ellipse.

Les tables de statistiques naturelles et les badges de classe sont comparés
avant/après par identifiant, indépendamment des corrections d'inventaire. La
légendaire d'Iseria reste orange, 4★, +9, avec une projection +15 conditionnelle.
Les deux fenêtres de Rune temporelle sont des **exceptions narratives explicites
d'identification partielle** : ni étoiles inventées ni fiche ordinaire exigée.

Les mutations couvrent valeur, ordre, suppression, doublon, déplacement, insertion
de préfixe et narration hors journal. Des mutations d'étoiles, de rareté et
d'affixes échouent aussi au contrôle métier sans utiliser le journal d'inversion.
Le II est désormais contrôlé par contrats ciblés sur ses trois chapitres (9/12/18
sections), sa provenance bornée par ancres, ses progressions, ses 32 runes de vie 2
et ses 52 SVG. Les fixtures historiques ne sont pas renouvelées. Les anciens
libellés de coloration restent des traces de provenance, pas des règles actives.

Limites : les comparaisons automatisées ne constituent pas une revue littéraire,
une validation visuelle GitHub/mobile ni un audit RGAA complet. Une future
correction éditoriale autorisée nécessite une nouvelle preuve bornée ; ne pas
renouveler les anciennes empreintes pour contourner un échec.

Validation locale actuelle : **90 tests réussis**. Le contrôle métier du I parcourt **124 lignes
d'inventaire** et **78 états canoniques**, en plus des fiches individuelles.
`generer_fenetres.py --check` confirme **153 fenêtres / 306 SVG à jour** ; son
ciblage explicite confirme **26 fenêtres / 52 SVG à jour** pour le II, et
`generer_lecture.py --check` confirme le lecteur à jour. Ces contrôles n'écrivent
ni manuscrit, ni lore, ni dérivé ; aucun commit ou push n'est effectué.

## Source actuelle du livre I

Les tests et les deux générateurs ciblent désormais
`livre_1_l_ascension_d_une_legende_oubliee.md`, renommé depuis `roman.md`
sans modification de contenu. Chaque livre possède son propre manuscrit nommé
selon son titre validé ; les tests actuels protègent le livre I, pas un manuscrit
commun à la trilogie. Les chemins temporaires et les noms de fixtures ci-dessous
sont des références historiques inchangées, pas des sources concurrentes.

## Import final du livre I — 23 novembre 2026

`test_import_livre_i.py` vérifie les seize chapitres uniques, dans l'ordre, puis
un épilogue non numéroté. Les SHA-256 supplémentaires des corps 1–12 et du 13
I–X proviennent de la copie **avant intervention d'intégration**
`/tmp/opencode/roman-baseline-test-writer-13.md`. Ils ne remplacent aucune fixture
ancienne et ne dépendent pas de la présence de cette copie lors des exécutions.
Le sommaire est hors de ces corps ; seule la clôture du 13 et ses séparateurs
peuvent être déplacés après la nouvelle section XI.

Les anciennes empreintes restent appliquées. Le helper historique inverse
uniquement onze corrections textuelles exactes antérieures à cet import
(descriptions visuelles DEC-104/106 et salon DEC-107), et retire les seuls liens
de sommaire ajoutés correspondant à des titres réellement présents. Il ne
supprime pas arbitrairement du texte, ne normalise pas la narration et ne
renouvelle pas les fixtures. La protection supplémentaire avant import empêche
également de rétablir les anciennes descriptions. Un test de mutation vérifie
qu'un ancien lien de sommaire altéré reste détecté.

### Correction ciblée de l'Œil — DEC-168

Les empreintes originales restent inchangées, y compris celle du chapitre 10.
`before_approved_oeil_corrections` inverse uniquement les deux paragraphes HTML
contigus de la fenêtre `095` et la réplique d'Orven autorisés par DEC-168
(`docs/new.txt:97371,97427`). Chaque remplacement exige le texte exact et une
occurrence unique dans le chapitre 10 ; aucun autre chapitre n'est normalisé.
Cette inversion est appliquée au préfixe historique et au calcul des empreintes
avant import. Le texte des fenêtres est comparé à la fixture après cette seule
inversion autorisée, sans exemption de fenêtre ni renouvellement de manifeste.

Un contrôle distinct exige les nouveaux textes exacts, une seule fois, dans la
fenêtre `095` du chapitre 10 et dans la narration pour la réplique : revenir à
l'ancienne version ne suffit donc pas à faire réussir la suite. Les mutations
couvrent nature aléatoire, mauvais palier, réplique altérée, suppression du
paragraphe voisin, doublon et ajout narratif ; les changements hors chapitre 10
ne sont pas inversés. Les fichiers JSON historiques ne sont pas modifiés.

La source mobile est recherchée par titres et fins de chapitres, jamais par
numéro de ligne ou nombre total de lignes. Pour les 14–16, la dernière version
complète est retenue ; la section XI du 13 est contrôlée séparément. Les
paragraphes de soixante caractères au moins, sans chiffres ni tableaux, sont
comparés dans l'ordre après normalisation des espaces, apostrophes, Markdown et
entités HTML. Le texte des transcriptions HTML compte, pas seulement la narration
hors fenêtres. Les exceptions explicites sont le surnom « ma princesse », le
raccord de trente secondes d'Infiltration, la précision sur les cheveux d'Hasol
et « une partie » de la famille de Samia, ainsi que la réplique de Ray qui rappelle
le niveau quarante sans inventer vingt-quatre niveaux d'attente ; leur résultat est
aussi vérifié.
Suppression, altération et inversion de paragraphes sont testées par mutations.
Ces ancres protègent largement la prose, sans prétendre comparer chaque fragment
court ou chiffré de l'archive : une revue éditoriale reste nécessaire.

Les contrats ciblés couvrent les compteurs distincts de 5 000/10 000 démons et
100 boss, la progression 13→14→15→16, les ensembles d'équipement, Siphon qualitatif
sans formule numérique, les douze DONG et l'unique DING. Le contrôle du surnom
n'interdit pas la relation familiale légitime « ma belle-sœur ».

`test_securite_documents.py` contrôle **tout** le manuscrit et le lecteur, y
compris hors fenêtres : ni script, base, formulaire, redirection meta refresh,
gestionnaire d'événement ni ressource externe. Des injections artificielles
vérifient ces refus. Les SVG dérivés ont désormais un vocabulaire fermé de
primitives passives ; liens, filtres, images et animations sont refusés, avec
mutations sur un asset temporaire. Ces contrôles ne sont pas un assainisseur
universel de contenu HTML ni une preuve du filtre distant de GitHub.

Validation finale locale : **54 tests réussis**, plus `generer_fenetres.py --check`
(138 fenêtres, 276 SVG) et `generer_lecture.py --check`. Aucun test n'écrit dans
le manuscrit ou les dérivés réels ; aucune publication n'est effectuée.

## Exécution et protections historiques

Depuis la racine, avec l’interpréteur disposant des dépendances du générateur :

```sh
python3 -m pip install -r requirements-lecture.txt
python3 -m unittest discover -s tests -v
```

Les tests eux-mêmes utilisent uniquement la bibliothèque standard. Aucun navigateur,
réseau, téléchargement ou changement du manuscrit n’est lancé. Les appels CLI écrivent
dans des répertoires temporaires, avec des chemins comprenant espaces et esperluettes.

`fixtures/roman_avant.json` vient exclusivement de la baseline éditoriale approuvée
`/tmp/opencode/arcaniste-fenetres-20261122/etape-2/roman.avant-refonte.md` :
SHA-256 `bd983162161efdb1acd6d2469339b2104cb6d93fc735fd5793722ca0d747cb3b`.
Elle protège douze chapitres et 110 fenêtres dans leur ordre, dont les textes
identiques répétés ne sont pas dédupliqués. Les 111 SHA-256 des segments narratifs sont
stockés comme 111 blocs binaires de 32 octets concaténés puis encodés en base64 ;
chaque segment est comparé séparément, à sa position. La comparaison relit les octets
UTF-8 sans normaliser les fins de ligne. Les nombres de fenêtres, segments, chapitres,
tables et la répartition par chapitre proviennent du manifeste, pas des tests.
Le manifeste est calculé après l’import éditorial validé, avant la refonte des
21 nouvelles fenêtres, jamais depuis le résultat de cette refonte.
Les identifiants numériques historiques 001–089 restent associés à leurs fenêtres ;
les nouvelles fenêtres reçoivent 090–110. Leur ensemble est vérifié sans imposer
une renumérotation séquentielle dans l’ordre du manuscrit.

Les chapitres ajoutés après cette baseline ne nécessitent aucun renouvellement de
fixture. `historical_prefix` retrouve la borne exacte du préfixe grâce au SHA-256
existant du dernier segment narratif : aucun `rstrip`, aucune découpe approximative
au prochain titre. Tous les octets historiques, y compris les fins de ligne et la
fin du chapitre 12 après sa dernière fenêtre, restent contrôlés. Après cette borne,
seul le début d'un nouveau chapitre (numéro supérieur au dernier historique),
précédé éventuellement d'espaces, d'un séparateur `---` et de l'ancre dédiée
`<span id="chapitre-N"></span>`, est admis. Le numéro de l'ancre doit correspondre
exactement à celui du titre ; aucun texte arbitraire avant ou entre les deux n'est
toléré. Cette prise en charge ne change ni la borne ni les empreintes historiques.
Le nombre de
chapitres ou de fenêtres ajoutés n'est pas figé. Les contrôles historiques portent
sur le préfixe ; structure, identifiants uniques, types, enveloppes, sécurité et
correspondance du texte SVG/HTML portent sur **toutes** les fenêtres découvertes.

Dans les fenêtres, seuls les espaces et les entités HTML sont normalisés ; ✦◆✓ sont
ignorés uniquement dans les headers. Le SVG décoratif n’entre pas dans le texte.
Les étoiles ★, signes +, pourcentages, séparateurs de milliers et associations des
bonus à leurs valeurs restent protégés. Les cinq tables sont contrôlées par lignes
et cellules, pas seulement par texte aplati. Aucun nouveau décor n’est autorisé
implicitement.

Historique conservé intégralement dans `fixtures/roman_avant_passe1.json` : baseline
initiale à neuf chapitres, 89 fenêtres et 90 segments. Sa preuve de réussite précède
l’import éditorial ; cette archive n’est pas appliquée au manuscrit à douze chapitres.

Exception de présentation explicitement arbitrée pour l’étape 1 : la fenêtre 17
peut ajouter un unique `passive-badge` autour du mot existant « Passive », dans
« Type : Passive — Légendaire ». Son empreinte textuelle reste strictement vérifiée.
Cette exception ne permet ni suppression des badges existants, ni modification
des classes de bonus, ni ajout d’une catégorie ou valeur ; toutes les autres
classes protégées restent comparées au manifeste original.
Ce badge est déjà présent dans la baseline de l’étape 2 : aucune exception n’est
nécessaire dans la fixture courante. Tout nouvel ajout de classe protégée doit faire
l’objet d’un arbitrage explicite ; aucune valeur de bonus n’est exemptée.

**Ne jamais renouveler le manifeste pour faire passer une refonte visuelle.**
Un renouvellement nécessite une nouvelle décision éditoriale explicite puis une
revue de la nouvelle source de référence. `lecture_support.manifest(source)` permet
de recalculer les données depuis cette source approuvée, jamais depuis un résultat
dont on cherche à masquer une régression. Aucun test ne renouvelle la fixture.

Pour préparer un manifeste depuis une **nouvelle baseline explicitement approuvée** :

```sh
python3 tests/lecture_support.py --baseline "/chemin/vers/baseline approuvée.md"
```

Cette commande affiche seulement le JSON : elle ne remplace aucune fixture.
Conserver d’abord la preuve de conservation de l’étape précédente, puis examiner
séparément le diff éditorial autorisé. Après cette revue seulement, remplacer le
manifeste par patch en conservant la fixture de la première étape comme historique.
Les comptages sont recalculés par le même helper. Les exceptions de présentation
arbitrées sont des métadonnées explicites de fixture, jamais déduites automatiquement
ni appliquées aux classes de valeurs des bonus. Les nombres actuels décrivent la
baseline de refonte à 110 fenêtres et douze chapitres, pas une validation littéraire
globale des textes en lecture. Un ajout autorisé en fin de manuscrit conserve cette
baseline ; il n'est pas une validation littéraire. Une révision du contenu historique
requiert en revanche l'arbitrage éditorial décrit ci-dessus.

Les tests CSS vérifient les déclarations contractuelles, non le rendu calculé :
contrastes réels, débordements, impression et comportement des lecteurs d’écran
nécessitent également une revue visuelle/accessibilité. Le contrôle des fenêtres
est éditorial/structurel et ne valide aucune nouvelle règle de lore.

## Présentation colorée dans l’aperçu Markdown GitHub

Les fixtures ci-dessus restent inchangées. La phase GitHub part de la source
`/tmp/opencode/arcaniste-github-20261122/roman.md`, SHA-256
`aef0ae36950a34bb3bf7cfb1dce08f31c3a282528226fe5ad045e3da8d3d8f23`.
La fonction publique `extraire_source_fenetres(source: str) -> str` doit retrouver
exactement cette empreinte pour le préfixe historique extrait du manuscrit enveloppé, sans dépendre de la
présence future du fichier temporaire. Elle est idempotente et laisse intacte une
source historique non enveloppée.

`test_fenetres_github.py` contrôle chaque fenêtre : un `picture` avec source mobile
à 600 px et image de secours, chemins stricts `assets/fenetres/ID[-mobile].svg`,
alternative non vide, puis un `details` fermé contenant le corps HTML original.
Seul le texte du `summary.lit-window__transcript-toggle` est exclu du calcul
canonique : ni un autre `summary`, ni une autre balise portant cette classe ne
bénéficie de l’exception. Les contrôles historiques des 111 segments, 110 textes,
identifiants, tables et associations bonus/valeurs continuent de s’appliquer.
Aucune illustration narrative n’est autorisée par cet assouplissement.

Les deux SVG par fenêtre sont découverts depuis les identifiants du manuscrit,
sans liste manuelle. Leurs dimensions, XML, palette et absence de code actif,
d’image embarquée ou de ressource distante sont vérifiés. Le texte porté par les
éléments SVG `text`/`tspan` doit correspondre au texte complet du corps HTML, dans
le même ordre, après suppression des espaces de mise en page. Une empreinte dans
les métadonnées n’est pas une preuve d’affichage. Les chiffres et séparateurs
restent contrôlés indépendamment par le manifeste historique du HTML.

Le lecteur local doit retirer ces enveloppes et conserver les SVG décoratifs
originaux et les tables ; ses tests CLI historiques sans enveloppe restent actifs.
La CLI confirmée du nouveau générateur est également testée : génération sans
argument, `--check` (0 à jour, 1 périmé, 2 erreur), `--help` et arguments invalides.
Chaque cas copie le script dans un projet temporaire sous `/tmp/opencode`, avec
une fenêtre de test et un dossier d’assets isolé : aucun test CLI n’écrit dans le
manuscrit ou les assets réels. Les contrôles couvrent déterminisme depuis une
source vierge, idempotence sans réécriture, source restaurée octet-identique,
SVG manquant/périmé, enveloppe absente, entrées invalides et refus de suppression
automatique d’un SVG obsolète. Les instantanés incluent les octets et dates de
modification afin de prouver que `--check` n’écrit pas, même en échec.
Les collisions de noms dérivés (`A` et `A-mobile`) doivent être refusées avant
toute écriture. Une interruption `OSError` simulée lors du remplacement atomique
du manuscrit vérifie que l’ancienne source reste intacte et que le fichier voisin
temporaire est nettoyé. L’extraction accepte aussi une source mixte, avec fenêtre
enveloppée et ancienne fenêtre sans identifiant, sans relâcher le contrôle strict
des identifiants lors du build SVG. Les versions approuvées de Markdown et Pillow
sont protégées par un test de contrat des dépendances.

Les cas anti-régression simulent plusieurs chapitres ajoutés, puis des altérations
du début, d'une fenêtre, du dernier segment et des derniers octets historiques.
Un autre cas génère les SVG d'une nouvelle fenêtre dans le projet temporaire :
l'ajout seul passe, les identifiants/types absents, le mauvais chemin d'image et un
texte SVG altéré dans chacune des deux variantes échouent.

Après la fin d'un ajout éditorial autorisé, faire générer les dérivés par l'agent
responsable, puis vérifier avec l'interpréteur disposant des dépendances :

```sh
python3 scripts/generer_fenetres.py
python3 scripts/generer_lecture.py
python3 scripts/generer_fenetres.py --check
python3 -m unittest discover -s tests -v
```

Les deux premières commandes écrivent les dérivés (et l'enveloppe des nouvelles
fenêtres), contrairement à la suite de tests. Ne pas conclure sur des écritures
éditoriales en cours ni renouveler les empreintes pour corriger un SVG manquant.

Ces tests ne contactent pas l’API GitHub et ne prétendent pas simuler son filtre.
GitHub filtre le CSS inline : ajouter du HTML avec `style` n’est donc pas une
solution de présentation pour son aperçu Markdown. La conservation distante de
`picture/source/img/details/summary` doit être prouvée séparément par l’intégration.
Le rendu réel desktop/mobile, les ombres, la lisibilité, les polices, les coupures
et l’absence de troncature nécessitent aussi une revue navigateur distincte :
présence du texte dans un SVG ne garantit pas à elle seule sa visibilité à l’écran.

## Import du livre II

`test_import_livre_ii.py` contrôle les deux chapitres intégrés dans leur source
unique : neuf sections au chapitre 1, douze au chapitre 2, aucun chapitre 3.
L'empreinte du chapitre 1 protège son état local antérieur à cet import, y compris
les retouches de Croissance encore à relire ; elle ne vaut pas validation de ces
retouches. Les contrôles historiques de ce chapitre restent limités à son texte.
Le sommaire demandé ensuite par l'auteur reprend le modèle du I pour les deux
seuls chapitres existants. Son retrait exact et celui des deux ancres immédiatement
devant leurs titres permettent de conserver l'empreinte historique sans la
renouveler. Les titres déduits du manuscrit doivent correspondre aux liens et aux
ancres uniques ; les mutations de lien, libellé, ancre, doublon, chapitre futur et
ajout entre ancre et titre sont refusées. Une mutation narrative reste intacte
après ce retrait et échoue au contrôle d'empreinte : aucune normalisation générale.

Pour le chapitre 2, la comparaison à `docs/new.txt:103069–108183` protège tout le
texte utile, dans son ordre, après retrait du balisage de présentation. Les
adaptations autorisées sont précisément bornées : noms explicites « Ranger
astral » de Samia (appellations génériques et Zéphyr inchangés), puis retouches
de relecture DEC-172 à DEC-176. Celles-ci couvrent la seule identification de la
rune d'exercice et sa fiche complète F01 (Résistance +4 %, première secondaire
Vitesse +1 en gras), les deux paragraphes de description de Lame dans F02,
les raccords des sept runes avec Orven/Ray, la seconde Énergie en réserve équipée
immédiatement au huitième cercle, le rangement des deux cadeaux et des six
autres runes, et les comptes 7→8 cercles / huit emplacements de F03. Les
remplacements exacts sont vérifiés avant comparaison, sans exemption générale
des fenêtres, descriptions ou de la section IV et sans renouveler la source.
Les tests couvrent aussi Vague runique, Bénédiction, les groupes à cinquante
points et la retraite d'Elric. Les neuf affichages du chapitre 2 gardent leurs
identifiants stables `L2-C2-F01` à `L2-C2-F09`.

DEC-179 ajoute cinq présentations `L2-C2-R01` à `R05`, soit **quinze fenêtres et
trente SVG** pour le II. `fixtures/corrections_runes_livre2_dec179.json` décrit
les six blocs du journal d'intégration : position en lignes, longueur en caractères
Unicode, SHA-256 des octets UTF-8 du bloc après et remplacement antérieur exact.
Les blocs sont vérifiés puis inversés de la fin vers le début, jamais retirés par
une exemption générale des nouvelles fenêtres. Leur contenu, valeur, insertion,
déplacement et duplication sont éprouvés par mutations. Une mutation hors journal
reste intacte après inversion et échoue à la comparaison de la source antérieure.
Les tests ne dépendent pas de la présence future du journal temporaire.

Cette inversion précède celles de DEC-172/174/175/176/178 pour la comparaison
intégrale à la transmission. Le SHA-256 historique hors F01 de DEC-178 reste
`8c25952b4307d21e5f12a9af961cba21ee10727b96e85567d30a037b2e4a57de` :
aucune baseline historique n'est renouvelée. Les dix anciennes fenêtres restent
comparées octet pour octet avant/après DEC-179 et le chapitre 1 est inchangé.

Des attendus indépendants du journal contrôlent rareté/couleur, étoiles,
amélioration, principale, secondaires et valeurs des seize IDs d'équipement de la
vie 2, ainsi que leur correspondance au ledger `lore/runes.md`. Les expériences
blanche +0 sans secondaire et verte +0/+6 avec une/deux secondaires sont vérifiées
séparément, avec Vitesse +1 en gras dans R03 en HTML et dans les deux SVG.
Le double affichage « grade actuel/natif » de F01 demeure légitime : aucun faux
positif de duplication de grade, et aucune promotion au vert à +3.
Les tests protègent les sept pièces portées plus une réserve avant le gain,
la remise des huit Vol de vie après ouverture du coffret mais avant équipement,
l'absence de révélation de leur origine à Hasol, et les états des porteurs dans
`lore/personnages.md` (DEC-180). Les PA +100 sont des choix propres à ces pièces,
pas un barème intermédiaire universel. Savoir runique n'est pas exposé dans le II.
Les quinze enveloppes ont des identifiants uniques, alternatives non vides,
transcriptions fermées et en-têtes de tableau à portée colonne. Ces contrôles
structurels ne remplacent pas une revue RGAA visuelle et avec lecteur d'écran.

Les SVG sont contrôlés sans écriture depuis `produire`, avec chemins isolés sous
`assets/fenetres-livre-2/` : variantes mobile/bureau, XML passif, correspondance
exacte des dérivés, absence d'images obsolètes et génération idempotente. La CLI
par défaut du générateur reste réservée au livre I ; utiliser la procédure II de
`docs/fenetres_github.md` pour régénérer ce livre.
