# Mario Chuck, la marionnette télécommandée

Une marionnette articulée par des servos, commandée en inclinant un Nunchuck
de Wii. Une version « maître/esclave » sépare la manette et la marionnette.

| Dossier | Contenu |
|---|---|
| `arduino/MarioChuckMaster` | Côté manette : lit le Nunchuck (I2C) et envoie roulis et tangage en série. |
| `arduino/MarioChuckSlave` | Côté marionnette : reçoit les angles et pilote quatre servos. |
| `arduino/MarioChuckDirect` | Tout sur une seule carte (classes `Marionnette`, `Articulation`, `WiiChuck`). |
| `arduino/UML/` | Modèle UML (JUDE). |
| `processing/MarioChuckDisplay` | Simulation 3D de la marionnette. |
| `processing/MarioChuckLibrary` | Classes partagées. |

**Compiler** : les trois sketches compilent (Uno). MegaServo, bibliothèque
d'avant Arduino 0017, est remplacée par Servo (même API).

**Dans le livre** : chronique 2009 ; partie 4, « Nunchuck Wii ».
