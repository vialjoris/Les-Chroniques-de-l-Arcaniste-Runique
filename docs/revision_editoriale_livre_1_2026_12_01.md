# Livre I — Journal de révision éditoriale du 1er décembre 2026

## Autorisation et parti pris

### Validation de l’auteur — E01 à E29

L’auteur valide explicitement **E01–E06 et E08–E29** et demande pour **E07**
d’ajouter **Mana et Puissance arcanique**, puis **Résistance et Précision**, à
l’énumération. E07 est retenue avec ces seuls compléments, appliqués au chapitre 1,
XII. **Les 29 retouches E sont donc
validées dans cette version complétée** ; cette réponse ne valide pas les groupes
M01–M31 ni F01–F37, qui restent en attente de relecture de l’auteur.

La phrase est la seule modification narrative de ce suivi. Aucun équipement,
gain, chiffre, caractéristique nouvelle, règle ou compétence n’est créé : quatre
caractéristiques déjà admises sont simplement rétablies dans l’énumération.
Sauvegarde avant ce complément :
`/tmp/opencode/validation-e07-2026-12-01/avant.tar`.
Sauvegarde avant l’ajout de Résistance et Précision :
`/tmp/opencode/validation-e07-resistance-precision/avant.tar`.
Les contrôles et empreintes de la première livraison ci-dessous restent des
preuves historiques, sans remplacement de leur fixture.

**Réception des compléments E07 achevée :** Mana, Puissance arcanique,
Résistance et Précision figurent dans la phrase unique du chapitre 1 XII et dans
le lecteur régénéré. Comparaison directe à la sauvegarde précomplément : aucun
autre octet du manuscrit ne change ; les fenêtres, titres et l’épilogue sont
préservés. Empreinte finale :
`14cc1840dbaac2910617237510e2add2d7439ddbb7911a5c70d3e63b8f5f2ea8`.

Le test-writer a adapté la preuve bornée à cette seule édition et les assertions
sur les quatre ajouts, sans remplacer la fixture historique des 97 groupes.
Après son interruption, l’orchestrateur a repris la vérification des changements
présents : **170 tests réussis en 32,293 s**, avec
`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q`.
Trace : `/tmp/opencode/validation-e07-resistance-precision/tests-finaux.log`.
Lecteur à jour ; contrôle SVG réussi : **153 fenêtres / 306 SVG**.
M/F restent non validés par cette réception technique ; aucun commit/push.

Demande directe de l’auteur, après la lecture critique du livre I :
« Met toi dans la peau d'un auteur a qui on aurait fait des remarques . Fait les ajustements et consignes les modifications dans un fichier ».

Cette demande autorise une révision locale de la prose existante des seize
chapitres et de l’épilogue, pas une nouvelle intrigue ni une publication.
Les retouches recherchent une émotion moins commentée, un rythme plus varié,
des rappels techniques mieux dosés et des dialogues plus naturels. Il ne s’agit
ni de supprimer systématiquement les répétitions ni de raccourcir toutes les scènes.

### Réponse d’auteur aux remarques

Je retiens surtout le besoin de faire davantage confiance aux scènes : lorsqu’un
geste ou un échange porte déjà une émotion, je préfère retravailler le commentaire
qui le suit plutôt qu’ajouter une émotion plus forte. Je conserve l’ampleur du
récit, les temps d’apprentissage, les bonheurs ordinaires et la persistance du
deuil. Les phrases courtes, les sourires et les rappels du système restent des
outils possibles, mais ne doivent plus remplir automatiquement chaque transition.
Je ne transforme pas Zio en un autre personnage pour corriger l’effet parfois
pédagogique de ses dialogues ; je recherche une parole plus située dans leur
relation, sans effacer sa prudence ni son rôle protecteur.

### Invariants et critères de réception

- Conserver titres, ordre, sections, événements, issues des combats, chronologie,
  relations, secrets et progression des personnages.
- Ne changer aucune donnée LitRPG ni aucune fenêtre HTML/SVG ; conserver les
  identités, raretés, étoiles et valeurs des runes mentionnées.
- Ne pas réintroduire les règles historiques remplacées, notamment après DEC-246.
- Conserver les modifications utilisateur préexistantes ; archives et livre II
  hors périmètre. Aucun commit, push ni déploiement.
- Documenter les passages retouchés et leur justification ; soumettre le diff
  à une lecture indépendante et contrôler les dérivés.

### État de départ et retour arrière

Le dépôt comportait déjà des modifications, notamment dans le manuscrit du I,
le livre II, le lore, les fenêtres, les tests et le lecteur. Elles ne constituent
pas le travail de cette révision et ne doivent pas être annulées.

Sauvegarde de départ : `/tmp/opencode/revision-livre1-2026-12-01/avant.tar`.
SHA-256 initial du manuscrit du I :
`17ad1c8042a744ca4d5221ea05d09ccd9cdd0332477fe2057e0c551e953abc3e`.
Cette archive est une sauvegarde externe locale, pas un second manuscrit.
Pour un retour arrière, restaurer uniquement les fichiers de ce lot après
comparaison avec l’état courant ; ne pas écraser d’éventuels travaux ultérieurs.

## Chapitres 1 à 5

### Périmètre et lecture du lot

Passe auteur locale : **29 groupes de retouches**, dans **25 sections** des
chapitres 1 à 5. Les **50 sections** ont été relues en narration continue,
hors enveloppes et transcriptions des fenêtres. Guide local et guide commun lus
intégralement, plan directeur lu intégralement ; direction éditoriale DEC-083,
états des personnages, inventaires, chronologie et décisions pertinentes consultés.

Les extraits ci-dessous sont exacts ; lorsqu’un passage est seulement retiré,
le retrait est indiqué. Un groupe peut comprendre plusieurs retouches proches
répondant au même problème. Ce journal décrit des choix de prose, sans nouvelle
décision de système ni changement du statut des textes.

### E01 — Chapitre 1, II : laisser la Révélation heureuse

- **AVANT :** « Elle ignorait encore que ce jour, qui aurait dû être le plus heureux de sa jeunesse, marquait également le commencement de trois années de souffrance. »
- **APRÈS :** retrait de cette phrase finale uniquement.
- **Motif :** ne pas annoncer la douleur avant que le lecteur ne vive la dégradation.
- **Invariants :** cérémonie, classe légendaire, joie et étreinte paternelle conservées ; les trois années restent racontées ensuite.

### E02 — Chapitre 1, III : préserver le cadeau sans présage ajouté

- **AVANT :** « Elle ne savait pas encore que ces deux runes rares à six étoiles deviendraient les témoins silencieux des années les plus difficiles de sa vie. »
- **APRÈS :** retrait de cette phrase uniquement ; la section finit sur « Cette nuit-là, Hasol s’endormit en imaginant les aventures qui l’attendaient. »
- **Motif :** éviter de répéter l’anticipation sombre après la scène familiale.
- **Invariants :** deux cadeaux, raretés, étoiles, améliorations, équipement et valeur affective intacts.

### E03 — Chapitre 1, VII : laisser porter les mots de Ray

- **AVANT :** « Hasol sentit quelque chose se briser doucement en elle. » puis « Il y a longtemps. »
- **APRÈS :** retrait du commentaire de rupture ; reprise intérieure en italique : « *Il y a longtemps.* »
- **Motif :** la minimisation de leur amitié suffit à blesser ; éviter l’image émotionnelle abstraite.
- **Invariants :** passé commun et désaveu public de Ray inchangés.

### E04 — Chapitre 1, VII : ne pas répéter le blocage de la gorge

- **AVANT :** « Mais les mots restèrent coincés dans sa gorge. »
- **APRÈS :** « Elle ne lui rappela rien de tout cela. »
- **Motif :** faire aboutir les souvenirs précis qui précèdent plutôt qu’ajouter un symptôme convenu.
- **Invariants :** Hasol ne formule pas ces reproches ; Ray ne reçoit aucun savoir nouveau.

### E05 — Chapitre 1, VII : alléger la clôture morale sur Zio

- **AVANT, ouverture du bloc :** « Pendant des mois, elle avait espéré que Ray prononce quelques mots pour la défendre. »
- **AVANT, conclusion :** « Zio avait été le premier à lui montrer qu’on pouvait défendre quelqu’un sans rien attendre en retour. »
- **APRÈS, bloc complet :** « Elle avait attendu ces mots de Ray pendant des mois. Ils étaient venus d’un garçon qui la connaissait à peine et qui était reparti sans rien lui demander.

  Les paroles de Ray resteraient. Mais en rouvrant ce carnet, elle pourrait aussi retrouver celles de Zio : *Alors continue.* »
- **Motif :** remplacer la succession de bilans et la morale explicite par le contraste entre les deux garçons et le carnet conservé.
- **Invariants :** intervention, confrontation de Ray, encouragements et départ de Zio intégralement maintenus ; aucune récompense, romance ou réparation de Ray ajoutée.

### E06 — Chapitre 1, VIII : réduire un second commentaire du potentiel

- **AVANT :** « Son corps accumulait de quoi nourrir une puissance qu’aucun geste appris ne parvenait à façonner. On lui parlait de potentiel, de réserves remarquables, d’une évolution que les instructeurs ne savaient pas expliquer entièrement. Mais lorsqu’elle demandait ce qu’elle pouvait en faire, les mots devenaient plus prudents. »
- **APRÈS :** « On lui parlait de potentiel, de réserves remarquables. Mais lorsqu’elle demandait ce qu’elle pouvait en faire, les mots devenaient plus prudents. »
- **Motif :** ne pas reformuler longuement la distinction entre caractéristiques et compétences juste après l’entretien.
- **Invariants :** entretien, normes chiffrées, profil magique et impuissance actuelle préservés.

### E07 — Chapitre 1, XII : resserrer un rappel des caractéristiques runiques

- **AVANT, bornes du passage remplacé :** de « Chaque rune pouvait renforcer une ou plusieurs caractéristiques. » à « Et les runes appartenant à un même ensemble pouvaient activer des bonus supplémentaires. »
- **APRÈS, première livraison :** « Attaque, Défense, Vitesse, Points de vie : les runes pouvaient lui apporter ce qui lui manquait, avec des bonus supplémentaires si elle réunissait les ensembles nécessaires. »
- **APRÈS, premier complément Mana/PA :** « Attaque, Défense, Vitesse, Points de vie, Mana et Puissance arcanique : les runes pouvaient lui apporter ce qui lui manquait, avec des bonus supplémentaires si elle réunissait les ensembles nécessaires. »
- **APRÈS, version complétée selon les demandes de l’auteur :** « Attaque, Défense, Vitesse, Points de vie, Mana, Puissance arcanique, Résistance et Précision : les runes pouvaient lui apporter ce qui lui manquait, avec des bonus supplémentaires si elle réunissait les ensembles nécessaires. »
- **Motif :** réunir une liste très découpée sans supprimer la compréhension du nouveau potentiel.
- **Invariants :** dix emplacements, absence de sort offensif, nécessité d’équipement et conditions des ensembles inchangées ; aucune rune identifiable supprimée de la narration.

### E08 — Chapitre 2, I : éviter une seconde gorge serrée dans l’échange

- **AVANT :** « Hasol sentit sa gorge se serrer de nouveau. » puis « — Huit paliers, maman. »
- **APRÈS :** « — Huit paliers, maman, reprit-elle. »
- **Motif :** laisser entendre la reprise de l’annonce ; conserver la première émotion de la scène sans la redoubler.
- **Invariants :** huit paliers annoncés et réaction maternelle maintenus.

### E09 — Chapitre 2, IV : rendre le coût concret

- **AVANT, extrait :** « L’échec n’avait pas disparu parce qu’elle avait fini par réussir. Il faisait partie du prix payé pour obtenir ce résultat. »
- **APRÈS, paragraphe complet :** « Hasol regarda les ressources consommées, celles qui restaient, puis la Fatal rare, trois étoiles, désormais +3. Il avait fallu puiser dans les réserves une fois de plus qu’elle ne l’aurait voulu. »
- **Retrait associé :** « Elle comprenait mieux pourquoi sa mère avait parlé de moyens de travailler. »
- **Motif :** remplacer deux conclusions pédagogiques par le constat matériel de la tentative supplémentaire.
- **Invariants :** échec initial, trois réussites, consommation et état +3 de la même Fatal préservés.

### E10 — Chapitre 2, VI : distinguer plus simplement l’arrêt et l’épuisement

- **AVANT :** « Elle regarda les marques sur ses vêtements. L’exercice ne disait pas que son corps n’avait plus de force ou que ses PV étaient épuisés. Il disait quelque chose de plus simple et de plus difficile à accepter : elle avait encore laissé passer trois attaques en moins d’une minute. »
- **APRÈS :** « Elle regarda les marques sur ses vêtements. Il lui restait des forces, ses PV n’étaient pas épuisés. Mais elle avait encore laissé passer trois attaques en moins d’une minute. »
- **Motif :** alléger le commentaire du protocole sans perdre la distinction technique nécessaire.
- **Invariants :** 42 secondes, une touche portée, trois reçues, arrêt à la troisième et absence de défaite par épuisement des PV intacts.

### E11 — Chapitre 2, X : ne pas expliquer deux fois les larmes

- **AVANT, extrait :** « Elle les retint, non pour les cacher, mais parce qu’elle essayait encore de comprendre ce qui lui faisait si mal dans ces mots. »
- **APRÈS, bloc complet :** « Cette fois, Hasol sentit les larmes monter. Elle avait enfin une preuve, après trois ans d’attente, et craignait encore qu’elle ne suffise pas. »
- **Motif :** conserver la peur centrale sans détailler l’interprétation du réflexe puis la reformuler en deux paragraphes.
- **Invariants :** soin maternel, inquiétude, reconnaissance de l’imprudence et objectifs du carnet conservés.

### E12 — Chapitre 3, I : laisser l’appui gagné prouver le progrès

- **AVANT :** « Pourtant, cette fois, elle avait retenu ce pas inutile. Elle pouvait se rappeler le moment précis, le pied qui n’avait pas quitté le sol. Ce n’était pas seulement un nombre plus agréable dans une fenêtre. »
- **APRÈS :** « Pourtant, cette fois, elle avait retenu ce pas inutile. Elle se rappelait le moment précis, le pied qui n’avait pas quitté le sol. »
- **Motif :** l’appui retenu montre déjà ce que le gain de durée signifie.
- **Invariants :** protocole, 78 secondes, blessure sensible et arrêt avant un nouvel essai conservés.

### E13 — Chapitre 3, IV : ne pas qualifier d’avance l’attente d’Hasol

- **AVANT :** « Hasol sentit revenir cette attente dangereuse, celle qui lui faisait chercher dans un visage la promesse que tout allait changer. Orven posa pourtant la plume sur la table et passa à une question pratique. »
- **APRÈS :** « Hasol chercha dans son visage ce qu’il pensait de cette découverte. Orven posa la plume sur la table. »
- **Motif :** laisser la question concrète d’Orven faire contraste avec son attente.
- **Invariants :** révélation privée, dix cercles, secret et évaluation professionnelle inchangés.

### E14 — Chapitre 3, V : privilégier les contrôles à un symptôme répété

- **AVANT, extrait :** « Hasol se pencha. Son cœur battait jusque dans sa gorge, mais les lignes de l’interface étaient nettes. »
- **APRÈS :** « Hasol se pencha. Les lignes de l’interface étaient nettes. »
- **Motif :** ne pas interrompre la vérification professionnelle par une nouvelle mention de gorge et de battements.
- **Invariants :** contrôle complet, rune à +1 après l’échec, principale et absence de secondaire conservés dans la suite inchangée.

### E15 — Chapitre 3, VI : donner sa place au premier salaire

- **AVANT :** « Hasol regarda la bourse. À l’Académie, le mot *épreuve* signifiait qu’on attendait un résultat d’elle. Elle n’avait pas pensé qu’il pût se terminer par ce geste, une somme posée devant elle plutôt qu’une appréciation à emporter. »
- **APRÈS :** « Hasol regarda la bourse. Elle s’était préparée à une appréciation, comme à l’Académie. Pas à recevoir un salaire. »
- **Motif :** rendre le contraste plus direct ; les pièces, leur poids et la marche avec sa mère restent développés ensuite.
- **Invariants :** rémunération sans montant, travail accompli et engagement à l’essai maintenus.

### E16 — Chapitre 4, III : revenir au travail plutôt qu’expliquer le flux

- **AVANT, extrait :** « Le flux ne demandait pas qu’elle oublie le client ; il demandait qu’elle cesse de deviner son visage pendant qu’elle travaillait. »
- **APRÈS, paragraphe complet :** « La circulation se forma sous ses mains. Hasol entendait encore les pas du client dans la boutique. Elle ramena son attention aux lignes qu’elle accompagnait, à l’artisan près de son épaule. »
- **Motif :** conserver les perceptions et le recentrage sans prêter au flux un commentaire sur son état intérieur.
- **Invariants :** client dans la boutique, Orven présent et dernière tentative autorisée inchangés ; aucune technique nouvelle.

### E17 — Chapitre 4, V : montrer les commandes plutôt que commenter le plaisir

- **AVANT, extrait :** « Elle savait, en entrant chez Orven, qu’ils pourraient servir au travail. Elle n’avait pas imaginé le plaisir de voir les commandes faites et de comprendre qu’il lui restait encore des moyens pour celles qui attendaient. »
- **APRÈS, fin du paragraphe :** « Elle regarda les commandes terminées, puis celles qui attendaient encore dans leurs boîtes. »
- **Motif :** les questions et réponses qui suivent portent déjà sa découverte de l’endurance ; éviter de l’expliquer en amont et en aval.
- **Invariants :** réserve non chiffrée, capacité connue, endurance distincte de la précision et de la réussite maintenues.

### E18 — Chapitre 4, VIII : oraliser une phrase à Orven

- **AVANT :** « — Pour devenir une bonne artisane… il faudra apprendre à faire tout cela sans vous avoir à côté chaque fois. »
- **APRÈS :** « — Un jour, il faudra que j’arrive à faire tout cela sans vous avoir à côté chaque fois. »
- **Motif :** faire parler l’apprentie de sa propre difficulté, plutôt que formuler une définition du métier.
- **Invariants :** autonomie encore future, supervision et réponse d’Orven inchangées.

### E19 — Chapitre 4, X : finir sur l’initiative

- **AVANT :** « Elle avait préparé la place, repéré une information manquante et apporté sa question. La fierté qu’elle en éprouvait était tranquille, assez solide pour ne pas lui faire précipiter la suite. »
- **APRÈS :** « Elle regarda son poste préparé, le carnet ouvert près du manuel. Cette fois, elle n’avait pas attendu qu’Orven lui dise par où commencer. »
- **Motif :** s’appuyer sur les objets et l’initiative déjà racontés plutôt que qualifier la solidité de sa fierté.
- **Invariants :** question sur les tables, information manquante, comparaison à venir et contrôle d’Orven préservés.

### E20 — Chapitre 5, I : laisser la rencontre se développer

- **AVANT :** « Hasol ignorait encore qu’elle venait de rencontrer quelqu’un qui allait profondément changer ses prochaines années. »
- **APRÈS :** retrait de cette phrase de clôture uniquement.
- **Motif :** ne pas annoncer la portée de l’amitié avant leur conversation.
- **Invariants :** reconnaissance de Zio, présentation de Yoon et installation au banc maintenues.

### E21 — Chapitre 5, II : rapprocher Hasol du désir de Yoon

- **AVANT :** « Yoon ne cherchait pas seulement à être utile. » puis « Elle voulait prendre part aux aventures de son équipe. »
- **APRÈS :** « Elle aussi aurait détesté attendre derrière un arbre. »
- **Motif :** répondre à la réplique de Yoon par l’identification d’Hasol, sans en répéter la signification.
- **Invariants :** volonté de participer de Yoon, autonomie et caractère modeste de Vague conservés.

### E22 — Chapitre 5, III : accord du participe passé

- **AVANT :** « — Combien de nourriture as-tu emporté ? »
- **APRÈS :** « — Combien de nourriture as-tu emportée ? »
- **Motif :** accord avec le complément d’objet direct antéposé.
- **Invariants :** nourriture et plaisanterie sur les provisions inchangées.

### E23 — Chapitre 5, III : alléger le second rappel de Chant

- **AVANT, bornes du bloc :** de « Hasol comprit alors toute l’utilité de la compétence. » à « La jeune Sage ne restait pas immobile à attendre que les autres combattent pour elle. »
- **APRÈS :** « Le cercle continuait à les soigner tandis que Yoon préparait son attaque. Hasol n’aurait pas à choisir entre ses soins et son aide contre le loup. »
- **Motif :** raccorder directement les soins à l’incantation en cours ; l’explication complète initiale reste au II.
- **Invariants :** Chant posé autonome, soins dans la zone, Vague préparée par Yoon et coopération conservés ; aucun soin instantané ni paramètre ajouté.

### E24 — Chapitre 5, IV : ménager le retour à l’humour après la morsure

- **AVANT :** « Puis étouffa un rire. »
- **APRÈS :** « Un rire bref lui échappa, encore hésitant. »
- **AVANT, seconde réaction :** « Yoon éclata de rire. » avant « — Il t’a eue ! »
- **APRÈS :** « Yoon retrouva un sourire. »
- **Motif :** garder la pique entre les personnages sans passer immédiatement de la peur au rire franc.
- **Invariants :** douleur, soins, bandage, peur exprimée et toutes les répliques humoristiques préservés.

### E25 — Chapitre 5, VI : faire attendre la réponse au cadeau

- **AVANT :** « Hasol sentit sa gorge se serrer. » puis « Elle contempla son épée. » puis « Puis les deux Notos. »
- **APRÈS :** « Hasol contempla son épée, puis les deux Notos. Elle tarda à répondre. »
- **Motif :** remplacer un nouveau serrement de gorge par le délai avant le remerciement.
- **Invariants :** financement de Zio, motif protecteur, refus de créer une dette et acceptation du cadeau inchangés.

### E26 — Chapitre 5, VII : ne pas surcommenter le partage du secret

- **AVANT :** « Elle venait de confier une partie importante de sa vie à deux personnes qu’elle commençait à apprécier. » puis « Et aucune d’elles ne l’avait regardée comme une curiosité à exploiter. »
- **APRÈS :** « Les deux Notos connaissaient désormais son secret. Elle n’avait pas eu à justifier chacun de ses emplacements. »
- **Motif :** garder le soulagement dans le prolongement de son expérience des refus, sans bilan général sur les deux Notos.
- **Invariants :** dix cercles révélés en privé aux mêmes personnes ; promesses de secret et équipe formée ensuite inchangées.

### E27 — Chapitre 5, IX : laisser vivre le silence du ruisseau

- **AVANT, bornes du passage :** de « Ce silence était différent de celui que Hasol connaissait lorsqu’elle chassait seule. » à « Elle pouvait simplement rester assise sans avoir à surveiller chaque bruit toute seule. »
- **APRÈS :** « Hasol écoutait l’eau. Pour une fois, elle n’était pas seule à guetter les bruits du bois. »
- **Motif :** conserver le répit partagé sans définir successivement ce que le silence n’est pas.
- **Invariants :** repas, vigilance, sensibilité du bras, engagement de rentrer et dialogue sur leur avenir conservés.

### E28 — Chapitre 5, X : doser la relecture du coût d’Aura

- **AVANT, premier rappel :** « À un prix. » / « Un prix considérable. » / « Une rune. » / « Entièrement détruite. »
- **APRÈS :** « Mais chaque activation lui prendrait une rune, définitivement. »
- **AVANT, assiette du sacrifice :** « Une rune quelconque… » puis les trois reprises « Pas nécessairement une rune rare. », « Pas nécessairement une rune puissante. », « Pas nécessairement une rune déjà améliorée. »
- **APRÈS :** « *Une rune quelconque…* Même une pierre faible, sans amélioration. »
- **AVANT, relecture de Yoon, extraits :** « — Sur ton arme… », « — Ou celle d’un allié… », « — Deux cents Mana… », « — Une rune détruite… »
- **APRÈS :** « Yoon relut la fenêtre. Son doigt descendit des armes concernées jusqu’au coût.

  — Deux cents Mana et une rune détruite à chaque fois… »
- **Motif :** maintenir la découverte et ses conséquences économiques sans refaire trois fois la même lecture morcelée.
- **Invariants :** fenêtre intacte, 200 Mana, rune quelconque détruite définitivement, 24 heures, arme personnelle ou alliée, élément choisi ; souvenirs des dix runes équipées conservés. Aucun essai, acquisition, sacrifice ou accord d’Orven anticipé.

### E29 — Chapitre 5, X : remplacer le catalogue moral final par le prochain travail commun

- **AVANT, bornes du passage :** de « Aujourd’hui, elle comprenait que ce n’était pas aussi simple. » à « Et en faisant confiance à quelqu’un d’autre. »
- **APRÈS :** « La morsure lui faisait encore mal. Le week-end prochain, elles devraient préparer leur sortie, choisir leur terrain, se parler avant d’avancer. Elle y pensait déjà avec les questions qu’elle poserait à Yoon. »
- **Motif :** revenir à la douleur et aux préparatifs partagés ; conserver ensuite la marche de Yoon et le dernier mouvement d’Hasol.
- **Invariants :** douleur persistante, projet du week-end seulement, partenariat et fin de chapitre conservés ; aucune arme attribuée à Yoon ni scène future accomplie.

### Sections relues sans modification

- **Chapitre 1 :** I, IV, V, VI, IX, X, XI, XIII.
- **Chapitre 2 :** II, III, V, VII, VIII, IX.
- **Chapitre 3 :** II, III, VII.
- **Chapitre 4 :** I, II, IV, VI, VII, IX.
- **Chapitre 5 :** V, VIII.

Leurs scènes et répétitions utiles ont été conservées, notamment les premières
explications complètes, le refus de recrutement, l’expulsion, le conflit familial,
le salaire et la pièce, les limites du travail, la leçon tactique de Zio et le
contrôle maternel avant la reprise de chasse.

### Contrôles propres au lot

Comparaison à la sauvegarde de départ : **52 fenêtres du lot strictement
identiques**, titres et ordre des sections identiques. La prose du lot est passée
de **334 308 à 331 323 caractères** dans la tranche précédant le titre du chapitre 6
(en-tête initial du livre inclus dans cette mesure). La réduction reste ciblée :
aucune scène, section, fenêtre ou donnée d’inventaire retirée. Les modifications
ont été appliquées par patches contextuels, sans réécriture du fichier entier.

Le lore, les scripts, les tests, le lecteur, les archives et les dérivés n’ont pas
été modifiés par cet auteur-réviseur. Les autres lots sont édités parallèlement :
leur validation et la régénération du lecteur relèvent du contrôle consolidé,
pas de cette attestation locale. Aucun commit, push ni publication. Aucun impact
sur la sécurité ou la performance applicative attendu d’une retouche de prose ;
enjeu de maintenance : conserver ce journal et contrôler les dérivés après fusion
des trois lots. Relecture indépendante et validation stylistique finale de l’auteur
restent nécessaires.

## Chapitres 6 à 10

Lecture de toute la narration des chapitres 6–10, puis **31 groupes de retouches
contextuelles**. Les extraits ci-dessous sont exacts ; lorsqu'un groupe porte
sur plusieurs paragraphes, ses bornes ou ses retraits sont précisés. Les
invariants communs restent ceux définis plus haut : aucune scène supprimée,
aucun résultat, chiffre de système, équipement, secret ou raccord DEC-246 changé.

| Groupe | Chapitre / section | AVANT (extrait exact) | APRÈS (extrait exact ou retrait délimité) | Raison et invariant particulier |
|---|---|---|---|---|
| M01 | 6 I | « Hasol franchit le seuil avec un sourire embarrassé. » | « Hasol franchit le seuil en ramenant sa sacoche contre elle. » | Remplacer une expression automatique par un geste ; embarras et entrée conservés. |
| M02 | 6 III | « Elle commençait à comprendre comment un artisan évaluait la valeur réelle d’une rune. » | « Elle commençait à évaluer les pierres autrement : leur rareté et leur nombre d’étoiles ne suffisaient pas, il fallait encore trouver à qui elles pourraient servir. » | Réunir le développement jusqu’à « Mais ce qu’elle pouvait apporter à un utilisateur précis. » ; même apprentissage, moins de fragmentation. |
| M03 | 6 IV | « Mais il lui faudrait apprendre à le mériter à chaque utilisation. » | « Avant le prochain essai, il faudrait récupérer son Mana et payer une nouvelle pierre. » | Remplacer la morale sur le pouvoir par ses contraintes concrètes ; coûts déjà établis, aucun essai ajouté. |
| M04 | 7 IV | « Ce n’était pas un événement impossible. » | Retrait de cette phrase ; raccord « Après tout, obtenir une valeur maximale était possible. Seulement… » | Supprimer une tautologie ; hasard, observation et vérifications conservés. |
| M05 | 7 VI | « Hasol sentit une chaleur agréable lui monter dans la poitrine. » | « Hasol redressa les épaules. Elle avait franchi ces portes comme l’apprentie d’Orven ; on y attendrait désormais son travail. » | Singulariser la satisfaction après l’épreuve, sans nouvelle reconnaissance ou commande. Le sourire isolé suivant est absorbé. |
| M06 | 7 VII | « Il ne suffisait pas d’améliorer une rune. » | « Aux améliorations s’ajoutaient les délais à respecter, les ressources à préparer, les lots à identifier et les consignes à vérifier. » | Réunir la liste jusqu’à l’explication au responsable ; toutes les obligations restent présentes. |
| M07 | 8 II | « Aucun nouvel effet ne s’était déclenché. » | Retrait des trois paragraphes allant de cette phrase à « Elle n’avait pas utilisé Aura runique. » | Ne plus refaire l’explication du 6 ; aura de Terre et réplique identifiant le critique d’épée conservées. |
| M08 | 8 II | « Son Attaque restait importante pour les dégâts ordinaires de son épée. » | Retrait du bloc de « Hasol contempla le loup vaincu. » à « C’était précisément ce qu’elle avait recherché en modifiant son équipement. » | Éviter la paraphrase immédiate du dialogue sur la PA et les critiques ; règles déjà expliquées intactes. |
| M09 | 8 II | « Elle ne chercha pas à poursuivre l’animal blessé. » | « Elle laissa l’animal blessé reculer et conserva les deux adversaires dans son champ de vision. » | Faire porter le progrès par le choix tactique, sans second commentaire sur la première chasse. |
| M10 | 8 II | « Elle pouvait observer. » | « Hasol contempla les trois loups. Elle avait pu attendre ses ouvertures sans céder à la panique de leurs premières sorties. » | Remplacer le bilan allant de « Hasol contempla les trois loups. » au sourire précédant « — Oui. » ; victoire et progression conservées sans troisième démonstration. |
| M11 | 8 VI | « Elle avait réussi. » | « Quelques semaines auparavant, cette attaque l’aurait probablement projetée au sol. Elle n’eut pas le temps de s’en réjouir. » | Resserrer la célébration du blocage jusqu’à « Mais elle n’eut pas le temps de s’en réjouir. » ; blocage, comparaison et attaque suivante inchangés. |
| M12 | 8 VI | « Elle avait besoin d’agir correctement. » | « Hasol retint l’élan qui l’aurait jetée entre les crocs et son amie. Yoon se dégageait déjà. » | Remplacer les deux paragraphes explicatifs par l’hésitation vécue ; même intervention sur le flanc, autonomie de Yoon préservée. |
| M13 | 8 VI | « Elles progressaient vraiment. » | « Hasol put reprendre sa garde : Yoon était à l’abri, et son propre bras hors de portée des crocs. » | Remplacer le bilan depuis « Hasol sentit une bouffée de soulagement. » ; laisser l’action prouver la coopération sans morale supplémentaire. |
| M14 | 8 VII | « Sa Puissance arcanique effective venait d’augmenter. » | « Avec sa Puissance arcanique effective, son taux critique et ses dégâts critiques avaient augmenté. Hasol raffermit sa prise. » | Réunir le commentaire après la fenêtre ; amplification des seules principales, taux et dégâts maintenus. |
| M15 | 8 VII | « Ce n’était pas Infiltration runique. » | « Ce critique à l’épée avait creusé une blessure bien plus profonde que les coups précédents. » | Remplacer le bloc depuis « Hasol sentit immédiatement la différence. » jusqu’à « Et ses dégâts critiques renforcés avaient rendu l’impact considérablement plus dangereux. » ; pas d’activation d’Aura ni de consommation nouvelle. |
| M16 | 8 VII | « Le résultat était enfin visible. » | « Hasol avait payé cher ses deux nouvelles runes Arcanique rares bleues, 3★, et ses améliorations jusqu’à +6. La trace sur le flanc de l’alpha lui en montrait le résultat ; pourtant, il ne tomba pas. » | Resserrer le bloc depuis l’emballement du cœur jusqu’à la résistance de l’alpha ; rareté, étoiles et amélioration explicitement conservées. |
| M17 | 8 IX | « Ce n’était pas seulement une question de statistiques. » | « Elle repensa au côté blessé de l’alpha, aux déplacements repérés par Yoon, aux rochers et au moment choisi pour Résonance runique. Il lui restait à retrouver ces ouvertures autrement que dans l’urgence. » | Réunir le récapitulatif tactique depuis « Elle repensa à leur stratégie. » ; ne pas doubler sa conclusion par une maxime. |
| M18 | 8 X | « Hasol sentit une chaleur agréable lui monter dans la poitrine. » | « Hasol chercha le regard de son amie. » | Donner un destinataire à l’émotion avant l’aveu de gratitude ; dialogue conservé. |
| M19 | 8 XI | « Hasol comprit quelque chose. » | « Autrefois, elle s’imaginait vaincre seule dès qu’elle aurait assez de puissance. Ce soir, en repassant le combat, elle entendait encore les avertissements de Yoon au milieu du fracas des coups. » | Remplacer la démonstration abstraite jusqu’à « Et de construire une victoire à partir de deux manières de combattre qui se complétaient. » ; souvenir du combat et confiance, sans savoir nouveau. |
| M20 | 8 XI | « Mais parce qu’elle avait appris à utiliser ce qu’elle possédait. » | « Mais elle avait vaincu un loup alpha de niveau douze avec Yoon, à l’épée et avec les compétences qu’elles possédaient déjà. Ses blessures la tiraillaient encore lorsqu’elle bougeait ; elle les sentait sans honte ce soir. » | Remplacer le bloc depuis « Mais elle avait vaincu un loup alpha de niveau douze avec Yoon. » jusqu’au sourire suivant ; conserver accomplissement et blessures, sans répéter la morale de coopération. |
| M21 | 9 VII | « Ce n'était pas un effet qui s'activait simplement parce qu'un coup d'épée était critique. » | « Elle pensa également au plancher de dégâts d'Infiltration runique, désormais renforcé si elle obtenait une activation critique d'Aura. » | Remplacer le rappel depuis « Elle pensa également à Infiltration runique. » ; condition exacte préservée en une phrase, première explication du 6 intacte. |
| M22 | 9 VIII | « — Mais… tu n'as plus tes runes Énergie, la rare bleue et la peu commune verte, trois étoiles, +9. » | « — Mais… où sont passées tes Énergie ? » | Réordonner la découverte : raretés/3★ reportées dans la narration ; deuxième reconnaissance remplacée par « — Tu les as gardées ? ». Conserver l’unique découverte « — Elles sont à +9 ? » et sa réponse ; remplacer ensuite « — Tu les as améliorées jusqu'à +9 ! » par « — Tu viens à peine de les améliorer ! ». Runes, coût, don et états inchangés. |
| M23 | 9 X | « — Tu fais encore cette tête. » | « — Je ne te demande pas ton niveau, cette fois. » | Remplacer l’entrée du dialogue depuis « Yoon remarqua immédiatement son expression. » jusqu’au détournement des yeux ; « Yoon attendit, sans regarder sa fiche. » laisse Hasol lire ses chiffres. Plus loin, « — Pourquoi ? » devient « — À cause de l'Académie ? » : Yoon se souvient du premier échange, sans nouvelle connaissance. |
| M24 | 9 X | « Puis éclata d'un petit rire. » | « Hasol fit courir son pouce sur le bord du banc. » | Remplacer le rire automatique avant « — Parce que je suis têtue. » et la réaction jusqu’à l’expression déterminée par « — Ça, je le savais déjà, répondit Yoon, sans lâcher sa main. » puis « Hasol releva enfin les yeux. » ; blessure prise au sérieux, affection conservée. |
| M25 | 9 X | « — Mais sache que je compte bien continuer à progresser. » | « — Je continuerai à progresser, moi aussi. » | Reprendre la fin depuis le silence après « — Mais ce n'est pas moins important. » : « Hasol regarda leurs mains jointes. », réponse « — Je sais. », puis « Cette fois, Hasol ne rouvrit pas sa fiche. Elle resta près de Yoon, encore contrariée par l'écart, mais moins pressée de le justifier. » La résolution n’est plus le même éclat de rire qu’en V ; désir de rattraper, progression propre de Yoon et frustration préservés. |
| M26 | 10 II | « Comme s’il savait que ses proies ne pouvaient plus lui échapper. » | « Il avançait lentement ; derrière Ray, l’archer ne pouvait même pas se remettre debout. » | Réunir la présentation sans changer cicatrices/oreille/museau ; remplacer l’intention prêtée au monstre par la vulnérabilité déjà établie du blessé. |
| M27 | 10 II | « Une peur véritable, qui lui nouait l’estomac et rendait sa respiration trop courte. » | « Le guerrier qui l’avait raillée quelques minutes plus tôt tremblait derrière sa garde. Elle lui avait conseillé de vérifier avant d’attaquer ; avoir eu raison ne lui donnait aucune satisfaction. » | Resserrer la peur dans le même paragraphe et situer le choix moral face à l’ancien persécuteur ; décision de secourir et temporalité inchangées. |
| M28 | 10 II | « Bien trop rapide pour qu’elle puisse simplement compter sur sa puissance. » | « Malgré sa taille, le loup la suivait trop vite ; derrière elle, Ray était encore à terre. » | Réunir le recul et la vitesse du loup, recentrer l’urgence sur la personne à dégager ; aucune attaque ou position tactique changée. |
| M29 | 10 II | « Elle tourna les yeux vers Ray. » | « Elle tourna les yeux vers Ray. Quelques minutes plus tôt, elle avait voulu s’éloigner de lui ; maintenant, il lui fallait compter sur sa réponse. » | Avant la demande du dernier sort, faire exister la coopération contrainte par le danger ; même Trait, même réserve et même consigne. |
| M30 | 10 II | « Son épée lui semblait soudain terriblement lourde. » | « Hasol contempla le corps de l’animal. Les trois chasseurs étaient encore vivants. Ses mains tremblaient pourtant, et son épée lui semblait soudain terriblement lourde. » | Réunir les trois paragraphes après la fenêtre de victoire ; soulagement sans triomphe ni pardon, chute assise et soins inchangés. |
| M31 | 10 VII | « une sacoche de cuir dans laquelle dépassait le coin d’un livre » | « une sacoche de cuir de laquelle dépassait le coin d’un livre » | Corriger la préposition, sans changer l’objet ni l’action. |

**Sections relues sans retouche :** 6 II, V, VI, VII, VIII, IX ; 7 I, II,
III, V, VIII, IX, X, XI ; 8 I, III, IV, V, VIII ; 9 I, II, III, IV, V,
VI, IX, XI, XII, XIII ; 10 I, III, IV, V, VI, VIII. Leurs scènes et leurs
répétitions utiles sont volontairement conservées, notamment la première
explication complète Aura/Infiltration (6 VI), la première comparaison des
niveaux à la fontaine (9 V), les réussites des cercles et la plaisanterie de
l’anneau.

**Contrôle local du lot :** comparaison à la capture des chapitres 6–10 avant
intervention : titres et blocs `picture`/`details` strictement identiques.
Le contrôle des tests, du lecteur et des autres dérivés appartient à la réception
globale après stabilisation des trois lots ; aucun dérivé généré par cet auteur.

## Chapitres 11 à 16 et épilogue

### Lot 3 — trente groupes de retouches locales

Les extraits ci-dessous sont exacts ; « retrait » désigne uniquement les phrases
identifiées, jamais la scène ni la section. Invariants communs à F01–F30 :
événements, ordre, relations, secrets, blessures, équipement et données LitRPG
conservés. Aucun changement dans les fenêtres, aucune modification du lore.

| Groupe | Chapitre / section | AVANT exact court | APRÈS exact court ou retrait | Raison et invariants particuliers |
|---|---|---|---|---|
| F01 | 11 I | « Elle avait économisé. » / « Compté. » / « Et recommencé le lendemain. » | « Elle avait compté ses économies, puis recommencé le lendemain. » | Réunir une fragmentation mécanique ; travail et acquisition payante des pierres inchangés. |
| F02 | 11 I | « Mais ils étaient entrés ensemble. » jusqu’à « Et quitté le donjon tous les trois. » | « Mais ils étaient entrés ensemble, avaient appris à corriger leurs erreurs et quitté le donjon tous les trois. » | Fluidifier le bilan sans supprimer erreurs, apprentissage ou retour des trois compagnons. |
| F03 | 11 II | « Elle plaisantait. » / « Intervenait lorsqu’un silence devenait gênant. » / « Et savait changer de sujet lorsque Hasol se refermait. » | « Elle plaisantait, intervenait lorsqu’un silence devenait gênant et savait changer de sujet lorsque Hasol se refermait. » | Rendre moins haché le rappel du rôle social de Yoon ; réparation progressive avec Ray conservée. |
| F04 | 11 VII | « Elle ignorait qu’elle venait de regarder son père partir pour la dernière fois. » | Retrait de cette seule phrase. | Ne pas annoncer la mort avant la scène de nouvelle ; titre, dispute et départ sans adieu inchangés. |
| F05 | 11 VIII | Bloc de « Iseria se mit à pleurer. » à « Elle pleurait avec une douleur si profonde qu’Hasol ne l’avait jamais entendue dans sa voix. » | « Iseria se mit à pleurer avec une douleur qu’Hasol ne lui avait jamais entendue dans la voix. » | Garder l’intensité sans comparer longuement les catégories de pleurs ; effondrement maternel conservé. |
| F06 | 11 IX | « Et cela ne changeait rien. » / « Son père était toujours mort. » | Retrait de ces deux phrases après « Aujourd’hui, elle venait de vaincre un adversaire bien plus puissant. » | Laisser le désir de courir au bureau paternel porter la perte ; victoire au mannequin et absence de joie intactes. |
| F07 | 11 IX | Bloc de « Elle avait travaillé. » à « Et recommencé. » | « Elle avait travaillé, chassé, souffert ; après chaque échec, elle avait recommencé. » | Varier la cadence de l’évocation des efforts ; souffrance et persévérance conservées. |
| F08 | 11 X | « — Mais je crois que tu essaies de juger cette journée avec ce que tu sais maintenant. » | « — À ta place, j’aurais cru avoir le temps, moi aussi. » | Zio se situe auprès d’Hasol plutôt que d’analyser son raisonnement ; aucun souvenir personnel nouveau ni réconciliation posthume. |
| F09 | 12 VIII | Bloc de « La vie reprit. » à « Et ses journées qui ne se déroulaient jamais exactement comme prévu. » | « La vie reprit entre les rapports à corriger, les outils à réparer et les engagements de chacun. » | Donner du relief à la transition avec les rapports, outils et engagements déjà présents juste avant ; aucune journée ni péripétie ajoutée. |
| F10 | 12 VIII | « Elle n’abandonnait pas les activités de son père. » / « Elle apprenait enfin à ne pas essayer de tout faire seule. » | Retrait après « Elle commença à répartir les responsabilités différemment. » | La délégation et ses hésitations sont montrées par la scène suivante ; responsabilités commerciales conservées. |
| F11 | 12 IX | Bloc de « Pour la première fois, elle comprit vraiment ce qu’il lui avait dit. » à « Mais elle pouvait aussi construire quelque chose de beaucoup plus durable. » | Retrait des trois paragraphes après « Elle contempla le registre de la commande. » | Éviter la morale redoublant le retour du marchand et les commandes ultérieures ; refus initial, retour et réussite inchangés. |
| F12 | 12 X | « L’absence d’Armin n’avait pas disparu. » / « Elle avait simplement trouvé une place dans les journées qu’Hasol continuait de vivre. » | Retrait après « Puis elle reprenait la conversation. » | Le sourire triste à la reprise d’une phrase paternelle suffit ; deuil non guéri ni effacé. |
| F13 | 13 X | « Elle pouvait aimer ceux qui étaient là sans cesser d’aimer celui qui manquait. » | Retrait de cette dernière phrase du paragraphe du repas. | Laisser coexister souvenir du père et plat demandé par Zio sans expliquer leur signification ; mariage et bonheur conservés. |
| F14 | 13 XI | « — Tu as peur de quelque chose que tu ne comprends pas. Ce n’est pas une honte. » | « — Je ne sais pas non plus ce que j’aurais fait devant cette fenêtre. » | Remplacer la validation professorale par une incertitude partagée ; Zio n’acquiert aucune information supplémentaire sur les portails. |
| F15 | 13 XI | « Il existait toujours un adversaire inconnu. » / « Un combat mal préparé. » / « Une décision dont on ne connaissait pas les conséquences. » | « Il restait des adversaires inconnus, des combats mal préparés, des décisions dont on ne connaissait pas les conséquences. » | Fluidifier l’énumération sans modifier les peurs ni les préparatifs du lendemain. |
| F16 | 14 I | « Elle ignorait encore que ce serait leur dernier petit déjeuner ensemble. » | Retrait de cette seule phrase. | Éviter la seconde annonce omnisciente d’un dernier moment ; petit déjeuner, cueillette et mort à cinquante-six heures inchangés. |
| F17 | 14 III | « Elle devait chercher. » / « Comme les autres. » | « Elle devait chercher comme les autres. » | Réunir la précision sans affaiblir la limite d’Œil ; aucune localisation magique de personne ajoutée. |
| F18 | 14 III | « Mais cette victoire ne changea rien à ce qui s’était produit. » | Retrait après « La brèche se referma. » | La demande de rentrer avec sa mère exprime déjà l’irréparable ; fermeture et décès conservés. |
| F19 | 14 IV | Bloc de « Zio ne lui dit pas que sa colère était inutile. » à « Il se contenta de prendre son propre équipement. » | « Zio prit son propre équipement. » | Montrer le soutien par sa décision de l’accompagner, sans commenter trois réponses qu’il ne donne pas ; départ commun préservé. |
| F20 | 14 XII | « Mais elle ne ressentait plus rien en l’entendant. » | « Elle écoutait les éloges sans savoir quoi en faire. » | Éviter une formulation absolue en regard de la réaction au jeune chasseur ; aucune joie réparatrice ajoutée. |
| F21 | 14 XII | « Le monde entier commençait enfin à la reconnaître comme une chasseuse légendaire. » / « La seule chose qu’elle aurait voulue, c’était que son père et sa mère soient encore là pour le voir. » | Retrait de ces deux derniers paragraphes narratifs, après « Hasol ferma les yeux. » | Terminer sur les deux voix manquantes plutôt que répéter le bilan reconnaissance/perte ; salon, étreinte, pleurs et titre final conservés. |
| F22 | 15 IX | « — Je sais qu'il y a une assiette devant toi. » | « — J'aimerais manger avec vous. Il y a une assiette devant toi. » | Donner à Zio un souhait personnel au repas ; plaisanterie de Ray sur la carte et retrait du document inchangés. |
| F23 | 15 X | « Mais Zio lui interdit presque de passer la seconde nuit dans l'atelier. » | « Mais Zio insista pour qu'elle ne passe pas la seconde nuit dans l'atelier. » | Soutien insistant plutôt qu’interdiction conjugale ; départ du lendemain et autorité tactique conservés. |
| F24 | 15 X | « — Parce que quelqu'un doit réfléchir pendant que tu prépares ta prochaine attaque. » | « — Parce que je m'accroche au plan. Ça m'aide. » | Exprimer sa façon personnelle de tenir face à sa peur, sans rabaisser Hasol ; préparation commune intacte. |
| F25 | 15 X | « Ces chiffres n'étaient pas des effectifs. » / « Une unité de quatre-vingts points pouvait rassembler des chasseurs de raretés différentes. » | Retrait de ces deux paragraphes ; « L'ensemble représentait plusieurs dizaines de personnes, chacune avec son équipement, son expérience et son rôle. » conservé. | L’explication explicite de l’officier en début de section reste en place ; plafond 250, groupe 50 et répartition 80/70/50 inchangés. |
| F26 | 15 X | « Mais au lieu de ressentir de la fierté, elle se demanda seulement combien de personnes risquaient de ne pas rentrer chez elles. » | « Elle se demanda combien de personnes risquaient de ne pas rentrer chez elles. » | Garder la peur des pertes sans invalider systématiquement toute fierté ; risque et mobilisation inchangés. |
| F27 | 16 IV | « — Suffisamment. » après « — Tu n'as pas dormi depuis combien de temps ? » | « — J'ai assez dormi. » | Corriger l’esquive temporellement incohérente ; Samia ne donne toujours aucune durée et reste épuisée. |
| F28 | 16 IV | « — Mais tu ne peux pas vivre à sa place. » | « — Je voudrais qu'elle revienne aussi. Je ne sais pas comment l'aider à s'arrêter. » | Zio partage le souci pour Samia plutôt que conclure par une maxime ; isolement de Samia et absence de jalousie inchangés. |
| F29 | 16 VII | « Il ne s'agissait pas de quatre cents personnes. » / « Seulement de quatre cents points de rareté, répartis entre plusieurs dizaines de combattants. » | « Plusieurs dizaines de combattants allaient devoir coordonner leurs mouvements. » | Ne pas refaire le cours points/effectifs ; plafond 400, groupe 50, renforts 350 et exclusion des unités logistiques conservés. |
| F30 | 16 VIII | « Hasol ne savait pas encore que c'était la dernière fois qu'ils la franchissaient ensemble. » | Retrait de cette seule phrase. | Laisser la tasse, la couverture et les projets conserver leur présent vécu ; départ, titre « La dernière nuit » et sacrifice ultérieur inchangés. |

### Couverture attestée du premier passage (avant complément)

Lecture continue de la narration, fenêtres exclues, attestée pour :
11 I–II et VII–X ; 12 VIII–XI ; 13 I–XI ; 14 I–IV et XII ;
15 IX–X ; 16 IV et VII–VIII ; épilogue intégral.
Le début de 11 III a seulement été aperçu avec la fin de II.

Sections relues intégralement **sans modification** : 12 XI ;
13 I–IX ; 14 II ; épilogue. Dans les sections retouchées, les autres
passages lus sont conservés, notamment les émotions du mariage,
les apprentissages longs et les détails domestiques.

**Réserve de couverture :** la lecture continue intégrale des autres sections
du lot n’est pas attestée par cette passe. Restent à relire : 11 III–VI ;
12 I–VII ; 14 V–XI ; 15 I–VIII et XI–XIV ; 16 I–III, V–VI et IX–XV.
Cette limite interdit de présenter ces trente groupes comme une recette
éditoriale exhaustive des six chapitres. Le contrôle indépendant doit compléter
cette couverture, en particulier le dénouement adulte.

### Complément de lecture et de révision de la fin

Lecture continue complémentaire achevée pour les **42 sections restantes**,
dans leur état après F01–F30 : **11 III–VI ; 12 I–VII ; 14 V–XI ;
15 I–VIII et XI–XIV ; 16 I–III, V–VI et IX–XV**. La narration a été
extraite en mémoire par segments, hors `picture` et `details`, sans réécriture
du fichier entier. Guide local entier, guide commun et section writer,
plan directeur entier et références pertinentes du lore ont été consultés.
Cette couverture complète celle de la première passe ; elle ne revendique
pas une seconde lecture des sections déjà attestées par celle-ci.

**Sept groupes supplémentaires F31–F37**, appliqués par patches contextuels :

| Groupe | Chapitre / section | AVANT exact | APRÈS exact ou retrait | Raison et invariants particuliers |
|---|---|---|---|---|
| F31 | 11 III | « Jusqu’à présent, elle associait surtout sa rémunération à une amélioration réussie. » / « Une rune remise au client. » / « Un résultat visible. » / « Un travail terminé. » | « Jusqu’à présent, elle associait surtout sa rémunération à une amélioration réussie, à une rune remise au client une fois le travail terminé. » | Réunir la fragmentation du même raisonnement ; rémunération des analyses, devis et apprentissage avec Orven et Armin préservés. |
| F32 | 11 V | « Hasol sentit une chaleur agréable lui monter dans la poitrine. » | Retrait de cette seule phrase ; suite conservée : « Cela faisait longtemps qu’elle n’avait pas entendu son père rire aussi naturellement lorsqu’elle racontait ses entraînements. » | Le rire paternel et l’enthousiasme portent déjà le bonheur ; dîner, petite épée et espoir de rapprochement inchangés. |
| F33 | 12 VI | « Et elle comprenait enfin pourquoi leur première défaite avait été nécessaire. » / « Ils n’avaient pas seulement manqué de puissance. » / « Ils avaient manqué d’un regard différent. » | Retrait de ces trois paragraphes seulement ; clôture conservée : « Cette fois, réellement cinq. » | Ne pas qualifier la défaite de nécessaire après avoir montré l’apport de Samia ; fuite initiale, mécanisme, victoire collective, coffre et autonomie de Samia inchangés. |
| F34 | 12 VII | « Ce soir-là, elle comprit quelque chose qu’elle n’aurait pas su expliquer quelques mois auparavant. » / « Elle pouvait être heureuse. » / « Et son père pouvait continuer à lui manquer. » / « Les deux sentiments n’étaient pas obligés de s’effacer l’un l’autre. » | Retrait de ces quatre paragraphes seulement ; raccord conservé : « Puis elle reprit son repas. » puis « En rentrant, Hasol trouva Iseria dans le salon. » | Laisser le souvenir, la douleur, la main de Yoon et la reprise du repas faire coexister bonheur et manque ; aucune guérison du deuil ni scène retirée. |
| F35 | 14 V | « Et toutes avaient atteint le niveau maximal d’amélioration. » / « +15. » | Retrait de ces deux paragraphes seulement ; phrase conservée : « À présent, toutes étaient améliorées à +15, sans avoir changé de rareté. » | Supprimer le doublon immédiat ; treize pièces rares bleues 6★ +15, cadeaux paternels, réserve et fenêtres intégralement conservés. |
| F36 | 15 I | « Elle ne savait pas encore combien cette image lui manquerait. » | Retrait de cette seule phrase de clôture. | Laisser le déjeuner heureux et l’image solaire de Samia exister avant le drame, sans l’annoncer ; lettre, visite promise, cousin et suite tragique inchangés. |
| F37 | 16 XI | « Mais un Gardien ne choisissait pas toujours les batailles qu'il devait mener. » / « Parfois, il devait simplement décider ce qu'il refusait de laisser détruire. » | Retrait de ces deux paragraphes seulement ; raccord conservé : « Il n'aurait jamais voulu devenir un souvenir. » puis « Zio ouvrit son interface. » | Éviter la généralisation morale entre le désir personnel de vivre et le choix fatal ; motivations de Zio, famille, souvenirs, adieux, 0 % conservés, sacrifice et issue intacts. |

**Sections relues intégralement sans retouche dans ce complément :**

- 11 IV, VI ;
- 12 I–V ;
- 14 VI–XI ;
- 15 II–VIII, XI–XIV ;
- 16 I–III, V–VI, IX–X, XII–XV.

Les autres passages des sept sections retouchées sont conservés. En particulier,
les dialogues tactiques et protecteurs de Zio n’ont pas été modifiés pour
atteindre un quota ; les adieux, le bouclier, la tasse, les dessins du berceau,
les réactions distinctes des survivants et toute l’activation temporelle restent
intacts. Aucun geste, objet, fait, donnée LitRPG, scène, issue, secret, date,
relation ou révélation future ajouté par ce complément.

**Contrôle de conservation effectué après ces patches**, contre le manuscrit
de `avant.tar` : les **153 blocs `picture` et 153 blocs `details`** sont
strictement identiques, ainsi que les titres dans leur ordre et l’épilogue
entier. Aucun test automatisé ni génération de dérivé exécuté par ce réviseur ;
ce constat de conservation ne vaut pas résultat de la recette globale.
Seuls le manuscrit et ce marqueur documentaire ont été modifiés par lui ;
aucun lore, script, test, lecteur, archive, autre document, commit ou push.
Les retouches restent soumises à la relecture stylistique de l’auteur.
La réserve de couverture de la première passe est donc levée par ce complément,
sans réécrire son compte rendu historique ni anticiper la recette indépendante.

### Contrôles locaux du premier passage du lot 3

Comparaison directe avec le manuscrit de `avant.tar`, limitée du titre du
chapitre 11 à la fin : 42 blocs `picture`, 42 blocs `details` et les blocs
`div` comparés identiques octet pour octet ; titres et ordre identiques.
Épilogue intégralement identique, donc dialecte, traduction et séquence
douze DONG/un DING préservés. Aucun lecteur ni dérivé régénéré par cet auteur ;
la recette globale après stabilisation appartient au contrôle indépendant.
Pas de commit/push, pas d’impact sécurité ou performance attendu de ces seules
retouches de prose. La réserve de couverture de ce premier passage a été levée
par le complément F31–F37 ; l’appréciation stylistique reste à relire par l’auteur.

## Contrôle indépendant et dérivés

### Baseline avant révision

Commande : `python3 -m unittest discover -s tests -v`.
Résultat de départ : **148 tests réussis**, en 26,559 s.
Journal externe : `/tmp/opencode/revision-livre1-2026-12-01/tests-avant.log`.
Invariants relevés dans la sauvegarde : **16 chapitres + épilogue,
177 titres de niveau 2 (sommaire compris), 153 fenêtres**.

### Stratégie de réception

La QA a identifié les tests de conservation historique qui comparent la prose
octet pour octet. Leur preuve d’origine ne doit pas être remplacée. Un nouveau
journal fermé d’éditions permettra de revenir exactement au manuscrit de départ
avant d’appliquer la chaîne de contrôles historiques. Les assertions métier et
de sécurité continueront de lire la source courante, non cette projection.
La comparaison automatique des fenêtres et des titres ne remplace pas la revue
littéraire indépendante du diff.

### Revue indépendante des chapitres 1–10

**GO sur les soixante groupes E01–E29 et M01–M31.** Le reviewer a confronté
l’intégralité du diff de ces chapitres au journal, avec lecture contextuelle
des passages sensibles : positions pendant le combat du 10, déclencheur
d’Infiltration, découverte des Énergie à +9 et seconde conversation à la fontaine.
Aucun contresens, déplacement contradictoire, suppression de scène ou changement
de donnée identifié ; raccords DEC-246 préservés.

Contrôle indépendant de la tranche avant le chapitre 11 : **111 fenêtres** et
**114 titres Markdown** comparés identiques dans leur ordre. La revue a porté
sur 42 sections modifiées ; elle n’est pas présentée comme une seconde lecture
continue exhaustive ni comme une certification orthotypographique.

### Revue indépendante des groupes F01–F30

**GO de la QA sur les trente groupes F01–F30**, après comparaison en contexte
au snapshot de départ. Aucun fait, savoir anticipé, étape d’apprentissage ou
scène nécessaire supprimé dans ces retouches. Les manifestations concrètes du
deuil subsistent sans guérison artificielle.

Contrôles sensibles : la réplique de Zio sur la fenêtre reste hypothétique après
les explications d’Hasol (F14) ; « J’ai assez dormi » est bien une esquive de
Samia, non un constat de récupération (F27) ; les points et les effectifs restent
distincts dans la préparation du raid (F25/F29). Les neuf fenêtres des sections
retouchées contrôlées et l’épilogue entier sont octet-identiques au départ.
Le complément F31–F37 a ensuite reçu son propre GO ci-dessous.

### Clôture de la revue de la fin, F31–F37

**GO final éditorial et continuité pour F01–F37.** Les sept retouches du
complément ont été comparées en contexte au snapshot : aucune anomalie concrète
relevée. Motivations de Zio, décision fatale à 0 % conservés, deuil, rôle de Samia,
états runiques et apprentissage commercial restent intacts.

La QA a aussi vérifié que les **35 sections du complément annoncées sans retouche
sont octet-identiques** au départ. La lecture complémentaire des 42 sections lève
la réserve du premier passage : la narration de tout le livre a bien été couverte
par les auteurs-réviseurs. Cette couverture et la revue du diff ne prétendent pas
constituer une double lecture exhaustive ni une certification orthotypographique.

L’état éditorial a été figé pour la preuve inversible après ce GO et celui des
chapitres 1–10. Les assertions métier restent sur la source courante.

### Travaux concurrents hors lot constatés

Pendant cette révision, une comparaison à la sauvegarde a détecté des ajouts
dans cinq référentiels du lore concernant la fin du **livre II** et les décisions
DEC-247–252. Ces écritures ne proviennent pas des auteurs-réviseurs du présent
lot, qui n’ont modifié que la prose du I et leurs rubriques de ce journal.
Elles sont conservées sans annulation ni incorporation à notre bilan éditorial.
Les SVG du I sont restés identiques à la sauvegarde lors de ce contrôle.
La recette devra distinguer un éventuel échec lié à cet autre travail d’une
régression de la présente révision ; un résultat global ne sera attesté que sur
un état effectivement stable.

### Contrôle mécanique après F37

Comparaison directe au membre du tar de départ : **195 titres Markdown,
153 blocs `picture`, 153 blocs `details` et cinq commentaires HTML** identiques,
dans leur ordre ; épilogue entier inchangé. Le manuscrit comprend toujours les
seize chapitres et l’épilogue. Les **97 groupes de retouches** sont répartis en
E01–E29, M01–M31 et F01–F37.

Le texte, fenêtres exclues, passe d’environ **177 002 à 175 828 mots** avec le
même comptage indicatif : allègement net de 1 174 mots, soit environ 0,66 %.
Ce n’est ni un quota de réduction ni une mesure de qualité : les scènes longues
et les répétitions utiles sont volontairement conservées.

SHA-256 après F37 :
`63266c370bc5b2ed16cf566510661aa232a02065fff8b4a02cffa513be76679d`.
Trace externe : `/tmp/opencode/revision-livre1-2026-12-01/controle-manuscrit.json`.

Lecteur régénéré par `python3 scripts/generer_lecture.py`, puis `--check` réussi.
`python3 scripts/generer_fenetres.py --check` : **153 fenêtres / 306 SVG à jour**,
sans régénération ni changement d’asset nécessaire.
`git diff --check` sur les chemins du lot contrôlés : aucune erreur signalée.

Sécurité : `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tests python3 -m unittest
test_securite_documents -v` : **cinq tests réussis**, incluant les documents
entiers, les injections hors fenêtres et la passivité des SVG. Aucun code actif,
ressource distante, dépendance ou changement de présentation ajouté par ce lot.

### Recette finale et preuve de conservation

**Réception locale achevée : 168 tests réussis**, suite complète réexécutée par
l’orchestrateur après livraison des adaptations de tests des deux lots :
`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`, en 31,969 s.
Trace : `/tmp/opencode/revision-livre1-2026-12-01/tests-finaux.log`.
Le contrôle de fraîcheur du lecteur et des 153 fenêtres / 306 SVG a été relancé
avec succès sur ce même état ; SHA du manuscrit inchangé depuis F37.

La première tentative intermédiaire de recette avait trouvé la nouvelle fixture
du I encore absente et les contrats du II en cours d’adaptation. Elle ne constituait
pas une réception ; les erreurs correspondantes sont levées dans l’exécution
finale ci-dessus. Aucun texte du II ou référentiel n’a été rétabli à son ancien
état pour satisfaire les tests de ce lot.

Le journal fermé `tests/fixtures/revision_livre1_20261201.json` contient **103
éditions machine**, obtenues par diff de lignes, correspondant aux **97 groupes
éditoriaux** du journal humain. Ces unités diffèrent : un groupe de travail peut
produire plusieurs substitutions disjointes. Le journal machine conserve les
textes exacts et les positions Unicode ; il ne constitue pas un second manuscrit.

SHA-256 de cette nouvelle fixture :
`f215faa09d4966755a793a19487f4c0728c948652947803ee2ca5a5c46cb1d73`.
Son inversion retrouve exactement le SHA initial `17ad1c80…abc3e` ; le rejeu
reconstruit le SHA final `63266c37…76679d`. Aucune dépendance permanente au tar.

Le test-writer a exécuté **12 tests dédiés** et **88 tests ciblés** : journal
tronqué/corrompu, ordre, chevauchement, bornes, mutations hors journal,
suppression/duplication/déplacement, préfixes/suffixes/dernier LF, conservation
des fenêtres, titres, ancres, sommaire, commentaires et épilogue. Les assertions
métier restent sur la source courante. Les **huit fixtures historiques de départ
sont octet-identiques** ; aucune ancienne preuve remplacée.

Fichiers de maintenance propres à cette révision :

- `AGENTS.md` : rappel borné de l’autorisation et lien vers ce journal ;
- manuscrit du I : seules les retouches E/M/F recensées ;
- `lecture.html` : export régénéré, jamais modifié à la main ;
- ce journal : justification éditoriale et résultats de réception ;
- `tests/revision_livre_i_support.py`, `tests/test_revision_livre_i.py` et la
  nouvelle fixture : preuve fermée, aller-retour et mutations ;
- adaptations ciblées des comparaisons historiques I dans
  `tests/donjons_academiques_support.py`, `tests/test_donjons_academiques.py`,
  `tests/test_import_livre_i.py`, et protocole dans `tests/README.md`.

Les évolutions concurrentes du livre II et de ses tests restent attribuées à leur
propre lot. `git diff --check` sur les chemins contrôlés et sur ce nouveau journal
réussit. Aucun commit, push, publication ou déploiement exécuté par cette révision.

## Limites

La révision porte sur les défauts discutés dans l’analyse, sans prétendre être
une certification orthotypographique exhaustive. Les choix stylistiques sont
des choix de révision proposés à la relecture de l’auteur, pas de nouvelles
règles de canon.
