# Réception du 30 novembre 2026 — intégration locale des chapitres 8–12

**État final : import et synchronisation réalisés.** Le II contient douze
chapitres, 189 sections et 199 fenêtres / 398 SVG. Les 122 fiches des chapitres
10–11 concordent avec `lore/runes.md`, les porteurs avec `lore/personnages.md`.
Les arbitrages locaux DEC-218/237/238 sont appliqués ; **130 tests réussis**,
contrôles des deux livres et lecteur du I à jour sur sources stables. Revue
éditoriale, revue documentaire, QA des données et contrôle de sécurité favorables ;
preuves et réserves dans [l’audit indépendant](controle_integration_30_11_2026.md).
Aucun chapitre 13, commit, push ou déploiement. Les sections ci-dessous gardent
la chronologie des deux passes, leurs responsabilités et leurs preuves.

## Périmètre et état de livraison

**Import textuel local effectué : chapitres 8–12 du livre II.** Cette note ne
constitue pas une livraison graphique ni une attestation de synchronisation du
lore. Ces travaux sont confiés aux autres agents, après cette première passe.

- Mandat : GO utilisateur d’exécution de
  [`plan_integration_conversation_30_11_2026.md`](plan_integration_conversation_30_11_2026.md),
  complété par les arbitrages directs Samia/Dernier Rempart transmis à l’agent.
- Propriété de cette passe : uniquement
  `livre_2_le_vertige_des_vies_oubliees.md` et la présente note.
- Sauvegarde antérieure fournie et vérifiée présente :
  `/tmp/opencode/integration-30-11-yjSbU2/worktree.tar`.
- Aucune archive, aucun autre manuscrit, aucun SVG ni fichier de lore modifié
  par cet agent. Aucun chapitre 13, commit, push, déploiement ou publication.
- Les guides local et global ont été lus intégralement ; la section writer
  globale et les règles communes locales s’appliquent. Les passages retenus de
  la conversation ont été relus ; la réception exhaustive antérieure est tracée
  dans le plan, sans prétendre à une seconde lecture exhaustive par cet agent.

## Source et versions effectivement importées

Source intacte : [`conversation/30_11_2026.txt`](conversation/30_11_2026.txt),
43 269 lignes. SHA-256 contrôlé :
`4539c4aeaa586d6298aab1ad966c3a32a6f097e983104fc218c280fca41d826a`.

| Chapitre | Plage retenue, bornes incluses | Validation dans la source | Sections | Blocs bruts repérés |
|---|---|---|---:|---:|
| 8 — Les signes que l’on ne voit pas | 2967–4629 | 4796 | 15 | 1 |
| 9 — Le poids des secrets | 11424–13272 ; fenêtre Déchirure corrigée selon 13344–13360 | 13328, puis 13344 | 20 | 5 |
| 10 — La force d’un groupe | 27211–30661 | 30875 | 20 | 20 |
| 11 — Le soleil et les ténèbres | V2 36978–39918 | 39930 | 27 | 13 |
| 12 — Trente-huit lettres | 41151–42655, avec remplacement de XI 42209–42298 par 42702–42750 | 43249, cadrage 43228–43234 | 14 | 3 |

Le compte « blocs bruts » décrit les unités textuelles repérées pour la prochaine
passe, **pas un nombre définitif de fenêtres SVG**. Il comprend l’avis de saisie
du 8 et sépare, par exemple, le réglage de Dernier Rempart de son échec.

Les cinq ajouts totalisent **96 sections**. Le manuscrit contient maintenant
**12 chapitres / 189 sections** ; les sept anciens en totalisent 93.

## Journal exact des transformations

### Présentation et exclusions

1. Ajout des cinq liens 8–12 au sommaire, des ancres `chapitre-8` à
   `chapitre-12` et des séparateurs `---`.
2. Titres de chapitre normalisés en `## Chapitre N — Titre` et titres de
   section en `### I. Titre`, comme dans le manuscrit existant. Retrait du gras
   enveloppant ces titres seulement, pas des données des fenêtres brutes.
3. Retrait des cinq en-têtes de livre répétés : 2967, 11424, 27211, 36978,
   41151. Retrait des cinq fins éditoriales « Fin du chapitre » : 4629, 13272,
   30661, 39918, 42655. Les fins éditoriales préexistantes des 1–7 restent intactes.
4. Retrait des seuls marqueurs d’illustration internes aux versions retenues :
   29196 (groupe en noir), 37554 (rencontre des deux jeunes femmes), 38652
   (tenue de combat de Ténébria). Aucune image narrative ajoutée. Aucun marqueur
   « Afficher » trouvé dans les plages retenues.
5. Le suffixe éditorial « — Passage corrigé » du titre de XI à 42702 est retiré ;
   le titre devient « XI. Les raisons de l’enlèvement ».
6. Les commentaires HTML `fenetre-brute debut` / `fenetre-brute fin` délimitent
   42 blocs et indiquent leurs plages sources. Les repères `C08-B01`, etc., sont
   des repères temporaires de conversion, **pas des IDs définitifs de fenêtres**.
   Les fiches, valeurs, tableaux, libellés et IDs bruts sont conservés pour
   conversion, sous réserve des deux corrections de fenêtres ci-dessous.

Les notes 4773–4794, 13274–13293, 30663–30667, 39920–39928 et
42657–42672 ne sont pas importées. L’ouverture du 9 accolée au 8
(4631–4771), les variantes antérieures, la V1 du 11 et les scènes destinées
au futur 13 (42754–42998 et après 43091) sont exclues. Aucun assemblage de
versions concurrentes hors remplacement explicite de XI au 12.

### Raccord autorisé du chapitre 7, XIII

Après la réplique commençant par « En effet, elle est plutôt persistante » et
avant « Et te laisser seule dans mon atelier ? Certainement pas ! », ajout
exclusif des deux répliques suivantes, reprises du rêve du 8 à 3009–3011 :

> — Je ne peux pas me le permettre pour le moment. L’impôt de l’atelier doit être réglé avant la fin du mois. J’ai encore plusieurs commandes à honorer.
>
> — Vous travaillez beaucoup trop, maître !

Le fichier conserve les apostrophes droites de ces répliques dans la source.
Ce raccord prépare la saisie de l’atelier et maintient la réponse préexistante
d’Orven. Aucun autre changement de narration aux 1–7.

### Chapitre 9 : Samia reste Commune

**CANON — arbitrage direct local transmis pour l’exécution :** Samia conserve
Marcheuse du voile, rang Commun, jusqu’au III. Le passage 12370–12376 qui
annonçait une transformation de classe et une Astrale violette est remplacé
par le seul raccord suivant :

> Ses compétences avaient évolué, mais elle conservait sa classe de Marcheuse du voile, de rang Commun.
>
> Son amie maîtrisait de mieux en mieux ses capacités.
>
> Pourtant, Samia ne manifesta aucune joie particulière en lui présentant ses progrès.

Sa déclaration suivante (« Cela nous permettra peut-être de sauver davantage
de personnes ») et la suite sont préservées. Ni nouvelle aptitude nommée, ni
nouveau rang, ni anticipation d’Exécutrice astrale. Le bilan des cinq reste
65 points de raid, sans en faire une équipe permanente admissible à 50.

### Chapitre 9 : Déchirure

La fenêtre 12434–12444 reçoit le texte correctif final 13356–13360 :

> Détruit les PV maximaux du monstre à hauteur de **10 % des dégâts infligés par ensemble actif**.
>
> Les PV détruits ne peuvent être restaurés par les soins ou la régénération.
>
> Nombre maximal de bonus cumulables : 2 (20 %).

Quatre runes par ensemble ; 44 cercles/44 runes et treize activations inchangés.
La correction n’ajoute aucun troisième ensemble de quatre pièces identiques.

### Chapitre 10 : Dernier Rempart

**CANON — arbitrage direct local transmis pour l’exécution :** réglage à
**3 % conservés / 97 % sacrifiés**, échec faute de Mana, **aucun PV sacrifié
par cet échec**. Dans la fenêtre 30445–30457 :

- `0 %` conservés devient `3 %` ; `100 %` sacrifiés devient `97 %`.
- « Puissance maximale — Sacrifice fatal. » devient
  « Sacrifice partiel — 3 % de PV conservés. »
- Dans le bloc d’échec 30463–30465, ajout de « Aucun PV sacrifié. » après
  « Mana insuffisant. »

Le coup adverse suivant (30481) et l’état critique à **3 % de PV** (30483–30493)
sont conservés : ces PV réels résultent de l’attaque, pas de la tentative
échouée. Aucun coût numérique en Mana inventé. Les motivations de protection
de Yoon et des blessés restent intactes ; sa grossesse n’est révélée qu’au 11.

### Chapitre 12 : version composée

La XI corrigée remplace entièrement l’ancienne XI ; XII–XIV restent issues de
la version de base. Le renvoi général à la divination d’Iseria dans cette XI
est conservé tel que transmis : aucune explication technique de Vision,
aucune fenêtre de classe d’Iseria ou explication supplémentaire ajoutée.
Le cadrage 43233 réserve les détails au futur 13. La dernière réplique reste
« — Bonne nuit, petite sœur… », sans DONG/DING ni nouveau chapitre ensuite.

## Repérage des fenêtres à reprendre

Plages de la conversation, bornes incluses. Ces blocs restent volontairement
bruts ; l’agent integration peut les scinder pour le rendu sans perdre les
fiches individuelles ni leurs associations.

- **8 :** 3581–3585.
- **9 :** 12388–12406 ; 12434–12444 (Déchirure corrigée) ; 12464–12526 ;
  12602–12622 ; 12674–12678.
- **10 :** 27585–27691 ; 27697–27712 ; 27784–27940 ; 27942–27955 ;
  28015–28121 ; 28123–28138 ; 28182–28776 ; 28778–28966 ;
  29212–29318 ; 29320–29365 ; 29399–29553 ; 29555–29600 ;
  29632–29738 ; 29740–29763 ; 29981–29995 ; 30157–30163 ;
  30223–30231 ; 30445–30457 (réglage corrigé) ; 30463–30465 (échec précisé) ;
  30483–30493.
- **11 :** 37588–37720 ; 37752–38178 ; 38250–38288 ; 38324–38340 ;
  38656–38670 ; 38784–38790 ; 38816–38824 ; 39058–39068 ;
  39264–39278 ; 39294–39300 ; 39326–39334 ; 39592–39598 ; 39716–39726.
- **12 :** 41483–41487 ; 41563–41579 ; 41645–41665.

À traiter dans les passes suivantes, sans décision implicite : raretés
individuelles absentes de certains blocs, absence de légende pour les comptes
« 25 / 15 / 4 », provenance des taux critiques/DCC et arrondis, identités
distinctes des anciens/nouveaux exemplaires et des vies différentes. Les
identifiants bruts `R001`, `TEN-R001`, etc. doivent devenir des métadonnées
invisibles selon les conventions, pas rester imprimés dans les fenêtres.
L’import n’a ni supprimé ces informations ni inventé une palette manquante.

**Addendum local DEC-239 :** le conflit de nom est résolu par l’auteur :
Griffon d'Argent. Les trois mentions du chapitre 12 sont harmonisées sur sa
demande ; archives inchangées, aucune seconde guilde créée.

## Contrôles de cette passe

- Comparaison binaire avec le manuscrit extrait de la sauvegarde : les seuls
  changements avant le chapitre 8 sont les cinq liens de sommaire et le raccord
  exact du 7 XIII décrit ci-dessus, hors espacement de séparation des chapitres.
- Chapitres 1–12 présents une seule fois et ordonnés ; aucun titre de chapitre 13.
- Sections par chapitre : **9 / 12 / 18 / 12 / 13 / 13 / 16 / 15 / 20 / 20 / 27 / 14**.
- Fins des 8/9/10/11 : **12 DONG + 6/7/8/9 DING** respectivement.
  Fin du 12 : aucun DONG/DING.
- **42 débuts / 42 fins** de blocs bruts concordants.
- **122 fiches individuelles portant un ID brut conservées** : 100 au chapitre
  10 (avant/après des trois compagnons et 44 runes d’Hasol), 22 au chapitre 11.
- Aucun marqueur Illustration/Afficher ni note hors manuscrit dans les ajouts.
- `git diff --check -- livre_2_le_vertige_des_vies_oubliees.md` : réussi.
- Tests globaux et générateurs non exécutés par cet agent : leurs contrats
  doivent être adaptés et les fenêtres converties avant recette du lot complet.

Empreinte SHA-256 du II avant cette passe :
`9bf169520974e06d1329a16477a3eaac1cd2aa8e0be44e49b0bd60c068294480`.
Après la première passe textuelle, avant conversion graphique :
`016ab16f9cd2f79070b7bda0a6a090dd054d374ebd6560461ccccbb853dd15b9`.

L’extraction contrôlée a produit un patch temporaire, appliqué après essai à
blanc sans approximation, et un manifeste sous le répertoire de sauvegarde
(`writer-import.patch`, `writer-manifest.json`). Aucun script d’import permanent
n’est ajouté au dépôt. La poursuite doit synchroniser personnages/runes,
chronologie, système et décisions, puis convertir les fenêtres et contrôler les
dérivés : **l’intégration globale n’est pas encore terminée**.

Sécurité/exploitation : aucune ressource active ou distante ajoutée, aucun
secret recherché ni opération de production. Le volume de texte augmente ;
le rendu et le poids des SVG restent à mesurer après génération, sans résultat
de performance ou d’accessibilité revendiqué à ce stade.

## Seconde passe — conversion des fenêtres par integration

**Conversion locale réalisée après libération du manuscrit par writer.** Propriété
exclusive de cette passe : manuscrit du II, `assets/fenetres-livre-2/` et ajout
de la présente section. Aucun CSS, script permanent, test, fichier de lore,
manuscrit du I, lecteur du I ou image de référence modifié par cette passe.
Aucun commit/push ni chapitre 13.

### Distinction entre papier et système

- **C08-B01 est l’avis de saisie impérial**, placardé sur la porte : conversion
  en `blockquote` HTML avec titre et texte complets, **sans libellé SYSTÈME,
  sans racine LitRPG et sans SVG**. Il ne devient ni règle ni compétence.
- Les trois unités du 12 sont bien Œil runique et les deux notifications de
  Croissance Astrea, pas les carnets ou les lettres. Aucun papier n’est
  transformé en mécanisme magique.
- Les 42 unités repérées donnent donc **un document et 41 unités système**.
  Les huit inventaires complets sont scindés en une présentation et une fenêtre
  par rune : les **122 fiches individuelles** restent lisibles et autonomes,
  au lieu d’un SVG vertical réunissant jusqu’à 44 pièces.
- Résultat de cette passe : **163 nouvelles fenêtres** (9 : 5 ; 10 : 120 ;
  11 : 35 ; 12 : 3), soit **199 fenêtres / 398 SVG** pour le II avec les
  36 fenêtres antérieures. Aucun identifiant système artificiel au chapitre 8.

### Conservation et présentation

- Sauvegarde exacte de départ :
  `/tmp/opencode/integration-30-11-yjSbU2/conversion/avant.md`, correspondant
  à l’empreinte de sortie writer indiquée plus haut. Le convertisseur et les
  manifestes de contrôle restent temporaires dans ce même répertoire, pas dans
  les sources maintenues du projet.
- **Les 43 intervalles hors des 42 blocs sont identiques octet pour octet**, y
  compris après génération des enveloppes GitHub : aucune nouvelle modification
  de prose, de sommaire, des 1–7 ou de la XI composée du 12. Les 12 chapitres et
  189 sections restent présents.
- Tous les paragraphes et cellules des blocs ont été contrôlés conservés, hors
  syntaxe de présentation : gras/titres Markdown convertis en HTML, étoiles
  répétées normalisées en `n★`, séparateurs de secondaires normalisés, espaces
  typographiques, et IDs locaux transférés vers les métadonnées documentaires.
  Les sources mobiles originales restent intégralement intactes.
- Les 122 fiches possèdent chacune un `tr[data-rune-id]` avec **trois cellules**
  identité/principale/secondaires. Valeurs, ordre des secondaires, étoiles,
  améliorations et mentions des cadeaux paternels sont conservés. Le mapping
  backend `rune-mapping.json` a été utilisé ; aucun ID concurrent créé.
- Raretés reprises du registre unique `lore/runes.md`, choix délégués compris.
  **DEC-238 appliquée aux anciennes Samia** : R001/002/004/005/007 épiques
  violettes ; R003/006/008 légendaires orange. Nouvelles R009–016 rares bleues,
  inchangées. Six anciennes Énergie de Yoon et 22 Ténébria légendaires orange.
  Les comptes « 25 / 15 / 4 » sont conservés **sans légende déduite**.
- Bulles de noms selon les deux palettes, `data-rarity`, `aria-label`, rareté
  explicite en transcription et dans la description accessible des SVG ; IDs
  de runes uniquement dans `data-rune-id`, jamais imprimés. Caractéristiques
  naturelles et totaux en anthracite, champs runiques en bleu, améliorations
  en bulles distinctes. Les tableaux statistiques bruts à cinq colonnes sont
  présentés par caractéristique avec libellés explicites, sans recalcul.
- Samia reste Commune ; Dernier Rempart conserve **3 % / sacrifie 97 % dans
  le réglage sélectionné**, puis échec faute de Mana **sans PV sacrifiés**.
  L’état à 3 % après l’attaque adverse reste une fenêtre séparée. Aucun coût
  numérique, calcul critique, arrondi ou règle universelle ajouté.
- Titres et valeurs utilisent les conventions existantes ; espaces insécables
  dans les milliers et valeurs/unités. Les lignes de rune réutilisent la règle
  d’impression existante `tr { break-inside: avoid; }`. Aucune nouvelle règle
  CSS ou modification de générateur nécessaire.

### Correspondance des 42 unités vers les identifiants définitifs

Plages mobiles conservées ci-dessous, bornes incluses. Les anciens marqueurs
`fenetre-brute` ont été retirés après conversion ; ce tableau remplace leur
fonction de traçabilité. Dans les plages d’IDs, les numéros sont contigus.

| Unité writer | Lignes de `30_11_2026.txt` | Destination |
|---|---|---|
| C08-B01 | 3581–3585 | Avis de saisie, document HTML sans SVG |
| C09-B01 | 12388–12406 | L2-C9-F01 |
| C09-B02 | 12434–12444, corrigée selon 13344–13360 | L2-C9-F02 |
| C09-B03 | 12464–12526 | L2-C9-F03 |
| C09-B04 | 12602–12622 | L2-C9-F04 |
| C09-B05 | 12674–12678 | L2-C9-F05 |
| C10-B01 | 27585–27691 | L2-C10-F01 à F09 |
| C10-B02 | 27697–27712 | L2-C10-F10 |
| C10-B03 | 27784–27940 | L2-C10-F11 à F23 |
| C10-B04 | 27942–27955 | L2-C10-F24 |
| C10-B05 | 28015–28121 | L2-C10-F25 à F33 |
| C10-B06 | 28123–28138 | L2-C10-F34 |
| C10-B07 | 28182–28776 | L2-C10-F35 à F79 |
| C10-B08 | 28778–28966 | L2-C10-F80 |
| C10-B09 | 29212–29318 | L2-C10-F81 à F89 |
| C10-B10 | 29320–29365 | L2-C10-F90 |
| C10-B11 | 29399–29553 | L2-C10-F91 à F103 |
| C10-B12 | 29555–29600 | L2-C10-F104 |
| C10-B13 | 29632–29738 | L2-C10-F105 à F113 |
| C10-B14 | 29740–29763 | L2-C10-F114 |
| C10-B15 | 29981–29995 | L2-C10-F115 |
| C10-B16 | 30157–30163 | L2-C10-F116 |
| C10-B17 | 30223–30231 | L2-C10-F117 |
| C10-B18 | 30445–30457, réglage DEC-237 | L2-C10-F118 |
| C10-B19 | 30463–30465, absence de sacrifice précisée | L2-C10-F119 |
| C10-B20 | 30483–30493 | L2-C10-F120 |
| C11-B01 | 37588–37720 | L2-C11-F01 |
| C11-B02 | 37752–38178 | L2-C11-F02 à F24 |
| C11-B03 | 38250–38288 | L2-C11-F25 |
| C11-B04 | 38324–38340 | L2-C11-F26 |
| C11-B05 | 38656–38670 | L2-C11-F27 |
| C11-B06 | 38784–38790 | L2-C11-F28 |
| C11-B07 | 38816–38824 | L2-C11-F29 |
| C11-B08 | 39058–39068 | L2-C11-F30 |
| C11-B09 | 39264–39278 | L2-C11-F31 |
| C11-B10 | 39294–39300 | L2-C11-F32 |
| C11-B11 | 39326–39334 | L2-C11-F33 |
| C11-B12 | 39592–39598 | L2-C11-F34 |
| C11-B13 | 39716–39726 | L2-C11-F35 |
| C12-B01 | 41483–41487 | L2-C12-F01 |
| C12-B02 | 41563–41579 | L2-C12-F02 |
| C12-B03 | 41645–41665 | L2-C12-F03 |

### Contrôles de la conversion

Génération et contrôle du II ciblés explicitement, sans toucher au I :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_fenetres.py \
  --input livre_2_le_vertige_des_vies_oubliees.md \
  --output-dir assets/fenetres-livre-2 --asset-prefix assets/fenetres-livre-2
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_fenetres.py --check \
  --input livre_2_le_vertige_des_vies_oubliees.md \
  --output-dir assets/fenetres-livre-2 --asset-prefix assets/fenetres-livre-2
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

Les résultats finaux et limites de recette sont consignés à la suite de cette
section après la dernière génération, sans assimiler un contrôle exécuté pendant
une écriture transitoire à une recette finale.

La réserve de provenance des critiques de la première passe est levée pour les
fiches d’Hasol et de Ténébria par la formule préexistante DEC-076, contrôlée dans
l’audit indépendant. Cela ne crée ni affixe CC/DCC ni règle générale d’arrondi.

**Résultat final de la seconde passe :** génération ciblée et `--check` réussis,
**199 fenêtres / 398 SVG**, dont **326 nouveaux SVG** ; les **72 anciens SVG
du II sont identiques aux blobs Git de départ**. Les SVG du II occupent
4 023 921 octets ; la nouvelle fenêtre la plus haute mesure 2 640 pixels en
variante mobile (fiche complète d’Hasol). Ce sont des mesures de fichiers,
pas un résultat de chargement ou une garantie EPUB/impression.

Contrôles : **130 tests réussis** après stabilisation de la conversion, dont
concordance des 122 fiches avec le ledger, DEC-238, rang Commun de Samia,
Déchirure à 10 %, Dernier Rempart, conservation de la prose et XI du 12.
`git diff --check` sur les trois périmètres autorisés réussi. Les captures
locales Chrome de deux anciennes runes épiques de Samia et du réglage Rempart,
en 390 et 740 pixels, permettent un contrôle complémentaire ; elles ne valent
pas certification globale d’accessibilité ou preuve de rendu GitHub sur tous
les appareils. La recette indépendante de l’orchestrateur reste distincte.

SHA-256 du manuscrit après conversion et enveloppes, avant harmonisation DEC-239 :
`45fc25242a3af49b848e77940e25b2f9b983d5cccf92adc2cecb6e2b46d6d5f3`.
SHA-256 de la concaténation des **43 intervalles hors blocs**, identique avant
et après conversion :
`c204e51b62a175ef0e1e96a2646a7dd0f56d9cfa87aee44d3501f2c9d7f3f554`.
Manifestes, contrôles et captures temporaires :
`/tmp/opencode/integration-30-11-yjSbU2/conversion/`.

**Réserves conservées :** légende des comptes 25/15/4 non définie ; aucune
nouvelle formule critique ou loi d’arrondi. L’absence de perte textuelle et la
concordance des fiches ne constituent pas un arbitrage sur ces champs. Aucun
manuscrit du I, script, CSS ou test modifié pour faire passer les contrôles.
