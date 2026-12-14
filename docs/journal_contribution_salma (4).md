# Journal de contribution : Salma (G1 / sujet 2)

Projet IoT Indus, module M31, Mundiapolis. Groupe G1 : Salma, Loubna, Rihab. Les durées sont des estimations.

| Date | Membre | Tâche réalisée | Durée | Preuve |
|---|---|---|---|---|
| 11/12 | Salma | Installation de Node-RED, import du flux (G1 / machine), test du simulateur | 1,5 h | capture Node-RED, `docs/` |
| 11/12 | Salma | Règles d'alerte (cadence, rebut, arrêt) et historisation CSV | 2,5 h | `historique_g1_machine.csv` |
| 12/12 | Salma | Dashboard (jauges, courbe, commandes ON / OFF / RESET) et calcul du TRS | 2 h | captures du dashboard dans `docs/` |
| 12/12 | Salma | Tests : alerte après défaut, retour à la normale, état offline, commandes | 1 h | `capture_alerte_defaut.jpg`, `capture_offline.jpg`, `capture_commande_off_on.jpg` |
| 12/12 | Salma | Jumeau numérique de la machine et présentation (PPT) | 1 h | fichier PPTX, jumeau |
| 13/12 | Salma | Dépôt GitHub : simulateur, README, flux Node-RED avec TRS | 1,5 h | commits `f5a5c42`, `ecb4083` |
| 14/12 | Salma | Dossier `docs/` : graphique de l'historique, captures, CSV | 1 h | commits `b7d935c`, `f5b5f13` |

Total estimé : 10,5 h.

## Difficultés rencontrées

- Erreur de réseau (`getaddrinfo failed`) au lancement du simulateur : vérification de la connexion, puis relance.
- Widgets en double dans le dashboard après import du flux : suppression des anciennes copies du flux dans Node-RED.
- Fichier du simulateur créé vide sur GitHub : correction du chemin et du contenu.
