"""
Simulateur maison - Sujet 2 : suivi de production (groupe G1 / poste machine)

Installation (une seule fois) :  pip install "paho-mqtt>=2,<3"
Lancer :                          python simulateur_sujet2.py

Pendant l'execution, tape dans le terminal puis Entree :
    defaut  -> la cadence chute, le rebut monte, la machine s'arrete
    ok      -> retour a la normale
    q       -> quitter proprement (publie "offline")
Ctrl+C -> arret brutal : le testament MQTT publie "offline" sur .../etat
"""
import json
import os
import random
import sys
import threading
import time

import paho.mqtt.client as mqtt

GROUPE = "g1"
POSTE = "machine"
BROKER, PORT = "broker.hivemq.com", 1883
PERIODE_S = 2
CADENCE_NOMINALE = 60.0  # pcs/min

RACINE = f"mundiapolis/2aci/indus/{GROUPE}/{POSTE}"
T0 = time.time()
verrou = threading.Lock()
connecte = threading.Event()
etat = {"mode": "normal", "off": False, "cadence": CADENCE_NOMINALE, "rebut": 2.0, "marche": 1}


def trame(grandeur, valeur, unite, seq):
    return {
        "groupe": GROUPE.upper(),
        "grandeur": grandeur,
        "valeur": valeur,
        "unite": unite,
        "ts_ms": int((time.time() - T0) * 1000),
        "seq": seq,
    }


def mise_a_jour():
    """Fait evoluer les 3 grandeurs et renvoie (cadence, rebut, marche)."""
    with verrou:
        if etat["off"]:
            etat["cadence"], etat["marche"] = 0.0, 0
            etat["rebut"] = max(0.0, etat["rebut"] - 0.5)
        elif etat["mode"] == "defaut":
            etat["cadence"] = max(0.0, etat["cadence"] - random.uniform(4, 8))
            etat["rebut"] = min(12.0, etat["rebut"] + random.uniform(0.5, 1.0))
            if etat["cadence"] < 8:
                etat["cadence"], etat["marche"] = 0.0, 0
            else:
                etat["marche"] = 1
        else:
            etat["cadence"] = CADENCE_NOMINALE + random.gauss(0, 1.5)
            etat["rebut"] = max(0.0, 2.0 + random.gauss(0, 0.4))
            etat["marche"] = 1
        return round(etat["cadence"], 1), round(etat["rebut"], 2), etat["marche"]


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"MQTT {BROKER}:{PORT} ... OK  (racine {RACINE})")
    client.subscribe(f"{RACINE}/cmd", qos=0)
    client.publish(f"{RACINE}/etat", "online", qos=1, retain=True)
    connecte.set()


def on_message(client, userdata, msg):
    cmd = msg.payload.decode(errors="ignore").strip().upper()
    print(f"<- {msg.topic} : {cmd}")
    with verrou:
        if cmd == "OFF":
            etat["off"] = True
        elif cmd in ("ON", "RESET"):
            etat["off"] = False
            etat["mode"] = "normal"
    # accuse de reception (utile pour l'option "commande confirmee")
    client.publish(f"{RACINE}/cmd/ack", cmd, qos=0)


def arret_propre(client):
    client.publish(f"{RACINE}/etat", "offline", qos=1, retain=True).wait_for_publish(2)
    client.disconnect()
    os._exit(0)


def clavier(client):
    for ligne in sys.stdin:
        c = ligne.strip().lower()
        if c == "defaut":
            with verrou:
                etat["mode"] = "defaut"
            print("** mode DEFAUT : cadence en chute, rebut en hausse, arret machine")
        elif c == "ok":
            with verrou:
                etat["mode"] = "normal"
                etat["off"] = False
            print("** retour a la normale")
        elif c == "q":
            arret_propre(client)


def main():
    client = mqtt.Client(
        mqtt.CallbackAPIVersion.VERSION2,
        client_id=f"sim-{GROUPE}-{POSTE}-{random.randint(0, 9999)}",
    )
    client.will_set(f"{RACINE}/etat", "offline", qos=1, retain=True)  # testament
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(BROKER, PORT, keepalive=10)
    client.loop_start()
    if not connecte.wait(10):
        print("Connexion impossible : verifie Internet / port 1883 (hotspot du telephone ?)")
        os._exit(1)

    threading.Thread(target=clavier, args=(client,), daemon=True).start()

    seq = 0
    try:
        while True:
            seq += 1
            cadence, rebut, marche = mise_a_jour()
            for grandeur, valeur, unite in (
                ("cadence", cadence, "pcs/min"),
                ("rebut", rebut, "%"),
                ("marche", marche, "0/1"),
            ):
                topic = f"{RACINE}/{grandeur}"
                payload = json.dumps(trame(grandeur, valeur, unite, seq))
                client.publish(topic, payload, qos=0)
                print(f"-> {topic} {payload}")
            time.sleep(PERIODE_S)
    except KeyboardInterrupt:
        print("Arret brutal (Ctrl+C) : le testament mettra .../etat a offline")
        os._exit(0)


if __name__ == "__main__":
    main()

