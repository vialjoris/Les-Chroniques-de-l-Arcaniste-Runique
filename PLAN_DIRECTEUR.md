# LES CHRONIQUES DE L'ARCANISTE RUNIQUE
## Dossier de transmission à Codex — plan narratif, canon et trajectoires

**Réception prioritaire du 30 novembre 2026 :** les anciens états du II ci-dessous
(trois chapitres, versions futures 4–12, grille et secrets antérieurs) sont des
repères historiques, pas le périmètre courant. L’auteur confirme tous les textes
déjà commités validés et autorise l’intégration locale des chapitres 8–12 reçus,
sans chapitre 13 rédigé ni commit/push. Appliquer le manifeste dans
[`docs/plan_integration_conversation_30_11_2026.md`](docs/plan_integration_conversation_30_11_2026.md)
et les références actives du [plan du II](PLAN_LIVRE_II.md). **Samia reste Commune
jusqu’au III** ; au II, Dernier Rempart est tenté avec **3 % de PV conservés**,
mais échoue faute de Mana sans sacrifice de PV. Le réglage fatal du I reste
**0 % conservés**. Cette notice n’atteste pas l’achèvement technique de l’import :
la note de réception et les contrôles du lot en rendent compte séparément.

**Actualisation prioritaire — DEC-171/178 à DEC-184 :** les chapitres 1 à 3 du II sont intégrés dans leur source distincte ; les ajouts Croissance III/VII du chapitre 1 restent à relire. Le chapitre 3 validé raconte le jalon de 32 cercles/32 runes en vie 2 à vingt-cinq ans, sans rétablir l’ancien objectif retiré de fin du II. Aucun chapitre 4 ni publication autorisé. Les fiches runiques complètes et la continuité DEC-180 restent obligatoires.

**État prioritaire — DEC-153/154 :** chapitre 1 du II validé et intégré dans sa source distincte, avec correction ciblée d’Iseria, raccord d’âge de Samia et distinction d’Aura/porteur. Voir `docs/integration_livre_2_chapitre_1.md`. Les anciennes notices de préparation sans chapitre sont historiques pour ce seul chapitre ; le II ne rejoint pas le manuscrit du I et aucun chapitre 2 n’est autorisé.

**Localisation des sources :** les noms historiques `new.txt` et `old.txt` ci-dessous renvoient désormais à [`docs/new.txt`](docs/new.txt) et [`docs/old.txt`](docs/old.txt), déplacés par l’auteur sans changement de contenu. Les copies de révision 1–4 sont également dans `docs/` ; voir la [notice de provenance](source.md#références-internes). Aucun changement des validations ou autorisations de rédaction.

> **Statut du document :** synthèse du canon établi dans les échanges et propositions de structuration. Les passages indiqués **[VALIDÉ]** sont des décisions de l'auteur ; **[À CONFIRMER]** signale une valeur ou une décision encore ouverte ; **[PROPOSITION]** désigne une piste créative que Codex ne doit pas imposer comme canon.
> **Cadre courant — DEC-110 à DEC-116 :** seize chapitres du livre I **lus et validés**, y compris 10–12 et 13 XI ; intégration de la dernière transmission autorisée. Seize chapitres au II, nombre du III à définir. Les notices anciennes « en lecture » ou « non autorisé » sont historiques ; aucune rédaction du II ni publication Git autorisée par ce GO.
>
> **Instruction fondamentale :** lire ce document et les chapitres déjà rédigés avant d'écrire ; ne jamais réécrire silencieusement une décision validée. Le manuscrit du livre I se trouve dans l’unique `livre_1_l_ascension_d_une_legende_oubliee.md` (anciennement `roman.md`) ; les fichiers de référence sont distincts.

**Travail du livre II — actualisé jusqu’à DEC-149 le 24 novembre 2026 :** préparation locale sur la branche `livre2`, sans autorisation de commit/push ni de rédaction de chapitre. Le livre II est intitulé *Le Vertige des vies oubliées* et son manuscrit distinct est `livre_2_le_vertige_des_vies_oubliees.md`. Le [plan dédié](PLAN_LIVRE_II.md) a ses seize titres, vies, points de sauvegarde et drames validés ; aucun emplacement dramatique ne reste ouvert. Le renommage du livre I ne modifie pas son texte ; les mentions historiques de `roman.md` désignent ce même manuscrit.

**Priorité de la nouvelle transmission — DEC-118 à DEC-128 :** pour le II, les anciennes formulations ci-dessous sur le poison de Ray, ses deux échecs de sauvetage, le quatuor astral à 50 points et le drame de Samia encore proposé sont **historiques et remplacées**. Premier drame : Ray et le loup alpha ; Yoon légendaire dans les nouvelles vies, donc ancien quatuor à 60 points, non admissible ; drame de Samia désormais validé. Consulter le plan dédié et les décisions pour les limites précises. Portails rouges au III uniquement. Ni ces changements ni le découpage proposé n’autorisent une révision du I ou la rédaction du II.

**Actualisation prioritaire — 23 novembre 2026 :** livre I complet validé. Notification des portails en XI du 13 ; Iseria morte au 14 ; centième boss de donjon : 13→14 cercles ; Siphon runique au niveau 40 et seuils 5 000/10 000 démons : 15 puis 16 cercles au 15. Grossesse, bataille orange et mort de Zio au 16, **Yoon/Ray/Samia survivants** ; réveil **en épilogue du I : Hasol a quinze ans, à la veille de ses seize ans et de la Révélation**. Cette position remplace le début du II une semaine avant, sans déplacer tous les autres retours. Voir [intégration 13–16](docs/integration_chapitres_13_16.md) pour versions, sources et limites ; DEC-116 pour Ténébria. Roman non illustré et paramètres non chiffrés inchangés.

---

# 1. Identité et intention du roman

- **Titre :** *Les Chroniques de l'Arcaniste Runique*.
- **Livre I :** *L'Ascension d'une légende oubliée*.
- **Format cible [VALIDÉ — DEC-030/080/115/149] :** trilogie ; livre I : vie 1 puis premier réveil en épilogue, seize chapitres ; livre II : onze réincarnations R1 à R11 (vies 2 à 12), seize chapitres, puis courte conclusion en vie 13 ; livre III : développement de la vie 13 et dénouement heureux durable avec Zio, nombre de chapitres à définir. Premier retour la veille de la Révélation ; vie 13 le jour de la Révélation ; aucun chapitre 17.
- **Genre :** fantasy LitRPG, aventure, progression, drame, relations humaines, runes et classes.
- **Protagoniste :** Hasol Shun, fille de bonne famille, yeux turquoise, longs cheveux brun sombre attachés en queue-de-cheval.
- **Voix :** troisième personne centrée principalement sur Hasol, prose française immersive, scènes développées, émotions incarnées par des gestes et des interactions, dialogues naturels, rythme non précipité.
- **Principe dramatique :** Hasol possède une classe légendaire et d'immenses statistiques magiques mais aucune compétence offensive au début ; son génie ne se révèle que par le système runique et une endurance forgée par les échecs.
- **Progression :** méritée, graduelle, avec limites concrètes, entraînement, blessures, argent, temps, XP et coopération.
- **Ne pas révéler prématurément :** les pouvoirs futurs, la tragédie finale, la rune temporelle, la véritable nature de la seconde chronologie.

## Direction éditoriale transversale [VALIDÉ — DEC-083]

L’auteur approuve le 21 novembre 2026 l’analyse conservée intégralement dans `lore/conversation_direction_oeuvre_2026-11-21.md` et demande qu’elle guide la suite. Il s’agit d’une orientation d’écriture, pas d’une nouvelle autorisation de rédaction ou de révision.

- **Livre I :** trouver sa valeur et sa place ; **livre II :** découvrir que progresser ne suffit pas à préserver les êtres aimés ; **livre III :** construire une vie heureuse sans nouvelle chance. Ces axes ne remplacent pas les jalons canoniques.
- Donner priorité aux années vécues, aux émotions et aux choix des personnages. Le système mesure une progression, pas la valeur d’une personne ni son bonheur. L’artisanat constitue un accomplissement propre, non une attente du premier sort offensif.
- Au II, distinguer les boucles par ce qu’elles changent en Hasol. Varier leur développement sans modifier leur nombre ni supprimer les répétitions validées ; éviter de raconter chaque démarrage et équipement à l’identique. Les vies interrompues doivent aussi contenir du bonheur et des liens qui ont compté.
- Préserver les avantages validés d’Hasol ; ne pas leur inventer de restrictions compensatoires. Travailler les difficultés de temps, de confiance, de coopération et les conséquences imprévues. Les enjeux sociaux possibles du donjon ne valident aucun conflit précis ni antagoniste supplémentaire.
- Chaque compagnon reste une personne au-delà de son utilité : Samia après sa transmission, Yoon dans sa trajectoire propre, Ray dans une réparation progressive. Les souvenirs d’Hasol ne lui donnent aucun droit sur Zio ; l’amour doit rester réciproque et librement reconstruit.
- Au III, assumer la promesse du prologue heureux : l’intérêt porte sur la façon d’y parvenir, pas seulement sur la survie du couple. Mémoire parfaite ne vaut pas omniscience.

# 2. Hiérarchie des classes et expérience [VALIDÉ]

**Équivalence d’inspiration validée par l’auteur — DEC-009 :** Commune ≈ 2★ natif de Summoners War ; Rare ≈ 3★ natif ; Légendaire ≈ 4★ natif ; Astrale ≈ 5★ natif. Cette correspondance concerne les personnages, pas les étoiles des runes. Les exemples externes au niveau 1 sont documentés dans `source.md`. Sur demande de correction de l’auteur, le chapitre 1 utilise désormais les quatre caractéristiques de départ du Danseur du ciel Vent non éveillé, rang 4★, niveau 1 (DEC-010). Mana et Puissance arcanique conservent leurs valeurs antérieures, faute de conversion définie.

| Rareté | Points d'équipe | Remarques |
|---|---:|---|
| Commune | 5 | Très répandue |
| Rare | 10 | Plus spécialisée ; progression en XP plus rapide que Légendaire à niveau comparable |
| Légendaire | 20 | Exceptionnelle ; meilleure probabilité de gros gains de caractéristiques, mais plus d'XP nécessaire |
| Astrale | 25 | Moins de dix cas recensés dans l'histoire, tous célèbres |

- Les classes ne déterminent **pas** mécaniquement la victoire. Équipement, niveau, compétences et expérience comptent.
- Les statistiques naturelles augmentent à chaque niveau sans répartition manuelle par le personnage. La rareté influence les chances de gains élevés, sans garantie déterministe.
- Rumeur non prouvée : les activités pratiquées avant de monter de niveau pourraient influer sur les gains ; ne pas présenter comme une loi confirmée.
- Équipe : **5 membres maximum, 50 points de classe maximum**. Duo Hasol (20) + Yoon (10) = 30/50, constitué au chapitre 5. Futur : Ray commun (5), trois membres et 35/50 au 10 ; Zio rare (10), quatre et 45/50 au 11 ; Samia Claire, Éclaireuse commune (5), cinq et 50/50 au 12. Ne pas appliquer au groupe de première vie la composition astrale ultérieure de quatre membres à 50/50, sans Samia.
- **Donjons [VALIDÉ — DEC-035] :** minimum trois membres pour accéder aux donjons. Cette contrainte motive l'acceptation de Ray par Hasol, distincte d'un pardon. Les modalités précises de cette condition restent **[À CONFIRMER]**, sans inventer contrôle magique, sanction ou dérogation ; elle ne s'applique pas aux chasses extérieures déjà racontées.
- Si Hasol monte de niveau durant une période de chasse partagée, examiner systématiquement si Yoon doit monter aussi : sa classe rare nécessite moins d'XP. Ne pas inventer une formule d'XP précise si elle n'est pas définie.

# 3. Runes et amélioration [VALIDÉ sauf précisions]

## Repères de cercles et de Vitesse [VALIDÉ — DEC-052, DEC-063 à DEC-067]

- **Normes au niveau 60 :** Commune 4 cercles, Rare 6, Légendaire 8. Classe astrale : nombre inconnu ; les légendes parlent de plus de dix, sans norme vérifiée ni total exact.
- **Exceptions :** Yoon et Zio ont huit cercles chacun au niveau 60, dans le haut du panier des classes rares. Ray et Samia sont des prodiges de classe commune ; les nombres individuels validés ne deviennent pas des normes ni des plafonds.
- **Obtention naturelle :** plus le personnage monte de niveau, plus elle devient difficile. Aucun barème ni application automatique aux compteurs de Croissance runique. Les courbes envisagées restent des **[PROPOSITIONS]** dans `lore/pistes.md`.
- **Vitesse :** augmente l'incantation et le déplacement ; la mobilité favorise l'esquive, sans probabilité automatique ou coefficient fixé.
- **Livre II seulement :** une hypothèse attribuera à la proximité d'Hasol en équipe une collecte de mana accrue et des cercles plus rapides. Son émission est validée, pas sa véracité ; aucun effet d'équipe confirmé.

## 3.1 Grades et affixes

**Toutes les runes ont une caractéristique principale.** Le grade fixe le nombre de **caractéristiques secondaires présentes dès +0** :

| Couleur | Grade | Secondaires à +0 | Total principal + secondaires |
|---|---|---:|---:|
| Blanc | Commun | 0 | 1 |
| Vert | Peu commun | 1 | 2 |
| Bleu | Rare | 2 | 3 |
| Violet | Épique | 3 | 4 |
| Orange | Légendaire | 4 | 5 |

**Quatre caractéristiques secondaires est le maximum.** Ne jamais présenter une rune bleue +0 avec « aucune secondaire ».

**[VALIDÉ — DEC-004 actualisée par DEC-098/100]** La précision et la résistance restent admises en pourcentages, y compris en secondaires. Le taux critique (CC) et les dégâts critiques (DCC) sont retirés des principales et secondaires des runes ; leurs anciennes tables sont historiques, pas un catalogue actif. Les mécanismes et formules critiques de DEC-076 restent inchangés. Les secondaires fixes des cadeaux du père restent inchangées. **Attaque % secondaire admise par DEC-100** ; PV % et Défense % secondaires restent à confirmer.

## 3.1 bis Rang en étoiles [VALIDÉ]

Chaque rune possède un rang de **1 à 6 étoiles**, indépendant de son grade de couleur et de son niveau d’amélioration. Le grade détermine le nombre initial de secondaires ; le rang influence les valeurs de la principale selon les tables définies. Une rune bleue n’est donc pas nécessairement une rune trois étoiles.

**DEC-007, précisée par l’auteur en session : plafonds de rang du butin** — monstres 1–10 : au plus 1★ ; 11–20 : au plus 2★ ; 21–30 : au plus 3★ ; 31–40 : au plus 4★ ; 41–50 : au plus 5★ ; 51–60 : au plus 6★. Le rang maximal n’est pas garanti. Au-delà de 60 et distributions hors exemple monstre 30 : **[À CONFIRMER]**. Ne pas en déduire un grade ou une rune à chaque élimination ; préciser grade et étoiles de toute pièce identifiable, sinon les noter à définir.

**Équipement — DEC-008 :** les runes sont équipables à tout niveau du personnage, indépendamment de leur rareté, de leurs étoiles et de leur amélioration, sous réserve de disposer d’un emplacement. Les tranches ci-dessus ne concernent que l’obtention sur les monstres. Hasol peut équiper ses deux cadeaux rares (bleus), 6★, +6 au niveau 1.

Les tables de principales Précision et Résistance adoptées par DEC-004 restent actives ; celles de taux critique et dégâts critiques sont conservées uniquement comme historique remplacé par DEC-098. Elles sont reproduites dans `lore/systeme.md` sous la forme valeur à +0 / gain par niveau / valeur à +15. Ne pas appliquer ces tables aux secondaires. Les deux cadeaux du chapitre 1 sont 6★ +6 ; leurs principales Attaque et Défense valent chacune +70 selon le tableau 6★ de la source. Les autres tables non documentées restent à définir.

## 3.2 Niveaux d'amélioration

**PA runique [VALIDÉ — DEC-099] :** principale fixe +0→+15 : 1★ 10→40 ; 2★ 20→75 ; 3★ 30→150 ; 4★ 40→300 ; 5★ 50→600 ; 6★ 70→1 200. Pas de PA %, pas de courbe chiffrée +1 à +14 inventée ; augmentation à chaque réussite et gain renforcé final maintenus. Secondaire PA : renforcements +20/+40/+60 cumulables aux paliers ordinaires, probabilités et modulation selon les étoiles **[À CONFIRMER]** ; +60 natif non universel. PA naturelle et bonus séparés, aucun affixe historique des chapitres 1 à 9 recalculé arbitrairement.

- Jalons affichés : **【 +3 】, 【 +6 】, 【 +9 】, 【 +12 】, 【 +15 】** ; les niveaux intermédiaires +1, +2, etc. existent.
- **Précision de l’auteur — DEC-014 :** la principale augmente à chaque amélioration réussie de +1 à +15, avec un gain plus important à +15. Une secondaire est aussi ajoutée ou renforcée à +3, +6, +9, +12 **et +15**. Les règles d’ajout jusqu’à +12 suivent DEC-006 ; à +15, les quatre secondaires déjà présentes impliquent le renforcement de l’une d’elles, pas une cinquième. Ce palier secondaire final est une adaptation propre au roman.
- Les tentatives peuvent échouer ; elles consomment des ressources (pierres de mana) ; préciser les conséquences exactes d'un échec seulement si établies dans le chapitre.
- **Bénédiction runique — DEC-076** : passif initial dont Orven découvre les deux propriétés au chapitre 7 : environ 30 % d’échecs en moins relativement à son taux et maximum des renforcements variables obtenu très fréquemment, sans garantie. Aucun choix libre d’affixe ni dépassement des limites ; fréquence exacte à définir.
- En chapitre 7 après insertion du chapitre d'artisanat (DEC-023), Orven établit que Hasol subit environ **30 % d'échecs en moins que lui, en relatif**, et non « 30 points de pourcentage » (exemple pédagogique : 40 % d'échec pour Orven contre 28 % pour Hasol). Le chiffre exact de chaque série de tests peut être créé de manière cohérente, sans prétendre à une probabilité universelle.
- **Coût et limites — DEC-024 :** chaque tentative consomme des pierres de mana et du Mana personnel, même en cas d'échec. Difficulté selon étoiles, grade et palier ; barèmes **[À CONFIRMER]**. Repos et potions restaurent le Mana sans supprimer toute fatigue mentale. La grande réserve de Hasol donne de l'endurance, pas une maîtrise automatique. Enseignement raconté au chapitre 4, distinct de la mesure des échecs au chapitre 7.
- **Œil runique — [VALIDÉ], DEC-097 :** déblocage **uniquement au niveau 20**, après le sauvetage de Ray. Les **types de secondaires sont prédéterminés**, quel que soit l’artisan ; l’Œil affiche le **résultat final exact à +15 si Hasol effectue les améliorations et atteint ce palier**. Ne pas en déduire les valeurs d’un autre artisan ou l’ordre exact des paliers intermédiaires. Bénédiction reste inchangée : pas de garantie de renforcements tous maximaux, pas de choix des affixes ; les tentatives peuvent échouer et consommer des ressources. Personne ne connaît ni ne prédit ce pouvoir avant sa découverte ; aucun accès au chapitre 9.

## 3.3 Ensembles officiels

**Cumul [VALIDÉ — DEC-099] :** maximum deux activations de chaque type d’ensemble de quatre pièces par porteur. Les affixes individuels restent actifs sur toutes les runes équipées, même au-delà de ce plafond. Ensembles de deux pièces sans plafond propre, cumul additif existant maintenu ; ni assiette ni arrondis nouveaux.

| Ensemble | Pièces | Bonus |
|---|---:|---|
| Fatal | 4 | +35 % Attaque |
| Vitesse | 4 | +30 % Vitesse |
| Énergie | 2 | +15 % PV |
| Gardien | 2 | +15 % Défense |
| Arcanique | 4 | +1 200 Puissance arcanique ; deux ou trois pièces n’activent rien |

**Arcanique — CANON, DEC-076, arbitrage auteur en session :** rare sur le marché et très coûteux, sans confondre disponibilité et grade d’une pièce. **Lame est retiré du catalogue actif, remplacé par Arcanique** ; son ancien contrat deux pièces/+12 % reste uniquement dans l’historique. Aucune Lame n’était équipée par Hasol ; pas de conversion matérielle rétroactive.

**Critiques — CANON, DEC-076 :** `CC (%) = 5 + PA effective / 80 + bonus CC` ; `DCC (%) = 150 + PA effective / 100 + bonus DCC`. Ces formules concernent aussi les attaques ordinaires à l’épée ; ni plafond artificiel ni surcritique. À CC ≥ 100 %, toute action éligible est critique. Ordre détaillé des contributions à la PA effective et arrondis encore ouverts : ne pas produire de fiche totale avec des affixes inconnus.

## 3.3 ter Affinités élémentaires [VALIDÉ — DEC-073]

Cycle **Eau > Feu > Terre > Eau** : avantage ×1,25 sur les dégâts finaux et la précision ; désavantage inverse ×0,75. **Lumière et Ténèbres sont neutres entre elles**, mais ont l’avantage sur les éléments du cycle : ×1,20, et inversement ×0,80 pour le cycle face à elles. Aucun double élément, effet de soin ou multiplicateur supplémentaire déduit ; appliquer les règles de précision sans inventer son assiette ou ses plafonds. Vague runique de Yoon est de Lumière selon la précision de session, pas neutre comme dans l’ancienne note.

Le bonus d'ensemble s'active selon le nombre de runes de cet ensemble équipées. Préciser dans `systeme.md` l'ordre exact des opérations (bonus plat, pourcentage, arrondis) **avant** de publier des totaux calculés complexes ; sinon afficher les bonus séparément sans fabriquer un total.

## 3.3 bis Principales fixes et principales en pourcentage [VALIDÉ — DEC-011]

L’auteur souhaite qu’Orven explique dans l’histoire que les principales en valeur fixe sont plus avantageuses à bas niveau, quand les caractéristiques naturelles sont encore faibles. Avec leur croissance, les principales en pourcentage deviennent rapidement plus intéressantes.

Présenter ce principe comme un conseil d’équipement contextualisé, à rang en étoiles et amélioration comparables, pas comme une supériorité absolue de toute rune en pourcentage sur toute rune fixe. Le point de bascule dépend des valeurs comparées et de la caractéristique naturelle concernée ; aucun niveau universel n’est fixé. L’intention d’une bascule rapide devra être vérifiée avec la progression chiffrée du roman avant de publier un exemple.

Cette décision admet les principales PV %, Attaque % et Défense %, sans adopter ces mêmes unités en secondaires. **Assiette précisée par DEC-024, racontée au chapitre 4 :** pourcentage calculé sur la caractéristique naturelle, avant ajout des bonus fixes runiques. Comparaison pédagogique +50 Attaque / +10 % : +20 à 200 naturels, +50 à 500, +200 à 2000. Ces exemples ne définissent pas de nouvelles tables. Le barème complet, les ensembles et les arrondis restent à documenter. Ne pas modifier rétroactivement les deux cadeaux rares (bleus), 6★, +6 du père.

## 3.4 Deux runes initiales de Hasol

> **Dernière décision prioritaire — DEC-006, 19 novembre 2026 :** les cadeaux sont **bleus 6★ déjà +6**. Conformément à la source, +3 et +6 renforcent deux secondaires existantes, sans ajout ; une rune bleue conserve deux secondaires à +6, gagne la troisième à +9 et la quatrième à +12. Les renforcements individuels ci-dessous sont des choix éditoriaux délégués, pas un barème fourni par le guide. La Fatal bleue à améliorer jusqu’à +3 au chapitre 2 devra être une autre rune si cette scène est conservée.

- Son père lui offre **deux runes bleues 6★ déjà +6** lors de la Révélation à 16 ans : **Fatal, principale Attaque +70** ; **Gardien, principale Défense +70**. Les principales suivent le tableau 6★ de la source : 22 à +0 et +8 par niveau, soit 70 à +6.
- **Secondaires natives à +0 validées dans DEC-001 :** Fatal, **Vitesse +2 et PV +15** ; Gardien, **PV +20 et Mana +10**. **Valeurs renforcées à +6 choisies par délégation dans DEC-006 :** Fatal, **Vitesse +4 et PV +25** ; Gardien, **PV +30 et Mana +20**. Les fiches des niveaux 1, 9 et 10 du chapitre 1 affichent les valeurs renforcées séparément des caractéristiques naturelles.
- Les deux runes restent équipées à +6 pendant les trois années de l’Académie ; ne pas les retirer ni les améliorer davantage avant le moment prévu.
- Ne pas confondre **statistiques naturelles** et **bonus runiques**.

## 3.5 Présentation des interfaces

- `livre_1_l_ascension_d_une_legende_oubliee.md` contient du Markdown et des blocs HTML ; un `style.css` externe est chargé dans l'aperçu VS Code via `.vscode/settings.json` : `"markdown.styles": ["./style.css"]`.
- Dans les fiches : caractéristiques naturelles en couleur normale, bonus de runes en bleu (`class="rune-bonus"`), buffs temporaires en vert (`class="temporary-bonus"`).
- Bulles d'amélioration visuellement marquées, par exemple `<span class="upgrade-badge">+6</span>` ; l'intitulé narratif peut utiliser `【 +6 】`.
- Fenêtres HTML réutilisables : `system-window`, `character-sheet`, `rune-window`, `system-header`, `legendary-text`, `success-text`, `passive-badge`.
- L'aperçu Markdown natif de GitHub ne charge pas arbitrairement le CSS ; le rendu stylé suppose VS Code configuré ou un site dédié.

# 4. Personnages et relations [VALIDÉ]

**Tenues [VALIDÉ — DEC-089] :** Hasol, Yoon et Samia changent régulièrement de vêtements et portent des tenues distinctes pour le combat. Zio combat en armure complète et porte des tenues civiles variées pendant le repos. La robe de mage gris foncé de Ray est sa tenue de combat ; ses vêtements quotidiens sont ordinaires et variés. Adapter les descriptions à la scène, sans imposer un costume permanent ni déduire des bonus ou changements de runes.

## Hasol Shun
- Âge 16 à la Révélation ; 19 ans à l'expulsion et au niveau 10 ; 34 ans environ à la fin du livre I.
- Classe **Arcaniste runique**, Légendaire ; deux cercles de mana avant la Révélation (premier à 7 ans, second à 10 ans).
- Départ : aucun sort offensif, grandes statistiques de Mana et Puissance arcanique, faibles capacités physiques.
- **Profil magique — DEC-015 :** classe de soutien mais Puissance arcanique comparable au profil d’un mage. Repères normaux au niveau 60 : Mana 1000 ; Puissance arcanique 600 pour un soutien, 2000 pour un mage. Hasol est hors norme en Mana et dépassera largement 1000 ; le niveau du franchissement et ses valeurs intermédiaires restent à fixer. Ces normes ne sont pas des plafonds et ne constituent pas une formule de progression. Ne pas lui accorder de sort offensif pour autant.
- **Référence naturelle au niveau 60 [VALIDÉ — DEC-054] :** PV 12 180, Attaque 350, Défense 250, Vitesse 130, Mana 3 500, Puissance arcanique 2 150, hors runes, ensembles et effets temporaires. Ne remplace pas les fiches actuelles ni la fin du livre I vers le niveau 45. Courbe, valeurs intermédiaires et date d'atteinte du niveau 60 **[À CONFIRMER]**.
- Traits : travailleuse, sensible, tenace, apprend progressivement à coopérer et à utiliser ses limites comme ressort tactique ; ne devient pas arrogante après ses premiers succès.
- Passifs : Bénédiction runique dès le niveau 1 ; Croissance runique au niveau 10 ; Œil runique au niveau 20.
- **Progression racontée [VALIDÉ — DEC-031/113/182] :** premier sort offensif au niveau 40, **Siphon runique** : Vent neutre, zone, 120 % PA, récupération de Mana égale à 75 % des dégâts, rayon 8 m, coût 100 Mana, recharge 20 s, plafond 1 200 Mana. Hasol atteint environ le niveau 45 en fin du I.
- **Maturité artisanale [VALIDÉ — DEC-032 et DEC-045] :** construction dès les chapitres 10 et 11, réputation installée au chapitre 12, vers vingt-cinq ans, avant le chapitre 13. Hasol est déjà une artisane réputée grâce à Œil runique et dispose de fonds colossaux permettant de financer ses runes jusqu'à +15. Son niveau de personnage et son inventaire exact à cette date restent **[À CONFIRMER]**. Elle privilégie les donjons avec son groupe et l'XP des boss plutôt que le farm intensif : sa croissance en niveaux ne signifie pas une multiplication rapide des cercles.
- Motivation immédiate : devenir suffisamment forte pour ne plus être blessée lors des chasses avec Yoon et pouvoir protéger sa partenaire.

## Père de Hasol
- **Vêtements [VALIDÉ — complément à DEC-089] :** tenues d’homme d’affaires adaptées à l’univers et à son activité commerciale ; détails non fixés.
- **Âge [VALIDÉ — DEC-088] :** 26 ans à la naissance d’Hasol ; âge au décès à calculer lorsque la date du chapitre 11 sera fixée.
- **Identité [VALIDÉ — DEC-086] : Armin Shun.** L’auteur ne souhaite pas développer ses statistiques.
- Affectueux durant l'enfance, l'appelle « ma princesse », finance son éducation et offre les deux runes bleues.
- Sa fierté se transforme en inquiétude et en distance pendant les trois années d'échec ; **il est vivant pendant le chapitre 1**.
- Meurt **au chapitre 11, pendant un voyage commercial lointain, avant la large reconnaissance artisanale d’Hasol**. Dernière grande dispute désormais fixée sur le Griffon d’Argent (DEC-080), dont il exige l’abandon sans expliquer son hostilité ; Hasol refuse sans justification. Pas de réconciliation. Origine du différend, date, destination, cause du décès et annonce **[À CONFIRMER]** ; aucun lien causal guilde/décès ou motif du voyage déduit.
- Éviter la caricature du père cruel : l'amour persiste sous les maladresses.

## Mère de Hasol
- **Vêtements et statut [VALIDÉ — compléments à DEC-089] :** porte toujours des robes de style elfique **haut de gamme, comparables à celles réservées à la noblesse**, sans disposer d’un rang nobiliaire en tant qu’épouse Shun. Cela ne fixe ni une robe unique, ni une ascendance elfique, ni un titre Astrea ou une interdiction vestimentaire.
- **Âge [VALIDÉ — DEC-088] :** 20 ans à la naissance d’Hasol.
- **Identité [VALIDÉ — DEC-086] : Iseria Astrea**, nom d’épouse **Shun**. Soigneuse pure d’élément **Terre** ; référence statistique et répertoire de soins choisis dans la délégation de l’auteur, consignés dans `lore/personnages.md`. Niveau courant, rareté, cercles et disponibilité des sorts **[À CONFIRMER]** ; aucun soin rétroactif ajouté au manuscrit.
- **Famille Astrea [VALIDÉ pour l’origine supposée — DEC-086] :** famille perdue dont un ancien héros astral **serait** le fondateur. Identité, histoire, preuves et révélation **[À CONFIRMER]**. Ne pas transformer cette origine en certitude ni en explication héréditaire de la classe d’Hasol.
- Aimante, attentive, liée aux soins et à l'artisanat runique.
- Apprend à Hasol la valeur des runes, lui donne huit runes supplémentaires au chapitre 2, puis la met en relation avec Orven.
- Présence émotionnelle stable, mais peut s'inquiéter du surmenage de sa fille.

## Maître Orven
- **Âge [VALIDÉ — DEC-088] : 52 ans**, date de référence **[À CONFIRMER]** ; le faire vieillir avec la chronologie.
- Orthographe canonique : **Orven**, pas Orwen.
- Marchand / artisan runique avec plus de 25 ans d'expérience.
- Rencontre au chapitre 3 ; devient employeur et mentor de Hasol.
- **Ne découvre la supériorité chiffrée de Hasol sur le taux d'échec qu'au chapitre 7** (ancien chapitre 6, décalé par DEC-023). Au chapitre 4, seule l'endurance liée à son Mana est remarquée.
- Recommande Hasol à la grande guilde **Griffon d'Argent** pour des améliorations jusqu'à +6, afin qu'elle gagne des ressources pour ses propres runes.
- **Enseignement raconté — DEC-011 et DEC-024 :** chapitre 4, section IV, puis conseil à une cliente en VII ; intérêt des principales fixes à bas niveau et des pourcentages avec la croissance, calcul sur les caractéristiques naturelles. Ne pas le répéter ensuite comme une première découverte.

## Yoon Notos
- **Apparence [VALIDÉ — DEC-088] :** cheveux violets tirant vers le rose ; même couleur d’yeux que Zio, teinte exacte **[À CONFIRMER]**.
- 16 ans au début de son arc ; classe **Sage runique**, Rare.
- **Rôle [VALIDÉ — DEC-046] :** soutien polyvalent, pas soigneuse pure. Son soin sur la durée reste très inférieur à celui d'une soigneuse spécialisée ; son apport combine renforcement, placement des zones et contrôle du terrain.
- Niveau 5 lors de la rencontre racontée au chapitre 5 ; niveaux de fin 5 à 8 **[À CONFIRMER]**, sans suite automatique 5→7→8. Au chapitre 9, elle annonce les niveaux 13, 20 avec Domaine, 22 puis 24 ; elle possède encore deux cercles équipables. Les huit du niveau 60 ne sont pas déjà acquis.
- **Résonance runique [DEC-046 et DEC-050] : actif ciblé**, amplifiant temporairement **les caractéristiques principales des runes équipées** d'un allié choisi. Avant le niveau 40 de Yoon, les secondaires sont exclues ; **au niveau 40, l'évolution inclut aussi les deux premières secondaires de chaque rune**. Les troisième et quatrième secondaires et les bonus d'ensemble restent exclus. Ce n'est pas une aura passive ; amplification, durée, coût, portée, récupération et règle précise d'ordre des secondaires **[À CONFIRMER]**.
- **Chant runique [VALIDÉ — arbitrage auteur en session] : zone de soin posée autonome**, chaque impulsion soigne **10 % des PV maximums de Yoon toutes les cinq secondes**, pas des PV maximums de chaque bénéficiaire. Yoon peut agir après le placement, sans canalisation continue ; rayon, durée totale, coût et cumul **[À CONFIRMER]**. Soutien polyvalent, pas soigneuse pure.
- **Vague runique [VALIDÉ — DEC-074] :** actif offensif de Lumière dès le niveau 1 ; 5 Mana, dégâts de 20 % de sa Puissance arcanique, portée 10 m, incantation 5 s, aucune recharge. Faible attaque de soutien, aucun effet supplémentaire ; Défense normale. Résonance et Chant sont également présents dès le niveau 1. Le texte transmis proposait auparavant une seconde et une attaque sans affinité : les précisions de session Lumière/5 s sont prioritaires.
- **Arbitrage résolu :** les valeurs 10 %/5 s de la transmission sont explicitement validées par l’auteur ; elles ne sont plus une question ouverte de DEC-046. Sans fiche complète des PV de Yoon, le soin effectif ne peut toutefois pas être chiffré.
- Fréquente l'Académie en semaine ; au début du livre I, chasse avec Hasol uniquement les week-ends et vacances (DEC-067).
- **Prochain sort au niveau 20 [confirmé DEC-046] : Domaine des Entraves Runiques**, contrôle de foule par zone de ralentissement, alliés épargnés, Mana consommé pour le maintien ; adversaires puissants partiellement résistants. Aucun nouveau sort de contrôle au niveau 10 n'est ajouté. Paramètres chiffrés **[À CONFIRMER]**.
- **Second soin au niveau 30 [VALIDÉ — DEC-049] :** Yoon pose une marque runique sur un allié pour un soin sur la durée, distinct du cercle de soin au sol. Nom du sort, puissance relative, durée, coût, portée, nombre de marques et cumul avec le soin de zone **[À CONFIRMER]**. Ne pas le transformer en soin instantané, en régénération permanente ou en soin de groupe automatique.
- **Évolution au niveau 40 [VALIDÉ — DEC-050] :** Résonance conserve sa forme active ciblée et ajoute les deux premières secondaires de chaque rune aux caractéristiques amplifiées. Pas de transformation en passif, pas de création d'affixes manquants ni d'amplification des ensembles.
- **Signature visuelle [DEC-046] :** ses zones au sol sont des cercles parcourus d'écritures runiques, rappelant sa classe de Sage runique. Cela concerne les zones de soin et de contrôle, sans imposer un fonctionnement de zone à Résonance, qui reste ciblée. Ne pas inventer permanence, empilement illimité ou effet de piège.
- **Couleurs [VALIDÉ — DEC-047, DEC-048 et DEC-186] :** vert pour le soin, violet pour le ralentissement, rouge pour **Tempête runique, obtenue au niveau 50**, zone de dégâts sur la durée. La suggestion de niveau 30 est remplacée. Puissance, coût, durée, rayon, cadence et règles de cumul restent **[À CONFIRMER]** ; aucun usage avant le niveau 50.
- À l'époque du sauvetage de Ray, niveau **24**.
- **Fin du chapitre 16 [VALIDÉ — DEC-046] : niveau 54**, tandis qu'Hasol est autour de 45. Dates et gains intermédiaires, caractéristiques et compétences ultérieures **[À CONFIRMER]** ; ce jalon ne donne pas de formule d'XP ni de gain de statistiques automatique à recopier.
- **Tempête runique [VALIDÉ — DEC-048/186] :** sort actif de zone au niveau 50, cercle rouge au sol avec écritures runiques, dégâts progressifs. Son acquisition précède le niveau final 54 ; chapitre précis et première utilisation à fixer, sans lui attribuer une attaque instantanée, des effets météorologiques ou une immunité des alliés non décidés.
- Relation avec Hasol : partenariat durable, confiance construite par l'action, complicité et différences de rythme ; éviter que Yoon soit une simple source de buff.

## Zio Notos

- **Apparence déjà racontée, à préserver — DEC-088 :** cheveux sombres soigneusement attachés, silhouette élancée, aisance sous l’équipement et grand bouclier dans le dos (chapitre 5). Plus costaud que Ray. Couleur des yeux **[À CONFIRMER]**, identique à celle de Yoon ; ne pas redéfinir les traits déjà établis.
- **Dernier Rempart [VALIDÉ — DEC-071, précision de DEC-058] :** Zio choisit les PV sacrifiés ; plus le pourcentage conservé est faible, plus l'explosion est puissante. Un sacrifice partiel peut être non mortel ; 0 % conservé entraîne sa mort et maximise le sort. Au chapitre 16, il choisit de tout sacrifier pour être certain de vaincre le démon ; tous deux meurent. Formule et paramètres **[À CONFIRMER]**, sans obligation d'être déjà mortellement blessé ni victoire automatique contre toute cible.

- **Fiche future [VALIDÉ — DEC-053] :** niveau **61** à la fin du livre I ; autodestruction débloquée au niveau **50**. Caractéristiques naturelles au niveau **60**, hors runes et compétences : PV **11 850**, Attaque **648**, Défense **593**, Vitesse **115**, Mana **1 000**, Puissance arcanique **600** (profil de soutien). Fiche au niveau 61 et gains intermédiaires **[À CONFIRMER]**, sans extrapolation.
- **Cercles [VALIDÉ — DEC-055] :** **huit cercles runiques au niveau 60**, soit huit emplacements ; acquisition, occupation et nombre au niveau 61 **[À CONFIRMER]**, sans progression générale déduite.
- **Inspiration désignée — DEC-053 :** Paladin d'Eden Eternal pour les passifs et sorts ; glyphes comme référence pour adapter les valeurs des runes dans les cercles. Classe Gardien, Rare, conservée. Adaptation des compétences validée par DEC-058 ci-dessous ; inventaire **[À CONFIRMER]**, sans reprise automatique des chiffres du guide.
- **Actifs [VALIDÉ — DEC-058] :** niveau 1, **Heurt du Gardien**, coup de bouclier renforcé par le Mana pour déséquilibrer et interrompre sans garantie ; 10, **Défi du Gardien**, provocation ciblée sans contrôle absolu ; 20, **Égide protectrice**, absorption limitée sur un allié sans soin ni transfert automatique des blessures ; 30, **Bénédiction de vigueur**, soin personnel progressif limité ; 40, **Rempart de lumière**, protection directionnelle devant le bouclier avec position et effet maintenus ; 50, **Dernier Rempart**, autodestruction au prix de sa vie.
- **Passifs [VALIDÉ — DEC-058] :** niveau 1, **Maîtrise du bouclier**, améliore les blocages corrects sans couvrir tous les angles ; 20, **Ancrage du Gardien**, résistance accrue aux déséquilibres et déplacements forcés en position défensive, sans immunité ; 60, **Volonté inébranlable**, meilleur maintien des protections malgré douleur et fatigue, sans supprimer dégâts, coûts ou incapacités et sans maintien après la mort.
- **Limites des compétences [VALIDÉ — DEC-058] :** protecteur avec soin personnel secondaire, pas remplaçant de Yoon. Effets détaillés dans `lore/systeme.md`. Coûts, durées, récupérations, puissances, portées et modalités précises **[À CONFIRMER]**. Au niveau 45 du chapitre 5, seules les capacités jusqu'au niveau 40 sont disponibles ; aucun pouvoir supérieur déduit pour la scène d'Académie.
- Frère aîné de Yoon ; classe **Gardien**, Rare ; niveau **45** prévu au chapitre 5 après décalage DEC-023, pas attribué à son intervention passée à l'Académie.
- **Présence et popularité [VALIDÉ — DEC-043] :** Zio est très beau et fort, ce qui le rend très populaire. Détails physiques et portée exacte de sa notoriété **[À CONFIRMER]** ; cette popularité n'impose ni arrogance ni comportement séducteur et ne garantit pas la victoire.
- A défendu Hasol d'intimidateurs à l'Académie.
- **Union [VALIDÉ — DEC-034/045/105/109] :** Zio devient l’époux d’Hasol au 13, vers vingt-huit ans d’Hasol ; cérémonie intime, texte validé. Il fait le premier pas et confie son coup de foudre secret dès ses premiers jours à l’Académie, puis l’évolution de cet engouement en amour mature grâce au temps partagé. Hasol le découvre en dialogue : ni romance établie rétroactive, ni récompense attendue pour son intervention. Aucun enfant fixé ; dates calendaires **[À CONFIRMER]**.
- Intervient pour sauver Hasol et Yoon au chapitre 5 ; conseille de prévoir les dangers au lieu de seulement réagir.
- Au dénouement du livre I, chapitre 16, son ultime est une **autodestruction** : l'explosion tue Zio et le **démon stellaire**, permettant à Hasol de survivre. Ce n'est pas une mort par simple épuisement (DEC-045).
- **Adhésion future [VALIDÉ — DEC-035, DEC-036 et DEC-045] :** au chapitre 11, après Ray, Zio rejoint officiellement Hasol, Yoon et Ray ; leur équipe compte alors quatre membres et 45/50 points. Le temps partagé en mission et au quotidien construit le rapprochement avec Hasol. Date et circonstances précises restent **[À CONFIRMER]** ; il reste superviseur extérieur au début. Ni ce groupe ni le mariage ne sont automatiquement reproduits dans la seconde chronologie.

## Ray Corvus

- **Apparence [VALIDÉ — DEC-088, arbitrage final] :** cheveux sombres, yeux noirs, lunettes ; moins costaud que Zio. L’auteur conserve la couleur déjà racontée au chapitre 1 ; l’option des cheveux gris est abandonnée.
- **Tenue [VALIDÉ — complément à DEC-088] :** robe de mage gris foncé, sans bonus d’équipement implicite.
- **Endurance magique [VALIDÉ — DEC-070] :** épuise rapidement son Mana en combat ; gérer les dépenses et les moments où il économise ses sorts. Combustion maîtrisée améliore son efficacité sans supprimer cette faiblesse. Coûts et récupération **[À CONFIRMER]**.
- **Spécialité et compétences [VALIDÉ — DEC-069] :** mage de feu commun. Actifs : Boule de feu (1), Souffle ardent (10), Trait incandescent (20), Mur de flammes (30), Déflagration (40), Fournaise (50). Passifs : Affinité du feu (1), Résistance à la chaleur (20), Combustion maîtrisée (40). Effets et limites dans `lore/systeme.md`. Ses flammes peuvent menacer ses alliés ; aucune immunité ni exclusion automatique. Au sauvetage niveau 22, seules les compétences jusqu'au niveau 20 sont disponibles ; les neuf sont disponibles au niveau 56 final. Paramètres chiffrés et scènes d'obtention **[À CONFIRMER]**.
- **Fin du livre I [VALIDÉ — DEC-068] :** niveau **56** au chapitre 16. Statistiques et cercles à ce niveau **[À CONFIRMER]**, sans transfert automatique de la fiche de référence au niveau 60.
- Étudiant de l'Académie impériale, classe **mage**, **Commune — correction prioritaire DEC-036**, soit cinq points d'équipe. **[VALIDÉ — DEC-021]** Apparaît dès le chapitre 1, section VII ; son niveau à cette date reste **[À CONFIRMER]**. Le niveau **22** est prévu lors du futur sauvetage, pas attribué rétroactivement à l'Académie.
- **[VALIDÉ — DEC-021]** Ami d'enfance de Hasol, leurs familles étant liées commercialement ; ils jouaient dans les jardins Shun et projetaient des aventures communes. Il devient complice des humiliations : rit, minimise leur amitié et ne défend pas Hasol lorsque son carnet est arraché. Zio le confronte ; Ray part sans présenter d'excuses. Sa spécialité de feu est désormais validée par DEC-069.
- **Savoir et amitié [VALIDÉ — DEC-044] :** véritable rat de bibliothèque, Ray possède de très nombreuses connaissances, davantage qu'Hasol. Leur proximité d'enfance vient notamment de cette curiosité et de ce savoir partagés ; ils passaient beaucoup de temps ensemble. Domaines précis, lectures, scènes d'enfance et limites de ce savoir **[À CONFIRMER]**. Ne pas le rendre omniscient, annuler les acquis théoriques d'Hasol ou utiliser son érudition comme excuse de son comportement à l'Académie.
- Au chapitre 10 (DEC-045), Hasol et Yoon le sauvent d'un loup alpha élite de niveau 25 à 27. **[VALIDÉ — DEC-035]** Sa famille, informée du sauvetage, lui impose d'aider Hasol. Les débuts sont difficiles ; elle l'accepte parce qu'un duo limite leurs possibilités et que les donjons exigent au moins trois membres. Coopération utilitaire d'abord, confiance et éventuelles réparations sincères construites ensuite, sans conversion instantanée.
- Son intégration porte l'équipe à trois membres et 35/50 points (DEC-036).

## Samia Claire — Éclaireuse [VALIDÉ, DEC-037/041/181]
- **Apparence [VALIDÉ — DEC-088] :** blonde, yeux bleus, très grande beauté et formes harmonieuses ; aucun tempérament ou lien amoureux déduit du physique.
- **Samia Claire est une femme, amie de Yoon à l'Académie.** Cinquième membre prévu du groupe du livre I, classe **Éclaireuse, Commune**, cinq points : archerie, détection des pièges et ouverture des coffres. Il ne s'agit pas d'un simple rôle de dégâts à distance.
- **Âge et niveau [VALIDÉ — DEC-042] :** même âge que Yoon, niveau légèrement inférieur lors de son introduction ; valeurs exactes au recrutement à fixer selon la chronologie. Ne pas la maintenir artificiellement à seize ans si Yoon a vieilli ni inventer un écart chiffré de niveaux. Apparence, personnalité, équipement et compétences détaillées **[À CONFIRMER]**.
- **Acceptation [VALIDÉ — DEC-042, précisée par DEC-105] :** Samia accepte dès qu’elle apprend la présence de Zio ; elle a des vues de jeunesse sur lui, puis comprend rapidement son amour pour Hasol et leur réciprocité. Elle renonce et soutient Zio, sans rivalité artificielle/prolongée. Sa place, ses amitiés et ses projets existent au-delà de cet intérêt et de la transmission.
- **Contexte précisé — DEC-043/105 :** beauté, force et popularité de Zio éclairent l’engouement initial ; pas de séduction systématique ni de couple antérieur inventé.
- **Motif du recrutement [VALIDÉ — DEC-039 et DEC-045] :** au chapitre 12, après l'adhésion de Zio, les quatre affrontent en donjon un boss niveau 32 qui invoque en masse des monstres niveau 11 tant qu'un piège n'est pas désactivé. Ils fuient ; Zio, le plus expérimenté, propose de recruter une Éclaireuse avant de revenir. Samia est déjà une amie de Yoon (DEC-041) et rejoint le groupe dans ce chapitre ; modalités de présentation, conditions détaillées d'adhésion et résultat de la seconde expédition restent **[À CONFIRMER]**. Le niveau 32 est celui du boss, pas celui d'Hasol.
- Au chapitre 13, dans la progression vers la fin du livre I, Hasol apprend auprès de Samia l'ouverture des coffres et la détection des pièges. Cet apprentissage long conduit à une amélioration d'Œil runique et à l'obtention de Main runique, sans niveau exact ni recette de déblocage définis ; pas de capacités gratuites dès le recrutement.
- Œil runique garde son nom et sa lecture des caractéristiques finales des runes ; il gagne la détection des pièges. Main runique est un sort actif d'ouverture des coffres. Coûts, portée, limites, délai de récupération et types de pièges ou serrures couverts restent **[À CONFIRMER]**.
- **Nouvelles vies — DEC-078, composition historique actualisée :** Œil runique amélioré et Main runique active sont disponibles dès le niveau 1 astral, cette dernière ouvrant coffres et portes sans restriction. Cette décision remplace le réapprentissage de DEC-037. L’ancienne équipe astrale de quatre à 50/50 n’est plus active avec Yoon légendaire et Ray rare en vie 4 ; les formations restent à définir. Samia reste dans l’histoire ; son recrutement et sa transmission au livre I restent inchangés.

# 5. Progression vérifiée de Hasol

## Fiches naturelles déjà établies

| Niveau | PV | Attaque | Défense | Vitesse | Mana | Puissance arcanique |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2940 | 199 | 182 | 100 | 30 | 20 |
| 9 | 3045 | 211 | 191 | 113 | 310 | 186 |
| 10 | 3058 | 213 | 192 | 115 | 355 | 211 |

**Méthode de correction — DEC-010 :** nouvelle base de niveau 1 issue du profil de soutien 4★ non éveillé de la source ; conservation des gains naturels déjà racontés. Les fiches 9 et 10 sont celles du roman recalculées, pas les statistiques de niveaux 9 et 10 de Summoners War. **Précision DEC-015 :** le rôle de soutien d’Hasol n’impose pas un profil magique de soutien : sa Puissance arcanique est celle d’un mage et son Mana dépassera largement la norme de 1000 au niveau 60. Les repères ordinaires sont 600 de Puissance arcanique pour un soutien et 2000 pour un mage au niveau 60 ; les courbes exactes restent à définir, sans remplacer les fiches actuelles par interpolation.

- Passage 1→2 : +10 PV, +1 Attaque, +0 Défense, +1 Vitesse, +28 Mana, +17 Puissance arcanique.
- Passage 8→9 : +12 PV, +1 Attaque, +0 Défense, +2 Vitesse, +24 Mana, +16 Puissance arcanique.
- Passage 9→10 : +13 PV, +2 Attaque, +1 Défense, +2 Vitesse, +45 Mana, +25 Puissance arcanique.
- **Attention :** ces fiches représentent les statistiques **naturelles**. Ajouter séparément les deux principales runiques et les quatre secondaires à leurs valeurs renforcées de +6, documentées dans `lore/runes.md`.
- Les autres niveaux ne sont pas chiffrés ici ; ne pas interpoler comme s'il existait une table officielle.

## Croissance runique

- Niveau 10 : +1 cercle et +1 emplacement **par tranche de 1 000 monstres admissibles tués** ; application rétroactive.
- Après plus de 8 000 slimes de niveau 1 éliminés sur trois ans : **8 tranches**, soit passage de **2 à 10 cercles / emplacements**, avec seulement 2 runes équipées à l'instant du déblocage.
- Monstres admissibles : niveaux de Hasol 10–19 → monstres de niveau 1+ ; 20–29 → niveau 10+ ; 30–39 → niveau 20+, et ainsi de suite.
- Entre niveau 10 et niveau 19, Hasol tue **au moins 2 000 monstres admissibles supplémentaires en solo**, permettant 10→11→12 cercles/emplacements. Éviter de compter deux fois les 8 000 premiers.
- **Rythme ultérieur [VALIDÉ — DEC-032] :** Hasol délaisse le farm intensif au profit du groupe et des donjons ; beaucoup d’XP de boss mais peu de seuils de mille monstres. Moment précis de la transition et répartition des gains **[À CONFIRMER]** ; total final du I fixé à seize cercles par DEC-056, sans gain rétroactif ou conversion d’XP en éliminations.
- **Évolutions racontées [VALIDÉ — DEC-112] :** trois compteurs séparés : mille monstres admissibles hors portails ; cent boss de **donjon**, premier gain immédiat au 14 (Hasol 38, 13→14 cercles), puis 200, 300… ; cinq mille démons de portails personnels sans restriction de niveau, débloqué à 0 en fin du 13. Les portails n’alimentent **que** les 5 000, jamais les mille ni les cent boss de donjon. Au 15 : 14→15 à 5 000 et 15→16 à 10 000 cumulés. Un boss de donjon peut encore avancer les mille s’il y est admissible. Origine exacte du treizième cercle **[À CONFIRMER]**.

# 6. PLAN NARRATIF DU LIVRE I — CHAPITRES 1 À 16 [VALIDÉ — DEC-045]

> Titres, ordre et jalons du livre I sont **CANON** (DEC-045). Les versions locales 1 à 4 restent préservées. **DEC-072 :** versions retenues et validées des chapitres 5 à 9 dans `new.txt` : 5 V2, lignes 10967–15157 ; 6, 15170–18270 ; 7, 18305–21697 ; 8, 22013–25089 ; dernière version 9, 29195–33081. Ces bornes sont des repères de provenance de cet import, pas des numéros immuables. Ne pas réimporter les variantes antérieures ni rédiger le 10. Le livre II a désormais seize chapitres ; son découpage scène par scène reste à établir.

## Chapitre 1 — « La légendaire inutile » [TEXTE VALIDÉ — DEC-018 ET DEC-022]

**Validation de l’auteur le 19 novembre 2026 :** version actuelle de `roman.md`, après reprise DEC-016 et correction DEC-017. Niveau 8 en section VII, passage au niveau 9 en section VIII ; treize sections au total. Les corrections runiques sont intégrées. Toute modification rétroactive demande une nouvelle autorisation ; les questions des chapitres suivants ne remettent pas silencieusement ce texte en chantier.

**Révision DEC-021 validée le 20 novembre 2026 — DEC-022 :** les sections I et VII sont actualisées depuis les deux premiers apports de `new.txt`, puis approuvées par « ok je valide ». L'auteur confirme que « Modif chap 2 » désigne en réalité la scène d'Académie du chapitre 1. Les sections II à VI et VIII à XIII, les statistiques et le chapitre 2 sont préservés. Cette validation ne porte pas sur le chapitre 2 ou les propositions futures.

**Période :** enfance de Hasol → 16 ans → trois années d'Académie → 19 ans, niveau 10.

**Ouverture actualisée — DEC-021 :** la veille de ses seize ans, Hasol peine à dormir et se remémore l'éveil de son premier cercle à sept ans. Scène de joie avec son père, puis soirée près de la cheminée : il explique la Révélation, les quatre raretés, les gains naturels et les limites des équipes avec cinq pièces de bois. Elle souhaite un groupe où chacun s'entraide ; il lui promet son soutien même en cas de classe commune ou de difficultés. Retour à la veille de la Révélation ; deuxième cercle à dix ans, livres, cours et salle d'entraînement évoqués. L'exposition passe par leur relation, sans changer les règles.

**Révélation :** cérémonie au temple, stèle dorée, émergence de la classe légendaire **Arcaniste runique**, Bénédiction runique. Joie familiale et fierté publique. Pas de prophétie temporelle.

**Cadeaux :** le père offre deux runes **bleues 6★ +6**, Fatal (principale Attaque +70 ; secondaires renforcées Vitesse +4 et PV +25) et Gardien (principale Défense +70 ; secondaires renforcées PV +30 et Mana +20), équipées immédiatement sur les deux cercles. Chacune conserve deux secondaires selon la règle de la source. La famille célèbre.

**Académie :** impossibilité de lancer des sorts malgré la forte Mana/Puissance arcanique ; entraînement physique et à l'épée, premières moqueries. Montrer le contraste entre gains magiques et besoins physiques. Exemple de passage au niveau 2 fixé dans le canon.

**Poids de groupe — reprise autorisée DEC-016 :** conserver l’explication des quatre coûts de classe et des deux plafonds, puis montrer leur effet humain dans une scène de refus au niveau 3. Un groupe de quatre (deux rares, deux communs) pèse trente points ; avec Hasol, cinq membres et cinquante points seraient légaux. Il la refuse néanmoins parce que sa compétence ne l’aide pas directement au combat. Ne pas reproduire une comparaison de « deux rares ou quatre communes » comme si ces remplacements tenaient dans l’unique place restante. Préparer la blessure relationnelle qui donnera son sens au choix futur de Yoon.

**Profil magique — reprise DEC-016 validée dans DEC-018 :** un professeur explique les normes au niveau 60 et le contraste soutien/mage de DEC-015 lors d’un entretien évoqué dans la section du niveau 9. Ces chiffres sont des repères, pas des prédictions ou une promesse de compétence offensive.

**Dégradation sur trois ans :** déceptions des enseignants, élèves qui progressent vers le niveau 30, Hasol qui n'atteint que le niveau 9, plus de 8 000 slimes de niveau 1 tués pour 1 XP chacun. Insérer des scènes de travail répétitif sans les rendre mécaniques : saisons, fatigue, obsession, évolution des relations. **Scène développée DEC-021, section VII, Hasol niveau 8 :** son ancien ami Ray Corvus participe aux rires, minimise leur amitié et reste passif pendant la confiscation du carnet. Zio le fait rendre, confronte Ray et encourage Hasol à noter ses progrès, sans combat ni réconciliation avec Ray. Cette scène remplace l'ancien épisode et le résumé de l'intervention, sans doublon. Le père se distancie par peur et déception sans cesser de l'aimer ; la mère demeure un soutien.

**Expulsion :** Académie refuse de prolonger sa scolarité ; scène de solitude et humiliation. Dîner familial pénible, père déçu, mère protectrice ; **père vivant**. Hasol sort secrètement la nuit.

**Point culminant :** dernier slime pour +1 XP, niveau 9→10 ; gain naturel exact +13 PV, +2 Attaque, +1 Défense, +2 Vitesse, +45 Mana, +25 Puissance arcanique. Désespoir devant de nouveaux gains magiques inutilisables, puis déblocage de **Croissance runique**. Huit paliers rétroactifs : 2→10 cercles/emplacements, 2/10 runes équipées. La chasse jugée inutile prend un sens nouveau.

**Fin :** espoir intime et décision de prouver sa valeur ; aucune puissance instantanée artificielle, aucun sort offensif. Préserver la blessure relationnelle avec le père.

**Contrôle avant validation :** fiches naturelles lvl1/lvl9/lvl10 exactes ; deux secondaires pour chaque rune bleue ; ne pas afficher « aucune secondaire » ; ne pas appliquer un ensemble avec une seule Fatal et une seule Gardien.

## Chapitre 2 — « La véritable valeur d'une rune » [TEXTE VALIDÉ — DEC-101/110 ; historique DEC-019]

Le texte est présent à la suite du chapitre 1 dans `roman.md`, avec les fenêtres HTML reconstruites. La composition quatre Fatal, quatre Gardien et deux Énergie est explicitement validée par DEC-020 ; les scènes adaptées et les valeurs individuelles déléguées restent à relire. Aucun changement du chapitre 1 validé.

**Point de départ :** Hasol revient de sa nuit de Révélation personnelle, toujours fragile mais pleine d'espoir. Sa mère perçoit le changement et accepte de l'aider à comprendre le potentiel runique.

**Séquence 1, pédagogie incarnée :** discussion à l'atelier maternel : cercles, emplacements, caractéristique principale, secondaires, grades, améliorations, ensembles. Éviter une exposition sèche : montrer des pierres, leurs textures, le coût et les choix. Expliquer que dix emplacements sont remarquables, mais qu'une rune seule ne suffit pas.

**Séquence 2, don — DEC-013 et répartition corrigée DEC-020 :** la mère offre **huit runes supplémentaires 3★**, de grades **peu commun (vert) et rare (bleu)** : **trois Fatal, trois Gardien, deux Énergie**. Hasol conserve les cadeaux paternels rares (bleus), 6★, +6, HAS-R001 et HAS-R002. Total validé : **quatre Fatal, quatre Gardien, deux Énergie**, dix runes équipées sur dix emplacements. L’ancienne proposition cinq Fatal, trois Gardien et deux Énergie est abandonnée ; pas de Lame. L’inventaire individuel de la version de lecture figure dans `lore/runes.md`.

**Séquence 3, ensembles :** quatre ensembles complets de trois types : un Fatal (4) +35 % Attaque, deux Gardien (2 + 2) +15 % Défense chacun, soit +30 %, et un Énergie (2) +15 % PV. Aucun Lame. Les pièces isolées ne donnent pas de nouvel ensemble. Ne pas rendre Hasol invincible.

**Séquence 4, amélioration :** Hasol commence à améliorer une nouvelle rune **Fatal rare (bleue), 3★, jusqu’à 【 +3 】**, distincte du cadeau paternel rare (bleu), 6★, déjà +6 ; progression par tentatives et ressources, Bénédiction runique utile mais non infaillible. Les secondaires et leur évolution doivent être consignées. Les exemples d’anciens brouillons sur la distribution de bonus ne sont pas automatiquement canon.

**Séquence 5, test réaliste :** mannequin simulant un guerrier ordinaire de niveau 10, arrêt à la troisième touche reçue ; temps mesuré jusqu'à cette touche. Hasol conserve ces réglages pour ses essais comparatifs (DEC-025). Elle perd en **42 secondes**, porte **1 coup** et en reçoit **3**. L'échec montre que l'équipement ne remplace ni réflexes ni technique. Le chapitre 3 refondu explicite désormais la reprise de ce protocole à 78 secondes (DEC-026), sans nouvelle modification du chapitre 2.

**Séquence 6, première chasse :** Bois des Crocs Gris ; combat contre **trois loups de niveau 5**, **12 XP chacun, soit 36 XP** pour Hasol si elle reçoit l'intégralité des éliminations. Elle subit une griffure au bras, utilise une potion et constate sa fragilité. Compteur Croissance runique depuis l'activation : **3 / 1 000**, sous réserve de la convention de suivi adoptée.

**Fin :** désir d'améliorer à la fois son jeu d'épée, son équipement et son économie. Une force naissante, pas un triomphe total.

**Vérification :** 10/10 runes, deux cadeaux paternels rares (bleus), 6★, +6 conservés, huit ajouts maternels 3★ verts ou bleus, composition arrêtée avant rédaction des fiches, Fatal et Gardien complets, ensembles calculés sans Lame, 36 XP, blessure et potion, nouvelle Fatal rare (bleue), 3★, +3 clairement identifiée.

## Chapitre 3 — « Le prix d'un rêve » [TEXTE VALIDÉ — DEC-101/110 ; historique DEC-026]

Texte initial transmis dans `new.txt` et intégré par DEC-023, puis refondu sur demande explicite de l'auteur (DEC-026). Nouvelle version à relire, sans validation littéraire globale implicite. Sept sections et événements conservés ; journée suivant la chasse du chapitre 2, Hasol niveau 10 du début à la fin. Aucun gain d'XP, nouvelle élimination ou changement des dix runes personnelles. Les autres chapitres restent intacts.

**Direction éditoriale choisie par l'auteur :** théorie acquise mais assurance fragilisée, moins de reformulations et de bilans ; les gestes et le travail portent davantage le sens. La mère protège sans décider à sa place, Orven évalue méthode et consignes. Le premier salaire est la récompense propre à ce chapitre ; l'endurance magique et l'enseignement fixe/pourcentage restent au chapitre 4.

**Ouverture :** Hasol travaille les déplacements et la garde après les loups ; nouvelle épreuve avec le même guerrier ordinaire simulé niveau 10 et arrêt à la troisième touche reçue. Deux touches sont déjà reçues avant les derniers échanges ; le balayage au mollet constitue la troisième et entraîne la chute et l'arrêt à **1 minute 18 secondes**, contre 42 la veille (DEC-025 et DEC-026). Progrès technique montré par le recul et les appuis, sans victoire ni total de dégâts inventé. Griffure encore douloureuse, carnet technique bref et arrêt avant un nouvel essai.

**Économie :** une rune Fatal verte lui fait envie, mais son prix la dépasse ; développer la frustration matérielle et le coût des pierres de mana. Son rêve exige une source de revenus.

**Risque extérieur :** elle apprend l'existence des **Collines de Braise** et de gobelins rouges de **niveau 11** ; ce territoire est dangereux à ce stade. Ne pas l'envoyer les vaincre facilement : la tension vient de l'écart entre ambition et préparation.

**Rencontre Orven :** sa mère la présente à **Maître Orven**, marchand et spécialiste des runes depuis plus de 25 ans. Mentor compétent, prudent, pas admirateur aveugle. Il est surpris par les dix cercles mais ne quantifie pas encore le bonus d'échec de Hasol.

**Choix de la mère — DEC-026 :** elle attendait qu'Hasol soit prête à envisager l'artisanat sans abandonner son rêve de chasseuse ; la demande de financer ses propres améliorations ouvre cette possibilité. Elle refait le bandage et propose la rencontre, mais Hasol formule elle-même sa demande de travail. Passifs et dix cercles sont révélés une fois la porte de l'atelier fermée ; aucune statistique magique partagée à ce stade.

**Premier travail :** Orven lui confie l'amélioration de runes **blanches jusqu'à +3**. Première rune **ORV-R001, Énergie commune (blanche), 2★** : +1 réussite, +2 échec, nouvelle tentative +2 réussite, +3 réussite ; apparition de Défense +3 à +3, principale PV +160 à cet état. **DEC-178/179 :** la rune reste commune blanche ; seules sa principale et ses secondaires progressent. Les états et valeurs détaillés sont dans `lore/runes.md`. L’échec au passage +2 est une divergence préexistante du roman avec la source, distincte de l’évolution des secondaires. Ressources fournies par l'atelier, rune jamais équipée par Hasol.

**Fin :** premier paiement et engagement à l'essai pour le lendemain ; fierté concrète, sans disparition immédiate du doute. Orven reconnaît le travail et exige le respect des commandes et des ressources, sans qualifier Hasol de prodige. Retour avec la mère puis préparation des affaires, mention « Pas encore » pour les collines et pièce laissée sur le chevet en raccord avec le chapitre 4. Ni nouveau dialogue avec le père ni réconciliation ; bilans répétitifs réduits.

**Vérification :** nom Orven ; aucune découverte des 30 % avant Ch7 ; échec au +2 ; coût des consommables ; récompense financière sans montant inventé.

## Chapitre 4 — « La voie de l'artisan » [TEXTE VALIDÉ — DEC-101/110 ; historique DEC-027]

**Provenance :** version initiale de `new.txt`, désignée comme validée par les consignes mobiles qui la suivent, importée par DEC-023. Après la refonte du chapitre 3, l'auteur autorise explicitement son adaptation (DEC-027). La nouvelle rédaction est à relire, sans validation littéraire implicite ni adoption automatique des consignes du chapitre 5.

**Période :** première journée complète à l'atelier, lendemain de l'épreuve du chapitre 3, puis début de la journée suivante. Dix sections, Hasol dix-neuf ans, niveau 10, dix emplacements occupés, équipement personnel inchangé.

**Apprentissage :** préparation et suivi des commandes, respect des budgets et ressources d'autrui. **CLI-R001, Gardien commune (blanche), 2★, +0 → +2** : un échec au premier passage +1 puis deux réussites, trois tentatives autorisées, rune rendue au client sans secondaire.

**Deux ressources — DEC-024, mise en pratique dans DEC-027 :** chaque tentative consomme pierres de mana et Mana personnel, succès ou échec. Hasol connaît cette dépense ; elle apprend à suivre sa réserve pendant une journée complète, pas à découvrir une règle élémentaire après trois ans de théorie. Difficulté selon étoiles, grade et palier ; aucune valeur définitive de coût ni table inventée. Le repos et les potions restaurent le Mana sans supprimer toute fatigue mentale.

**Principales fixes et pourcentages — DEC-011 complétée :** une scène centrale avec les exemples +50 Attaque et +10 % sur 200, 500 et 2000 naturels, sans les transformer en nouvelles runes d'inventaire. Assiette naturelle avant bonus fixes, mais ensembles et arrondis toujours ouverts. Valeur affective des cadeaux paternels évoquée par le souvenir du coffret unique, sans remplacement. La cliente met la méthode en pratique : profil et équipement à demander avant tout choix, pas de reprise intégrale du cours avec elle, la mère ou le carnet.

**Découverte émotionnelle :** Orven constate l'endurance de Hasol, Mana naturel 355 et bonus connu +20, réserve disponible non chiffrée. Son Mana trouve une utilité réelle, mais l'artisan lui fait arrêter le travail lorsqu'elle commence à mal lire une consigne. Ni maîtrise automatique, ni découverte des 30 %.

**Famille et fin :** mère attentive ; père affectueux mais absorbé par son travail, distance non résolue. Hasol poursuit son rêve de chasseuse tout en donnant une valeur propre au métier. Aucune nouvelle XP, compétence, élimination, amélioration personnelle ou rencontre de Yoon ; griffure refermée mais sensible.

**Direction de la révision — DEC-027 :** le premier salaire appartient au chapitre 3 ; ici, la progression repose sur la commande réellement rendue, le suivi d'une journée et les premières initiatives. Section VIII « Le travail du lendemain » : rémunération sans nouveau discours sur la valeur humaine, supervision maintenue. La mère écoute son expérience, le père ne la réconcilie pas avec lui, mais sa réaction ne décide plus seule de la satisfaction d'Hasol. Fin dominée par la fierté et l'autonomie : poste préparé, information manquante signalée, question apportée et comparaison commencée sous contrôle. Tous les événements et les dix sections sont conservés.

## Chapitre 5 — « Le premier lien » [TEXTE VALIDÉ — DEC-072]

**État raconté :** version V2 retenue ; rencontre de Yoon, deux chasses, morsure, secours de Zio, soins maternels, forgeron, secret des dix cercles et constitution du duo. Hasol 10→11 et Aura runique à la fin ; pas de nouveau cercle. Chant autonome à 10 % des PV maximums de Yoon toutes les cinq secondes validé en session ; coût/rayon/durée/cumul encore ouverts.

**Objectif :** introduire une coopération authentique et un danger qui force Hasol à admettre ses limites.

**Rencontres :** retrouver **Zio Notos**, classe rare Gardien, niveau 45, qui l'avait défendue à l'Académie. Introduire sa sœur **Yoon Notos**, 16 ans, **Sage runique rare**, niveau **5**.

**Découverte racontée des pouvoirs de Yoon :** soutien très demandé, trois compétences dès le niveau 1. **Résonance**, active ciblée, amplifie les principales des runes de l’allié choisi, sans secondaires ou ensembles à cette étape ; **Chant**, cercle autonome soignant 10 % des PV maximums de Yoon toutes les 5 s ; **Vague**, faible attaque de Lumière dont les paramètres sont rappelés dans sa fiche. Placement et protection restent nécessaires ; coûts et paramètres non documentés de Résonance/Chant **[À CONFIRMER]**.

**Chasse :** premiers combats en binôme, apprentissage du rythme et de la communication. Hasol protège Yoon et se fait **mordre au bras** ; la scène doit faire mal et rappeler le danger réel. Zio intervient et évite un pire résultat.

**Leçon de Zio :** « anticiper » au lieu de seulement « réagir » ; développer son conseil en dialogue et en observation tactique. Il ne résout pas les problèmes de Hasol à sa place.

**Arme de Terre et forgeron — raconté :** Zio finance l’enchantement de Terre de l’épée d’Hasol, pour un mois ; prix élevé sans montant. Le forgeron rappelle le niveau 10 minimum du porteur (DEC-028) et la nécessité de refaire et repayer l’opération pour changer d’élément. Ne pas ajouter de conséquence sous le seuil. Ce seuil est distinct de l’équipement des runes, sans niveau minimum.

**Secret :** Yoon et Zio découvrent les **dix cercles/emplacements** de Hasol et promettent de ne pas en parler. L'information reste limitée.

**Équipe :** Hasol et Yoon deviennent partenaires durables, **2/5 membres, 30/50 points**. Yoon étudie à l'Académie en semaine, chasse avec Hasol le week-end.

**Seconde chasse racontée :** dimanche après contrôle et nouveaux soins maternels ; peau refermée mais tissus sensibles, bandage et engagement de rentrer si la douleur augmente. Zio n’accompagne pas cette reprise. La récupération n’est pas une invulnérabilité.

**Fin racontée [DEC-072/075] :** Hasol passe **10→11** et débloque **Aura runique**, après exploitation réussie des faiblesses élémentaires ; niveau final de Yoon **[À CONFIRMER]**. Arme personnelle ou alliée, élément choisi, 200 Mana et destruction définitive d’une rune quelconque par activation, durée 24 h. Aucun essai immédiat dans le bois, aucun sacrifice de ses dix runes équipées. Yoon voit la fenêtre ; l’approvisionnement reste à discuter avec Orven.

## Chapitre 6 — « Deux chemins, un même objectif » [TEXTE VALIDÉ — DEC-072]

**Raccord et faits racontés :** Hasol reste niveau 11, dix cercles et équipement inchangé. Orven autorise le tri puis la cession rémunérée à valeur de récupération de runes destinées au recyclage ; aucun prélèvement sur les biens clients. Travail, cours de Yoon, entraînements et repos alternent. Infiltration runique est découverte lors des essais, sans nouveau passage 10→11.

**Concept :** alternance entre les deux vies : Hasol travaille chez Orven en semaine et s'entraîne à l'épée le soir ; Yoon étudie à l'Académie, s'entraîne et chasse dans son cadre scolaire.

**Progression de Yoon :** montrer ses cours, ses chasses et son travail personnel, ainsi que sa vie hors d'Hasol. Niveaux exacts après les deux chasses du chapitre 5 et gains suivants **[À CONFIRMER]**. L'exemple de deux niveaux pour Yoon contre un pour Hasol n'est pas une règle universelle ni une formule d'XP.

**Progression de Hasol :** amélioration de la précision, de la discipline, des réflexes et de la lecture des adversaires ; les revenus d'Orven servent à l'achat de ressources, pas à une montée instantanée de puissance.

**Aura et Infiltration — raconté, DEC-075 :** chaque essai coûte 200 Mana et une rune détruite ; récupération nécessaire. Une activation critique d’Aura déclenche Infiltration pendant ses trente premières secondes : plancher de dégâts par attaque avec l’arme égal à la PA effective actuelle d’Hasol, que la Défense ne peut abaisser. La Défense n’est pas réduite et les dégâts supérieurs restent possibles. L’aura normale dure 24 h. Un critique d’épée ne déclenche jamais Infiltration. Orven assiste à la découverte ; Yoon en est informée ensuite.

**Retrouvailles du week-end :** commencer par des **loups de niveau 5**, puis confronter le duo à des loups de **niveau 7, 8 et 9**. L'espace se resserre ; les personnages exploitent un **passage étroit** pour limiter les attaques simultanées.

**Tactique :** Yoon choisit quand cibler Hasol avec Résonance runique, active (DEC-046), et où poser sa zone de soin ; Hasol utilise placement, garde et épée pour abattre **trois loups** dans le passage. Éviter que le renforcement ou le soin règlent tout : coordination, limites de placement et fatigue restent perceptibles, sans paramètre numérique inventé.

**Résultat raconté :** Hasol reste **11**, dix cercles et même équipement ; gains exacts et niveau final de Yoon **[À CONFIRMER]**. **Pas de blessure majeure**. Infiltration est l’effet conditionnel d’Aura découvert aux essais, pas un sort offensif direct ou un nouveau niveau gratuit.

**Vérification :** suivre réellement les activités et l'XP de Yoon sans figer l'ancienne suite 5→7→8 ; ne pas attribuer à Résonance un effet sur secondaires/ensembles. Préserver le combat des loups de niveaux 7, 8 et 9 dans le passage étroit.

## Chapitre 7 — « Le talent d'une légende » [TEXTE VALIDÉ — DEC-072]

**Motivation :** Hasol veut éviter de souffrir à chaque chasse et surtout ne plus mettre Yoon en danger. Elle comprend qu'elle doit améliorer significativement ses runes avant le samedi suivant.

**Provenance :** version mobile retenue du chapitre 7 ; l’ancienne trame du chapitre 6 d’`old.txt` n’est qu’un historique, sans réimport de ses statistiques ou Lame.

**Observation d'Orven :** après une série suffisamment large d'améliorations, Orven compare ses résultats à ceux de Hasol. Il constate **30 % d'échecs en moins, relativement à son propre taux**. Il la qualifie de **prodige** ; la surprise est authentique et justifiée par son expérience de plus de 25 ans.

**Seconde propriété découverte :** les renforcements variables atteignent très fréquemment le maximum autorisé, sans résultat garanti, fréquence précise ni affixe choisi. Cette propriété préexistait ; ne pas retoucher les gains antérieurs. Les formules critiques et l’ensemble Arcanique sont établis dans cette version (DEC-076).

**Recommandation :** Orven la recommande à une grande guilde, **Griffon d'Argent**, qui a besoin de quelqu'un pour monter des runes jusqu'à **【 +6 】**. Enjeux : réputation d'Orven, regard sceptique des professionnels, prix des ressources, exigences de qualité.

**Semaine de travail :** scènes concrètes d'améliorations pour la guilde, succès et échecs, fatigue, gains financiers, achats de pierres de mana et amélioration des propres runes de Hasol. Garder un équilibre entre artisanat et entraînement.

**Équipement final raconté :** **4 Fatal, 2 Gardien, 2 Énergie, 2 Arcanique ; 10/10, six +6 et quatre +3**. Les deux cadeaux paternels rares (bleus), 6★, +6 sont inchangés et compris dans les six +6. Deux Gardien maternelles sont retirées et conservées, remplacées par deux Arcanique à principale PA ; grades, étoiles, affixes chiffrés et répartition individuelle des améliorations non affichés restent à définir. Arcanique 2/4 : bonus inactif. Ne pas choisir arbitrairement lesquelles des trois Gardien maternelles sont stockées ; voir `lore/runes.md`.

**Famille — raconté, DEC-080 :** le père reconnaît le nom du Griffon d’Argent et se ferme lorsque Hasol annonce sa collaboration ; première réserve, pas grande dispute ni révélation de son passé. La mère accepte que les cadeaux soient conservés plutôt qu’équipés à vie.

**Niveaux personnages :** Hasol **11**, sauf nouvelle décision préalable ; niveau de Yoon **[À CONFIRMER]**. Pas de nouvelle compétence. La récompense est une montée en puissance runique, pas une montée de niveau arbitraire. La guilde constitue un débouché professionnel, pas une notoriété déjà équivalente à celle de ses vingt-cinq ans.

**Fin :** anticipation du samedi et du prochain défi commun.

## Chapitre 8 — « La puissance des dix runes » [TEXTE VALIDÉ — DEC-072]

**Ouverture :** samedi au **Bois des Crocs Gris** ; Hasol et Yoon comparent leurs progrès depuis la première chasse. Les six runes +6 et les quatre +3 doivent produire une différence **visible** dans les gestes et les combats.

**Première série :** les loups auparavant dangereux sont maintenant mieux gérés ; montrer ce qui a changé (défense, force, préparation, timing, meilleure coopération), sans gommer le coût en mana de Yoon ni les limites de Hasol.

**Montée en tension :** indices d'un prédateur supérieur : traces, silence du bois, réactions des loups. L'arrivée du **loup alpha niveau 12** doit être préparée, pas surgir comme un boss arbitraire.

**Combat final :** l'alpha reste une menace ; Yoon place sa Résonance au bon moment, Hasol utilise les contraintes du terrain, garde ses appuis, bloque une attaque qui l'aurait auparavant blessée. Construire plusieurs échanges avec une adaptation tactique et des conséquences réelles.

**Climax émotionnel :** Hasol réalise qu'elle a réellement progressé et qu'elle peut désormais mieux protéger sa partenaire ; ne pas transformer cela en invulnérabilité ni en proclamation publique de son secret.

**Progression :** niveaux finaux et gains d'XP **[À CONFIRMER]**, depuis Hasol 11 et le niveau de Yoon encore à fixer. Ne pas imposer l'ancienne option 8 ou 9 pour Yoon ; si Hasol gagne un niveau, vérifier aussi l'XP de Yoon.

**Fin :** première grande victoire du duo, méritée, fatigue et confiance renouvelée ; premiers projets ambitieux et transition vers une progression sur plusieurs périodes. **Ray n'apparaît pas encore dans un sauvetage.**

**Bilan raconté :** alpha niveau 12 vaincu à deux, Hasol part du niveau 11 ; aucune fiche naturelle finale chiffrée récupérable. Dix runes conservées dans la configuration du chapitre 7. Résonance augmente les principales, notamment la PA des Arcanique, et donc les critiques selon les formules, mais ni secondaires ni ensembles. Les critiques ordinaires d’épée ne sont pas Infiltration. Le compromis offensif/défensif après retrait des deux Gardien est sensible ; le duo choisit le terrain et ses lignes de tir plutôt qu’une victoire automatique.

## Chapitre 9 — « Douze cercles » [DERNIER TEXTE VALIDÉ — DEC-072]

**Durée et travail :** plusieurs périodes d'entraînement, de travail à l'atelier et de farm initial, pas une progression instantanée. Conserver le coût des ressources, la fatigue, la prudence, les changements de terrain et les inquiétudes de la mère et d'Orven. Hasol discipline ses suivis : XP, éliminations personnelles admissibles, pierres et runes sont distincts.

**Deux nouveaux cercles racontés :** farm de loups niveau 5, deux paliers **10→11→12** ; Hasol niveau 12 quand Yoon annonce 13, puis niveau 19 au douzième cercle. **Raccord validé :** les fenêtres suivent 999/1 000 puis 1 998/2 000 éliminations après les huit paliers déjà récompensés, **reliquat historique inclus** ; ce ne sont pas les seules éliminations depuis le niveau 10. Valeur isolée du reliquat **À DÉFINIR**, sans effacement ni double récompense des anciens milliers. Les nouveaux emplacements accueillent les deux anciennes Gardien maternelles, pas deux nouvelles pièces vertes inventées.

**Équipement raconté avant Ray — DEC-178/179 :** HAS-R009 rare bleue puis HAS-R010 peu commune verte, Énergie 3★, atteignent +9 sans changer de rareté ; HAS-R003/004 sont les Fatal maternelles améliorées à +9. Au onzième cercle : HAS-R013 rare bleue et HAS-R014 peu commune verte, Arcanique 2★ déjà +6, remplacent les deux Énergie données à Yoon. HAS-R007 stockée est rééquipée : **4 Fatal + 4 Arcanique + 3 Gardien, 11/11**. Au douzième : HAS-R008 revient, **4 Fatal + 4 Arcanique + 4 Gardien, 12/12**. Fiches, affixes et états précis dans l’inventaire unique. Fatal +35 % Attaque, Arcanique +1 200 PA, deux Gardien +30 % Défense. Vitesse reste une ambition coûteuse, non équipée. Le total n’est pas « douze runes +6 ».

**Yoon et Samia — raconté :** deux cercles équipables, deux Énergie épiques (violettes), 3★, +9 reçues d’Hasol ; ses deux anciennes runes, grades/étoiles/affixes **À DÉFINIR**, +6, sont stockées pour ses futurs cercles. Hasol refuse de les prendre : « Tu les porteras quand tu auras quatre cercles. » Samia apparaît dans les exercices d’Académie avec Yoon, mais ne rejoint pas encore l’équipe d’Hasol.

**Deux trajectoires :** montrer Yoon à l'Académie, ses choix, sa personnalité et sa vie hors d'Hasol, ainsi que leurs différences de rythme sans jalousie simpliste. Son passage au **niveau 20** et **Domaine des Entraves Runiques** doivent être montrés ou explicitement racontés avant son niveau 24 : ralentissement des ennemis dans le cercle lumineux, alliés épargnés, Mana consommé pour le maintien et résistance partielle des adversaires puissants.

**Situation finale :** Hasol **niveau 19**, Yoon **niveau 24**, avant le sauvetage. Hasol commence à privilégier le groupe plutôt que le farm intensif. Ne pas bloquer son niveau 19 jusqu'à un âge arbitraire ; dates et durée des périodes restent à construire.

## Chapitre 10 — « Ceux qui riaient autrefois » [TEXTE VALIDÉ — DEC-110 ; plan DEC-045]

**Retrouvailles et danger :** Ray Corvus, **mage commun niveau 22**, et d’autres anciens de l’Académie reconnaissent Hasol et la sous-estiment. Un **loup alpha élite niveau 25 à 27** met leur groupe en danger. Hasol et Yoon les sauvent malgré le passé ; Domaine et Résonance de Yoon, douze runes dans l’état réel de fin du chapitre 9 pour Hasol, sans les ramener toutes à +6. Blessures, pertes éventuelles et ressources **[À CONFIRMER]**. Aucun texte de ce chapitre n’est ajouté par la mise à jour documentaire.

**Révélation :** Hasol porte le **coup fatal**, passe **19→20** et débloque **Œil runique pour la première fois**. Ni elle, ni Yoon, ni Orven ne prédisent ce pouvoir. Lecture des types de secondaires prédéterminés et du **résultat final exact à +15 si Hasol effectue les améliorations et atteint ce palier** (DEC-097). Les tentatives peuvent échouer et consommer des ressources ; les valeurs d’un autre artisan et l’ordre exact des paliers intermédiaires ne sont pas déduits. Aucun texte du chapitre 10 rédigé ou validé par cette précision.

**Butin prévu [VALIDÉ — DEC-100] :** **rune Vitesse rare (bleue), 3★, +0**, principale **Vitesse +3**, secondaires **Attaque +8 % et PA +60**. Cette confirmation remplace les anciens affixes CC/DCC historiques et admet Attaque % secondaire, pas PV % ni Défense % secondaires. Ce butin précis atteint le plafond 3★ de son monstre ; cela ne garantit pas ce rang à tous les monstres de la tranche. Rune ni améliorée ni équipée dans le texte transmis ; projection complète +15 **[À CONFIRMER]**.

**Examen de la rune d’Iseria [VALIDÉ — DEC-100] :** Énergie légendaire (orange), 4★, +9 ; principale PV +25 %, projection +43 % à +15 ; secondaires PA +60, Vitesse +4, Défense +30, Mana +20. Projection personnelle d’Hasol : PA +140 via +20/+60, ordre des deux paliers inconnu ; autres secondaires inchangées. Prêt puis restitution intacte, **aucune amélioration effectuée** ; ne pas inscrire +15 comme état réel ni déduire une table universelle de cette fiche.

**Dette puis coopération :** après avoir appris le sauvetage, la famille de Ray lui impose d'aider Hasol. Hasol et Yoon débattent des possibilités et des risques ; Hasol accepte pour accéder aux donjons, **minimum trois membres**. Trio **3/5, 35/50 points** : Hasol 20 + Yoon 10 + Ray 5. Forme précise de la pression familiale, réactions de l'Académie ou des guildes, témoignages et risque de révélation des cercles restent à construire ; la famille n'apprend pas automatiquement les secrets d'Hasol.

**Précision DEC-077 :** la famille impose à Ray une période de test parce qu’elle connaît les difficultés de recrutement d’Hasol ; celle-ci reste libre de l’acceptation définitive. Ray lui remet aussi un **Anneau runique**, inventaire spécialisé pour les runes, sans capacité ni bonus chiffré ajouté ; l’inventaire ordinaire mêle les objets sans tri des runes. Scène humoristique obligatoire : Hasol ironise sur une demande en mariage, Ray prend la plaisanterie au sérieux et se justifie. Aucun début de romance ni pardon instantané n’en découle.

**Jalon ultérieur, niveau 21 — DEC-077 :** après équipement de l’anneau et combat en le portant, **Aimant runique** ; chapitre précis **[À CONFIRMER]**, pas au niveau 20 ni nécessairement dans le 10. L’interface dit seulement que les chances d’obtention de runes sont améliorées. Effets cachés : fréquence, étoiles et grades favorisés, jusque légendaires. **Arbitrage auteur :** les tranches de DEC-007 fixent un **plafond d’étoiles**, pas un rang garanti. Exemple au monstre niveau 30 : distribution ordinaire 1★/2★/3★ = 50/35/15 %, avec Aimant = 20/30/50 %. Ne pas extrapoler d’autres tables de rang ni garantir une rune par monstre.

**Grades — arbitrage final auteur, distributions conditionnelles à une rune obtenue :**

| Grade natif | Couleur | Ordinaire | Avec Aimant |
|---|---|---:|---:|
| Commun | Blanc | 74 % | 39 % |
| Peu commun | Vert | 20 % | 35 % |
| Rare | Bleu | 5 % | 20 % |
| Épique | Violet | 0,9 % | 5 % |
| Légendaire | Orange | 0,1 % | 1 % |
| **Total** | — | **100 %** | **100 %** |

La fréquence globale d’obtention d’une rune reste **[À CONFIRMER]**. Ces tables ne définissent pas l’indépendance entre grade et étoiles : ne pas multiplier leurs probabilités pour inventer une distribution conjointe. Effets cachés à découvrir, pas table immédiatement connue d’Hasol.

**Réparation en plusieurs scènes :** distinguer trois étapes, sans pardon instantané : aide d'abord contrainte, coopération éprouvée en mission, puis engagement personnel choisi au fil des chapitres suivants. Des excuses éventuelles ne rétablissent pas immédiatement la confiance. Répertoire de mage de feu de Ray validé par DEC-069 ; paramètres numériques **[À CONFIRMER]**.

## Chapitre 11 — « Le dernier départ » [TEXTE VALIDÉ — DEC-110 ; plan DEC-045]

**Le trio à l'épreuve :** premières expéditions difficiles, protection, contrôle runique et magie offensive doivent se coordonner. Le savoir livresque de Ray devient utile sans le rendre omniscient ni effacer son comportement passé. Début d'un engagement personnel au-delà de la dette ; coopération ne signifie pas confiance déjà acquise.

**Période de chasses avec Ray — [VALIDÉ, DEC-067] :** Ray a terminé l'Académie. Pendant que Yoon poursuit ses études et chasse avec Hasol uniquement les week-ends et vacances, Ray effectue énormément de chasses en duo avec Hasol durant sa propre tranche de niveaux 30–40. Cette activité contribue à expliquer ses dix cercles au niveau 60 : l'obtention des cercles naturels devient plus difficile avec le niveau. Durée, gains exacts et niveaux correspondants d'Hasol **[À CONFIRMER]**. Ces chasses à deux ne dérogent pas au minimum de trois membres en donjon. L'influence d'Hasol sur la collecte de mana reste une hypothèse future du livre II.

**Zio rejoint officiellement le groupe :** quatre membres, **4/5, 45/50 points**. **[VALIDÉ, DEC-067]** Il appartient auparavant à un autre groupe et rejoint celui d'Hasol lorsque Yoon termine l'Académie. Son rôle initial de superviseur extérieur est préservé. Missions et quotidien partagé ouvrent les premiers rapprochements avec Hasol, sans couple déjà établi ni mariage immédiat ; circonstances du départ de l'autre groupe et date exacte **[À CONFIRMER]**.

**Artisanat :** Œil runique donne ses premiers résultats économiques ; Orven reste mentor, pas distributeur de contrats. La pleine notoriété et les fonds colossaux de ses vingt-cinq ans ne sont pas encore acquis d'un seul coup.

**Dernière grande dispute — DEC-080 :** le père exige qu’Hasol cesse de travailler pour le Griffon d’Argent ; elle refuse sans explication, lui demande ses raisons, il se ferme et invoque son autorité. Tous deux restent aimants et fiers ; ni excuses définitives ni révélation du différend. Ce conflit précise le dernier échange sans changer le titre du chapitre. Après la dispute, départ commercial lointain et décès avant la large reconnaissance artisanale d’Hasol, sans réconciliation. Origine du conflit, date, destination, cause et annonce du décès **[À CONFIRMER]**. Aucun lien causal entre guilde, départ et mort n’est validé ; pas de complot ou de faute d’Hasol déduits.

**Deuil :** plusieurs scènes, réactions propres à la mère et aux compagnons, conséquences durables. La mort du père n'est ni un simple obstacle à lever ni une douleur résolue par la prochaine réussite.

**Focalisation [VALIDÉ — DEC-090] :** ne pas expliquer au lecteur l’origine de l’hostilité d’Armin envers le Griffon d’Argent. Il reste dans la même incertitude qu’Hasol, qui trouve l’exigence injuste. Aucune scène privée, pensée parentale ou explication omnisciente ne doit révéler la raison cachée. Cause réelle et savoir d’Iseria restent **[À CONFIRMER]**, sans obligation de les fixer pour écrire ce conflit ni promesse de révélation ultérieure. Aucun jugement objectif sur le bien-fondé d’Armin ou lien avec son décès déduit.

## Chapitre 12 — « La légende prend sa place » [TEXTE VALIDÉ — DEC-110 ; plan DEC-045]

**Responsabilités commerciales [VALIDÉ — DEC-092] :** après la mort d’Armin, Hasol reprend une partie de ses activités. Cette charge réduit le temps qu’elle peut consacrer à la chasse et contribue à son retard de niveau par rapport à ses alliés, en plus des exigences de sa classe légendaire. Elle reste extrêmement travailleuse et déterminée à suivre le groupe. Tâches précises, organisation, revenus et niveaux **[À CONFIRMER]** ; pas de reprise automatique de tout le commerce familial. Les blocages techniques des textes 10 à 12 recensés dans DEC-093 sont levés par DEC-097 à DEC-100 ; leur intégration effective est suivie séparément et ne constitue pas une validation littéraire globale.

**La limite des quatre :** Hasol, Yoon, Ray et Zio affrontent un **boss de donjon niveau 32** qui invoque en masse des **monstres niveau 11** tant qu'un piège reste actif. Ils fuient. Zio, le plus expérimenté, propose de recruter une Éclaireuse avant le retour. Le niveau 32 n'est pas attribué à Hasol ; ni invulnérabilité du boss, ni désactivation ou victoire automatiques ne sont ajoutées.

**Samia Claire :** Yoon présente son amie de l'Académie, une femme **Éclaireuse commune**, cinq points, spécialisée dans l'archerie, la détection des pièges et l'ouverture des coffres. Même âge que Yoon, niveau légèrement inférieur au recrutement ; chiffres **[À CONFIRMER]**. Elle accepte dès qu'elle apprend la présence de Zio, beau, fort et populaire ; ses sentiments précis, son motif profond et une éventuelle connaissance antérieure restent à construire, sans rivalité amoureuse imposée. Groupe complet : **5/5, 50/50 points**.

**Retour au donjon :** seconde tentative à construire pour montrer l'utilité de Samia et la nouvelle coopération ; déroulement et issue **[À CONFIRMER]**, pas de victoire garantie par le seul recrutement. **[VALIDÉ — DEC-081]** Les invocations sont infinies tant que le piège reste actif et le boss en vie ; elles comptent pour Croissance sous les conditions habituelles et donnent **×0,5 l'XP d'un monstre classique comparable**. Piège, rythme, blessures, ressources, XP de base, partage et arrondis restent à établir avant tout calcul.

**Reconnaissance installée :** la réputation construite depuis les chapitres 10 et 11 s'affirme **vers vingt-cinq ans**, avant le chapitre 13. Grâce à Œil runique, Hasol est une artisane réputée et dispose de **fonds colossaux** pour financer ses runes jusqu'à +15. Montrer l'accumulation du travail, des résultats et des responsabilités, pas une richesse gagnée en un épisode. Inventaire exact, grades, rangs et calendrier des +15 **[À CONFIRMER]** ; les moyens de payer ne garantissent pas la réussite de toutes les améliorations.

**Rythme de progression :** Hasol privilégie désormais les donjons du groupe ; l'essentiel de l'XP vient des boss, mais peu de nouveaux cercles proviennent des mille monstres. Niveau à vingt-cinq ans et total de cercles **[À CONFIRMER]**. Ne pas convertir l'XP en multiples éliminations.

## Chapitre 13 — « Ce que nous construisons » [TEXTE VALIDÉ — DEC-109/110]

**Autorisation et état :** dix sections rédigées sur le « go » du 22 novembre, validées par DEC-109, corrections DEC-106/107/108 incluses. Ajout **XI** issu du nouvel apport, validé par DEC-110 ; conserver I–X sans réimport ou réécriture. Fiche historique dans `docs/preparation_chapitre_13.md`, réception dans `docs/integration_chapitres_13_16.md`.

**Des années vécues :** missions, vie ensemble et responsabilités artisanales ; la précarité des débuts n'est plus l'obstacle central. Argent et influence créent des choix, des attentes et des limites de disponibilité ; temps, Mana et fatigue demeurent. Développer les conséquences de l'ancien surnom et de la reconnaissance nouvelle.

**Relations réciproques — DEC-105 :** jalousie d’Hasol envers Samia révélant ses sentiments, sans rivalité prolongée. Samia reconnaît ses vues de jeunesse, renonce et soutient Zio ; ses projets d’exercices d’observation lui donnent une activité propre dans le texte de lecture. Yoon, sa meilleure amie et sœur de Zio, souhaite Hasol pour belle-sœur. Zio prend l’initiative du dîner et de la déclaration malgré son manque de confiance sentimental, confie son coup de foudre secret à l’Académie et la maturation de ses sentiments. Amour réciproque construit, mariage intime vers **vingt-huit ans** ; aucun enfant inventé. Ray continue à choisir ses actes d’amitié au-delà de l’ancienne dette, sans effacement de son passé. Fin : vie commune apaisée.

**Transmission longue racontée — DEC-105 :** apprentissage auprès de Samia sur plusieurs années, exercices ordinaires et observations en mission ; acquisition du **même Œil amélioré**, lecture des runes conservée, puis de **Main active** pour les coffres. Fenêtres `C13-F01`/`C13-F02`. Ni pouvoirs gratuits au recrutement, ni désamorçage ou ouverture universels. Scènes d’acquisition présentes, mais aucune recette universelle de déblocage, niveau exact, coût, portée, récupération ou protection couverte définis. Aucun premier sort offensif ; centième boss non atteint et compteurs non chiffrés.

**XI — La nuit où tout a changé [VALIDÉ] :** annonce mondiale des portails, évolution de Croissance à 0/5 000 sans restriction de niveau ; aucun cercle immédiat. Hasol cherche du réconfort auprès de Zio, sans connaissance anticipée de l’origine des portails.

## Chapitre 14 — « Le centième boss » [TEXTE VALIDÉ — DEC-110/112/115]

**Monde et deuil :** ouverture des portails blancs après 48 h ; Iseria meurt 56 h après notification, démons d’un blanc non repéré en forêt pendant sa cueillette. Recherche, panier, découverte, funérailles et chasse obsessionnelle suivent ; blancs puis verts combattus. Pas de sort offensif ajouté à Iseria ni de notification automatique de son décès.

**Jalon au niveau 38 :** Hasol achève personnellement son **centième boss de donjon**, Manticore des Cendres niveau 41 ; son coup final compte, pas la seule présence ou l’XP. **13→14 cercles**, pas un niveau minimum universel de déblocage.

**Croissance runique évolue :** premier cercle immédiat pour les cent boss de donjon, puis 200, 300… sans restriction du niveau de boss. Ancien effet des mille conservé pour les admissibles hors portails. Les **trois compteurs** restent distincts ; boss de portail non admissible aux cent boss de donjon, portails exclusivement aux 5 000. Pas de conversion de l’XP en victimes.

**Équipement — DEC-178/179 :** début : 4 Fatal/4 Arcanique/4 Vitesse/1 Gardien, 13/13 ; après le gain : deuxième Gardien, 14/14. Toutes rares bleues, 6★, +15 ; cadeaux paternels HAS-R001/002 conservés, autres pièces finales distinctes HAS-R016 à 027. Fiches complètes dans `lore/runes.md` ; aucune ancienne pièce 2★/3★ ne gagne d’étoiles. Yoon : six cercles, six runes équipées et une en réserve. Pas de report automatique au II ni acquisition datée ajoutée.

## Chapitre 15 — « Enfin, la magie » [SECONDE RÉDACTION VALIDÉE — DEC-110/112/113/114]

**Niveau 40 :** premier sort offensif **Siphon runique**, Vent neutre, zone, 120 % PA, récupération de Mana égale à 75 % des dégâts, rayon 8 m, coût 100 Mana, recharge 20 s et plafond 1 200 Mana. Essais et apprentissage, puis synergie avec les relances d’Aura et Infiltration ; aucune formule supplémentaire déduite.

**Campagne et deuil :** portails bleus, village familial de Samia détruit, plusieurs proches tués, pas toute sa famille affirmée disparue. Présage des failles acquis : ~10 h et localisation approximative. Hasol et Samia se poussent à la chasse, Zio/Yoon/Ray posent des limites. Violets à **250 points**, opérations collectives ; puissance et soin ne suppriment pas fatigue et pertes.

**Progression :** 5 000 démons personnels cumulés = quinzième cercle ; 10 000 = seizième. HAS-R028/029, deux Énergie rares bleues, 6★, +15, complètent les quatorze runes du 14 sans changer de rareté ; fiches complètes sous DEC-179, acquisitions datées non inventées. Ces pièces sont attestées par le texte validé, non par une validation imaginaire du questionnaire. Environ 33 ans à la fin, puis 34 au 16.

## Chapitre 16 — « Celle qui demeure » [TEXTE ET ÉPILOGUE VALIDÉS — DEC-110/115]

**Bonheur et catastrophe :** Hasol **34 ans**, grossesse découverte à environ **sept semaines**, Zio informé avant l’orange ; avenir parental et ralentissement d’Hasol, isolement de Samia sans jalousie. Présage évolue en carte magique par couleur. Portail orange près de la demeure Shun : démons 50, Démon stellaire 70, **400 points**, dont 50 du groupe. **Yoon, Ray et Samia survivent** ; l’ancien plan de décès et d’unique survivante est remplacé. Niveaux finaux de référence : Hasol environ 45, Yoon 54, Ray 56, Samia 52 ; pas de fiches naturelles au 60 transférées.

**Ultime de Zio : AUTODESTRUCTION.** Zio, devenu le mari d'Hasol et de **niveau 61**, déclenche cette capacité obtenue au **niveau 50** (DEC-053) : une explosion qui **le tue et tue le démon stellaire**, permettant à Hasol de survivre. Ce n'est ni un simple épuisement ni une attaque dont l'issue pour le démon resterait indécise. Préserver ses motivations propres sans les réduire à son seul statut d'époux ; paramètres de l'ultime **[À CONFIRMER]**, sans restriction cosmique ajoutée.

**Cercles d’Hasol [VALIDÉ — DEC-056/112] :** seize acquis dès la fin du 15, seize runes équipées ; composition agrégée connue, affixes et remplacements détaillés **[À CONFIRMER]**. Aucun transfert automatique au II. Zio nomme Hasol **« ma princesse »** ; funérailles et deuil après le sacrifice. Sexe, prénom, naissance et devenir de l’enfant non fixés.

**XV — Rune temporelle, DEC-115 :** trouvée près du lieu de chute du démon, confiée à Hasol pour expertise ; après plusieurs jours, Œil l’identifie partiellement, grade/étoiles indéterminés. Activation involontaire pendant son deuil, notification d’instabilité émotionnelle, cadran et sablier, **12 DONG + 1 DING**. Origine profonde, formule du déclencheur et devenir de l’enfant **[À CONFIRMER]**, pas d’ellipse jusqu’à 45 ans.

**Épilogue final du I — DEC-115 :** Hasol a quinze ans, à la veille de ses seize ans et de la Révélation ; elle fait le cauchemar du cadran, **douze DONG puis un DING**, se réveille et cherche sa mère. Iseria la serre dans ses bras : **« Astrae vaël norien… thara sel ven. »** (« Qu’Astrae soit avec nous… Ça a commencé. »), dialecte incompris d’Hasol. Fin sans explication d’Astrae ou des secrets d’Iseria. Remplace le réveil seulement au II une semaine avant ; ne déplace pas automatiquement tous les autres retours. Aucun chapitre 17.

# 7. GARDE-FOUS TRANSVERSAUX DU LIVRE I

- **Durée :** les quinze années de dix-neuf à trente-quatre ans se répartissent en plusieurs périodes dans les chapitres 9 à 16 ; ne pas les réduire à une ellipse unique. Les dates intermédiaires restent à construire, en respectant réputation et richesse vers vingt-cinq ans avant le chapitre 13.
- **Provenance et remplacement :** les anciennes propositions après le chapitre 8 sont remplacées par l'unique séquence 9 à 16 ci-dessus. Leurs détails utiles sont redistribués, non maintenus comme un découpage concurrent. `old.txt` reste une source historique intacte, subordonnée aux décisions récentes ; les trames 5 à 8 gardent leur place. DEC-045 valide le cadre 1 à 16, pas les anciennes variantes numériques ou les paramètres laissés ouverts.
- **Famille et deuil :** préserver l'amour maladroit du père, le non-dit et les conséquences du décès au-delà du chapitre 11. Il connaît les débuts chez Orven, pas la pleine réussite publique de sa fille. La mère et chaque compagnon réagissent différemment.
- **Menace :** les modalités d'indices tels que déséquilibres magiques, raids plus fréquents ou monstres inhabituels restent des **[PROPOSITIONS]** de mise en scène. Ni origine de l'apocalypse ni rune temporelle ne doivent être expliquées prématurément.
- **Coopération :** Orven reste mentor ; Yoon, Ray, Zio et Samia ont leurs choix et leurs limites. Construire les missions, les responsabilités, les décisions éthiques et les pertes sur la durée. Richesse, niveau, rareté et nombre d'emplacements ne garantissent aucune victoire.
- **Séparation des vies :** le donjon invocateur prépare le réemploi voulu au livre II (DEC-040), sans annonce au livre I. Les accès au niveau 1 astral sont précisés par DEC-078 ci-dessous ; compteurs de Croissance remis à zéro à chaque nouvelle vie, report des cercles non fixé. Aucun transfert général des sorts ou équipements. Mariage et groupe du livre I ne sont pas automatiquement reconduits.
- **Statuts actuels — DEC-110 :** 1–16 lus et validés, 10–12 et 13 XI compris. Les anciens statuts de préparation décrivent l’historique. DEC-080 fixe seize chapitres au II, pas leurs titres ou répartition ; aucune nouvelle rédaction du II autorisée.

# 8. LIVRE II — DIRECTION CANONIQUE

> **Notice historique :** cette section conserve la trajectoire antérieure à DEC-118–139. Les éléments remplacés ou désormais tranchés sont qualifiés dans la notice prioritaire en tête de document et dans `PLAN_LIVRE_II.md` ; les anciens tableaux marqués [VALIDÉ] ou [À CONFIRMER] ne doivent pas rétablir le poison, Yoon rare, le quatuor à 50 points, les anciens placements des chapitres 11/12, les drames ouverts d’Orven/Iseria ni les 32 cercles de fin du II.

## Cadre et capacités [VALIDÉ — DEC-078 à DEC-080]

- **Nouveaux personnages [VALIDÉ — DEC-084] :** trois à quatre personnages seront introduits au livre II et repris au livre III, avec un **mélange de compagnons proches d’Hasol et d’alliés extérieurs**. Nombre exact, répartition, identités, rôles précis, moments d’introduction et trajectoires **[À CONFIRMER]**. Aucune entrée automatique dans l’équipe principale ni modification de ses plafonds.
- **Antagonistes supplémentaires [PROPOSITION — DEC-085] :** l’auteur envisage d’en ajouter en supplément de ces trois à quatre personnages, mais précise que l’idée n’est pas encore fixée. Nombre, identités, motivations, intrigues, livres d’apparition et éventuel réemploi au III **[À CONFIRMER]**. Aucun antagoniste précis ni lien avec les drames ou le donjon n’est validé.
- **Seize chapitres**, racontant les onze réincarnations R1 à R11, soit les vies 2 à 12, puis une courte conclusion en vie 13. **Titres, ordre, points sauvegardés et drames validés jusqu’à DEC-149 dans `PLAN_LIVRE_II.md`** ; les paramètres explicitement ouverts restent à préparer. Les anciens essais à douze unités sont archivés dans `lore/pistes.md`, non actifs.
- Le réveil de R1 est désormais montré **en épilogue du I, la veille de la Révélation** (DEC-115). Au II Hasol devient **Arcaniste Astral, Astrale, 25 points**. En vie 2, elle ne se rappelle aucun drame du I. À partir de la vie 3, elle reçoit après chaque réincarnation des fragments cumulatifs, incomplets et désordonnés des drames terminaux vécus depuis la vie 2. La première vie reste entièrement inaccessible jusqu’à Mémoire runique en R11. Les autres n’ont aucun souvenir des vies antérieures ; variations de classes et personnalités et leur cause restent à encadrer.
- **Dès le niveau 1 astral :** Bénédiction runique, Croissance runique, Œil runique avec détection des pièges, **Main runique active ouvrant coffres et portes sans restriction**, **Aura runique active**. Main remplace le réapprentissage antérieur ; ne pas attribuer l’ouverture à Aimant. Cette liste ne transfère pas toutes les anciennes actives ni le sort offensif du niveau 40.
- **Aimant runique — DEC-148 :** obtenu en vie 3 après combat avec l’Anneau, conservé dès la Révélation à partir de la vie 4 ; absent au début du III, mais Hasol sait comment le retrouver. **Mémoire runique :** seulement en R11, ensuite conservée en vie 13.
- Les compteurs de Croissance repartent de zéro à **chaque nouvelle vie**. Le report ou non des cercles reste **[À CONFIRMER]** ; ne pas confondre compteurs et emplacements, ni modifier le reliquat historique inconnu de la première vie.
- **Arbitrage auteur résolu :** Aura est accessible au niveau 1 astral, mais le **seuil d’utilisation personnelle d’une arme imprégnée reste niveau 10**, même pour Hasol. Ce potentiel peut impressionner les recruteurs sans permettre son usage personnel au niveau 1 ; ne pas inventer d’exception ou de conséquence sous le seuil.
- **Composition historique remplacée par DEC-120 :** l’ancien groupe Hasol 25 + Yoon rare 10 + Zio 10 + Ray 5 à 50/50 n’est plus admissible tel quel dans les nouvelles vies, car Yoon y est légendaire (20) et porterait ce quatuor à 60. Les formations réelles restent à définir sans relever le plafond. Samia demeure dans l’histoire sans intégration automatique à l’équipe principale.
- **Donjon connu — DEC-040/081 :** exploitation volontaire des **invocations infinies niveau 11** du boss niveau 32, piège actif et boss maintenu en vie, pour les éliminations personnelles de Croissance. **Levier majeur des livres II et III [VALIDÉ]** : conserver sa place dans les deux tomes, pas seulement une visite ponctuelle au II. XP des monstres invoqués **×0,5 celle d'un monstre classique comparable**. Admissibilité connue aux niveaux 10–29 d'Hasol, plus au 30 ; avant 10, fonctionnement **[À CONFIRMER]**. Minimum trois membres, aucun accès solitaire ni quota anti-farm inventé. Gains exacts, XP de base, partage, arrondis, rythme et scènes dans les vies **[À CONFIRMER]** ; ne pas achever répétitivement le boss ni supprimer les coûts de combat.
- **Difficulté du II / projet du III — DEC-082 [VALIDÉ] :** au II, les autres groupes gênent Hasol et tuent le boss, interrompant les invocations qu'elle cherche à entretenir. Au III, elle fait tout pour **privatiser le donjon** et sécuriser son exploitation. Autorité, statut, méthode, prix, calendrier et réussite **[À CONFIRMER]** ; ne pas supposer une propriété achetable ou une exclusivité déjà acquise. Aucune hostilité délibérée des groupes ou règle de réapparition du boss déduite.

## Trajectoire des réincarnations [VALIDÉ — DEC-079/080]

### Portails et Ténébria — actualisation DEC-111/114/116

Portails déjà présents au retour initial d’Hasol, passif de Samia présent dès le début ; premiers **bleus au même moment chronologique que dans la première vie**, couleurs ultérieures **[À CONFIRMER]**. Carte évoluée dès l’ouverture du II et mort solitaire de Samia au village restent des propositions, pas des faits imposés.

Ténébria, sœur d’Hasol de quatre ans plus âgée, Mage Noir astrale, a subi une vie imposée par le clan Astrea. La bible conserve l’invocation de première vie ayant rouvert accidentellement une faille scellée, puis le sceau fragilisé et la résonance de deuxième vie. **Au chapitre 1, ne dire, suggérer ni préfigurer aucune responsabilité de première vie : montrer seulement Ténébria innocente dans la situation actuelle et injustement accusée.** Révéler l’histoire plus tard, après compréhension de sa souffrance, sans copier la confrontation proposée par ChatGPT. Prophétie, détails familiaux/impériaux et état des retours suivants **[À CONFIRMER]**.

**Filiation impériale — DEC-137 à DEC-139 :** publiquement et pour Ténébria elle-même, elle est la fille biologique de l’empereur actuel et de son épouse. Iseria, l’ancien empereur, son épouse Carmela Astrea, l’empereur actuel et son épouse connaissent ses vrais parents ; Iseria a effacé de la mémoire d’Armin toute existence de Ténébria. Carmela, mère d’Iseria et de l’empereur, est la matriarche et garante du pacte protégeant Iseria, Armin et leur future famille. En vie 10, elle sauve Iseria en menaçant de révéler que son fils a obtenu le trône par une manœuvre au détriment d’un frère qui ignore encore la vérité.

| Réincarnation | Vie absolue | Jalon retenu | Sons à la sortie |
|---|---:|---|---|
| R1 | 2 | Ray, meilleur ami hors équipe, meurt face au loup alpha ; Hasol n’a aucun souvenir des drames de première vie | 12 DONG + 2 DING |
| R2 | 3 | Fragments incomplets de la mort de Ray ; Hasol le sauve, puis Samia meurt en tentant de protéger son village contre un portail bleu | 12 DONG + 3 DING |
| R3 | 4 | Ray devient Stratège runique rare ; Samia sauvée ; formation artisanale accélérée, toux d’Orven non repérée par Iseria, maladie puis décès sans faute morale ni tisane miraculeuse | 12 DONG + 4 DING |
| R4 | 5 | Relation heureuse avec le père ; internat dans l’Académie la plus prestigieuse du monde ; même voyage marchand fatal ; annonce, flashs et retour | 12 DONG + 5 DING |
| R5 | 6 | Père sauvé ; défaite d’Hasol vers 34 ans contre le démon, détresse et retour **avant le coup fatal** | 12 DONG + 6 DING |
| R6 à R10 | 7 à 11 | R6 : issue/pertes ouvertes ; R7/vie 8 : mort de Ténébria au chapitre 11 ; R8/vie 9 : recherche anticipée, village de Samia sauvé avec Ténébria, victoire contre le démon, puis exécution d’Iseria par ordre de son frère empereur ; R9 : la matriarche Astrea sauve Iseria, sœur reconnue, séparation éventuelle ouverte ; R10 : annonce des morts de Zio et Yoon | 12 DONG + 7 à 11 DING selon la sortie |
| R11 | 12 | 20 000 lectures cumulées entre Hasol et Ténébria : lecture décisive de Ténébria, Mémoire runique, retour intégral du sacrifice de Zio ; ultime instabilité émotionnelle | 12 DONG + 12 DING ; Rune temporelle détruite |

L’ancien cycle où Ray mourait deux fois du poison est remplacé. Ray meurt face au loup alpha en vie 2 puis est sauvé en vie 3 ; Samia devient le drame terminal de cette troisième vie. Âges, niveaux, circonstances détaillées du loup et modalités du sauvetage restent **[À CONFIRMER]**.

**Notos :** dans une vie postérieure à la victoire sur le démon, Hasol n’a pas eu besoin d’être défendue par Zio à l’Académie et n’a pas construit la même relation avec lui. Zio et Yoon sont membres d’un groupe parmi les plus célèbres du pays ; ils meurent lors d’un raid, Zio tentant de protéger sa sœur. Hasol l’apprend à 45 ans, leurs noms provoquent les flashs. Ni absence de romance comme cause de l’accident ni numéro de boucle ou circonstances du raid inventés.

**Rune temporelle — DEC-079/145/147 :** notification d’instabilité émotionnelle et d’activation lors des drames prévus ; horloge et sablier progressent à chaque DONG puis DING. Douze DONG à chaque activation, DING correspondant au numéro ; fin du I : un DING, fin de R11 : douze. **Défaites contre le démon : la détresse déclenche le retour avant le coup fatal.** La Rune choisit les points sauvegardés variables ; 20 000 lectures cumulées déclenchent Mémoire en R11. Pas d’automatisme universel « toute mort ou toute émotion = retour ».

**Fin du livre II :** Mémoire runique rend toutes les vies, première incluse, présentes avec une précision parfaite ; larmes, souvenir de Zio et de son sacrifice, ultime activation **12 DONG/12 DING**, Rune temporelle fissurée puis réduite en poussière. Le réveil suivant appartient au livre III.

**Progression de fin du II — DEC-136 :** Hasol est nettement plus puissante que dans la première vie grâce aux portails présents tôt et à l’urgence permanente de chasse, à sa progression artisanale accélérée et à Armin maintenu vivant dans les vies ultérieures pour gérer les affaires Shun. **L’ancien jalon de 32 cercles/emplacements est retiré.** Niveau, total de cercles et équipement restent **[À CONFIRMER]** ; ne pas en déduire 32 runes. Le jalon de 36 à la fin du III n’est pas visé.

# 8 bis. LIVRE III — DERNIER LIVRE DE LA TRILOGIE

**Cadre [VALIDÉ — DEC-080] :** treizième et dernière vie ; aucune nouvelle chance temporelle, Rune temporelle détruite. Hasol conserve Mémoire runique et se rappelle les douze vies dans leurs détails. Mémoire parfaite n’est pas connaissance des conséquences inédites de ses choix.

- **Prologue validé :** Hasol devenue grand-mère, extrêmement célèbre pour sa classe astrale ; Zio est vivant, leur mariage et leur famille sont heureux. Elle garde ses petits-enfants ; à la demande de son petit-fils, elle commence à leur raconter sa dernière vie pour les endormir. Le cadre révèle le bonheur durable, pas sa méthode. Noms, nombres et âges des enfants et petits-enfants **[À CONFIRMER]** ; le texte de scène proposé par ChatGPT n’est pas validé mot pour mot.
- **Début du récit principal — DEC-149 :** vie 13 commencée à seize ans, le jour de la Révélation. Grâce à sa mémoire parfaite, Hasol rapproche les faits et conclut qu’une **catastrophe mondiale surviendra l’année de ses 45 ans** ; elle prépare sans relâche puissance, ressources et alliances pour sauver le monde et ses proches.
- **Continuité :** cette catastrophe ne remplace ni la crise de ses 34 ans au livre I ni l’issue de Dernier Rempart. Origine, responsables, nature précise, indices de la déduction et lien éventuel avec le démon stellaire **[À CONFIRMER]** ; aucune cause commune imposée.
- **Relations et dénouement :** amour réciproque reconstruit avec Zio qui ne se souvient de rien, mariage, enfants et bonheur durable ; la résolution laisse une vraie place à la vie familiale. Le lecteur connaît déjà les solutions de Ray et du père apprises au II ; la méthode pour sauver Yoon/Zio et le monde reste à construire. Pas d’amour dû à Hasol ni d’effacement de l’autonomie de ses proches.
- **Jalon conservé — DEC-057/136 :** **36 cercles et emplacements à la fin du livre III**, sans niveau, âge précis, acquisition ou inventaire imposé. Le retrait du jalon de fin du II ne modifie pas ce total et n’impose aucun report au réveil.
- **Ray, anneau et dilemme moral [VALIDÉ — DEC-142] :** Hasol se rappelle une vie du II où Ray, amoureux, lui a offert l’Anneau runique et où elle l’a accepté en disant devoir encore réfléchir à leur relation. Au III, elle se juge horrible de vouloir exploiter ses sentiments pour retrouver l’anneau et Aimant, mais estime ce gain de puissance nécessaire. Cette nécessité est son jugement, pas une justification objective ni une obligation du système. Décision effective, franchise envers Ray, sentiments actuels de celui-ci et conséquences **[À CONFIRMER]** ; pas de manipulation accomplie déduite. Aimant exige toujours un combat avec l’anneau, non sa seule réception.
- **[À CONFIRMER] :** titre, nombre de chapitres, scènes détaillées, coûts et prix de la résolution, devenir individuel des autres personnages ; reprise de la scène familiale en épilogue seulement **[PROPOSITION]**.
- **Origines Astrea [PROPOSITION DE L’AUTEUR — DEC-087] :** une scène montrerait Hasol utilisant sa mémoire parfaite pour rapprocher sa classe astrale des origines de la famille de sa mère et ouvrir une piste face à une difficulté. Indices, nature du lien, difficulté, placement et résultat **[À CONFIRMER]**. Ni hérédité astrale, ni vérité du fondateur supposé, ni résolution de la catastrophe mondiale validées par cette idée ; mémoire parfaite ne vaut pas omniscience.

# 9. Questions ouvertes à trancher avant rédaction définitive

**Préparation sur téléphone :** les questions des chapitres **10 à 16**, les acquis utiles et les limites de délégation sont regroupés dans `lore/transmission_mobile_chapitres_10_16.md`. Document de travail à compléter avec l’auteur, pas une validation des réponses ni un substitut au chapitre 9 et aux références. **DEC-090 :** la cause du conflit d’Armin et le savoir d’Iseria peuvent rester indéfinis pour préserver la focalisation ; ce ne sont pas des préalables obligatoires à la rédaction.

1. **Point résolu le 19 novembre 2026 — cadeaux initiaux :** deux runes bleues 6★ +6, principales Attaque +70 et Défense +70 ; deux secondaires renforcées chacune, valeurs et historique dans `lore/runes.md`. Voir DEC-001, DEC-005 et la correction prioritaire DEC-006 dans `lore/decisions.md`.
2. **Règle d’amélioration résolue par DEC-006 puis DEC-014 :** principale augmentée à chaque niveau, plus fortement à +15 ; secondaire ajoutée ou renforcée à +3, +6, +9, +12 et +15, avec un maximum de quatre. À +15, renforcer une des quatre secondaires présentes. Les gains numériques des secondaires restent à définir en dehors des deux cadeaux déjà documentés.
3. **Règles d'arrondi et ordre de calcul des bonus d'ensemble**, ainsi que le traitement des PV maximums lors d'un changement d'équipement.
4. **Répartition individuelle des six +6 et quatre +3 au chapitre 7**, identité des deux Gardien maternelles retirées, grades/étoiles des deux premières Arcanique, affixes et améliorations ultérieures. Les configurations globales racontées 7 et 9 sont acquises ; ne pas inventer une correspondance d’ID.
5. **Niveaux de Yoon en fin de 5 à 8 et niveaux finaux du 8, gains naturels et XP intermédiaires.** Aura 200 Mana/rune détruite/24 h et Infiltration 30 s canoniques. Résonance et Chant dès le niveau 1 ; Chant 10 % des PV max de Yoon toutes les 5 s explicitement validé, coût/rayon/durée/cumul ouverts. Les précisions Lumière/5 s de Vague priment l’ancienne proposition sans élément/1 s.
6. **Inventaire détaillé du chapitre 9 et reliquat :** total final 4 Fatal/4 Arcanique/4 Gardien, pas de Vitesse équipée ; deux nouvelles Arcanique 2★ +6, grade et affixes chiffrés à définir. Deux Énergie maternelles 3★ +9 désormais épiques/violettes données à Yoon ; ses anciennes +6 restent stockées. Identifier les Fatal maternelles +9 sans toucher aux cadeaux paternels. Valeurs du futur butin Vitesse rare (bleu), 3★, +0 du chapitre 10 encore ouvertes.
7. **Paramètres numériques des compétences de Ray** et niveau lors de son apparition au chapitre 1. Sa spécialité de feu et son répertoire sont validés par DEC-069. Son rôle antérieur est fixé par DEC-021 : ami d'enfance devenu complice des humiliations, sans excuses abouties lors de l'intervention de Zio.
8. **Échelle et règles des pierres de mana, prix et récompenses**, si l'auteur souhaite des montants numériques réguliers.
9. **Chronologie détaillée et inventaires individuels** : dates absolues, origine du treizième cercle, affixes et identités de remplacement, origine profonde de la Rune temporelle, devenir de l’enfant. Le mariage/apprentissages du 13, Iseria morte au 14, Siphon au 15, Samia survivante et acquisition/activation de la Rune temporelle au 16 sont racontés et validés, non des questions à rouvrir. Cause d’Armin, différend avec le Griffon et savoir détaillé d’Iseria restent ouverts.
10. **Vies astrales :** report des cercles (compteurs remis à zéro), total de fin du II, acquisition et équipement, cumul des livres pour Mémoire, devenir des autres personnages et origine des variations. Deux drames restent ouverts aux chapitres 10 et 14. Aura au niveau 1 ne lève pas le seuil d’arme au niveau 10 ; les défaites contre le démon déclenchent le retour par détresse **avant le coup fatal**.
11. **Coûts personnels en Mana des améliorations**, récupération et fatigue : règles qualitatives établies au chapitre 4, barèmes et grade de référence pour le coût à définir. La principale en pourcentage utilise désormais la statistique naturelle ; cela ne résout pas le calcul des ensembles et arrondis.
12. **Proposition de coefficients d'XP et courbe de référence**, conservée avec son statut non adopté dans `lore/pistes.md`. Ne pas appliquer un barème ni l'ajouter au récit avant arbitrage ; l'auteur ne souhaite pas d'exposition détaillée de l'XP dans le roman.
13. **Courbes de cercles des cinq personnages :** propositions conservées dans `lore/pistes.md`, non validées par le choix du niveau final de Ray ou de ses compétences. Rattachement des sept cercles de Samia, totaux de fin de livre I hors Hasol et paliers intermédiaires à arbitrer.
14. **Butin :** fréquence globale de rune et distribution conjointe grade/étoiles ouvertes, sans indépendance inventée. Tables de grades explicitement validées ; seul exemple de rang au niveau 30, pas d’extrapolation. **Œil résolu — DEC-097 :** types prédéterminés, résultat final exact à +15 si Hasol effectue les améliorations et atteint ce palier ; pas de prédiction des valeurs d’un autre artisan ou de l’ordre exact des paliers intermédiaires. Bénédiction, échecs et coûts inchangés. Ne pas rouvrir Lame retiré, Chant 10 %/5 s ou plafonds d’étoiles.

**Paramètres récents toujours ouverts — DEC-111 à DEC-116 :** recharge/rayon/coefficients/coût/plafond de Siphon, portée et couverture de Présage, entrée anticipée et effectif des portails, délai exact de réinitialisation des donjons, détails de Ténébria et de la faille dans les retours ultérieurs. Vent neutre, barème final des points, exclusivité des 5 000 et retour initial la veille sont résolus.

# 10. Structure de dépôt recommandée

```text
Les-Chroniques-de-l-Arcaniste-Runique/
├── livre_1_l_ascension_d_une_legende_oubliee.md # Manuscrit unique du livre I
├── livre_2_le_vertige_des_vies_oubliees.md      # Manuscrit unique du livre II
├── PLAN_LIVRE_II.md           # Plan de travail du II, distinct du manuscrit
├── style.css                 # Affichage HTML dans VS Code / site
├── AGENTS.md                 # Consignes d'écriture et de maintenance Codex
├── PLAN_DIRECTEUR.md         # Ce document
├── .vscode/
│   └── settings.json
└── lore/
    ├── personnages.md        # États des personnages + historique par chapitre
    ├── runes.md              # Inventaire runique par ID, grade, affixes, améliorations
    ├── systeme.md            # Règles canoniques du LitRPG
    ├── chronologie.md        # Âges, périodes, événements, spoilers
    └── questions_ouvertes.md # Points non validés
```

## Format conseillé pour `runes.md`

Pour chaque rune, consigner : ID stable (ex. `HAS-R001`), propriétaire, état équipée/inventaire, ensemble, grade, rang de 1 à 6 étoiles, niveau d'amélioration, principale et valeur, chaque secondaire et valeur, date/chapitre d'acquisition, date/chapitre des améliorations, éventuel remplacement. Ne jamais remplacer les caractéristiques d'une rune existante sans événement narratif explicite.

## Format conseillé pour `personnages.md`

Pour chaque personnage : âge à la date du chapitre, classe/rareté, niveau, XP connue, stats naturelles, compétences et déblocages, cercles/emplacements, IDs des runes équipées, buffs temporaires distincts, blessures, relations, informations connues et inconnues. Conserver un historique des modifications par chapitre, pas seulement l'état actuel.

# 11. Consignes de fonctionnement pour Codex

1. **Avant un chapitre :** lire `AGENTS.md`, `PLAN_DIRECTEUR.md`, le plan du livre concerné, `lore/systeme.md`, `lore/personnages.md`, `lore/runes.md`, `lore/chronologie.md` et les chapitres précédents pertinents dans le manuscrit de ce livre.
2. **Proposer une fiche de chapitre** (date/période, protagonistes, niveau initial/final, runes, événements, scènes, enjeux, continuité) ; ne pas modifier le canon sans accord.
3. **Rédiger un chapitre long et immersif** : scènes vécues, descriptions sensorielles utiles, émotions crédibles, dialogues et tactique claire. Éviter les résumés déguisés en chapitres.
4. **Conserver un manuscrit Markdown distinct par livre, nommé selon son titre — DEC-117.** Livre I : `livre_1_l_ascension_d_une_legende_oubliee.md`. Livre II : fichier portant son titre une fois celui-ci retenu, sur la branche `livre2` ; ne pas ajouter ses chapitres au livre I. Ajouter les chapitres autorisés à la suite du manuscrit concerné avec titres Markdown et séparateurs `---`.
5. **Fenêtres de système en HTML** compatibles avec les classes CSS existantes ; stat naturelle en texte normal, bonus runique bleu, buff temporaire vert, badges d'amélioration visibles.
6. **Contrôler la logique :** XP et niveaux, 50 points / 5 membres, cercles, nombres de runes, secondaires par grade, ensembles, coût et échecs d'amélioration, blessures et guérison, disponibilités réelles (Académie de Yoon, chasses de Ray, autre groupe de Zio), secrets connus par chaque personnage. Pour Ray, contrôler les niveaux de déblocage, le risque des flammes pour les alliés et l'épuisement rapide du Mana, sans inventer de décompte chiffré.
7. **Après validation du chapitre :** mettre à jour `personnages.md`, `runes.md`, `chronologie.md` et éventuellement `systeme.md` ; consigner les changements et les points en suspens.
8. **Ne pas écrire les révélations futures dans les dialogues ou pensées des personnages** tant qu'ils n'ont aucune raison de les connaître. La bible contient des spoilers réservés à l'auteur et à Codex.
9. **Ne pas confondre proposé et validé.** Demander l'arbitrage de l'auteur sur toute contradiction ou information canonique manquante qui influe matériellement sur le chapitre.
10. **Respecter DEC-110 à DEC-116 et leurs limites** : livre I 1–16 validé, anciennes versions conservées comme provenance et non réimportées. Seize chapitres au II, découpage détaillé encore ouvert ; III ultime vie, structure à définir. Une correction technique ne permet pas de réécrire les relations ou les scènes ; aucune rédaction de suite sans nouvelle demande.

# 12. Prompt de démarrage Codex (à copier)

> Tu travailles sur le roman français LitRPG « Les Chroniques de l’Arcaniste Runique ». Lis `AGENTS.md`, le plan, le manuscrit et `lore/`, notamment les décisions récentes jusqu’à **DEC-184** et les audits mobiles. Distingue [VALIDÉ], [À CONFIRMER] et [PROPOSITION]. Le I contient seize chapitres validés, le II trois chapitres intégrés ; ne réimporte pas les variantes de l’archive et ne rédige pas le chapitre suivant sans GO. Respecte les trois compteurs, la rareté fixe pendant les améliorations, les fiches de rune complètes et la survie de Yoon/Ray/Samia. Synchronise obligatoirement `lore/runes.md` et `lore/personnages.md` à chaque changement, sans dupliquer les affixes ou inventer des acquisitions. Applique les points sauvegardés DEC-145, les 20 000 lectures DEC-147 et la vie 13 le jour de la Révélation DEC-149. Roman non illustré, image du README et fenêtres système conservées. Aucun commit/push sans autorisation.

---

**Principe de transmission :** ce document est une bible de continuité et un plan de production, pas un substitut au texte validé des chapitres. Les scènes approuvées ont priorité sur toute proposition nouvelle.
