# Arduino + Raspberry Pi — Système Combiné (2024)

Architecture maître-esclave : RPi (maître) ↔ Arduino (esclave) via UART/I2C.

## Communication
- **UART** (Serial) : commandes texte et données capteurs
- **I2C** : protocole secondaire pour données structurées

## Fonctionnement
1. Arduino lit les capteurs (DHT22, ultrasons, photorésistance)
2. Arduino envoie les données via UART (JSON) au RPi
3. RPi analyse, stocke et affiche via interface web
4. RPi peut envoyer des commandes à l'Arduino (activer relais, etc.)
