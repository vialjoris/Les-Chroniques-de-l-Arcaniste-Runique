# Accès aux donjons — minimum académique de trois, DEC-246

## Arbitrage et périmètre

L’auteur précise localement : « c'est au niveau academique qu'il faut etre mini
3 , la elle sont expirimentés , corrigé le/les chapitres si besoin ».

**CANON :** le minimum de trois concerne le cadre académique. Hasol et Ténébria,
expérimentées, peuvent effectuer des donjons en duo, pour **50 points**. Maximum
cinq membres et cinquante points, conditions de Croissance et règles de butin
inchangés. Aucun âge, niveau, diplôme, seuil d’expérience ou contrôle inventé.
Aucune permission générale de donjon solitaire déduite.

Ce mandat autorise les corrections ciblées, pas l’import des chapitres 14–16,
une nouvelle expédition, un commit/push ou une publication. L’archive actualisée
`conversation/30_11_2026_2.txt` est conservée intacte par cette intervention.
Les anciens manifestes et journaux gardent leur portée historique.

## Corrections des manuscrits

- **Livre I, chapitre 10, VII :** fenêtre 100, condition d’effectif désormais
  explicitement liée aux expéditions de l’Académie. Composition 3/5, 35/50,
  classes et autres données inchangées.
- **Livre I, chapitre 10, VIII :** même précision dans la réplique « Et maintenant
  que nous sommes trois… ». Le recrutement de Ray reste nécessaire à ce projet,
  sans imposer un minimum universel aux chasseurs expérimentés.
- **Livre II, chapitre 2, X :** minimum qualifié d’académique pendant les premières
  expéditions avec Elric.
- **Livre II, chapitre 2, XII :** suppression de la seule phrase « Le minimum
  requis pour un groupe de donjon. » après le remplacement d’Elric par Samia.
  Trio et plafond de cinquante points conservés.

Aucune autre modification narrative autorisée. Les références actives du
système, des personnages, de l’inventaire et de la chronologie, le plan II et le
guide portent DEC-246. Aucun changement de rune ni de compétence : les états
matériels sont inchangés. Les anciens rappels universels sont historiques sur
ce seul champ, pas de nouvelles restrictions à réintroduire.

## Contrôles

Contrôle indépendant par comparaison à HEAD : les deux manuscrits correspondent
exactement à leur état antérieur après application des **quatre seules retouches
autorisées** ci-dessus. Aucun autre octet narratif ou de fenêtre modifié.
Empreinte de l’archive utilisateur vérifiée inchangée depuis réception :
`991944e45e7da9024522a369a70f564fa6115770d1fb0e73e0d932267e0ea64f`.

Régénération du I effectuée, puis contrôles sans écriture réussis : I **153
fenêtres / 306 SVG**, II **199 fenêtres / 398 SVG**, lecteur du I à jour. Seuls
les deux SVG de la fenêtre 100 ont changé ; aucun dérivé du II modifié.
Les deux SVG sont également valides en XML et leur description textuelle
mentionne bien les expéditions de l’Académie.

Revue indépendante : **GO** sur les quatre retouches, les références et les
dérivés. Aucun événement, seuil d’expérience ou changement de plafond ajouté ;
contrôle `git diff --check` hors archive et tests sans erreur. Cette revue ne
remplace pas la recette des tests.

La première exécution de la suite après correction a signalé les empreintes
historiques des manuscrits : leur projection doit intégrer ce nouveau lot
autorisé, sans remplacer les fixtures ni affaiblir les contrôles de conservation.
Les tests historiques comportaient déjà une erreur de provenance du 13 avant
cette intervention : l’archive utilisateur est passée de 7 046 à 26 230 lignes,
avec des insertions décalant la version retenue. Ne pas restaurer l’ancienne
archive pour satisfaire ces assertions.

**Recette finale : 148 tests réussis**, suite complète réexécutée par
l’orchestrateur en 26,118 secondes, avec
`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -q`.
Projection inverse strictement bornée des quatre retouches, contrôlée contre
les empreintes intégrales antérieures ; fixtures historiques inchangées.
Les nouveaux tests refusent les retouches absentes, altérées, dupliquées,
déplacées et les changements hors périmètre. La finale historique du 13 est
sélectionnée par bornes sémantiques et empreinte de son bloc, avec validation
exigée, plutôt que par numéros de ligne ou empreinte globale de l’archive
évolutive. Cela ne valide pas les nouveaux échanges hors de ce bloc.
Contrôle final `git diff --check` sur les fichiers du lot réussi ; aucun
commit/push ni publication exécuté.

Impact technique limité au libellé de la fenêtre 100, à ses SVG locaux et à
l’export lecteur du I. Pas de ressource distante, secret, JavaScript ou nouvelle
dépendance ajouté ; pas de changement de calcul, ni d’impact de performance
attendu. Alternative textuelle de la fenêtre conservée avec son libellé corrigé.
