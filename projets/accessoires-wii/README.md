# Accessoires de la Wii

Utiliser les manettes de la Wii comme capteurs : Nunchuck (accéléromètre et
joystick), Wii Motion Plus (gyroscope) et caméra infrarouge de la Wiimote.

| Dossier | Contenu |
|---|---|
| `arduino/NunchuckPrint` | Lecture du Nunchuck et envoi des valeurs en série. |
| `arduino/WiiSansFil` | Nunchuck sans fil (initialisation non chiffrée, I2C à 400 kHz). |
| `arduino/WmpTest` | Lecture du Wii Motion Plus. |
| `arduino/ChuckServoTest` | Un bras et une pince commandés au Nunchuck. |
| `arduino/ChuckPID`, `ChuckWirelessTest` | Asservissement et version sans fil. |
| `processing/Nunchuck_USBI2C` | Lecture du Nunchuck depuis le PC via un adaptateur USB-I2C. |
| `processing/WiiCamera` | Affichage des points vus par la caméra IR. |
| `cao/` | Deux montages Sketchup de la caméra de Wiimote. |

**Réorganisation de 2026** : les sketches Arduino étaient rangés dans le
dossier Processing ; deux copies en double ont été retirées.

**Compiler** : tous les sketches Arduino compilent (Uno). SoftwareServo est
remplacée par Servo, `CPU_FREQ` par `F_CPU`.

**Dans le livre** : partie 4, « Nunchuck Wii », « Caméra infrarouge de la
Wiimote » ; partie 7, « Télécommande Nunchuck et XBee ».
