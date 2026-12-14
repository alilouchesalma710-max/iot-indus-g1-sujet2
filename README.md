# iot-indus-g1-sujet2 — Suivi de production et TRS (OEE-lite) d'une machine

Projet IoT Indus — Mundiapolis, 2ACI Génie Industriel (module M31)
Groupe **G1** · Sujet **2** · Poste **machine**

## Membres et rôles

| Nom | Rôle |
|---|---|
| Salma | Supervision : flux Node-RED, règles d'alerte, calcul du TRS, dashboard, historisation CSV |
| Loubna | Nœud machine : simulateur Python et kit ESP32 (Wokwi), topics, trame JSON, état et commandes |
| Rihab | Documentation et livrables : rapport, vidéo de démonstration, cahier des charges, dépôt GitHub |

## Arbre des topics

Racine : `mundiapolis/2aci/indus/g1/machine/`

| Topic | Contenu |
|---|---|
| `.../cadence` | mesure JSON (pcs/min) |
| `.../rebut` | mesure JSON (%) |
| `.../marche` | mesure JSON (0/1) |
| `.../etat` | online / offline (message retenu + testament) |
| `.../cmd` | ON / OFF / RESET |
| `.../cmd/ack` | accusé de réception de la commande |
| `.../alerte/<grandeur>` | alerte publiée par Node-RED (ALERTE / RETOUR_NORMAL) |

Format des trames : `{"groupe","grandeur","valeur","unite","ts_ms","seq"}`

## Règles d'alerte

- `cadence` < 50 % de la cadence nominale (60 pcs/min → seuil 30)
- `rebut` > 5 % (moyenne sur 10 min)
- `marche` = 0 pendant plus de 2 min (arrêt non justifié)

Une alerte n'est publiée qu'au changement d'état.

## Installation et lancement

1. Installer Node.js LTS puis Node-RED : `npm install -g node-red`
2. Installer la palette dashboard : menu ≡ → Manage palette → `@flowfuse/node-red-dashboard`
3. Importer `nodered/flux_nodered_g1_machine_dashboard_trs.json` (menu ≡ → Import), puis Deploy
4. Lancer le simulateur : `pip install "paho-mqtt>=2,<3"` puis `python noeud/simulateur_sujet2.py`
   - `defaut` : la cadence chute, le rebut monte, la machine s'arrête
   - `ok` : retour à la normale · `q` : quitter proprement
5. Dashboard : http://127.0.0.1:1880/dashboard

## Dossiers

- `noeud/` : simulateur du poste
- `nodered/` : flux Node-RED exporté
- `docs/` : captures, historique CSV
