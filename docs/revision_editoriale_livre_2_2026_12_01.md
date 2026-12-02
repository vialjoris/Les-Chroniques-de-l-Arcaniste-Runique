# Livre II — Propositions de révision éditoriale du 1er décembre 2026

## Statut actuel — Validation et application locales du 1er décembre 2026

L’auteur confirme : **« j'ai lu je valide toutes les propositions »**.
Les **37 propositions A01–A11, B01–B07, C01–C09 et D01–D10 sont validées
et appliquées exactement** dans la prose du seul manuscrit II, soit
**38 substitutions** (deux extraits pour B06), sans reformulation des APRÈS.
Les blocs AVANT / APRÈS PROPOSÉ et les intentions ci-dessous sont conservés.

**Lecture historique :** de « Demande et statut initial » jusqu’à « Limites »,
les mentions « non validées », « non appliquées », « proposées seulement »,
les attentes de validation et les interdictions d’application décrivent la
livraison initiale du dossier, antérieure à cet accord. Elles ne décrivent
plus l’état actuel des 37 entrées. Les preuves et les 170 tests mentionnés
dans cet historique portent uniquement sur les sources alors inchangées,
pas sur le manuscrit après application. La clôture d’application figure en fin
de document ; l’application exacte est revue indépendamment et la recette
finale est achevée : **181 tests réussis**. Les détails et le complément local
postérieur au commit de l’auteur sont consignés en fin de document.

Le livre I demeure hors périmètre : **M01–M31 et F01–F37 ne sont pas validés**
par cet accord sur le II. Aucun commit, push ni publication.

## Demande et statut initial (historique)

Après la lecture critique du livre II, l’auteur demande :
« fait comme pour le livre 1 consigne tout dans un md ».
Il précise ensuite : « et propose les corrections selon le point de vue d'un auteur ».
Le travail consiste donc à proposer des retouches mesurées, sous la forme
**AVANT / APRÈS PROPOSÉ / INTENTION D’AUTEUR**, avec identifiants et vérification
indépendante. **Aucune proposition n’est appliquée au manuscrit du II.**
L’auteur pourra les approuver, refuser ou préciser par identifiant avant toute
application. Les sections ci-dessous constituent un document de travail, pas
une nouvelle source narrative ni un second manuscrit.

Le livre I, notamment E01–E29 validés et E07 complété, reste hors périmètre.
Aucun commit, push ni publication n’est autorisé par cette demande.

## Diagnostic reçu et réponse d’auteur

1. **Langue :** constructions maladroites et accords ponctuels à corriger,
   notamment « j’aurai toujours eux » et « oubliée » dans la réplique de Zio.
2. **Exposition :** réduire les explications répétées d’une règle déjà acquise,
   sans supprimer sa première présentation ni ses conséquences.
3. **Vies et temps vécu :** donner une fonction propre aux reprises ; préserver
   toutes les boucles et leurs années heureuses, sans inventer des âges.
4. **Fiançailles :** mieux articuler l’incertitude d’Hasol et son engagement,
   sans supprimer l’événement ni lui attribuer une certitude absente.
5. **Causalités :** améliorer la perception des conséquences médicales ou
   politiques déjà établies, jamais créer une maladie, une clause ou un moyen
   de pression pour combler une lacune.
6. **Voix adultes :** varier les conversations et les taquineries sans effacer
   la tendresse familiale, l’humour ou les personnalités.
7. **Place des proches :** conserver la culpabilité d’Hasol sans réduire le
   deuil de Samia ou le lien avec Ténébria à une démonstration sur l’héroïne.
8. **Conclusion :** conserver l’ampleur des souvenirs, les détails domestiques,
   les deux promesses et le battement de cœur ; lever l’ambiguïté de
   « partageaient » sans inventer un échange de mémoires entre les sœurs.

Je retiens les remarques qui rendent les scènes plus lisibles et plus vécues,
pas une obligation de supprimer toute répétition. Les objets, les habitudes,
les bonheurs interrompus et les réactions singulières restent prioritaires.
La puissance ne sera pas affaiblie pour simplifier le drame ; les retours ne
seront ni supprimés ni réduits à un résumé.

## Invariants des propositions et contrôle attendu

- Un seul manuscrit : `livre_2_le_vertige_des_vies_oubliees.md`.
- Titres, ordre, seize chapitres et 258 sections inchangés.
- Aucune suppression de scène, de vie ou de souvenir canonique ; événements,
  issues, chronologie, relations, blessures et savoirs préservés.
- Fenêtres, enveloppes, métadonnées et SVG inchangés ; aucune valeur, rune,
  caractéristique ou règle inventée.
- Vision d’Hasol seule, limites de Mémoire parfaite, souvenirs propres à chaque
  sœur, absence d’explication du mécanisme de Ténébria et secrets du III préservés.
- Dernier Rempart au 10 : tentative à 3 % conservés, échec sans consommation de
  PV ; Ray Mage de feu Commun ; Samia Commune au II ; DEC-246 préservé.
- Archives, lore, visuels originaux et travail utilisateur préexistant conservés.
- Aucun changement de fixture, test, dérivé ou référentiel nécessaire pour ce
  document de propositions ; vérifier l’empreinte du manuscrit inchangé.
- Si l’auteur autorise ensuite une application, prévoir sa propre preuve fermée
  sans remplacer les fixtures historiques ni neutraliser les assertions métier.

## Sauvegarde et provenance

État de départ du II :
`b2bd15581116d37ae12d0d658f5422d7a17e8e0ca639c8d1e363953d3e10e01d`.
Sauvegarde : `/tmp/opencode/revision-livre2-2026-12-01/avant.tar`.
Le dépôt était déjà modifié : la sauvegarde, et non HEAD, sert de référence
pour isoler ce lot. Elle inclut aussi le I, les références, les tests et les
dérivés utiles ; elle n’est pas un manuscrit concurrent.

Pour un retour arrière, comparer d’abord l’état courant et ne restaurer que
les fichiers du lot, sans écraser de changements ultérieurs. Les textes sources
des conversations restent intacts.

## A — Chapitres 1 à 4

### Portée du lot A

**Statut de toutes les entrées A01–A11 : PROPOSÉES, NON VALIDÉES, NON APPLIQUÉES.**
Les repères désignent les lignes du manuscrit source portant l’empreinte indiquée
ci-dessus, non les lignes de ce document. Chaque bloc AVANT est un extrait continu,
complet entre ses bornes ; son APRÈS ne vise que cet extrait. Les justifications à
la première personne expriment une intention de révision soumise à l’auteur,
pas une décision déjà prise par lui.

La lecture critique préalable couvre intégralement la narration des chapitres
1–4, lignes 28–10772, soit 51 sections. Les textes utiles des fenêtres ont été lus
une fois, sans compter leurs variantes d’affichage comme des répétitions. Les
contextes des propositions ci-dessous ont ensuite été relus sur la source intacte.

### A01 — Rendre naturelle la pensée tournée vers les parents

**Repère :** chapitre 1, I « Un anniversaire pas comme les autres », ligne 226.
**Nature : faute de construction.** Le pronom tonique « eux » ne peut pas ici
servir directement de complément à « j’aurai » dans cette construction non détachée.

**AVANT**

```text
Au moins, j'aurai toujours eux.
```

**APRÈS PROPOSÉ**

```text
Au moins, ils seront toujours là.
```

**INTENTION D’AUTEUR :** Je veux que cette pensée demeure une assurance affective
très simple, sans que sa construction arrête la lecture.

**Invariants :** même confiance d’Hasol dans ses parents, même emplacement avant
la Révélation ; aucune promesse objective de survie ni connaissance de l’avenir.

### A02 — Clarifier le mouvement de l’imagination

**Repère :** chapitre 1, III « Le secret de la maison Shun », ligne 533.
**Nature : style / maladresse lexicale, non faute d’accord.** « Favorisa son
imagination » ne décrit pas clairement ce qu’Hasol fait à la découverte du pouvoir.

**AVANT**

```text
Elle favorisa un instant son imagination.
```

**APRÈS PROPOSÉ**

```text
Un instant, elle imagina les possibilités de ce pouvoir.
```

**INTENTION D’AUTEUR :** Je veux accompagner son émerveillement sans lui faire
prévoir des applications qu’elle ne découvre que plus tard.

**Invariants :** Bénédiction runique reste le pouvoir examiné ; aucune maîtrise,
réussite garantie ou application nouvelle n’est ajoutée.

### A03 — Éviter de refaire le premier cours sur le seuil d’Aura

**Repère :** chapitre 1, IV « Une Astrale à l’Académie », lignes 1005–1009.
**Nature : style / exposition répétée.** Le directeur vient déjà de parler de
l’usage personnel de l’arme ; Hasol a compris la condition dans la section III.
L’échange « Je sais » répète surtout la vérification faite au lecteur.

**AVANT**

```text
— La compétence est déjà disponible, mais votre niveau actuel ne vous permet pas encore de manier personnellement une telle arme.

— Je sais.

— Nous allons donc adapter votre formation afin de faciliter votre progression jusqu'au niveau dix.
```

**APRÈS PROPOSÉ**

```text
— Nous allons donc adapter votre formation afin de faciliter votre progression jusqu'au niveau dix.
```

**INTENTION D’AUTEUR :** Je veux que le directeur avance vers la conséquence
pratique — le programme de formation — au lieu de recommencer l’explication.

**Invariants :** première explication complète conservée au chapitre 1 III,
notamment ligne 607 ; Aura disponible dès le niveau 1, maniement personnel d’une
arme imprégnée à partir du niveau 10, y compris pour Hasol. Aucun changement de
condition pour Elric ou pour l’équipement des runes.

### A04 — Centrer la seconde réunion sur le désaccord de méthode

**Repère :** chapitre 1, VIII « Le véritable potentiel d’une Astrale »,
lignes 1881–1883.
**Nature : style / exposition répétée.** Le seuil d’Aura est de nouveau détaillé,
alors que la scène porte désormais sur l’articulation entre niveau et cercles.

**AVANT**

```text
— Nous souhaitons toujours découvrir les possibilités d'Aura runique lorsqu'Hasol manie elle-même une arme imprégnée.

— Et nous pourrons le faire lorsqu'elle atteindra le niveau dix, répondit Elric. L'imprégnation est déjà possible, mais pas cet usage personnel. Toutefois, se précipiter sans considérer ses autres compétences serait une erreur.
```

**APRÈS PROPOSÉ**

```text
— Nous souhaitons toujours découvrir les possibilités d'Aura runique lorsqu'Hasol manie elle-même une arme imprégnée.

— Nous gardons cet objectif, répondit Elric. Mais se précipiter sans considérer ses autres compétences serait une erreur.
```

**INTENTION D’AUTEUR :** Je veux faire entendre la priorité d’Elric : adapter la
formation à toute la classe d’Hasol, sans opposer artificiellement Aura à Croissance.

**Invariants :** objectif du niveau 10 et limites d’usage inchangés, premières
explications conservées ; Elric ne renonce ni à l’expérience ni à Aura. Cette
retouche peut être évaluée séparément d’A03 et ne nécessite aucune suppression
générale des rappels techniques du chapitre 2.

### A05 — Retirer une phrase de dossier au milieu de l’évaluation de Samia

**Repère :** chapitre 2, VIII « Une Marcheuse du voile », ligne 5268.
**Nature : style / exposition.** L’absence de chiffrage des « autres paramètres »
sonne comme une note destinée au suivi du système, plutôt que comme l’observation
d’un exercice. Il n’est pas nécessaire de combler cette absence.

**AVANT**

```text
Les enseignants étudièrent ensuite **Flèche du Néant**. Samia banda son arc ; une énergie de Ténèbres enveloppa la flèche avant son tir. L'attaque active exigeait bien l'arc. Ses dégâts, son coût et les autres paramètres ne furent pas chiffrés pendant cette présentation.
```

**APRÈS PROPOSÉ**

```text
Les enseignants étudièrent ensuite **Flèche du Néant**. Samia banda son arc ; une énergie de Ténèbres enveloppa la flèche avant son tir. L'arc était indispensable à cette attaque active.
```

**INTENTION D’AUTEUR :** Je veux rester auprès de Samia et de son geste, tout en
laissant explicite la condition d’utilisation de son attaque.

**Invariants :** arc requis, attaque active de Ténèbres ; interception du second
projectile, obstacles et rôle de la dague inchangés dans la suite. Aucun dégât,
coût, délai, effet de traversée ou nouvelle aptitude ; Samia reste de rang Commun.

### A06 — Lever l’ambiguïté sur les deux dates de Révélation

**Repère :** chapitre 2, IX « L’Astrale et la Légendaire », ligne 5294.
**Nature : clarification chronologique de formulation.** Le pluriel « leur
Révélation » peut laisser croire à une cérémonie commune, alors que le chapitre
a distingué celle d’Hasol de celle de Yoon trois ans plus tard.

**AVANT**

```text
La rencontre officielle entre Hasol et Yoon fut organisée peu après leur Révélation.
```

**APRÈS PROPOSÉ**

```text
La rencontre officielle entre Hasol et Yoon fut organisée peu après la Révélation de Yoon.
```

**INTENTION D’AUTEUR :** Je veux que l’arrivée de Yoon soit immédiatement située,
sans obliger le lecteur à corriger mentalement une proximité de dates trompeuse.

**Invariants :** mêmes cérémonies, mêmes âges et trois années d’avance d’Hasol ;
aucune rencontre antérieure ajoutée et aucun déplacement de la scène.

### A07 — Faire sentir le premier boss par les mouvements déjà racontés

**Repère :** chapitre 2, X « Trois chasseurs, cinquante points »,
lignes 6097–6109.
**Nature : style / incarnation de l’action.** L’évaluation abstraite du monstre
et le bilan des rôles atténuent la sensation d’affrontement. La proposition
réorganise uniquement les gestes présents, sans créer une attaque particulière.

**AVANT**

```text
Le monstre était puissant.

Ses attaques obligeaient régulièrement Elric à reculer.

Plusieurs fois, Hasol dut interrompre son offensive pour éviter de s'exposer.

Mais progressivement, ils trouvèrent un rythme.

Elric absorbait ou détournait les attaques les plus dangereuses.

Hasol exploitait les ouvertures.

Yoon soutenait le groupe et utilisait ses sorts lorsqu'elle disposait d'une position suffisamment sûre.
```

**APRÈS PROPOSÉ**

```text
La puissance du monstre se mesurait aux reculs d'Elric. Plusieurs fois, Hasol dut interrompre son offensive pour éviter de s'exposer.

Peu à peu, elle trouva sa place dans ce rythme : Elric absorbait ou détournait les attaques les plus dangereuses ; elle exploitait les ouvertures. Yoon soutenait le groupe et utilisait ses sorts lorsque sa position le lui permettait sans danger.
```

**INTENTION D’AUTEUR :** Je veux que le lecteur éprouve la difficulté à travers
ce qu’Hasol doit interrompre et attendre, plutôt qu’à travers un adjectif général.

**Invariants :** mêmes reculs, interruptions et rôles ; même coup final d’Hasol
dans la suite. Aucune espèce, anatomie, blessure, statistique ou compétence du boss
inventée. Le trio académique reste à trois membres et cinquante points ; aucune
extension de ce minimum à tous les donjons après DEC-246.

### A08 — Faire évoluer la réponse d’Hasol sans effacer sa complicité avec Elric

**Repère :** chapitre 2, XII « Le dernier entraînement », lignes 6741–6745.
**Nature : style / voix adulte.** À vingt-quatre ans, le soupir suivi d’une
protestation familière reproduit encore le mécanisme de ses premières leçons.
Une variation située peut laisser sentir l’expérience acquise sans supprimer l’humour.

**AVANT**

```text
Hasol soupira.

— Je m'en doutais…

Le mentor sourit.
```

**APRÈS PROPOSÉ**

```text
Hasol retint un sourire.

— Vous n'alliez tout de même pas nous laisser partir sans vos recommandations.

Le mentor sourit.
```

**INTENTION D’AUTEUR :** Je veux qu’Hasol reconnaisse avec affection les habitudes
de son maître, plutôt qu’elle semble encore seulement contrariée par ses précautions.

**Invariants :** même conversation et même place laissée aux recommandations ;
enthousiasme, tendresse et autorité d’Elric préservés. Ni maturité parfaite ni
autonomie tactique supplémentaire attribuée à Hasol ; le sourire d’Elric demeure.

### A09 — Garder la différence de progression sans vocabulaire de référentiel

**Repère :** chapitre 3, XIII « Une progression différente », ligne 8462.
**Nature : style / exposition.** « Qualitativement » et l’absence de « table »
font entendre le contrôle documentaire derrière la narration. La différence
reste importante, mais aucun rapport numérique n’a besoin d’être fourni.

**AVANT**

```text
Malgré le nombre considérable de démons qu'Hasol éliminait personnellement, sa classe astrale nécessitait qualitativement davantage d'expérience, à niveau égal, que les classes de rareté inférieure. Aucune table ne lui permettait d'en déduire un écart exact.
```

**APRÈS PROPOSÉ**

```text
Malgré le nombre considérable de démons qu'Hasol éliminait personnellement, sa classe astrale exigeait, à niveau égal, davantage d'expérience que les classes de rareté inférieure. Elle ne pouvait pas chiffrer cet écart.
```

**INTENTION D’AUTEUR :** Je veux expliquer pourquoi ses amies la rattrapent sans
interrompre leur joie par une formulation qui ressemble à une réserve de calcul.

**Invariants :** même différence qualitative, aucun coefficient ni courbe d’XP ;
les niveaux et le bonheur d’Hasol pour ses amies ne changent pas. Samia n’est pas
reclassée Astrale ; les progressions des cercles et des niveaux restent distinctes.

### A10 — Assumer le relais de focalisation vers Iseria

**Repère :** chapitre 4, VI « Une confidence nocturne », lignes 9644–9650.
**Nature : clarification de focalisation / style, non correction d’une
interdiction.** La scène peut quitter Hasol endormie. Nommer à nouveau les deux
personnages rend le relais plus net que la succession de « elle ».

**AVANT**

```text
Elle finit par s'endormir contre sa mère.

Iseria déposa délicatement un coussin sous sa tête et la recouvrit d'une couverture.

Elle observa sa fille pendant plusieurs minutes.

Son sourire avait disparu.
```

**APRÈS PROPOSÉ**

```text
Hasol finit par s'endormir contre sa mère.

Iseria déposa délicatement un coussin sous sa tête et la recouvrit d'une couverture. Pendant plusieurs minutes, elle resta à observer sa fille. Son sourire avait disparu.
```

**INTENTION D’AUTEUR :** Je veux que le lecteur comprenne que je reste maintenant
avec Iseria, sans prétendre qu’Hasol perçoit ce qui se déroule pendant son sommeil.

**Invariants :** mêmes gestes, même attente et même disparition du sourire ;
passage secret et pensée déjà présente sur « ma plus jeune fille » conservés
ensuite, sans développement explicatif. Ce choix ne révèle ni le nom ni le
mécanisme de Vision, ne restaure aucun compteur et ne dévoile pas la classe
d’Iseria réservée au III. Aucun savoir transféré à Hasol.

### A11 — Relier le besoin de temps à la proposition de fiançailles

**Repère :** chapitre 4, XII « Le cœur et la raison », lignes 10645–10659.
**Nature : clarification émotionnelle / style.** L’hésitation dite juste avant
et la proposition d’engagement se suivent sans rendre tout à fait sensible le
choix qu’Hasol peut faire malgré son incertitude. Il ne s’agit pas de supprimer
les fiançailles ni de lui donner une certitude amoureuse nouvelle.

**AVANT**

```text
Elle réfléchit quelques instants.

Puis elle releva les yeux vers lui.

— Si tu es d'accord… Soyons fiancés, dans un premier temps.

Ray resta bouche bée.

— Fiancés ?

— Oui. On n'est pas obligés de se marier demain, non plus !

— Non, évidemment !

— On pourrait prendre notre temps. Continuer à faire ce qu'on aime ensemble et voir où tout cela nous mène.
```

**APRÈS PROPOSÉ**

```text
Elle réfléchit quelques instants. Elle n'avait pas trouvé toutes ses réponses. Mais elle avait envie de découvrir la suite avec lui, pas de lui demander de l'attendre à l'écart de sa vie.

Elle releva les yeux vers lui.

— Si tu es d'accord… Soyons fiancés, dans un premier temps.

Ray resta bouche bée.

— Fiancés ?

— Oui. Ça ne veut pas dire que je n'ai plus de questions. Mais je voudrais qu'on prenne ce temps ensemble. On n'est pas obligés de se marier demain, non plus !

— Non, évidemment !

— On pourrait continuer à faire ce qu'on aime ensemble et voir où tout cela nous mène.
```

**INTENTION D’AUTEUR :** Je veux distinguer le choix présent d’avancer avec Ray
d’une certitude sur tous ses sentiments. Je garde son hésitation, sa demande de
temps et sa proposition ; je rends seulement leur articulation plus lisible.

**Invariants :** même déclaration de Ray, même demande d’Hasol, même acceptation
dans la suite, même anneau et mêmes fiançailles ; pas de mariage immédiat, de
contrat particulier ou de définition sociale nouvelle des fiançailles. Le doute
entre amour et peur de perdre Ray n’est pas résolu par cette proposition.

### Conclusion du lot A — Ce que je conserve sans réécriture

Je retiens onze propositions locales, pas une réécriture des 51 sections lues.
Je ne traite pas la reprise des vies comme un défaut en soi : le lecteur connaît
le I, tandis qu’Hasol n’en possède pas les souvenirs conscients. Cette dissymétrie
fait partie de l’intérêt du II. L’ouverture heureuse du chapitre 1, la reconnaissance
nouvelle et la relation différente avec Zio doivent garder leur durée et leur sens.

- **Chapitre 3 XVI–XVIII : je préserve le loup vaincu en deux frappes, la
  découverte de Ray, le réconfort silencieux d’Iseria et la chaise vide.**
  Les répétitions « Deux coups d’épée » (8878–8880), les souvenirs de bibliothèque
  et « Elle avait simplement besoin d’être là » (9048) ont ici une fonction
  émotionnelle, pas celle d’une explication redondante. Aucun APRÈS n’est proposé
  pour ces passages ; le retour et les douze DONG puis deux DING restent intacts.
- **Chapitre 2 XII : je garde le dernier entraînement et sa lenteur affective,**
  notamment les appuis enfin maîtrisés et « Elles prendront aussi soin de moi »
  (7171). A08 ne vise qu’une réponse antérieure à cet entraînement, pas son bilan.
- **Chapitre 4 I–VI : je garde les rêves, leurs réveils successifs et leur
  reconnaissance progressive.** Je ne les transforme ni en démonstration
  mécanique ni en souvenir complet du I. L’accès extérieur à Iseria et la scène
  des deux mères au X sont des choix de focalisation assumables, pas des fautes
  à supprimer automatiquement.
- **Les fenêtres et le plaisir LitRPG restent en place.** Je ne propose pas de
  remplacer toutes les explications par des sous-entendus : les premières
  présentations, les distinctions utiles et les conséquences tactiques gardent
  leur fonction. Les rangs, étoiles, améliorations et identités des runes sont
  intouchés ; aucune garantie de réussite n’est déduite d’Œil runique.

Les questions qui exigeraient de préciser une règle sociale des fiançailles,
une nouvelle propriété de boss ou le fonctionnement des rêves restent hors prose
et à arbitrer séparément si l’auteur souhaite les développer. Ce lot ne certifie
ni l’orthographe exhaustive des quatre chapitres ni la cohérence chiffrée de tout
le livre. Il n’autorise aucune application au manuscrit, aucun commit ni push.

## B — Chapitres 5 à 8

Les sept retouches B01–B07 sont des **PROPOSITIONS NON VALIDÉES**, sans
application. Les lignes renvoient au manuscrit II dont l’empreinte figure
ci-dessus. Chaque bloc AVANT est un extrait continu, borné par ces lignes ;
les extraits d’une même proposition sont indépendants lorsqu’ils sont numérotés.

### B01 — Faire porter la troisième reprise sur ce que Ray comprend

- **Repère :** 6 III, « Le frère de Yoon », lignes 12224–12234 ; échos
  conservés en 5 VIII, 11464–11468, et 6 I, 12042–12046.
- **Nature : style / clarification.**

**AVANT**

```text
Zio sourit avant de s'approcher de Ray.

— Comment vas-tu ?

— Très bien… Et toi ?

— Pas de quoi me plaindre.

Ray demeura silencieux quelques instants.

Comment Hasol avait-elle pu savoir que Zio participerait à cette expédition ?
```

**APRÈS PROPOSÉ**

```text
Zio sourit avant de s'approcher de Ray.

— Comment vas-tu ?

— Très bien… Et toi ?

— Pas de quoi me plaindre.

Ray demeura silencieux. Hasol avait annoncé la venue de Zio sans même lui avoir parlé. Et le voici, appelé par le directeur, comme il venait de l'expliquer à Yoon.

Comment avait-elle pu le savoir ?
```

**Intention d’auteur.** Je garde les trois occurrences de « Tu participes aussi
à l’expédition ? » et la réponse du directeur : la scène vécue, son retour
dans le rêve et sa réalisation ne remplissent pas la même fonction. Je fais
porter l’accent nouveau sur Ray, qui rapproche ce qu’il entend de l’annonce
d’Hasol en 6 II, 12150–12158. Je prépare ainsi son rappel explicite en 7 IV,
13752–13760, sans lui donner l’explication des cauchemars avant sa confidence.

**Invariants.** Même arrivée, même dialogue de retrouvailles, même appel du
directeur ; Hasol absente de ce raid ; Ray ne découvre aucun mécanisme magique.
Le rêve unique et l’arc du petit cousin sont conservés.

### B02 — Supprimer un second mouvement impossible du petit cousin

- **Repère :** 5 XII, lignes 11902–11910.
- **Nature : style / cohérence gestuelle**, pas suppression de sa parole.

**AVANT**

```text
— Samia est restée derrière pour nous laisser le temps de fuir…

Il baissa les yeux.

— Elle m'avait promis de m'apprendre à tirer à l'arc.

Il baissa les yeux.

— J'ai perdu le mien.
```

**APRÈS PROPOSÉ**

```text
— Samia est restée derrière pour nous laisser le temps de fuir…

Il baissa les yeux.

— Elle m'avait promis de m'apprendre à tirer à l'arc. J'ai perdu le mien.
```

**Intention d’auteur.** Je retire le second « Il baissa les yeux » : aucun
mouvement intermédiaire ne permet de baisser de nouveau le regard. Je réunis
les deux dernières phrases dans le même tour de parole pour qu’elles restent
clairement attribuées au petit cousin, sans ajouter un sanglot ni une réaction.

**Invariants.** Promesse de Samia, arc perdu, sauvetage de la famille, lettre,
pots cassés et poules effrayées inchangés ; aucune coupe de l’arc du cousin.

### B03 — Donner une tournure plus soignée à l’aveu d’Orven

- **Repère :** 7 XV, « Un atelier silencieux », ligne 15036.
- **Nature : style / registre de langue.** L’indicatif après « il semblerait
  que » n’est pas traité ici comme une faute absolue dans toute situation.

**AVANT**

```text
— Il semblerait que tu avais raison.
```

**APRÈS PROPOSÉ**

```text
— Tu avais raison, semble-t-il.
```

**Intention d’auteur.** Je conserve l’imparfait, qui renvoie au conseil de
repos antérieur, et l’atténuation d’Orven. Je déplace simplement « semble-t-il »
pour éviter une construction qui accroche à cet instant fragile.

**Invariants.** Orven reconnaît le conseil d’Hasol ; son sourire tenté et sa
réplique sur le repos restent à leur place. Aucun diagnostic ajouté.

### B04 — Relier les heures de veille à l’absence d’amélioration

- **Repère :** 7 XV, lignes 15082–15088 ; contexte antérieur 7 XIII,
  14748–14750, toux persistante depuis plus d’un mois.
- **Nature : style / clarification temporelle.**

**AVANT**

```text
Hasol tenta de sourire.

Elle resta auprès de lui une bonne partie de la journée.

Mais son état ne s'améliora pas.

En fin d'après-midi, Orven finit par s'endormir.
```

**APRÈS PROPOSÉ**

```text
Hasol tenta de sourire.

Elle resta auprès de lui une bonne partie de la journée. Les heures passaient sans que son état s'améliore.

En fin d'après-midi, Orven finit par s'endormir.
```

**Intention d’auteur.** Je donne une durée à l’attente déjà racontée, au lieu
de juxtaposer présence et résultat. Je m’appuie sur les étapes existantes :
toux ancienne, mauvaise nuit, respiration difficile, journée sans amélioration,
puis annonce du décès. Je ne transforme pas cette liaison de rythme en
explication médicale de l’échec du soigneur.

**Invariants.** Même durée approximative, même présence d’Hasol, mêmes soins
tentés et même issue. Aucune maladie nommée, aucun symptôme supplémentaire,
aucun stade clinique ni limite des pouvoirs des soigneurs inventés.

### B05 — Rendre explicite le « à temps » du remède validé

- **Repère :** 7 XVI, « Une simple infusion », lignes 15170–15174.
- **Nature : clarification**, fondée sur DEC-206 et le suivi d’Hasol dans
  `lore/personnages.md`, ligne 197.

**AVANT**

```text
— Il toussait ?

— Oui… Pourquoi ?

— Mais pourquoi ne m'en as-tu pas parlé ? Une simple infusion aurait suffi à le soigner !
```

**APRÈS PROPOSÉ**

```text
— Il toussait ?

— Oui… Pourquoi ?

— Mais pourquoi ne m'en as-tu pas parlé ? Une simple infusion, donnée à temps, aurait suffi à le soigner !
```

**Intention d’auteur.** Je maintiens le drame du remède suffisant, expressément
validé, tout en rappelant que sa suffisance dépendait du moment où il aurait
été donné. Je ne remplace ni cette infusion par un traitement complexe ni le
regret d’Iseria par une leçon médicale. La colère d’Hasol reste son jugement
sur elle-même, pas un verdict objectif du narrateur.

**Invariants.** Visites négligées pendant les préparatifs du mariage, toux
connue d’Hasol, décès, étreinte et retour préservés ; guérison d’Orven au 8
toujours effective. **À arbitrer séparément :** la réplique ne suffit pas à
expliquer comment Iseria reconnaît précisément ce qui aurait soigné Orven.
Je ne lui invente ni examen antérieur, ni message du soigneur, ni diagnostic,
ni souvenir médical de la première vie. Cette proposition précise seulement
la temporalité déjà canonique ; elle ne prétend pas résoudre ce fondement.

### B06 — Séparer le libellé de la saisie et son interprétation politique

- **Repères :** 8 VII, ligne 15883, puis 8 VIII, ligne 16005.
- **Nature : clarification du savoir d’Hasol.** DEC-216 et
  `lore/personnages.md`, ligne 95, maintiennent la saisie punitive et
  l’information apportée par Carmela.

**AVANT — extrait 1 (15883)**

```text
*Pourquoi l'empereur s'intéresserait-il à l'atelier de maître Orven ?*
```

**APRÈS PROPOSÉ — extrait 1**

```text
*Un ordre impérial… Pourquoi s'intéresser à l'atelier de maître Orven ?*
```

**AVANT — extrait 2 (16005)**

```text
— Un impôt impayé. Il a dû cesser de travailler quelque temps à cause de ses problèmes de santé. Mais ce que je ne comprends pas, c'est que la saisie a été ordonnée par l'empereur lui-même !
```

**APRÈS PROPOSÉ — extrait 2**

```text
— Un impôt impayé. Il a dû cesser de travailler quelque temps à cause de ses problèmes de santé. Mais l'avis porte la mention « Par ordre impérial ». Pourquoi l'empereur s'intéresserait-il à son atelier ?
```

**Intention d’auteur.** Je distingue ce qu’Hasol a lu de ce qu’elle cherche à
comprendre. Son soupçon reste formulé comme une question ; Carmela lui donne
ensuite l’explication politique. Je conserve donc « Il sait parfaitement à
quel point cet atelier compte pour toi. C’est sa manière de se venger »
(16033), ainsi que le refus des rencontres matrimoniales et les démarches
infructueuses. Je n’affaiblis pas un fait canonique pour fabriquer du mystère.

**Invariants.** Avis intégral inchangé, impôt réellement impayé, ordre impérial,
vengeance établie par Carmela, saisie définitive et retraite d’Orven conservés.
Aucun informateur, canal d’enquête, texte juridique ou levier de pression
nouveau. La manière dont Carmela connaît ces intentions reste hors de la
retouche : je ne fabrique pas une preuve documentaire pour sa certitude.

### B07 — Raccourcir l’auto-interrogatoire sans détourner le deuil de Samia

- **Repère :** 8 XII, « Une profonde colère », lignes 16531–16547 ; réplique
  de Samia à préserver intégralement en 16473.
- **Nature : style / équilibre des points de vue.**

**AVANT**

```text
Hasol récupéra le mouchoir.

Elle aurait tellement aimé lui expliquer.

Mais que pouvait-elle bien lui dire ?

Que son père était apparu dans l'un de ses cauchemars ?

Qu'elle aurait peut-être pu empêcher sa mort ?

Hasol passa doucement ses bras autour de son amie.

— Je suis vraiment désolée, Samia…

Samia posa sa tête contre son épaule.

Les deux jeunes femmes restèrent ainsi de longues minutes.
```

**APRÈS PROPOSÉ**

```text
Hasol récupéra le mouchoir. Elle aurait tellement aimé lui expliquer son cauchemar, et cette pensée qui la rongeait : elle aurait peut-être pu empêcher la mort de Zéphyr.

Mais que pouvait-elle bien lui dire ?

Elle passa doucement ses bras autour de son amie.

— Je suis vraiment désolée, Samia…

Samia posa sa tête contre son épaule.

Les deux jeunes femmes restèrent ainsi de longues minutes.
```

**Intention d’auteur.** Je resserre trois questions successives en une pensée
et une hésitation. Je laisse ainsi revenir plus vite le geste partagé,
sans retirer la culpabilité d’Hasol. Samia garde sa colère, son constat
« J’aurais simplement voulu qu’il rentre à la maison ! », sa question sur
la dernière rencontre, son mouchoir offert et sa manière de chercher appui.
Elle ne devient ni la consolatrice attitrée d’Hasol ni une endeuillée à qui
le récit dicterait de pleurer.

**Invariants.** Morsure jusqu’au sang et mouchoir inchangés en amont ; émotion
ressentie sans explication, silence d’Hasol sur ses cauchemars, mort de Zéphyr,
colère de Samia et absence de retour temporel à ce moment préservés. Le
« peut-être » maintient une culpabilité subjective, pas un sauvetage garanti.

### Réserves et passages volontairement conservés — lot B

- **Âge en 7 V, 13836–13842 : À DÉFINIR si une précision chiffrée est souhaitée.**
  « Quel âge as-tu ? » / « Hasol lui répondit » masque le repère au lecteur,
  mais je ne remplace pas cette réponse par un âge déduit d’une grille
  historique : DEC-206 laisse la sauvegarde exacte non chiffrée. Je conserve
  ici le passage. Il faut d’abord arbitrer l’âge dans cette scène si l’auteur
  veut l’expliciter ; un nombre entre crochets ne serait pas une réplique
  prête à lire. Ce point n’est pas présenté comme une correction achevée.
- **Années vivantes :** je ne propose pas de remplacer les scènes domestiques
  par des bilans de progression. Livres et recherches avec Ray, tissus du
  mariage, apprentissage du métier et plaisirs partagés restent hors coupe.
  L’économie de B01 et B07 porte sur l’accent et les questions, pas sur les
  vies heureuses ou les objets qui les rendent concrètes.
- **Orven :** je conserve les outils et registres sauvés de l’atelier (8 VII,
  15909), son souvenir de son épouse et son choix de retraite (8 IX,
  16111–16159), puis les outils délaissés dans leur caisse et les visites
  (8 XIII, 16587–16603). Je ne répare pas cette perte par l’argent d’Hasol :
  guérir et survivre ne rendent pas l’ancien atelier ni la vie qui s’y tenait.
- **Causalités laissées ouvertes :** B04–B05 ne donnent pas un diagnostic à
  Orven ni une explication nouvelle au savoir d’Iseria. B06 ne crée aucun
  circuit de renseignement impérial. Les secrets du III restent des secrets.
- **Couverture réelle :** retouches ciblées des passages critiques des
  chapitres 5–8 et lecture de leurs contextes utiles ; pas certification
  exhaustive de chaque ligne, des données LitRPG ou de toute la chronologie.

## C — Chapitres 9 à 12

### Portée du lot C

Les neuf entrées C01–C09 sont des **PROPOSITIONS non validées et non appliquées**.
Les lignes renvoient au manuscrit II dont l’empreinte est indiquée plus haut,
pas aux archives mobiles. Chaque bloc AVANT est un extrait continu, borné et
exact ; seul ce bloc serait remplacé si l’auteur retenait l’entrée.
Relecture ciblée des contextes des chapitres 9–12, et non certification intégrale
de leur langue. Références de continuité consultées : AGENTS.md entier et
`lore/decisions.md`, DEC-231–234 et DEC-237–238. Les réserves de placement anciennes
de ces décisions ne remplacent pas les consignes prioritaires actuelles.

### C01 — Garder l’indice géographique, éviter de le commenter deux fois

**Repère :** chapitre 9, I « Pas mon père », lignes 17013–17017.
**Nature :** style — resserrement. **Statut : PROPOSITION.**

**AVANT**

```text
Elle se remémora la conversation entre son père et Elric.

*Les monts de Valdren !*

Heureusement que monsieur Arowell était apparu dans son cauchemar. Sans cette conversation, elle n'aurait jamais su dans quelles montagnes son père allait perdre la vie.
```

**APRÈS PROPOSÉ**

```text
Elle se remémora la conversation entre son père et Elric.

*Les monts de Valdren !*

Sans monsieur Arowell, elle n'aurait pas su dans quel massif son père comptait se rendre.
```

**Intention d’auteur :** je garde le déclic précis qui permet à Hasol d’agir,
mais je ne réannonce pas la mort que le cauchemar vient de montrer. Je préfère
terminer sur la destination identifiée plutôt que sur l’explication de l’indice,
sans suggérer qu’Hasol doit déjà rechercher son père dans les montagnes.
**Invariants :** même rêve, même conversation, même massif identifié ; aucune
connaissance supplémentaire, aucun changement du départ ni du sauvetage.

### C02 — Faire entendre l’incrédulité de Yoon sans multiplier les exclamations

**Repère :** chapitre 10, IX « Quarante-quatre cercles », lignes 20458–20474.
**Nature :** style — voix et rythme. **Statut : PROPOSITION.**

**AVANT**

```text
Yoon resta bouche bée.

— Quarante-quatre cercles ?! Plus de cent mille points de vie ?! Mais quand est-ce que tu vas t'arrêter ?

— Pourquoi devrais-je m'arrêter ? répondit Hasol en riant.

Ray examina attentivement sa fiche.

— Vingt-deux mille quatre cent trente points de Puissance arcanique… Et huit cent onze de Vitesse !

— Pas mal, hein ?

Yoon secoua la tête.

— Et dire que le Système considère toujours que tu as une classe de soutien…

Hasol éclata de rire.
```

**APRÈS PROPOSÉ**

```text
Yoon relut la fiche.

— Quarante-quatre cercles… Plus de cent mille points de vie. Tu comptes t'arrêter un jour ?

— Je n'en vois pas la raison, répondit Hasol en riant.

Ray se pencha à son tour sur les caractéristiques.

— Vingt-deux mille quatre cent trente points de Puissance arcanique… Et huit cent onze de Vitesse !

— Pas mal, hein ?

Yoon secoua la tête.

— C'est le mot « soutien » que je vais finir par ne plus comprendre.

Hasol éclata de rire.
```

**Intention d’auteur :** je laisse Ray compter et Hasol savourer son travail ;
je donne à Yoon une ironie plus sèche pour que leurs trois voix ne manifestent
pas le même émerveillement. Je conserve la joie, pas une humiliation d’Hasol.
**Invariants :** 44 cercles, plus de 100 000 PV, PA 22 430, Vitesse 811 et classe
de soutien inchangés ; aucune fenêtre ni donnée d’équipement touchée. La
discussion suivante et le refus de remplacer les cadeaux paternels restent.

### C03 — Laisser Zio reconnaître son erreur au lieu de la redémontrer

**Repère :** chapitre 10, XX « Un nouvel échec », lignes 22026–22034 ; préparation
relue en XIX, 21816–21880, notamment l’attaque qui ne menaçait pas Yoon.
**Nature :** style et clarification de la responsabilité. **Statut : PROPOSITION.**

**AVANT**

```text
Zio consulta ses réserves de Mana.

Il avait épuisé ses dernières ressources en protégeant les chasseurs blessés, mais surtout sa sœur. À plusieurs reprises, il avait utilisé ses compétences de protection alors qu'elle n'était pas directement menacée.

Sa tendance à vouloir la protéger de manière excessive avait fini par lui coûter le Mana nécessaire à l'activation de son ultime compétence.

Il serra les dents.

— Si seulement j'avais été plus raisonnable…
```

**APRÈS PROPOSÉ**

```text
Zio consulta ses réserves de Mana.

Il revit les chasseurs blessés sous la lumière du démon, puis Yoon, hors de portée d'une attaque devant laquelle il avait pourtant dressé son rempart.

Il serra les dents.

— J'aurais dû t'écouter, Ray…
```

**Intention d’auteur :** je fais revenir un geste précis déjà montré et
l’avertissement déjà prononcé, plutôt que d’énoncer deux fois la leçon. Je
distingue le secours nécessaire aux blessés de la surprotection de Yoon :
toutes ses interventions ne sont pas des erreurs.
**Invariants :** les scènes de XIX, y compris les ressources dépensées à tort,
restent intactes. Dernier Rempart est réglé à **3 % conservés**, échoue faute de
Mana et **ne consomme aucun PV** ; l’attaque ultérieure cause l’état critique.
Aucun coût numérique, nouvelle cause ou efficacité garantie du sort ajouté.
L’offensive et la responsabilité d’Hasol dans la suite ne sont pas déplacées
sur Zio par cette retouche (DEC-237).

### C04 — Donner à l’artisane un émerveillement plus personnel

**Repère :** chapitre 11, IX « Une autre Astrale », lignes 23202–23218.
**Nature :** style — variation du dialogue d’équipement. **Statut : PROPOSITION.**

**AVANT**

```text
— Oh là là…

Hasol se rapprocha de Ténébria pour examiner plus attentivement son équipement.

— Vingt-deux runes légendaires, toutes à six étoiles et toutes à +15 ! Mais tu te rends compte de la valeur de ton équipement ?!

— Je suppose qu'elle est assez élevée.

— Assez élevée ?!

Hasol se tourna vers Samia.

— Tu as vu ses runes ?!

— Oui, Hasol.

Samia connaissait suffisamment son amie pour savoir qu'elles risquaient de passer une bonne partie de l'après-midi à parler d'artisanat runique.
```

**APRÈS PROPOSÉ**

```text
Hasol se rapprocha de Ténébria pour examiner son équipement.

— Vingt-deux runes légendaires, toutes à six étoiles et toutes à +15… Je crois que je pourrais passer l'après-midi à les regarder.

— Elles ont tant de valeur ?

— Énormément.

Hasol se tourna vers Samia.

— Je vais essayer de faire vite.

— Je ne te crois pas, répondit Samia.
```

**Intention d’auteur :** je garde l’enthousiasme professionnel d’Hasol et le
recul de Samia, mais je remplace la surenchère d’exclamations par une petite
complicité. Ténébria reste étrangère à l’estimation de ce qu’on lui fournit.
**Invariants :** 22 runes légendaires, orange selon les références, toutes 6★
et +15 ; leur provenance imposée, les ensembles et les valeurs ne changent pas.
La suite sur l’absence de choix de Ténébria et son premier rire reste intacte.

### C05 — Faire participer Yoon à la scène plutôt qu’étiqueter les passionnés

**Repère :** chapitre 11, XIII « Je te fais confiance, Hasol », lignes
23562–23572. **Nature :** style — humour. **Statut : PROPOSITION.**

**AVANT**

```text
Yoon contempla Ray, puis Hasol.

— Oh non… Ils sont trois, maintenant !

— Trois quoi ? demanda Hasol.

— Trois passionnés de caractéristiques ! On ne va plus jamais réussir à avoir une conversation normale !

Hasol et Ray éclatèrent de rire.

Ténébria esquissa un léger sourire.
```

**APRÈS PROPOSÉ**

```text
Yoon contempla Ray, puis Hasol.

— Je vous préviens : si nous devons examiner une autre fiche, je m'assieds.

— Nous avons presque fini, assura Hasol.

— C'est ce que vous dites toujours.

Hasol et Ray éclatèrent de rire.

Ténébria esquissa un léger sourire.
```

**Intention d’auteur :** je conserve la taquinerie de Yoon tout en évitant de
nommer encore les « passionnés » après les conversations précédentes. Je
préserve le sourire discret de Ténébria, sans ajouter un nouvel éclat de rire.
**Invariants :** chiffres et compétences exposés avant cet extrait inchangés ;
Samia reprend aussitôt la préparation du raid, répartition entre groupes et
confiance mutuelle conservées. Aucune exclusion affective de Yoon ou Samia.

### C06 — Après le combat, faire porter le dialogue sur la perte

**Repère :** chapitre 11, XXVI « Une victoire amère », lignes 24781–24797 ;
combat et explication initiale relus en XXV, 24645–24729.
**Nature :** style — réduction d’une redite explicative. **Statut : PROPOSITION.**

**AVANT**

```text
— Je l'ai trouvé beaucoup plus facile que le Démon stellaire.

Ray rejoignit les deux jeunes femmes.

— Il était surtout bien plus adapté à ta manière de combattre.

— Pourtant, ils étaient tous les deux de niveau soixante-dix…

— Le niveau d'un adversaire ne suffit pas à déterminer les difficultés qu'un chasseur rencontrera face à lui.

Hasol baissa les yeux.

— Ténébria était beaucoup plus puissante que moi à distance. Mais face à celui-ci, elle ne pouvait même pas utiliser correctement ses compétences…

Samia acquiesça.

— Les circonstances de son affrontement lui étaient particulièrement défavorables.
```

**APRÈS PROPOSÉ**

```text
— Je l'ai trouvé beaucoup plus facile que le Démon stellaire.

Ray rejoignit les deux jeunes femmes.

— Il venait à ta rencontre. Tu n'avais plus à le poursuivre.

— Pourtant, ils étaient tous les deux de niveau soixante-dix…

Hasol baissa les yeux.

— Ténébria était beaucoup plus puissante que moi à distance. Mais face à celui-ci, elle ne pouvait même pas utiliser correctement ses compétences…

Samia acquiesça sans rien ajouter.
```

**Intention d’auteur :** je laisse Ray constater concrètement ce que le lecteur
vient de voir, sans lui faire donner un cours sur les niveaux. Le silence de
Samia laisse la comparaison déboucher sur le regret plutôt que sur une
troisième formulation de la même règle.
**Invariants :** deux boss niveau 70, spécialités respectives inchangées ;
XXV reste la présentation complète de l’avantage du corps à corps. Démon
spectral, mort de Ténébria, raid de fermeture, coopération et victoire sont
intégralement conservés, ainsi que l’absence de satisfaction d’Hasol (DEC-231).

### C07 — Chez Iseria, ne pas refaire le compte rendu tactique

**Repère :** chapitre 11, XXVII « Quelle terrible injustice… », lignes
24825–24829. **Nature :** style — transition vers le deuil. **Statut : PROPOSITION.**

**AVANT**

```text
— C'est étrange… J'ai trouvé ce boss bien plus facile à affronter que le Démon stellaire. Pourtant, ils étaient tous les deux de niveau soixante-dix.

— Leurs compétences étaient différentes ?

— Complètement ! Celui-ci pouvait se téléporter directement auprès de ses adversaires. C'était particulièrement dangereux pour les mages, mais pour moi, ce n'était pas vraiment un problème. Je combats déjà au corps à corps.
```

**APRÈS PROPOSÉ**

```text
— Je pensais être soulagée en rentrant…

— Qu'est-ce qui te tourmente, ma chérie ?

— Ce démon venait droit sur nous. À l'épée, je pouvais lui répondre. Pour une mage, c'était autre chose…
```

**Intention d’auteur :** je transforme la troisième explication distance/corps
à corps en difficulté à dire le deuil. Je garde assez de contraste tactique
pour que la réflexion ultérieure d’Iseria sur les deux raids reste intelligible.
**Invariants :** la suite immédiate annonce la chasseuse morte ; « Ténébria »
reste nommé à 24837, et c’est ce nom qui fige Iseria à 24839. Ni parenté révélée
à Hasol, ni souvenir de la première vie, ni nouveau savoir d’Iseria ajouté.
Les sanglots, l’injustice, les deux étreintes et les carillons restent.

### C08 — La parenté approfondit le chagrin, elle ne le crée pas

**Repère :** chapitre 12, V « Ma chère Ténébria », lignes 25406–25410.
**Nature :** clarification affective. **Statut : PROPOSITION.**

**AVANT**

```text
Elle comprenait enfin pourquoi la disparition de Ténébria l'avait autant affectée.

Cette étrange impression d'avoir perdu une personne essentielle à sa vie n'était pas sans fondement.

Elle avait perdu sa propre sœur.
```

**APRÈS PROPOSÉ**

```text
Elle repensa à leur promesse de combattre ensemble de nouveau, puis aux larmes de sa mère.

À ce chagrin s'ajoutait désormais tout ce qu'elles n'avaient pas vécu ensemble.

Elle avait perdu sa propre sœur.
```

**Intention d’auteur :** je veux que leur rencontre ait sa valeur avant la
révélation biologique. Je relie la douleur déjà vécue à une nouvelle perte,
celle des années de sœur dont Hasol ignorait l’existence, sans expliquer son
affection par le seul sang.
**Invariants :** reconnaissance familiale, première lettre, 38 enveloppes,
notification et déclenchement de Croissance Astrea placés exactement comme
avant ; aucun souvenir conjugal ou prémonitoire ajouté. Hasol ne lit toujours
pas les 37 autres lettres (DEC-232).

### C09 — Garder « mamie », donner une direction à la colère adulte

**Repère :** chapitre 11, VI « Une interdiction de trop », lignes 22636–22640.
**Nature :** style — voix familiale en contexte politique. **Statut : PROPOSITION.**

**AVANT**

```text
L'Arcaniste croisa les bras.

— Il commence sérieusement à m'énerver, celui-là ! Je vais voir mamie ! Cette fois, il va m'entendre !

Hasol récupéra précipitamment ses affaires avant de quitter la pièce.
```

**APRÈS PROPOSÉ**

```text
L'Arcaniste croisa les bras.

— Elle souhaite nous rencontrer et il le lui interdit… Je vais voir mamie. Je ne veux pas en rester là.

Hasol récupéra ses affaires et quitta la pièce.
```

**Intention d’auteur :** je garde l’appellation affective, qui appartient à
Hasol, mais je centre sa colère sur le désir refusé à Ténébria. Je ne cherche
pas à la vieillir artificiellement en supprimant toute spontanéité familiale.
**Invariants :** Zio reste impuissant devant l’interdiction ; Hasol consulte
Carmela, dont l’intervention demeure l’événement suivant. Aucun droit,
autorisation ou succès politique nouveau n’est promis par cette réplique.

### Réserves du lot C — Ne pas combler les ellipses par une invention

#### Accès au château : fondement à arbitrer, pas solution rédigée

**Statut : À DÉFINIR pour une éventuelle précision ; aucune correction appliquée.**
Les passages suivants sont relus ensemble :

- 11 VI, 22630 : « Les restrictions qui lui sont imposées par l'empereur ne lui
  permettent pas de vous rencontrer. »
- 11 VII, 22692 : « Carmela se rendit auprès de Ténébria sans en informer son fils. »
- 11 XIII, 23526 : « Carmela leur avait permis de retrouver discrètement Ténébria
  au château afin de préparer leur intervention. »
- 11 XIV, 23634 : « Le jour du raid, Carmela s'assura personnellement que Ténébria
  puisse quitter le château sans avoir à se soumettre aux contrôles de sécurité
  habituels. »
- 12 VI, 25442 : « Elle se rendit au château et parvint à rejoindre discrètement
  les appartements de Ténébria. »

Je conserve l’intervention explicite de Carmela au 11 : la rencontre n’est pas
présentée comme une réussite sans aucun relais. En revanche, ces phrases ne
donnent ni la procédure permettant d’écarter les contrôles ni le fondement de
l’accès autonome d’Hasol au 12. Remplacer « parvint » par un verbe plus assuré
ne résoudrait rien. **Arbitrage à demander :** l’auteur veut-il conserver ces
ellipses, ou préciser lui-même comment ces accès réussissent malgré les
restrictions ? Je ne propose ni complice, ni permission de sécurité, ni pouvoir
d’invisibilité, ni droit général attaché au rang de Carmela. C09 améliore la
motivation d’Hasol, pas cette causalité politique.

#### Divination au 12 XI : limite volontaire à préserver

**Repère :** 26046, phrase exacte :

```text
Armin lui raconta alors la divination d'Iseria, lui expliquant l'importance que la famille impériale accordait à leur descendance.
```

**Statut : limite volontaire conservée ; placement détaillé À DÉFINIR si
l’auteur souhaite le modifier.** Je ne développe pas cette ellipse en récit
de prophétie. DEC-234 réservait historiquement le détail au 13 ; les consignes
prioritaires actuelles ne permettent pas de le réintroduire au 12 ou dans le
13 final. Son développement relève des révélations ultérieures du 16 et des
secrets du III, selon leurs périmètres respectifs. L’absence de détail ici
n’autorise surtout pas à dévoiler Vision, la classe réelle d’Iseria ou les
origines du pouvoir. Je garde la colère de Ténébria et le motif général déjà
énoncé : la famille impériale voulait l’enfant annoncé sous son autorité.

#### Tendresse, puissance et responsabilité : choix de conservation

Je ne traite pas « mamie », les réprimandes familiales ou « Ça, c'est bien mon
papa ! » (12 XIII, 26239) comme des fautes d’âge. Dans la chambre conservée,
cette dernière réplique témoigne de l’affection et laisse place à la question
de Ténébria sur les années perdues : je la garde. Je ne diminue pas davantage
les fiches de puissance pour rendre les dialogues plus sobres : C02 et C04
modifient les voix, pas les gains ni les données. Au 10, les blessés ont bien
besoin de protection ; l’excès vise certains gestes envers Yoon, pas le secours
en général. Au 11, le regret d’Hasol ne devient pas une preuve qu’elle serait
responsable de l’épreuve imposée à Ténébria par l’empereur.

## D — Chapitres 13 à 16

### Couverture, diagnostic et statut du lot D

**D01–D10 : PROPOSITIONS, non validées et non appliquées.** Une seule faute
de langue certaine est isolée ; les autres entrées sont des choix de style ou
de clarification soumis à l’auteur, pas des corrections obligatoires.

Lecture intégrale des chapitres 13–16, lignes source 26431–32003 : 69 sections
(18 / 12 / 21 / 18). Les images et leurs transcriptions ne sont pas comptées
comme répétitions ; le contenu utile des quatre notifications finales est lu
une seule fois. Cette couverture ne vaut pas certification orthographique
exhaustive. Les contextes des propositions ont été relus sur la source dont
l’empreinte est indiquée plus haut ; les lignes ci-dessous concernent cette
source, pas la numérotation du présent document.

Références de continuité consultées : guide courant et guide global, section
writer ; `lore/decisions.md`, DEC-248–252. Ces décisions récentes priment les
anciens plans : libération de Zio contre maintien du titre et des obligations,
mariage imposé avec Raven Morte, traumatisme durable de Samia, rétablissement
de Zio puis enseignement choisi, souvenirs propres aux deux sœurs sans
omniscience ni explication ajoutée de la compétence de Ténébria.

**Réponse d’auteur au diagnostic :** je veux conserver le mouvement propre à
cette fin du II : la puissance ne garantit pas la liberté, un bonheur retrouvé
n’efface pas la souffrance des autres, et les retours accumulent des vies
réellement vécues. Je propose de retirer des commentaires redondants plutôt
que des drames, et de rendre les risques déjà présents plus perceptibles plutôt
que d’inventer une solution politique ou médicale.

### D01 — Accord dans la réplique de Zio

- **Repère :** chapitre 15, X « Un rendez-vous très attendu », ligne 29313.
- **Nature : faute de langue certaine. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je corrige l’accord avec « m’ », qui désigne Zio,
  sans modifier sa plaisanterie ni sa relation avec Hasol.
- **Invariants :** locuteur, destinataire, retard d’Hasol et tonalité inchangés.

**AVANT — extrait exact complet, ligne 29313**

```text
— Je commençais à me demander si tu m'avais oubliée.
```

**APRÈS PROPOSÉ**

```text
— Je commençais à me demander si tu m'avais oublié.
```

### D02 — Laisser la réplique porter la compréhension de Ténébria

- **Repère :** chapitre 13, VII « Deux prisonniers de la même autorité »,
  lignes 26895–26901 ; contexte relu depuis les paroles de Zio, ligne 26887.
- **Nature : style, exposition émotionnelle. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je garde le parallèle entre les deux fratries, mais
  je n’annonce plus deux fois que Ténébria comprend avant qu’elle le dise.
  Je veux que sa réplique achève elle-même le renversement de son jugement.
- **Invariants :** son ancien malentendu, le souhait de Zio de rejoindre Yoon,
  les retrouvailles avec Hasol, la responsabilité de l’empereur et les excuses
  qui suivent sont conservés. Ténébria n’est pas rendue coupable des contraintes.

**AVANT — extrait exact complet, lignes 26895–26901**

```text
Elle en comprenait désormais la véritable raison.

Sans le savoir, elle avait été l'obstacle qui l'empêchait de vivre auprès de sa propre sœur.

Elle comprenait d'autant mieux sa frustration maintenant qu'elle avait elle-même retrouvé Hasol.

— Finalement… Nous étions tous les deux prisonniers de ses décisions.
```

**APRÈS PROPOSÉ**

```text
Depuis qu'elle avait retrouvé Hasol, Ténébria savait ce que représentait pour Zio le temps qu'il n'avait pas pu passer auprès de Yoon.

— Finalement… Nous étions tous les deux prisonniers de ses décisions.
```

### D03 — Faire sentir le risque de l’accord sans annoncer le mariage

- **Repère :** chapitre 15, III « Un accord avec l'empereur », lignes
  28917–28929 ; conditions relues aux lignes 28901–28915.
- **Nature : clarification dramatique et style. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je donne un contenu à l’hésitation déjà écrite :
  Ténébria obtient la liberté de Zio sans rompre ses propres engagements.
  Je remplace le bilan triomphal trop absolu par la coexistence de sa victoire
  et de cette limite. Elle ne prévoit pas encore l’usage matrimonial du titre.
- **Invariants :** aucune clause, garantie, contrepartie ou institution ajoutée ;
  menace de révéler origines et sévices, titre, obligations, résidence auprès
  des parents et libération restent exactement les conditions de la scène.
  La réserve de Carmela demeure, sans lui inventer un plan ou un veto.

**AVANT — extrait exact complet, lignes 28917–28929**

```text
Ténébria hésita quelques instants.

— Dans ce cas, nous avons un accord.

Carmela contempla sa petite-fille.

Elle aurait préféré que Ténébria n'accepte aucun nouvel engagement envers la famille impériale.

Cependant, elle savait à quel point cette dernière tenait à obtenir la libération du Gardien.

Pour la première fois, Ténébria venait de contraindre l'empereur à céder sans avoir eu besoin d'utiliser sa puissance.

Elle avait découvert l'une de ses plus grandes faiblesses.
```

**APRÈS PROPOSÉ**

```text
Ténébria hésita quelques instants. Zio serait libre ; elle conserverait les obligations de son titre. L'empereur lui permettait néanmoins de continuer à vivre auprès de ses parents.

— Dans ce cas, nous avons un accord.

Carmela contempla sa petite-fille.

Elle aurait préféré que Ténébria n'accepte aucun nouvel engagement envers la famille impériale.

Cependant, elle savait à quel point cette dernière tenait à obtenir la libération du Gardien.

Pour la première fois, Ténébria venait de contraindre l'empereur à céder sans avoir eu besoin d'utiliser sa puissance. Mais elle restait officiellement une princesse de l'Empire.
```

### D04 — Faire revenir les mots de l’accord au moment du piège

- **Repère :** chapitre 15, XV « Les obligations d'une princesse », ligne
  29763 ; échange relu aux lignes 29749–29781.
- **Nature : clarification et focalisation. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je remplace l’étiquette « piège » par les mots
  mêmes que Ténébria vient d’entendre. Le lecteur voit ainsi comment l’accord
  obtenu pour Zio est retourné contre elle, sans une explication juridique.
- **Invariants :** elle comprend cet usage maintenant, pas au chapitre III ;
  aucune portée nouvelle n’est donnée au titre. Sa protestation, la menace
  ultérieure contre Ray et le rappel de Zio restent inchangés.

**AVANT — extrait exact complet, ligne 29763**

```text
Ténébria comprit immédiatement le piège dans lequel elle s'était enfermée.
```

**APRÈS PROPOSÉ**

```text
Assumer les obligations de son titre. Elle avait accepté ces mots pour libérer Zio ; l'empereur les lui opposait maintenant pour lui imposer un époux.
```

### D05 — Garder la taquinerie familiale sans reconduire la pression impériale

- **Repère :** chapitre 15, XII « Il n'y a pas que Ray », lignes 29513–29523.
- **Nature : style, voix adultes et tonalité. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je conserve la mère malicieuse et les filles qui
  protestent, mais je laisse à Iseria le dernier mot sur son propre espoir,
  pas sur une échéance reproductive imposée à ses filles. Je veux que la
  chaleur de cette famille se distingue sans ambiguïté de la cour.
- **Invariants :** trente-quatre et trente-huit ans, souhait de devenir
  grand-mère, gêne de Ténébria, liberté de prendre leur temps, rires et
  intervention d’Armin ensuite préservés ; aucune naissance ou union promise.

**AVANT — extrait exact complet, lignes 29513–29523**

```text
— Ma chérie, tu as trente-quatre ans et ta sœur en a trente-huit. Vous n'avez plus vraiment le temps de passer de longues années à flirter !

Ténébria rougit légèrement.

— Je ne pensais pas avoir à subir une telle pression en venant vivre auprès de vous…

— Oh, ne t'inquiète pas, ma chérie. Je plaisante ! Vous êtes parfaitement libres de prendre votre temps.

Iseria marqua une courte pause avant d'ajouter avec un sourire malicieux :

— Mais pas trop quand même, la nature n'attend pas !
```

**APRÈS PROPOSÉ**

```text
— Ma chérie, tu as trente-quatre ans et ta sœur en a trente-huit. Je peux bien vous taquiner un peu !

Ténébria rougit légèrement.

— Je ne pensais pas avoir à subir un tel interrogatoire en venant vivre auprès de vous…

— Oh, ne t'inquiète pas, ma chérie. Je plaisante ! Vous êtes parfaitement libres de prendre votre temps.

Iseria marqua une courte pause avant d'ajouter avec un sourire malicieux :

— Je ne vais tout de même pas m'interdire d'espérer !
```

### D06 — Rendre à Samia le récit de son impuissance

- **Repère :** chapitre 16, II « Une amie oubliée », lignes 30503–30507 ;
  gestes, verre et récit de la dague relus en II–III.
- **Nature : style, voix et exposition. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je fais passer le bilan tactique général dans les
  paroles difficiles de Samia. Je m’appuie sur ses silences et ses yeux baissés,
  déjà présents dans la scène, sans reconstruire un combat que je ne raconte pas.
- **Invariants :** expérience, difficulté du combat à distance, impuissance et
  mort des compagnons préservées ; aucune attaque, blessure ou sensation nouvelle.
  L’arc brisé, la survie grâce à la dague paternelle, le deuil, l’alcool,
  l’isolement et le refus du combat demeurent dans les passages suivants.

**AVANT — extrait exact complet, lignes 30503–30507**

```text
Samia leur raconta difficilement les événements.

Malgré son expérience, elle avait rencontré d'importantes difficultés durant l'expédition. Son style de combat à distance s'était révélé particulièrement peu adapté aux conditions de l'affrontement.

Elle avait assisté, impuissante, à la mort de ses compagnons.
```

**APRÈS PROPOSÉ**

```text
Samia baissa les yeux.

— Même avec mon expérience, j'ai eu beaucoup de mal… Le combat à distance était si peu adapté à cet affrontement…

Elle resta un instant silencieuse.

— J'ai vu mourir mes compagnons sans pouvoir les sauver.
```

**Réserve de relecture :** le texte conservé dit presque aussitôt « Je les ai
tous vus mourir, Hasol… Tous… ». Je propose donc ici une reprise orale de
l’impuissance, compatible avec le traumatisme, mais susceptible d’alourdir ce
raccord. D06 reste une option de voix à apprécier avec les répliques suivantes,
et non une correction obligatoire ni un ajout d’information.

### D07 — Resserrement du commentaire sur la culpabilité d’Hasol

- **Repère :** chapitre 16, III « La dague de mon père », lignes 30601–30609 ;
  questions précédentes et étreinte suivante relues.
- **Nature : style, rythme émotionnel. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je conserve le reproche qu’Hasol s’adresse sans
  refaire, phrase par phrase, le récit qu’elle vient d’entendre. Je veux
  revenir plus vite à Samia dans ses bras, et non faire de sa souffrance un
  simple exemple de la négligence de l’héroïne.
- **Invariants :** danger mortel, perte de tous les compagnons, semaines de
  souffrance ignorées, parents d’Hasol vivants et sœur retrouvée préservés.
  Les excuses, le refus de Samia de l’accuser et l’absence de guérison rapide
  restent inchangés ; aucune responsabilité causale dans le massacre ajoutée.

**AVANT — extrait exact complet, lignes 30601–30609**

```text
Son amie avait failli mourir.

Elle avait perdu tous ses compagnons.

Elle souffrait depuis plusieurs semaines.

Et Hasol n'en savait absolument rien.

Elle qui avait la chance de pouvoir encore profiter de ses deux parents, qui venait de retrouver une grande sœur aimante, avait complètement oublié la solitude de son amie.
```

**APRÈS PROPOSÉ**

```text
Samia avait failli mourir, perdu tous ses compagnons, souffert pendant des semaines sans qu'Hasol en sache rien. Hasol avait encore ses deux parents ; elle venait de retrouver sa sœur. Dans ce bonheur, elle avait oublié combien son amie était seule.
```

### D08 — Alléger le commentaire, pas les souvenirs d’Orven

- **Repère :** chapitre 16, XI « Les souvenirs d'une autre existence »,
  lignes 31290–31298 ; anneau précédent, chagrin et sauvetage suivants relus.
- **Nature : style, montage mémoriel. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je rassemble l’explication de la pluralité des vies
  en une phrase et je garde le rythme fragmenté des souvenirs eux-mêmes.
  Je ne transforme pas cette submersion en résumé chronologique.
- **Invariants :** toutes les années auprès d’Orven, dans cette vie et les
  autres, chaque leçon et conversation, anneau, mort et sauvetage conservés.
  Aucun souvenir de XI–XIV supprimé ; aucun savoir jamais appris ajouté.

**AVANT — extrait exact complet, lignes 31290–31298**

```text
Elle se souvenait désormais de toutes les années qu'elle avait passées auprès de lui.

Pas seulement de celles de cette existence.

De toutes les autres également.

Elle se souvenait de chaque leçon.

De chaque conversation.
```

**APRÈS PROPOSÉ**

```text
Toutes les années passées auprès de maître Orven lui revenaient, dans cette existence comme dans les autres.

Chaque leçon.

Chaque conversation.
```

### D09 — Éviter de commenter cinq fois le lien retrouvé avec Zio

- **Repère :** chapitre 16, XIII « L'homme qu'elle avait aimé », lignes
  31518–31526 ; souvenirs et trois phrases de clôture de la section relus.
- **Nature : style, rythme émotionnel. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je conserve tous les liens qu’Hasol établit avec
  ses réactions antérieures, mais je raccourcis leur commentaire pour laisser
  résonner les phrases déjà présentes : elle l’avait aimé, elle avait été
  son épouse. Je ne supprime pas les fragments concrets qui précèdent.
- **Invariants :** affection, coordination au combat, douleur de la
  condamnation, aide pendant l’incapacité et plaisir de sa compagnie préservés.
  Mariage du I et amour retrouvé inchangés ; aucune mémoire conjugale ajoutée
  au Zio actuel, aucune relation imposée pour le III.

**AVANT — extrait exact complet, lignes 31518–31526**

```text
Elle comprenait désormais pourquoi elle avait toujours éprouvé une affection particulière pour lui.

Pourquoi leurs mouvements étaient si naturellement coordonnés au combat.

Pourquoi sa condamnation l'avait autant affectée.

Pourquoi elle avait été incapable de l'abandonner lorsqu'il avait perdu ses capacités physiques.

Pourquoi elle appréciait autant sa compagnie.
```

**APRÈS PROPOSÉ**

```text
Son affection pour lui, leur coordination au combat, le bonheur de sa compagnie prenaient désormais un autre sens. Elle comprenait aussi la douleur de sa condamnation et pourquoi elle n'avait pu l'abandonner lorsqu'il avait perdu ses capacités physiques.
```

### D10 — Distinguer souvenirs propres et mémoire mise en commun

- **Repère :** chapitre 16, XVIII « Cette fois », ligne 31981 ; notifications,
  réveils et clôture relus jusqu’à la ligne 32003.
- **Nature : clarification lexicale. Statut : PROPOSÉ, non validé.**
- **Intention d’auteur :** je garde la symétrie des deux réveils en précisant
  que chacune retrouve ses propres souvenirs. Je ne veux pas que « partageaient »
  fasse croire à une transmission de mémoire entre elles.
- **Invariants :** ignorance réciproque de ce réveil mémoriel, compétences et
  souvenirs de chacune préservés. Origine de Mémoire parfaite chez Ténébria
  toujours À DÉFINIR ; aucune Vision pour elle, aucun mécanisme inventé.
  Battement de cœur puis les deux promesses, dans l’ordre exact, inchangés.

**AVANT — extrait exact complet, ligne 31981**

```text
Sans le savoir, les deux sœurs partageaient désormais les souvenirs de leurs existences passées.
```

**APRÈS PROPOSÉ**

```text
Sans savoir ce qu'il en était pour l'autre, chacune des deux sœurs avait retrouvé les souvenirs de ses propres existences passées.
```

### Choix de conservation et limites du lot D

- **Raven Morte et son fils, chapitre 15 XVII :** je ne réécris pas leur deuil
  pour fabriquer un prétendant malveillant. Le veuf dit que la proposition
  émane de la famille impériale ; l’enfant cherche une mère. Leur vulnérabilité
  rend précisément le mariage imposé plus complexe. Pas de cause de décès ni
  de sauvetage futur de l’épouse introduit dans le II.
- **Carmela :** je conserve son soutien, ses limites et sa réserve devant
  l’accord. Je ne lui invente ni ressource juridique, ni institution alliée,
  ni nouvelle stratégie ; le détail politique absent n’est pas comblé par une
  fausse précision. D03–D04 travaillent la perception des mots déjà prononcés.
- **Samia :** je conserve la dague, l’arc brisé et le refus persistant du combat.
  D06 ne raconte ni monstre ni attaque supplémentaire ; D07 ne transforme pas
  l’accueil chez les Shun en traitement efficace. La phrase sur l’impossibilité
  d’effacer sa souffrance par quelques paroles (30653) reste intacte.
- **Montage de Mémoire parfaite :** je ne retire ni nom, ni drame, ni souvenir
  heureux pour accélérer artificiellement. Les énumérations restent le langage
  de la submersion. D08–D09 ne resserrent que des commentaires ; les douze vies,
  la jambe d’Elric, le séisme des monts de Valdren, l’union du I, la grossesse,
  les dessins, les funérailles et la peur de perdre l’enfant sont conservés.
- **Détail domestique, ligne 31578 :** je conserve exactement « Prévoir une
  commode suffisamment haute pour qu'Hasol ne puisse pas y empiler ses dossiers. »
  Sa singularité fait revivre Zio davantage qu’un bilan abstrait sur leur amour.
- **Clôture, lignes 31987–31995 :** je conserve le battement de cœur puis
  « Cette fois, tout ira bien. » et « Cette fois-ci, je serai heureuse. ».
  Le contraste entre espoir collectif d’Hasol et bonheur personnel de Ténébria
  est un point fort ; je ne le double pas d’une explication narrative.
- **Secrets et focalisation :** aucune explication du bébé, de l’origine de la
  compétence de Ténébria ou du clan Notos n’est ajoutée. Les questions d’Hasol
  après la notification de destruction restent sans réponse : Mémoire parfaite
  restaure des souvenirs, pas une omniscience. Le III n’est pas anticipé.

**Risque de révision à arbitrer :** D05 modifie volontairement la saveur d’une
plaisanterie, D06 transforme un récit indirect en paroles et D08–D09 resserrent
un effet d’insistance. Ces choix peuvent être refusés indépendamment ; ils ne
doivent pas devenir une règle de suppression systématique des taquineries ou
des répétitions. D03 et D04 sont complémentaires, mais aucune ne constitue
une nouvelle règle politique. Les dix entrées restent proposées seulement ;
aucun manuscrit, fenêtre, archive, lore, test ou dérivé n’est modifié par ce lot.

## Arbitrages non déduits de la critique

Toute précision qui exigerait un fait nouveau sera documentée ici comme
**À DÉFINIR** ou **PROPOSITION**, et non insérée silencieusement dans le roman.
Les auteurs-réviseurs consignent également, dans leur rubrique, les remarques
qu’ils choisissent de ne pas traduire en réécriture et pourquoi.

## Contrôle indépendant et technique

### Livraison et repérage

**37 propositions non validées et non appliquées** : A01–A11 pour les
chapitres 1–4, B01–B07 pour les 5–8, C01–C09 pour les 9–12 et D01–D10 pour
les 13–16. Elles sont issues de la lecture critique préalable de toute la
narration, suivie d’une relecture ciblée des passages à proposer. Cela ne vaut
pas une seconde lecture exhaustive certifiée.

Pour répondre, l’auteur peut utiliser un identifiant suivi de « validé »,
« refusé » ou d’une formulation corrigée. Une validation de proposition ne
s’étend pas implicitement aux autres entrées.

### Vérifications mécaniques réalisées

- 37 identifiants uniques, ordonnés et complets ; aucun marqueur de lot restant.
- **38 extraits AVANT** retrouvés exactement dans la prose du manuscrit,
  hors fenêtres : B06 comporte deux extraits distincts. Chaque proposition
  possède un AVANT et un APRÈS PROPOSÉ rédigé.
- Comparaison de **450 fichiers existants** à la sauvegarde, hors AGENTS.md
  volontairement modifié et caches Python : aucune différence. Manuscrits I
  et II, lecteur, lore, tests, scripts et assets du II préservés.
- Le SHA-256 du II reste
  `b2bd15581116d37ae12d0d658f5422d7a17e8e0ca639c8d1e363953d3e10e01d`.
  Celui du I reste
  `14cc1840dbaac2910617237510e2add2d7439ddbb7911a5c70d3e63b8f5f2ea8`.
- Suite existante exécutée sur les sources inchangées : **170 tests réussis**
  en 31,043 s, avec `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover
  -s tests -q`. Trace :
  `/tmp/opencode/revision-livre2-2026-12-01/tests-source-inchangee.log`.
  Ce résultat ne teste pas la qualité littéraire des APRÈS proposés.

Les rapports mécaniques sont conservés dans le même répertoire externe :
`controle-propositions.json` et `extraits-verifies.json`.
Aucune génération de dérivé ni modification de fixture n’est nécessaire tant
que les propositions ne sont pas appliquées. Aucun code, dépendance, ressource
distante ou mécanisme de publication n’est ajouté ; le document contient
uniquement des explications et extraits textuels.

### Revue indépendante

**GO pour présenter le dossier à l’auteur, pas pour l’appliquer.** Le reviewer
a lu les 37 propositions et leurs contextes immédiats, retrouvé les 38 AVANT
exacts et vérifié les points sensibles : seuil d’Aura, hésitation avant les
fiançailles, absence de diagnostic inventé, origine des informations de Carmela,
échec de Dernier Rempart, portée de l’accord impérial et souvenirs propres aux
sœurs. Aucun blocage de continuité ou de canon relevé dans les propositions.

Trois ajustements ont été intégrés au document après cette revue :

- **B02** : réunion des deux phrases du petit cousin dans un seul tour de parole,
  pour éviter une ambiguïté de locuteur après retrait du geste redondant ;
- **C01** : destination prévue du père, plutôt qu’une recherche déjà engagée ;
- **C05** : chute de plaisanterie plus directement compréhensible.

La réserve locale sur la répétition du témoignage de Samia figure sous **D06**.
Les choix de tonalité, notamment D05–D06 et les resserrements mémoriels, restent
soumis à l’auteur. Une revue littéraire ne vaut pas validation de celui-ci ni
autorisation d’application. Le reviewer n’a modifié aucun fichier.

## Limites

Ce document traite les remarques de la lecture critique sans prétendre être
une certification orthotypographique exhaustive. Aucune réécriture de la trame,
nouvelle scène du III, publication ou mise en production n’est incluse.

## Clôture de l’application locale et des tests

Les 37 entrées validées ont produit exactement **38 substitutions de prose**
par patchs contextuels dans `livre_2_le_vertige_des_vies_oubliees.md`.
La reconstruction mécanique depuis la sauvegarde, avec les seuls APRÈS
validés aux positions des AVANT, est identique au manuscrit obtenu.
Aucun octet extérieur à ces substitutions n’a changé dans ce manuscrit.

**B05 :** le repère validé est le chapitre 7 XVI, ligne source 15170.
La reprise identique au chapitre 8 I, ligne source 15323, est hors du bloc
visé et reste inchangée ; aucun remplacement global n’a été effectué.

### Empreintes et preuves

- Dossier validé avant mise à jour des statuts, SHA-256 :
  `83362c6f4697ad26d9af2bee1181b12a95a740f0300a2fffc2cdeae5418f6191`.
- Manuscrit II avant application, SHA-256 :
  `b2bd15581116d37ae12d0d658f5422d7a17e8e0ca639c8d1e363953d3e10e01d`.
- Manuscrit II après application, SHA-256 :
  `565db7341027917b28012c1cccd25576042b5fcfc91339a9efe0ce5a01f39d7e`.
- Manuscrit I inchangé, SHA-256 :
  `14cc1840dbaac2910617237510e2add2d7439ddbb7911a5c70d3e63b8f5f2ea8`.
- Sauvegarde de référence incluant dossier validé et manuscrits :
  `/tmp/opencode/application-propositions-livre2-2026-12-01/avant.tar`.
- Manifestes externes dans ce même répertoire : `editions.json` (identifiants,
  AVANT/APRÈS, positions et contextes d’origine), `application.patch` et
  `rapport-application.json`.

### Invariants locaux contrôlés et limites

- **203 `picture`, 203 `details` et 203 fenêtres** conservés ; les enveloppes
  `picture` et `details`, avec leur HTML et métadonnées, sont identiques.
- Les 276 titres Markdown, leurs ordre et libellés, le sommaire et la fin
  suivant D10 sont identiques : battement de cœur puis les deux promesses
  préservés. Seize chapitres et 258 sections conservés.
- L’agent chargé de l’application n’a modifié que le manuscrit II et les statuts
  de ce journal. L’orchestrateur a séparément consigné l’autorisation puis l’état
  de réception dans `AGENTS.md` ; le guide n’est donc pas présenté comme identique
  à la sauvegarde. Aucun changement de livre I, lore, script, lecteur ou asset
  par ce lot d’application. Les adaptations de tests constituent une étape
  distincte en cours, sans autorisation de changer la prose approuvée.
- Les réserves d’âge, de diagnostic et de savoir médical d’Iseria, d’accès
  au château et de détail de divination restent ouvertes et intactes.
  La validation de D05–D06 et des resserrements mémoriels ne crée pas une
  règle générale de réécriture ; aucun secret ou mécanisme nouveau n’est ajouté.
- Aucun code, dépendance, ressource distante ou mécanisme de publication
  ajouté ; aucun impact d’exécution ou de sécurité introduit par ce lot textuel.

**Tests non exécutés dans cette étape.** Ces vérifications mécaniques locales
ne constituent ni une recette globale ni une certification littéraire nouvelle.
La preuve fermée, les tests et les contrôles des dérivés sont laissés à
l’agent test-writer, sans remplacement des fixtures historiques.
Aucun commit, push, déploiement ou publication exécuté par les agents.

### Revue indépendante de l’application

**GO sur l’exactitude des 37 propositions appliquées.** La QA a extrait elle-même
les 38 paires du document approuvé dans le tar puis reconstruit le manuscrit attendu
depuis l’état antérieur, sans prendre les manifestes de l’agent d’application
comme oracle. Le résultat est identique à tous les octets du manuscrit courant.
Les blocs des 37 entrées, y compris leurs intentions et invariants, restent
inchangés dans le journal ; seules les indications de statut ont évolué.

Contrôles supplémentaires : 16 titres de chapitre, 258 titres de section,
16 ancres, 203 fenêtres complètes, 10 079 balises HTML et 209 lignes contenant
DONG/DING identiques dans leur ordre. Le suffixe du battement de cœur jusqu’à la
fin, incluant les deux promesses, est intact. B05 ne touche bien que le 7 XVI ;
B06 conserve ses deux remplacements distincts au 8 VII et au 8 VIII.

La comparaison des 453 fichiers sauvegardés hors caches a trouvé uniquement les
trois différences attendues : manuscrit II, journal II et guide AGENTS. Les
fixtures, tests, scripts, lore, lecteur, livre I et 406 SVG du II étaient encore
identiques avant le démarrage de l’adaptation des tests.

Les archives de conversation ne figurent pas dans le tar de ce sous-lot : aucune
comparaison exhaustive de toutes les archives n’est revendiquée à partir de cette
sauvegarde. Aucune écriture d’archive n’a été effectuée par ces agents. Les deux
archives principales ont en outre été contrôlées contre leurs empreintes déjà
consignées dans les réceptions antérieures :

- `docs/conversation/30_11_2026.txt` :
  `4539c4aeaa586d6298aab1ad966c3a32a6f097e983104fc218c280fca41d826a` ;
- `docs/conversation/30_11_2026_2.txt` :
  `991944e45e7da9024522a369a70f564fa6115770d1fb0e73e0d932267e0ea64f`.

Contrôles des dérivés sans écriture réussis : I **153 fenêtres / 306 SVG**, II
**203 fenêtres / 406 SVG**, lecteur du I à jour. Aucun dérivé n’a dû être régénéré.

### Recette des tests après application

La QA a reproduit la rupture des preuves historiques avant ajout de l’inverse
éditorial : 170 tests découverts, 119 exécutés et 10 erreurs, dont trois classes
non exécutées à cause de leur initialisation. Cause commune : la prose approuvée
ne correspond plus à la finale importée historiquement au chapitre 15.
Ce constat n’est pas un écart d’application ; il interdit de réutiliser le bilan
« 170 tests réussis » de l’étape de propositions comme recette postapplication.

Le test-writer a préparé une preuve inverse fermée des 38 substitutions,
placée avant les seules projections historiques, sans remplacer de fixture ni
projeter les assertions métier hors de la source courante. Après interruption
de ce sous-agent, l’orchestrateur a repris la vérification du code présent et
la recette finale, sans retoucher les manuscrits.

**Réception finale : 181 tests réussis en 32,016 s**, avec :

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q
```

Trace :
`/tmp/opencode/application-propositions-livre2-2026-12-01/tests-cloture-finale.log`.
Les erreurs intermédiaires de fidélité historique signalées plus haut sont
levées ; aucun test n’a été désactivé et aucune fixture historique renouvelée.

### Relevé technique livré

- `tests/fixtures/revision_livre2_20261201.json` : 38 éditions exactes, 37
  identifiants, provenance du dossier approuvé et positions Unicode ;
- `tests/revision_livre_ii_support.py` : validation stricte du schéma, des
  identifiants et des empreintes indépendantes ; réutilisation du moteur
  d’éditions existant, sans nouvelle dépendance ;
- `tests/test_revision_livre_ii.py` : **11 tests supplémentaires**, couvrant
  aller-retour, paires du journal humain, B05 au seul 7 XVI, les deux B06,
  suppressions/duplications/altérations/déplacements réels, hors-périmètre,
  fins de ligne, schéma/ordre/chevauchement/bornes, corruption coordonnée et
  intégrité du livre I, des fenêtres, titres, ancres, carillons et promesses ;
- `tests/README.md` : protocole et empreintes de cette nouvelle étape ;
- adaptations ciblées des comparaisons historiques et des assertions de prose
  courante ; la classe commune de Samia reste contrôlée dans sa formulation
  validée. Les vérifications de fin de chapitre isolent l’ancre du chapitre
  suivant, sans supprimer les assertions de clôture.

SHA-256 de la nouvelle fixture :
`1c39eb1995e8568f5703156f57e8cc1b69a2d9f8c430b84b6a57004e920b7207`.
Contrôle supplémentaire de l’orchestrateur : l’inverse restitue exactement le
membre du tar avant application, et le rejeu reconstruit chaque octet du
manuscrit final. Les **neuf fixtures antérieures** ont été comparées directement
au snapshot : toutes identiques. Les tests permanents ne dépendent pas du tar.

Les manuscrits restent aux empreintes finales ci-dessus : I `14cc1840…5f2ea8`,
II `565db734…39d7e`. Les contrôles sans écriture des générateurs ont été relancés
avec succès : I **153/306**, II **203/406**, lecteur du I à jour. Aucun dérivé,
calcul, règle, secret, donnée runique ou nouvelle scène n’a été ajouté par la
clôture technique. Les contrôles de sécurité des documents et SVG font partie
de la suite réussie ; aucune ressource distante ou contenu actif nouveau.

### Reprise mobile et publication par l’auteur

L’auteur annonce qu’il effectue lui-même le commit et le push pour reprendre
sur son téléphone et demande de poursuivre séparément le relevé technique.
Cette consigne n’autorise aucune nouvelle retouche de prose ni action Git des
agents : aucun ajout à l’index, commit, push, changement de branche ou reset.
La suite du travail est limitée à la preuve fermée, aux tests et à leur compte
rendu. Ce complément peut rester local après la publication de l’auteur ; sa
présence dans le dépôt distant ne sera pas supposée à partir du seul état local.

Le commit local observé après cette annonce est `9073645` (« add chapitre
14;15;16 »). Il n’a été ni créé ni modifié par les agents ; l’annonce de push
vient de l’auteur. La clôture ne constitue pas un nouveau push : les changements
techniques restants sont laissés dans l’arbre de travail pour une publication
ultérieure décidée par lui. Les deux manuscrits restent figés pour sa relecture.
