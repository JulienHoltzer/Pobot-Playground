# Pobot Easy

Petit robot pédagogique à deux servomoteurs à rotation continue, odomètres
optiques et capteur Sharp, piloté par Arduino et souvent commandé depuis un PC
(Processing, PureData) par liaison série ou XBee.

| Dossier | Contenu |
|---|---|
| `arduino/FirstDrivePobotEasy`, `CalibreServo*`, `VitesseServo*`, `RegulariteServo` | Prise en main et calibrage des servos. |
| `arduino/FirstTestOdoEasy`, `SecondTestOdoEasy`, `TroisiemeTestOdoEasy`, `CalibreOdo`, `AsservissementOdo` | Odométrie puis asservissement. |
| `arduino/TelecommandePobotEasy` | Commande par trames série (0xFF, vitesse gauche, vitesse droite), renvoie l'odométrie. |
| `arduino/CoupeMed2009` | Programme de la Coupe méditerranéenne 2009 (pince à deux servos). |
| `arduino/EasyLibraryDevelopment` | Ébauche de bibliothèque : `EasyRobot`, `EasyOdo`, `EasyTurnGo`, `EasyPince`. |
| `arduino/SharpUsage` | Lecture du capteur de distance Sharp. |
| `processing/EasyControl*`, `EasyRobot` | Télécommande au clavier ou à la souris. |
| `processing/EasyVisualisation*` | Tracé des consignes, de l'odométrie et de la carte parcourue. |
| `processing/EasyXbee*` | Mesure de la qualité du lien XBee (RSSI). |
| `puredata/` | Patchs PureData (Firmata) : démo d'odométrie, test du bipède. |

**Compiler** : tous les sketches Arduino compilent pour Arduino Uno (IDE 2.x),
avec les bibliothèques Servo et MsTimer2.

**Corrections de 2026** :
- `EasyRobot.cpp` avait été écrasé par des espaces lors d'une synchronisation
  d'avril 2010 ; il est restauré depuis l'historique git ;
- `CoupeMed2009` : SoftwareServo remplacé par Servo.

**Dans le livre** : partie 1, « Pobot Easy », « Pobot Easy : odométrie »,
« Coupe méditerranéenne » ; partie 8, odométrie.
