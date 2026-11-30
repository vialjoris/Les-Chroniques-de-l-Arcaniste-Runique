# Contrôles de l’intégration du 30 novembre 2026

## Périmètre et retour arrière

Exécution locale autorisée par « ok go » après le
[plan d’intégration](plan_integration_conversation_30_11_2026.md).
Pas de chapitre 13 rédigé, commit, push ou déploiement.

Arbitrages explicites reçus avant modification :

- Samia reste **Marcheuse du voile, rang Commun jusqu’au III** ; la phrase
  annonçant son rang Astral au chapitre 9 doit être corrigée.
- Au chapitre 10, Dernier Rempart est réglé à **3 % de PV conservés / 97 %
  sacrifiés**. Le lancement échoue faute de Mana, sans sacrifice effectif de PV.

Arbitrage ciblé supplémentaire pendant l’audit des fiches : les anciennes
runes de Samia étaient explicitement violettes dans la source 9025, pas de
rareté inconnue. Trois fiches à +9 présentaient quatre secondaires. L’auteur
retient **trois légendaires (R003/R006/R008), cinq épiques**, sans changement
de valeurs ni du nouvel équipement. Le choix délégué bleu par défaut ne
s’applique donc pas aux cinq anciennes pièces épiques.

Instantané de l’arbre local avant intervention, fichiers non suivis compris :
`/tmp/opencode/integration-30-11-yjSbU2/worktree.tar`. Diffs de l’index et du
travail, état Git et manifeste SHA-256 des 42 sources de conversation/PNG
conservés dans le même dossier. La lecture de l’archive a été contrôlée.
Le retour arrière doit restaurer seulement les chemins du lot, jamais l’arbre
global depuis HEAD.

Le contrôle SHA-256 des **42 conversations et PNG** du manifeste a été réexécuté
après la première passe textuelle : aucun fichier source modifié ou supprimé.
Les treize liens locaux du plan, de cet audit et de l’index visuel sont résolus.

## Contrôles de départ

- 112 tests réussis avant import.
- I : 153 fenêtres / 306 SVG à jour.
- II : 36 fenêtres / 72 SVG à jour.
- Lecteur du I à jour.

Ces résultats sont la baseline, pas la validation du lot étendu.

## Lot séparé du livre I — Dernier Rempart

Fenêtre `C16-F04` : ajout du taux de sacrifice **100 %** et de l’avertissement
fatal, sans changer les **0 % conservés** ni le dénouement. Retirer exactement
les trois lignes HTML ajoutées restitue le manuscrit reçu octet pour octet.
Seuls les deux SVG de cette fenêtre et le lecteur dérivé du I sont régénérés.
Comparaison indépendante avec l’instantané : **304 SVG du I identiques** ; les
deux seuls SVG différents sont `C16-F04.svg` et `C16-F04-mobile.svg`.

- SHA-256 du I avant : `a8b862d03e4d67530aaf24f61d34a8ecb7e2d13b43a730d2f1672bfb0e9957ac`.
- SHA-256 du I après cette clarification : `2d9455773d55e85b51eb1952111baa7b4de8a002eb810ef429cf1d02cfa127c6`.
- Contrôles des fenêtres du I et du lecteur réussis par l’agent de réalisation.
- Captures locales Chromium, fichiers SVG ouverts hors ligne : bureau
  **900 × 650**, mobile **390 × 844**. Fenêtres complètes, avertissement et
  pourcentages lisibles, pas de texte tronqué observé dans ces deux captures.

Le navigateur de bureau connecté à la session était indisponible ; les captures
ont été réalisées avec Chrome headless local, sans modifier les documents pour
la revue. Preuves temporaires : `rempart-I-bureau.png` et
`rempart-I-mobile.png` dans le dossier de l’instantané.
Ces observations ne constituent pas une attestation RGAA ni une preuve du rendu
GitHub sur tous les appareils.

## Documentation de navigation

Le README et la notice prioritaire du plan directeur renvoient vers la réception
actuelle au lieu d’imposer l’ancien état du II à trois chapitres. L’image du couple
dans le README est préservée ; les nouveaux designs sont reliés par un index,
pas insérés dans le roman. La mention erronée d’un premier réveil « à seize ans »
dans le README est raccordée à DEC-115 : quinze ans, veille des seize ans et de
la Révélation, sans toucher au récit.

## Contrôle visuel des nouvelles fenêtres du II

Quatorze captures Chromium locales ont été ouvertes et examinées : variantes
mobile (390 pixels de viewport, SVG de 320 pixels) et bureau (900 pixels de
viewport, SVG de 680 pixels), avec hauteur adaptée au contenu. Échantillons :
Déchirure `L2-C9-F02`, introduction d’inventaire de Yoon `L2-C10-F01`, cadeau
paternel `L2-C10-F68`, réglage de Dernier Rempart `L2-C10-F118`, fiche de
Ténébria `L2-C11-F01`, introduction et première rune de Ténébria
`L2-C11-F02`/`F03`, Croissance Astrea `L2-C12-F02`, puis ancienne Fatal épique
de Samia `L2-C10-F26` après application de DEC-238.

Dans ces captures : cadres complets, texte lisible, pas de troncature observée ;
couleurs distinctes des classes/runes, bonus runiques bleus, valeurs naturelles
séparées, réglage Rempart 3 %/97 % et Déchirure 10 % cohérents. Les 122 pièces
sont présentées dans des fiches distinctes, plutôt qu’un unique SVG démesuré.
Les captures ne remplacent pas les tests de concordance ni une validation réelle
de GitHub ou au lecteur d’écran. La Fatal épique de Samia apparaît bien violette
dans les deux variantes ; la concordance exhaustive des cinq épiques et trois
légendaires relève du contrat DEC-238.

Preuves temporaires : `controle-L2-*.png` et `controle-Samia-DEC238*.png` dans
le dossier de l’instantané.

## Réception finale du lot étendu

**Réception locale acceptée après stabilisation.** Vérification indépendante
exécutée après libération de tous les fichiers par les agents :

- `python3 -m unittest discover -s tests -q` : **130 tests réussis** en environ
  26 secondes dans cet environnement, tests de sécurité compris.
- Fenêtres du I : **153 / 306 SVG à jour** ; lecteur du I à jour.
- Fenêtres du II : **199 / 398 SVG à jour**, dont 163 nouvelles fenêtres et
  326 nouveaux SVG ; les **72 anciens SVG du II sont identiques à l’instantané**.
- Les empreintes des deux manuscrits et des référentiels personnages/runes sont
  **identiques avant et après** l’ensemble de ces commandes sans écriture.
- Douze chapitres / 189 sections ; aucun chapitre 13, identifiants techniques
  invisibles, marqueurs temporaires retirés, IDs de fenêtres uniques.
- `git diff --check` réussi ; HEAD inchangé :
  `d335f4866c84903fb803c4f979f81b1806a16b27`. Aucun commit/push effectué.

SHA-256 du manuscrit II à la réception 8–12, avant harmonisation DEC-239 :
`45fc25242a3af49b848e77940e25b2f9b983d5cccf92adc2cecb6e2b46d6d5f3`.
Les sources de conversation et les PNG restent conformes aux 42 empreintes de
réception. Les mesures de poids/hauteur des SVG et le manifeste des 42 unités
figurent dans la note de réception ; aucune performance réseau universelle n’est
revendiquée.

**Nom résolu par DEC-239 :** Griffon d'Argent ; harmonisation locale des trois
mentions du chapitre 12, sans régénération des fenêtres. L’empreinte du manuscrit
ci-dessus décrit le contrôle antérieur à cette harmonisation ; voir
`harmonisation_griffon_argent.md` pour ce sous-lot et ses limites de contrôle.

**Réserves maintenues :** signification des comptes bruts 25/15/4 non déduite, ordre général des calculs et
arrondis non inventé, paramètres futurs encore ouverts. Les critiques des deux
fiches citées sont justifiés ci-dessous par DEC-076. Origine/droits précis des
visuels à documenter avant exploitation externe. Aucun de ces points n’autorise
à écrire le chapitre 13 ou à publier le dépôt.

Les exécutions globales croisées avec les écritures de conversion ne sont pas
retenues comme recette : le contrôle des empreintes avant/après a révélé des
changements concomitants du corpus. Un échec transitoire « transcription absente »
pendant le dépliage/régénération des enveloppes ne justifie pas d’affaiblir le
test ; la recette exige un corpus stable et les contrôles sans écriture à jour.

### Première revue éditoriale indépendante

Revue favorable : versions retenues et prose comparées aux sources, V2 du 11
complète, XI corrigée du 12 et exclusion des scènes futures du 13 confirmées.
Aucune omission narrative détectée hors retraits éditoriaux journalisés.
La comparaison indépendante avec l’instantané confirme les corps 1–6 identiques
et le seul raccord fiscal exact au 7, hors nouvelle séparation et ancre du 8.
Les indices du 11 ne donnent pas aux personnages la fraternité révélée au 12.
Le résumé indirect de la divination dans XI du 12 reste celui de la version
composée reçue, sans développement technique ajouté avant le 13.
Cette revue ne valide pas encore les fenêtres ou la synchronisation des données.

### Revue documentaire indépendante

QA confirme la cohérence des références actives : vies et carillons 8–12,
Samia Commune, réglage de Dernier Rempart, Déchirure à 10 %, classe/actifs de
Ténébria, frontières des secrets et numérotation DEC-215 à DEC-237. L’arbitrage
supplémentaire des anciennes raretés de Samia est ensuite consigné en DEC-238.
L’ancienne réserve de couleur de Samia encore présente dans la rubrique
DEC-104 d’`AGENTS.md` a été corrigée sur la base textuelle DEC-153/154 : argentée
au II, pas un choix déduit des images.

Les DCC affichés d’Hasol et Ténébria se rattachent à la formule déjà canonique
DEC-076 (`150 + PA effective / 100`) : PA 22 430 → 374,3 % et PA 25 820 →
408,2 %. Aucun nouvel affixe CC/DCC ni barème de progression n’en découle.
Cela ne résout pas par extrapolation l’ordre général des opérations ou les
arrondis des autres caractéristiques.
Un contre-calcul indépendant confirme également les totaux affichés d’Hasol
(PV, Attaque, Défense, Vitesse, Mana, PA) et les PV/PA/Vitesse de Ténébria avec
les contributions de ces instantanés. Les fractions 5 288,8 / 1 734,4 / 811,2
correspondent aux affichages reçus 5 289 / 1 734 / 811 ; ce constat ne fixe pas
une règle générale d’arrondi pour le système.

### Revue de sécurité des sources

Avis favorable pour l’intégration locale selon le manifeste : aucun HTML actif,
lien distant ou secret technique identifié dans les plages retenues. La
recherche technique sur l’archive complète n’a pas révélé de clé privée, jeton
ou coordonnées explicites ; elle ne certifie pas l’absence exhaustive de données
personnelles rédigées en langage naturel et n’autorise aucune publication.

Les neuf PNG ont une structure et des CRC valides, sans octets ajoutés après
`IEND`. Ils contiennent une provenance **C2PA dans un chunk `caBX`** : ne pas les
qualifier de fichiers sans métadonnées. Ces références ne sont pas chargées
comme ressources HTML lors de l’affichage normal des images ; aucune validation
distante n’a été appelée. Originaux et métadonnées sont préservés.

Les générateurs ne sont pas des assainisseurs de HTML arbitraire. Leur sûreté
dépend de l’import borné et des contrôles du manuscrit complet et des SVG finaux.
Les tests de sécurité devront donc être réexécutés sur les sorties stabilisées.

### Revue des tests

Les anciennes fixtures restent inchangées. Les empreintes des corps 1–7 de la
nouvelle fixture ont été vérifiées contre l’instantané préimport, indépendamment
du manuscrit après import. L’inversion des trois lignes explicatives du I est
bornée à `C16-F04` et exige le SHA-256 complet d’origine.
Deux renforcements ont été demandés à `test-writer` après revue : refuser la
prose ajoutée après une formule de fin de chapitre et contrôler les occurrences
des 122 fiches, pas seulement l’ensemble de leurs identifiants.
Ils ont été réalisés puis relus favorablement : suffixe fermé avec ancre exacte
du chapitre suivant, rejet des IDs dupliqués avant écrasement et mutations
associées. Le contrat DEC-238 vérifie séparément le ledger et les bulles HTML
contre un attendu indépendant : cinq anciennes Samia épiques, trois légendaires.
Les renvois DEC explicites des références actives ont également été contrôlés :
ils pointent tous vers une entrée existante du registre ; les 24 entrées nouvelles
DEC-215 à DEC-238 sont uniques.

### Revue indépendante des données

QA confirme les 122 fiches et leurs identités uniques contre les passages
sources : 44 Hasol, 56 compagnons avant/après, 22 Ténébria. Compositions,
étoiles, affixes ordonnés, agrégats et raretés DEC-238 concordants. Les cadeaux
paternels R033/R039 sont conservés et les identités entre vies séparées.
Le tiroir du 12 n’ajoute ni acquisition de runes ni Savoir runique.

Le seul manque de suivi factuellement relevé a été corrigé : au chapitre 12 X,
Hasol confie à Armin l’avoir vu dans un cauchemar de tempête de sable
(42185–42195). Ce savoir limité figure désormais dans son suivi et la ligne
12 IX–XI ; il ne connaît par déduction ni tous les rêves, ni les retours,
ni Vision ou son mécanisme. La correction ne touche pas la narration.

**Clôture QA : GO pour l’intégration locale 8–12**, après vérification de cette
correction et des statuts de livraison. Aucun nouveau défaut bloquant ou important
relevé ; pas d’autorisation de publication ou de chapitre 13.

Le manifeste final `livraison-manifest.json`, dans le dossier de l’instantané,
recense **352 fichiers créés/modifiés** par rapport à l’état local reçu et les
**dix nouveaux apports préexistants inchangés** (conversation et neuf PNG).
Il permet de distinguer le lot des modifications déjà présentes avant intervention.
