# Journal de contribution : Salma (G1 / sujet 2)

Projet IoT Indus, module M31, Mundiapolis. Groupe G1 : Salma, Loubna, Rihab.

| Date | Membre | Tâche réalisée | Durée | Preuve |
|---|---|---|---|---|
| 11/12 | Salma | Installation de Node-RED, import du flux (G1 / machine), test du simulateur | 1,5 h | capture Node-RED, `docs/` |
| 11/12 | Salma | Règles d'alerte (cadence, rebut, arrêt) et historisation CSV | 2,5 h | `historique_g1_machine.csv` |
| 12/12 | Salma | Dashboard (jauges, courbe, commandes ON / OFF / RESET) et calcul du TRS | 2 h | captures du dashboard dans `docs/` |
| 13/12 | Salma | Dépôt GitHub : simulateur, README, flux Node-RED avec TRS | 1,5 h | commits `f5a5c42`, `ecb4083` |
| 14/12 | Salma | Dossier `docs/` : graphique de l'historique, captures, CSV | 1 h | commits `b7d935c`, `f5b5f13` |

Total estimé : 8,5 h.

## Difficultés rencontrées

- Erreur de réseau (`getaddrinfo failed`) au lancement du simulateur : vérification de la connexion, puis relance.
- Widgets en double dans le dashboard après import du flux : suppression des anciennes copies du flux dans Node-RED.
- Fichier du simulateur créé vide sur GitHub : correction du chemin et du contenu.
