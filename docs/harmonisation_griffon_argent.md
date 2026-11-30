# Harmonisation locale du Griffon — DEC-239

## Décision et périmètre

Source : demande explicite locale de l’auteur,
**« Griffon d'Argent , fait l'harmonisation »**. Nom canonique :
**Griffon d'Argent**, une seule guilde. La réserve de DEC-124/220 est levée.

- Livre II, chapitre 12 : exactement trois remplacements littéraux de
  `Griffon ardent` par `Griffon d'Argent`, hors fenêtres ; aucune autre prose modifiée.
- Références synchronisées : `AGENTS.md`, `PLAN_LIVRE_II.md`,
  `lore/decisions.md`, `lore/chronologie.md`, `lore/pistes.md`,
  `lore/personnages.md`, `docs/integration_livre_2.md`,
  `docs/plan_integration_conversation_30_11_2026.md`,
  `docs/reception_conversation_30_11_2026.md` et
  `docs/controle_integration_30_11_2026.md`.
- Citations historiques conservées, notamment « griffon ardent » à 75430 ;
  leur nom est qualifié d’historique et remplacé par l’addendum DEC-239,
  sans réécriture de la provenance.

## Préservation et contrôles

Sauvegarde de référence avant intervention :
`/tmp/opencode/griffon-argent-nvm5vh36/avant.tar` ; manifeste de préservation :
`intacts.json` dans le même répertoire. Aucun changement demandé au livre I,
aux archives, visuels, anciennes fixtures, fenêtres, SVG des deux livres ou
lecteur du I. Aucune régénération nécessaire : les trois noms sont hors fenêtres.
Les compétences de Ray, dont Souffle ardent, ne sont pas concernées.

Contrôles finaux indépendants réalisés :

- Comparaison binaire à `avant.tar` : exactement les trois substitutions
  autorisées, aucun autre octet du manuscrit II modifié.
- **750 fichiers protégés inchangés**, dont archives, visuels, livre I,
  lecteur du I et SVG des deux livres.
- **134 tests réussis** ; tests de mutation refusant déplacement, doublon,
  rétablissement de l’ancien nom ou autre modification de prose.
- Générateurs en contrôle sans écriture : I **153 fenêtres / 306 SVG**, II
  **199 fenêtres / 398 SVG** à jour ; lecteur du I à jour. Aucune génération.
- `git diff --check` réussi. La réserve a aussi été levée dans les résumés
  actifs du chapitre 12 du plan et de la chronologie.

SHA-256 du manuscrit II après harmonisation :
`ed58cc39e7e9d8f9a181f5c71c035b1fc2b8f042e4992b25f667ce143cd41a74`.
L’empreinte antérieure `45fc2524…` des journaux d’import reste une preuve
historique de la livraison 8–12, pas une empreinte du manuscrit harmonisé.

Aucune nouvelle scène, aucun chapitre 13, aucune publication, aucun commit/push.
Pas d’impact d’exécution, de sécurité ou de performance identifié pour cette
correction textuelle locale ; l’enjeu de maintenance est la cohérence du nom
sans perte des sources historiques.
