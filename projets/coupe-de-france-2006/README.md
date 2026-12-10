# Coupe de France de robotique 2006

Carte de commande des moteurs du robot 2006 : un ATmega8 reçoit les consignes
de vitesse par I2C (esclave) et commande les deux moteurs.

| Fichier | Rôle |
|---|---|
| `CarteMoteurs/moteurs.c` | Programme de la carte (esclave I2C, commande des moteurs). |
| `CarteMoteurs/vitesses.h` | Table des vitesses. |
| `CarteMoteurs/*.pnproj` | Projet Programmer's Notepad (WinAVR). |

**Compiler** : `make AVRLIB=chemin/vers/avrlib` (voir le README racine).
Vérifié avec avr-gcc 14.

**Dans le livre** : partie 1, « Robot 2006 : conception » et « programmation ».
