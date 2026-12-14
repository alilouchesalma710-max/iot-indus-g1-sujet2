# Journal de contribution : Rihab (G1 / sujet 2)

Projet IoT Indus, module M31, Mundiapolis. Groupe G1 : Salma, Loubna, Rihab.

| Date | Membre | Tâche réalisée | Durée | Preuve |
|---|---|---|---|---|
| 12/12 | Rihab | Mise en place du kit (nœud machine) et envoi des mesures MQTT | 3 h | dossier `noeud/`, simulation du kit |
| 13/12 | Rihab | Test du kit : topics, trame JSON, état online / offline, commandes ON / OFF / RESET | 1,5 h | captures `docs/` |
| 13/12 | Rihab | Tests de bout en bout avec le dashboard : alerte après défaut, retour à la normale, état offline | 1 h | `capture_alerte_defaut.jpg`, `capture_offline.jpg` |
| 14/12 | Rihab | Jumeau numérique : vérification des règles d'alerte et de la logique du TRS | 1 h | jumeau numérique |
| 14/12 | Rihab | Rapport : partie technique (nœud machine, topics, trame JSON) | 1 h | rapport |

Total estimé : 7,5 h.

## Difficultés rencontrées

- Connexion du kit au WiFi et au broker MQTT : vérification de l'adresse du broker et des topics.
- Respect du format de la trame JSON (champs et unités) pour que Node-RED la lise correctement.
