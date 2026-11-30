# Plan d’intégration — conversation du 30 novembre 2026

**Plan exécuté localement : chapitres 8–12 intégrés, références synchronisées,
199 fenêtres / 398 SVG pour le II, 130 tests réussis.** La
[réception](reception_conversation_30_11_2026.md) et les
[contrôles](controle_integration_30_11_2026.md) distinguent l’état livré des
diagnostics et mesures de départ conservés ci-dessous. Aucun chapitre 13 ni
commit/push.

## 1. Mandat et limites

**État initial : préparation ; exécution locale autorisée ensuite par « ok go ».** Demande locale de
l’auteur : préparer le plan, prendre acte de la validation de tous les chapitres
déjà commités et des chapitres validés jusqu’au 12 dans la nouvelle conversation.
Cette confirmation lève les anciennes réserves littéraires sur les textes
commités, sans réécrire leur provenance historique.

- Source nouvelle : `conversation/30_11_2026.txt`, **43 269 lignes**.
- SHA-256 : `4539c4aeaa586d6298aab1ad966c3a32a6f097e983104fc218c280fca41d826a`.
- Source unique cible : `../livre_2_le_vertige_des_vies_oubliees.md`.
- Aucun chapitre 13 à intégrer ou rédiger ; les décisions futures restent documentaires.
- Aucun commit, push, déploiement ou publication autorisé par cette préparation.
- Conversation, anciennes archives et images originales à conserver intactes.
- Les visuels servent au design, pas à établir une classe, des pouvoirs ou des règles.
- La consignation définitive dans le registre des décisions et la synchronisation
  du lore font partie de l’exécution autorisée ; la note de réception rapporte leur réalisation effective.

**Arbitrages locaux avant exécution :** Samia reste **Marcheuse du voile, rang
Commun jusqu’au III** ; corriger la phrase annonçant son rang Astral au chapitre 9.
Au chapitre 10, Zio sélectionne **3 % de PV conservés / 97 % sacrifiés** pour
Dernier Rempart ; le lancement échoue faute de Mana, sans sacrifice de PV.
Ces deux réponses explicites lèvent les réserves A/B ci-dessous pour ces champs.
**Raccord de rareté arbitré pendant la recette :** parmi les huit anciennes
runes de Samia au 10, **R003/R006/R008 sont légendaires**, les **cinq autres
épiques**. L’auteur autorise ces trois exceptions à l’annonce initiale des huit
violettes (source 9025) pour conserver leurs quatre secondaires à +9. Valeurs et
nouvel équipement inchangés ; ne pas traiter les cinq anciennes épiques comme
des raretés inconnues déléguées.
Instantané pré-intervention : `/tmp/opencode/integration-30-11-yjSbU2/worktree.tar`,
avec état Git et diffs index/travail dans le même dossier. Aucun commit/push autorisé.

## 2. État réel de départ

Révision Git observée : `d335f4866c84903fb803c4f979f81b1806a16b27`.
Le II contient déjà **sept chapitres**, pas trois ; ne pas réimporter 4–7.

| Chapitre existant | Sections |
|---|---:|
| 1 — Une Astrale nommée Hasol | 9 |
| 2 — Les prodiges de l’Académie | 12 |
| 3 — Celle qui n’était pas dans les bois | 18 |
| 4 — Cette fois, avec moi | 12 |
| 5 — Le village sur la carte | 13 |
| 6 — Préparer une place pour les vivants | 13 |
| 7 — Le poids du sang | 16 |

Empreintes des manuscrits avant cette préparation :

- I : `a8b862d03e4d67530aaf24f61d34a8ecb7e2d13b43a730d2f1672bfb0e9957ac`.
- II : `9bf169520974e06d1329a16477a3eaac1cd2aa8e0be44e49b0bd60c068294480`.

Modifications locales **déjà présentes** : `AGENTS.md`, `lore/chronologie.md`,
`lore/decisions.md`. Ne pas les écraser ni les assimiler à des changements de ce plan.
La nouvelle conversation et neuf PNG sont non suivis à la réception.

Contrôles exécutés avant intégration :

- `python3 -m unittest discover -s tests -q` : **112 tests réussis**.
- Fenêtres du I : **153 fenêtres / 306 SVG à jour**.
- Fenêtres du II : **36 fenêtres / 72 SVG à jour**.
- `python3 scripts/generer_lecture.py --check` : lecteur du I à jour.

Ces résultats valident le point de départ, **pas les chapitres 8–12 encore absents**.

## 3. Ordre d’exécution proposé

1. **Geler la réception** : manifeste des sources, empreintes, plages retenues,
   validations, variantes exclues et instantané local de l’arbre courant.
2. **Consigner les décisions** : séparer CANON, PROPOSITION, À DÉFINIR et
   CONTRADICTION ; expliciter les seuls champs remplacés des décisions historiques.
3. **Résoudre les raccords** : inventorier les retouches demandées dans les
   chapitres existants, sans transformer l’import en réécriture générale.
4. **Intégrer chronologiquement 8, 9, 10, 11 puis 12**, à partir du manifeste
   composé, sans concaténer les réécritures ni les scènes préparatoires.
5. **Synchroniser après chaque chapitre** : personnages et runes ensemble,
   chronologie, système, secrets effectivement appris et plan du II.
6. **Mettre en forme les fenêtres** : HTML source, IDs invisibles, transcriptions,
   SVG mobile/bureau ; ne pas ajouter d’illustrations narratives.
7. **Référencer les nouveaux visuels** dans la documentation de design, sans
   importer leurs annotations comme canon ni supprimer les doublons sans accord.
8. **Adapter et exécuter les tests**, puis revue indépendante du diff et contrôle
   visuel des nouvelles fenêtres. Livrer un journal des imports et corrections.

### Carte de délégation

Pour cette préparation : lecture exhaustive répartie entre `writer` (1–11000),
`product-owner` (11001–22000), `architect` (22001–33000) et `reviewer`
(33001–43269) ; audit des neuf images par `integration` ; audit de couverture par
`qa`. Chaque agent a lu les guides et travaillé sans modification.

Pour l’exécution future : `writer` pour la consignation et l’import éditorial ;
`integration` pour les fenêtres et liens de design ; `test-writer` pour les
contrats automatisés ; `qa` et `reviewer` pour les contrôles sans écriture.
L’orchestrateur garde la sélection des versions et les arbitrages de périmètre.
Les écritures de manuscrit/lore doivent être séquencées, pas confiées en parallèle
à plusieurs agents sur les mêmes fichiers.

## 4. Manifeste de sélection des chapitres

Toutes les lignes ci-dessous renvoient à `conversation/30_11_2026.txt`.
La lecture intégrale a été couverte par les quatre tranches contiguës indiquées
ci-dessus ; les inspections ciblées ne remplacent pas cette réception complète.

| Chapitre retenu | Source de base | Validation auteur | Traitement particulier |
|---|---|---|---|
| **8 — Les signes que l’on ne voit pas** | **2967–4629** ; 15 sections | **4796**, « Chapitre 8 validé » | Ne pas ajouter l’ouverture du 9 accolée en 4631–4771. |
| **9 — Le poids des secrets** | **11424–13272** ; 20 sections | **13328**, puis **13344** | Corriger la fenêtre Déchirure : **10 % par ensemble**, pas 20 %. La composition et les treize activations sont validées. |
| **10 — La force d’un groupe** | **27211–30661** ; 20 sections | **30875**, « Chapitre 10 validé » | Grossesse de Yoon non révélée à ce chapitre. Exclure le marqueur d’illustration 29196. Voir garde-fou Dernier Rempart. |
| **11 — Le soleil et les ténèbres** | **36978–39918** ; 27 sections | **39930**, « Je valide le chapitre » | Retenir V2 et son raid supplémentaire contre le spectral après la mort de Ténébria ; exclure V1 34162–36730. |
| **12 — Trente-huit lettres** | **41151–42655** ; 14 sections | **43249**, « ok je valide » après cadrage final | **Remplacer XI 42209–42298 par 42702–42750**. Garder la fin « Bonne nuit, petite sœur… ». |

### Exclusions impératives

- Réécritures antérieures du 8, du 9 et du 10 : matériaux historiques, pas scènes
  supplémentaires à conserver dans le roman.
- Notes hors manuscrit : notamment 4773–4794, 13274–13293, 30663–30667,
  39920–39928 et 42657–42672.
- Indications « Illustration », « Afficher », libellés d’interface copiés et
  instructions d’insertion : retrait technique journalisé, pas narration.
- **42754–42998** : scènes réaffectées au futur 13, malgré leur proximité avec le
  chapitre 12. Même exclusion pour les scènes préparatoires de Zio après 43091.
- Aucun nouveau découpage global 13–16 tiré d’un récapitulatif ChatGPT.

### Enchaînement à inscrire dans la chronologie

| Chapitre | Vie | Issue du texte retenu |
|---|---:|---|
| 8 | 6 | Orven guéri mais atelier perdu, Zéphyr mort sans retour ; séisme et mort d’Armin en fin de chapitre ; **12 DONG + 6 DING**. |
| 9 | 7 | Armin sauvé ; Elric amputé, cousin de Samia mort ; raid incapable d’atteindre le boss, capitale et demeure Shun dévastées, sort des parents inconnu ; **12 DONG + 7 DING**. |
| 10 | 8 | Optimisation collective, vagues franchies facilement mais échec contre le stellaire ; **12 DONG + 8 DING**. |
| 11 | 9 | Victoire avec Ténébria ; mort de celle-ci lors d’une nouvelle épreuve, fermeture du spectral par Hasol puis deuil avec Iseria ; **12 DONG + 9 DING**. |
| 12 | 10 | Reconnaissance des sœurs, carnets et 38 lettres, restrictions mentales d’Armin levées ; **aucun retour**, la dixième vie continue. |

Cette table remplace les placements affectés de l’ancien plan, pas l’ensemble
des paramètres historiques, âges ou sauvegardes par extrapolation.

## 5. Décisions à consigner et raccords de continuité

Les identifiants DEC seront attribués lors de la consignation définitive, après
vérification du dernier numéro du registre. Ne pas créer ici une numérotation
concurrente. Les éléments suivants constituent le registre de travail sourcé.

### Narration, famille et secrets

| Sujet | Éléments reçus / priorité | Sources |
|---|---|---|
| Validation locale | Tous les chapitres déjà commités validés ; ne plus maintenir une attente de validation actuelle du 5 ou des retouches commitées du 1. | Demande locale de cette session. |
| Atelier d’Orven | Infusion efficace, mais impôt négligé et saisie impériale punitive ; démarches d’Hasol et Carmela infructueuses ; Orven refuse un nouvel atelier lié au souvenir de son épouse et prend sa retraite. | 415, 2139–2502 ; chapitre 8 validé 4796. |
| Armin / Elric / cousin | Armin voyage seul, détour de condoléances révélé dans le rêve du 9 ; monts de Valdren (nom délégué), séisme ; Elric blessé par wyvern et amputé à cause du venin ; cousin mort à la pêche, sans scène détaillée. | 2369, 2638–2833, 6008 ; chapitres 8–9 retenus. |
| Cuisine familiale | Armin cuisine le lapin aux figues ; Iseria apporte plantes et aromates ; Hasol chasse et demande à son père de lui apprendre la recette. | 10956–10991 ; version finale du 9. |
| Samia / confession | Après la mort du cousin, Samia ne rit plus mais reste bienveillante ; elle exige le partage des futurs cauchemars. Iseria, Ray et Carmela étaient déjà informés, contrairement à elle. | 5408–5757 ; 11026–11057. |
| Divination | Service exclusif de la couronne ; refus ou dissimulation volontaire passible de mort. Ne dévoile pas le mécanisme de Vision au lecteur. | 5002, validation 5068. |
| Griffons / Armin | Guilde au service des Astrea, enlèvement de Ténébria, rancœur survivant à l’effacement. L’explication consciente n’est pas ajoutée au I. | 11067–11149 ; chapitre 12. |
| Fragment du I | Exception onirique précise : don de deux Énergie à Yoon jeune. Hasol ne reconnaît pas sa première vie et ne récupère pas sa mémoire conjugale. | Demande 6507, 6530, validation 6562 ; 27311–27363. |
| Grossesse de Yoon | Motivation cachée de la surprotection au 10 ; révélation par paroles réentendues dans le cauchemar du 11. Steve Ardi, relation discrète et promesse de marraine. | 30669–30875 ; 31069–31233 ; chapitre 11 validé. |
| Carmela / Ténébria | Contact direct et sortie clandestine sans informer l’empereur ; fraternité Hasol/Ténébria non révélée avant le 12. Carmela est déjà connue comme grand-mère d’Hasol. L’empereur ne sait pas que les deux Astrales ont coopéré. | 31246, 33964 ; version finale du 11. |
| Ressemblance / prénom | Ressemblance presque parfaite, yeux blancs de Ténébria ; celle-ci apprend à Hasol le sens « soleil » de son prénom. Ne pas réécrire le coup de foudre de Zio au I. | 31286–31545. |
| Deuxième épreuve | Gardiens retirés, boss différent de difficulté équivalente : Démon spectral ; refus du repli de Ténébria lié à sa peur des chaînes et de la pièce noire ; raid de fermeture ensuite confié à Hasol. | 34000–34151 ; 36838–36961 ; V2 du 11. |
| Reconnaissance des sœurs | Hasol 34 ans / Ténébria 38 ans ; 38 lettres, pas 36. Croissance Astrea s’active dès les carnets et la première lettre ; notification simultanée à Ténébria. Hasol lui laisse lire les autres lettres. | 40371–40721 ; chapitre 12 composé. |
| Consentement d’Armin | Il a demandé/accepté les restrictions mentales ; Iseria les lève lors des retrouvailles. Remplace la variante d’une décision unilatérale. Apprendre les faits et recouvrer les souvenirs ne sont pas à confondre. | 41092–41150 ; section X 42101–42207. |
| Question finale du 12 | Ténébria réclame les raisons impériales ; explication détaillée de la divination réservée au 13. | XI corrigée 42702–42750 ; cadrage 43228–43249. |
| Émotion de Ténébria | Les sanglots privés et retrouvailles du 12 validé remplacent le rappel trop absolu « de marbre pendant tout le II ». Ne supprime pas automatiquement la future scène avec Ray au III. | Chapitre 12 validé, priorité sur DEC-208 pour ces scènes. |

### Système, équipement et présentation

- **Déchirure :** apparaît avec les violets, quatre pièces, destruction de PV
  maximaux égale à **10 % des dégâts par ensemble**, 20 % avec deux ; maximum
  deux activations de chaque ensemble de quatre pièces maintenu. Sources
  11159–11219 puis arbitrage final **13344**. Pas troisième Fatal conservé.
- **Hasol au 10 :** niveau 64, 44 cercles/44 runes +15, 40 pièces 6★ et quatre
  5★, treize activations : 8 Vol de vie / 8 Arcanique / 8 Vitesse / 8 Fatal /
  4 Déchirure / 4 Énergie / 4 Gardien. Cadeaux paternels conservés, pas remplacés
  par des pièces optimales. Base de contrôle : **28182–28966** et 19928–20244.
- **Compagnons au 10 :** Yoon 58, huit cercles, 4 Vitesse / 4 Énergie ; Ray 62,
  douze cercles, 8 Vitesse / 4 Arcanique, Mage de feu ; Samia 59, huit cercles,
  4 Fatal / 4 Vitesse. Fiches avant/après à conserver, anciens exemplaires et
  nouveaux à distinguer. Sources finales **27585–28138**, **29212–29763**.
- **Affixes et calculs :** Mana/PA fixes seulement, pas de pourcentages
  (15601–15645). Les pièces validées comportent PV %/Défense % secondaires :
  documenter leur validation locale sans inventer un barème général. Ne pas
  transformer les arrondis des fiches ou l’objectif « 80 % du parfait » en loi.
  Auditer aussi la justification des taux critiques/DCC affichés, sans réintroduire
  les affixes CC/DCC retirés par DEC-098.
- **Tenues :** noir pratique et mobile pour les cinq, « cadeau de mamie » ;
  Hasol seule porte le chapeau noir à symbole Arcanique, utilisé contre les
  flashs lumineux. Pas bonus magique implicite. L’effet du rouge sur le ciblage
  reste analyse/observation de personnages, pas invisibilité du noir. Sources
  11255–11410, 15386, 15715–15723, 16094.
- **Commerce :** runes 4–6★ obtenues depuis les violets avec Aimant, améliorées
  à +12, vendues à bas prix sous pression du calendrier ; premier lot vendu
  dès le premier jour. Sources 10864–10886 et 15657–15707.
- **Ténébria :** **Mage astrale**, rang Astral, niveau 68, 22 cercles/22 runes
  légendaires orange 6★ +15 : 8 Vitesse / 8 Arcanique / 4 Déchirure / 2 Énergie.
  PV naturels 15 000, équipés 20 250 ; ancienne fiche à 15 880 PV remplacée.
  Équipement et fiche validés **32886**, repris **37588–38178**. Les 22 fiches
  détaillées restent à transcrire, pas seulement les totaux.
- **Sorts de Ténébria :** tous Ténèbres : Orbe astral 300 % PA, Pluie astrale
  600 % en cinq vagues de 120 %, Rayon astral 1 000 % en cinq secondes à
  200 %/s ; Sang astral, Vol de vie sur elle ou un allié, cumulable avec les
  ensembles. Validations **33819/33893**. Coûts, recharges et paramètres non fixés
  restent ouverts ; aucun droit universel au donjon solitaire déduit.

### Retouches ciblées dans les textes déjà présents

1. **Chapitre 7, XIII :** ajouter la mention de l’impôt dans la conversation
   Orven/Zéphyr/Hasol pour préparer le rêve du 8 ; demande de raccord 2135,
   4792/4811. Diff exact et exception de conservation à journaliser.
2. **Livre I, Dernier Rempart :** la demande auteur **40871** prévoit un
   ajustement explicatif des fenêtres d’utilisation. Préparer un lot séparé,
   limité à ces fenêtres et leurs dérivés, pas une révision du dénouement.
   Jauge, boutons et mise en page proposés par ChatGPT ne sont pas une validation
   graphique distincte. Ne pas attribuer de coût en Mana non fixé.
3. Pas de remplacement des chapitres 4–7 par leurs anciennes transmissions,
   pas d’ajout rétroactif de scènes d’optimisation au début du II.

### Arbitrages identifiés au plan et résolution avant exécution

**A et B sont résolus par les réponses locales consignées en tête de ce plan,
DEC-218 et DEC-237.** Les paragraphes suivants conservent le diagnostic initial,
pas deux choix encore ouverts. Le point C reste une réserve de nom ou de données
à traiter sans inventer de canon.

**A. Samia : contradiction matérielle de rang et de chronologie.** Le 9 validé
dit explicitement qu’elle est devenue Astrale (**12370–12378**), après les deux
drames. Les fiches suivantes gardent « Marcheuse du voile » ; les références
actives réservent Exécutrice astrale au III. Ne pas supprimer silencieusement
la phrase validée ni rebaptiser la classe par déduction. Faire préciser si le
passage au rang Astral est bien avancé au II, et quel libellé retenir. Si ce rang
est confirmé, les cinq héros valent désormais **85 points**, pas 65 ; les 65
restent le bilan daté des chapitres 6–7. Vérifier tous les groupes réellement formés.

**B. Dernier Rempart : réglage et PV restants.** La demande **27161** peut viser
3 % conservés ; le chapitre 10 rédigé montre 0 % sélectionnés, échec faute de
Mana, puis une attaque laissant Zio à 3 %. La proposition de fenêtres après
40871 revient à 3 % sélectionnés. Fixer ce réglage avant harmonisation, sans
confondre tentative échouée et PV réellement sacrifiés. Le coût numérique reste
À DÉFINIR et n’est pas nécessaire pour montrer le manque de Mana.

**C. Nom résolu, données non complètement établies.** DEC-239 fixe
Griffon d'Argent sur demande locale de l’auteur ; l’ancien conflit de nom est
clos, sans seconde guilde. Associer chaque rune à une rareté sourcée ou à un choix explicitement
délégué ; les comptes isolés « 25 / 15 / 4 » ne constituent pas une légende de
couleurs. Les calculs et taux critiques sont à auditer avant de figer les fenêtres.

Ces diagnostics ciblés ne remettent pas en cause la validation littéraire des
chapitres. Elles ne justifient pas une nouvelle demande de validation générale.

### Futurs à consigner sans intégrer de chapitre 13

- III : carnet collectif Hasol/Ténébria/Samia, souvenirs complémentaires,
  mémoire exacte n’assurant pas l’interprétation juste (342, 5095–5187).
- Préparation du 13 : disparition puis retour avec Carmela, révélation des sévices,
  installation chez les Shun ; Carmela ignorait les maltraitances. Zio torturé,
  incapable de combattre et en attente de procès, Yoon avertissant Hasol ;
  soutien des sœurs. Sources auteur 42674–42698 et 43091.
- Les scènes 42754–42998 et 43097–43215 sont des matériaux futurs, pas du texte
  validé à ajouter au 12 ; issue du procès et découpage 13–16 non fixés en bloc.
- Conclusion du II et secrets du III déjà consignés conservés sauf remplacement
  explicite, pas suppression par un nouveau résumé de ChatGPT.

## 6. Lot des références visuelles

**Neuf PNG reçus, quatre contenus distincts**, tous ouverts et inspectés.

| Contenu | Chemins sous `references-visuelles/` | Usage |
|---|---|---|
| Alignement de cinq personnages en noir.png | hasol shun, ray corvus, samia claire, yoon notos, zio notos | Cinq copies binaires identiques ; tenues et silhouettes du groupe. |
| Confrontation des doubles royales.png | hasol shun, tenebria astrae | Deux copies binaires identiques ; contraste blanc/or et noir/argent. |
| Fiche de référence de Ténébria.png | tenebria astrae | Tenue sombre structurée, variante distincte. |
| Planche de personnage Ténébria en robes d’Iseria.png | tenebria astrae | Robe longue sombre, variante distincte à conserver. |

Validations textuelles retrouvées : **31421**, **31434** (« Je garde les deux
planche de tenue »), **31447/31455**. Ténébria ne porte que des tenues sombres
jusqu’au III (**31434**). Le fichier ne prouve pas à lui seul la possession
antérieure d’une robe par Iseria ; confronter au texte raconté.

Actions futures : liens dans `source.md` et `lore/personnages.md` ; si utile,
un index unique `references-visuelles/README.md`, pas deux catalogues à maintenir.
Signaler les doublons sans les supprimer/déplacer. Utiliser des liens plutôt que
charger toutes les copies lourdes. Mettre à jour la réserve obsolète de
`source.md` sur l’argenté de Samia **depuis les validations textuelles existantes**.
Aucune image narrative dans le roman ni ses exports. Origine et droits précis
à documenter avant une exploitation externe ; l’inspiration Epic Seven n’en tient
pas lieu.

## 7. Fichiers prévus pour l’exécution

| Ensemble | Intervention attendue |
|---|---|
| Manuscrit unique du II | Sommaire, chapitres 8–12 composés, fenêtres et raccord exact du 7. |
| `lore/decisions.md`, `AGENTS.md` | Réception, validations, remplacements ciblés, règles prioritaires et limites. |
| `lore/personnages.md`, `lore/runes.md` | Mise à jour couplée des états par vie/chapitre, inventaires complets et transitions. |
| `lore/chronologie.md`, `lore/systeme.md`, `PLAN_LIVRE_II.md` | Nouvelle succession 8–12, savoirs et règles effectivement établis ; futurs distincts. |
| `lore/pistes.md` | Propositions futures seulement, si nécessaire ; pas un registre concurrent du canon. |
| `source.md`, documentation des visuels | Provenance du texte et des designs, liens, restrictions d’usage. |
| `assets/fenetres-livre-2/` | Dérivés générés, jamais édités comme source du canon. |
| Tests et `tests/README.md` | Extension des contrats, préservation, compte rendu à jour, anciennes preuves conservées. |
| Livre I et SVG concernés | Uniquement lot explicatif Dernier Rempart demandé, distinct de l’import ; reste préservé. |

Créer à l’exécution une note de réception/livraison renvoyant au manifeste de ce
plan et journalisant les transformations effectivement appliquées. Ne pas annoncer
la synchronisation ou les générations avant leur réalisation.

## 8. Contrôles et retour arrière

### Tests à faire adapter par `test-writer`

- `tests/test_import_livre_ii.py` fige actuellement 1–7 et interdit le chapitre 8 :
  passer au contrat 1–12, interdire le 13 et vérifier les sections exactes retenues.
- `tests/lecture_support.py` retire seulement les entrées 4–7 du sommaire pour
  reconstruire la baseline historique : étendre l’extraction des seuls ajouts
  autorisés, **sans remplacer les empreintes ni les fixtures historiques**.
- Ajouter des gardes de conservation des corps 1–7, avec exceptions exactes pour
  les raccords autorisés ; pas d’exemption globale d’un chapitre.
- Couvrir les versions composées, exclusions, fins de vies, secrets, fiches
  présentées et concordance avec les deux référentiels personnages/runes.
- Conserver la découverte dynamique des fenêtres et la bijection de deux SVG
  par fenêtre ; ne pas transformer 36/72 en compte attendu du futur lot.

### Commandes de réception du futur lot

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_fenetres.py --check
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_fenetres.py --check \
  --input livre_2_le_vertige_des_vies_oubliees.md \
  --output-dir assets/fenetres-livre-2 \
  --asset-prefix assets/fenetres-livre-2
PYTHONDONTWRITEBYTECODE=1 python3 scripts/generer_lecture.py --check
git diff --check
git status --short
```

Le lecteur par défaut reste celui du I : son contrôle ne prouve pas l’existence
d’un lecteur II. Ne pas l’écraser pour produire un export du II.

### Critères d’acceptation

- Douze chapitres uniques, ordonnés, sommaire concordant, aucun chapitre 13.
- Textes retenus complets ; variantes, commentaires, instructions et marqueurs
  d’illustration exclus, avec journal des transformations.
- Anciennes narrations conservées hors corrections précisément autorisées.
- Personnages/runes synchronisés à chaque changement raconté ; aucun transfert
  d’objet ou d’inventaire entre vies inventé.
- Secrets et règles récents respectés ; aucune règle universelle déduite d’une
  fiche particulière ou d’une proposition ChatGPT.
- Dérivés reproductibles, aucune ressource active ou distante introduite ;
  vérification des données privées de tiers avant toute publication future.
- Alternatives lisibles sans couleur, IDs techniques invisibles et rendu des
  nouvelles fenêtres vérifié sur mobile et bureau.

### Retour arrière local

Avant toute intégration, sauvegarder sous un chemin unique `/tmp/opencode/` les
fichiers qui seront touchés, les fichiers non suivis concernés, les empreintes,
l’état de l’index et les diffs existants. Tenir un manifeste des fichiers du lot.
En cas d’échec, restaurer uniquement les changements du lot depuis cet instantané
et conserver à part les nouveaux fichiers pour diagnostic. Ne pas revenir
globalement à HEAD : il ne représente pas l’état local reçu. **Aucun `reset --hard`,
`clean` ou remplacement global des fichiers de l’utilisateur.**
