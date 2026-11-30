# Contrôle de la seconde transmission du 30 novembre 2026

## Demande et périmètre

Demande locale de l’auteur : « lis les converations et ajoute les chaîtres ».
Nouvel apport découvert : `docs/conversation/30_11_2026_2.txt`, 7 046 lignes,
222 000 octets, SHA-256
`15156991e5af2b1c1bc1f0d8db1d1572af8cf77fb129ff5c521ea5ac2e0330fc`.

Objectif : intégrer localement les nouveaux chapitres transmis, après lecture
intégrale et sélection des versions, sans réimporter les douze chapitres déjà
présents. Cette demande n’autorise ni rédaction de scènes absentes, ni révision
générale des textes validés, ni commit, push ou publication.

Critères d’acceptation :

- versions et validations repérées avec leurs lignes de provenance ;
- nouveaux chapitres complets, sans variantes ni commentaires de conversation ;
- chapitres préexistants préservés hors raccord explicitement autorisé ;
- personnages, runes, chronologie et décisions synchronisés selon les faits reçus,
  sans valeur ou acquisition inventée ;
- fenêtres et dérivés cohérents, contrôles automatisés adaptés et exécutés ;
- archives et visuels originaux inchangés ; limites et arbitrages rapportés.

## Sauvegarde et retour arrière

État initial : HEAD `0229043`, seul nouvel apport non suivi ci-dessus.
Sauvegarde complète hors `.git` :
`/tmp/opencode/import-suite-30-11/avant.tar`.
Empreintes des archives : `archives.sha256` dans le même dossier.
Restaurer uniquement les chemins de cette intervention en cas de retour arrière,
jamais l’arbre global depuis HEAD. Ne pas supprimer le nouvel apport utilisateur.

## Contrôles préparatoires

Audit statique de sécurité de l’archive : aucun HTML actif, ressource distante,
secret technique ou coordonnée privée identifiable détecté par les recherches
effectuées. Ce résultat n’est ni une garantie exhaustive d’absence de données
personnelles en prose, ni une validation du pipeline HTML, ni une autorisation
de publication. Importer seulement les passages retenus et les composants locaux.

Baseline exécutée par QA avant import : **134 tests réussis** ; fenêtres du I
153/306 SVG, du II 199/398 SVG et lecteur du I à jour, contrôles sans écriture.

## Sélection et arbitrages locaux

Lecture intégrale de la nouvelle archive réalisée par writer, lignes 1–7046.
Un seul nouveau chapitre complet : **13 — La liberté retrouvée**, version
5656–7010, dix-huit sections, validation explicite de l’auteur à 7025.
Le 14 reste préparatoire ; aucun texte complet des 14–16 n’est transmis.

Deux contradictions ont été soumises à l’auteur avant import :

- Classe de Ray : réponse locale **« Mage »**. Corriger les trois appellations
  « Stratège runique » de la version retenue ; conserver le canon Mage de feu
  Commun, sans acquisition ni changement de classe ajouté.
- Premier éclat de rire de Ténébria : réponse locale **« Retoucher le chapitre
  12 »**. Autorisation limitée aux trois passages la faisant déjà rire au 12,
  remplacés par sourire/amusement sans rire, pour préserver la scène du 13.
  Aucun autre changement rétrospectif de prose autorisé.

Attendu après import : 13 chapitres / 207 sections, mêmes 199 fenêtres / 398 SVG.
Les tests historiques doivent conserver leurs fixtures et leurs empreintes :
seule une projection bornée du nouveau lot peut restaurer l’état antérieur.

## Revue de continuité de la source retenue

QA a lu indépendamment 5656–7010 et n’a pas démontré de contradiction importante
supplémentaire au-delà des deux points arbitrés. Réserves à maintenir :

- Croissance Astrea exige le même **groupe**, pas seulement le même raid ; les
  projets d’expéditions ne prouvent ni composition admissible ni progression.
- Deux Astrales font déjà 50 points ; ni ajout de Ray à ce groupe, ni dérogation
  au minimum de trois membres en donjon n’est acquis.
- Yoon apprend les cauchemars parfois prémonitoires **des deux sœurs**, pas le
  nom ou mécanisme de Vision ; aucun partage avec Steve, Ray ou Zio déduit.
- Les ellipses ne chiffrent aucun gain ; la promesse d’équiper la fille de Yoon
  à seize ans n’est ni une fabrication accomplie ni une condition système.
- La réaction d’Hasol au nourrisson reste inexpliquée pour elle ; Zio n’est ni
  libéré ni condamné au 13 ; les recherches ne révèlent pas l’histoire des clans.

## Import réalisé — revue indépendante en cours

L’agent d’intégration a livré le chapitre 13 dans l’unique manuscrit du II.
Contrôle de réalisation : **13 chapitres / 207 sections / 199 fenêtres**,
égalité à la source après normalisation des titres et trois substitutions de Ray.
Les 199 enveloppes et transcriptions sont annoncées identiques à l’instantané ;
aucune génération nécessaire. Ces vérifications de réalisation ne remplacent
pas la recette indépendante du corpus stabilisé.

Corrections autorisées au 12 :

- « Ténébria contempla le berceau avant de laisser échapper un rire. » devient
  « Ténébria contempla le berceau avant d’esquisser un sourire amusé. »
- « Leurs rires emplissaient une pièce… » devient « Le rire d’Hasol emplissait
  une pièce… », sans autre modification de cette phrase.
- « Ténébria éclata de rire. » devient « Ténébria lui adressa un large sourire. »

Les apostrophes de la présente transcription typographique ne remplacent pas
celles du manuscrit. Au 13, les trois « Stratège runique » deviennent
respectivement « Mage », « mage », « Mage » ; aucun changement de classe ajouté.

SHA-256 du manuscrit après import :
`2d2827140da0b745f76a5c18036cba33ba66d21faea932f958cca0c385a28722`.

## Contrôles indépendants déjà réalisés

Reviewer confirme l’import fidèle et le diff fermé aux ajouts du 13, au sommaire
et aux trois retouches du 12 ; aucune autre prose des 1–12 modifiée. Les 199
enveloppes/transcriptions et les 398 SVG sont identiques à l’instantané.

Les trois contrôles sans écriture ont réussi sur le manuscrit livré :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_fenetres.py --check
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_fenetres.py \
  --input livre_2_le_vertige_des_vies_oubliees.md \
  --output-dir assets/fenetres-livre-2 \
  --asset-prefix assets/fenetres-livre-2 --check
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_lecture.py --check
```

Résultats : I **153 fenêtres / 306 SVG**, II **199 fenêtres / 398 SVG**, lecteur
du I à jour. Aucune régénération effectuée. Les sources visuelles étant
inchangées octet pour octet, aucune nouvelle validation visuelle ou du rendu
GitHub n’est revendiquée.

Comparaison aux empreintes de la sauvegarde : **760 fichiers protégés inchangés**,
dont les archives de conversation, les visuels, tous les assets, les fixtures
historiques, le manuscrit I, son lecteur et la feuille de style.

## Revue documentaire et revue des tests

QA donne un **GO documentaire** : DEC-240 à DEC-245 sourcées et distinctes des
arbitrages locaux, accessoires et nouveaux savoirs synchronisés, verdict futur
séparé du procès en cours. Aucun nouveau lien de fichier cassé identifié dans
les ajouts examinés. Treize occurrences de liens historiques vers `docs/new.txt`
ou `docs/old.txt` restent absentes ; elles préexistaient au lot et ne sont pas
redirigées sans vérifier la correspondance des archives.

La revue indépendante confirme le maintien des fixtures et empreintes
historiques ainsi que la projection inverse bornée. Elle a demandé de fermer
une lacune : une comparaison du seul texte normalisé acceptait l’ajout d’une
balise HTML `hidden` autour d’une phrase. Une comparaison brute à la source
après les seules transformations autorisées et une mutation de régression sont
demandées à test-writer, avec les contrats de synchronisation des références.

## Recette finale sur sources stabilisées

Les deux renforcements ont été réalisés par test-writer : comparaison brute du
13 après les seules transformations autorisées (mutation HTML masquant une
phrase refusée), contrats documentaires indépendants et douze mutations sur les
accessoires, savoirs, procès et préparatifs. Fixtures et empreintes historiques
conservées. Exécution ciblée : **59 tests réussis**.

Recette globale exécutée par l’orchestrateur :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

**143 tests réussis en 27,227 secondes.** Les trois contrôles sans écriture des
générateurs ont été réexécutés avec succès : I 153/306 SVG, II 199/398 SVG,
lecteur du I à jour. `git diff --check` réussi. Empreintes des deux manuscrits et
des cinq références lore identiques avant/après l’ensemble des commandes.

**Événement extérieur pendant le travail :** HEAD est passé de `0229043` à
`2d207ed` (« add chapitre 13 »). Le garde-fou final sur HEAD a donc échoué,
**pas les 143 tests ni les contrôles de génération**. Ce commit n’a été exécuté
par aucun agent de cette intervention. Son état est conservé, sans reset ni
amendement. Il contient une étape antérieure des tests et du journal : les
derniers renforcements des tests et la présente clôture restent locaux à la
livraison. Aucun push ou publication n’a été exécuté par les agents ; la
publication éventuelle d’une action extérieure n’est pas attestée ici.

**Réception locale : conforme.** Un seul chapitre nouveau importé, le 13 ; aucun
14 rédigé. Réserves : divination détaillée à replacer si l’auteur la souhaite,
modalités concrètes des groupes/Croissance non fixées par les projets, liens
historiques absents inchangés. Aucun de ces points ne bloque l’import livré.
