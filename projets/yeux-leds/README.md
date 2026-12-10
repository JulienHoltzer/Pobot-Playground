# Yeux à LED du robot 2008

Deux matrices de LED 8×8 donnaient une expression au robot 2008 (content,
mécontent, concentré…). Deux microcontrôleurs se partagent le travail :

| Dossier | Microcontrôleur | Rôle |
|---|---|---|
| `emotion_engine/` | ATmega8 | Devait recevoir les ordres de la carte principale en I2C (pas encore implémenté d'après le `README`), choisit l'image dans `dbimage.h` et l'envoie en série aux écrans, avec un CRC. Le `README` décrit la trame. |
| `graphics_synthesizer/` | ATtiny2313 | Pilote une matrice : reçoit la trame série et rafraîchit les LED. |
| `common.h` | — | Définitions partagées (format de trame). |

**Compiler** : `make AVRLIB=…` dans chaque dossier ; les deux compilent.

**Correction de 2026** : `emotion_engine` appelait `uartSendBuffer()`, qui est
commentée dans AVRlib ; la trame est maintenant envoyée octet par octet avec
`uartSendByte()`.

**Dans le livre** : partie 1, « Robot 2008 : conception » (l'expression du
robot) et chronique 2008.
