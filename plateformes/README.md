# Plateformes : essais, outils et petites démos

Ce qui n'appartient pas à un projet complet (voir `../projets/`) est rangé par
plateforme. La plupart des dossiers sont des essais d'atelier : un capteur, un
actionneur, une bibliothèque. Les noms se terminant par `_JHR` sont ceux de
Julien Holtzer.

## Arduino (`arduino/`)

Tous les sketches sont au format `.ino` et compilent pour Arduino Uno avec
l'IDE 2.x, sauf mention contraire.

| Dossier | Contenu |
|---|---|
| `tests-simples/` | Un composant par sketch : LED RGB (`LedsRGB*`, `FonduEnchaineRGB`, `BlinkRGBPWM`), servos (`ServoSimple`, `ServoPosition`, `TestServo`), moteurs (`TestMoteurCC`, `TestL298`, `TestMotorKnob` pas à pas, `MotorPotar_*` potentiomètre motorisé), capteurs Sharp (`Sharp_*`, `proxir_01`), accéléromètres (`TestMMA7260Q`, `AcceleroDump`), capteur de flexion (`Flexible`), interrupteur à lame souple (`ReedSwitch`), afficheurs LCD (`TestLCD*`), interruptions et timers (`InterruptExternes`, `Modif_Timer`), optimisation (`OptimizationCode`, `MacroTest`). |
| `tests-simples/Maximus` | Tests pour Arduino **Mega** (registres PINE, PINK). |
| `tests-simples/PIDSample` | Utilise PID_Beta6, ancêtre de la bibliothèque PID actuelle : à porter. |
| `ateliers/` | Sketches présentés en réunion : servo commandé en série, BlinkM (LED I2C), télémètre à ultrasons I2C, XBee, visualisation d'une centrale inertielle. |
| `demos/` | `BlinkWineDemo` (BlinkM), `IHM2_0` (interface à servo). |
| `outils/` | Oscilloscopes : l'Arduino envoie les mesures analogiques, Processing les trace (`plateformes/processing/outils`). `FirmataInterrupt` est un StandardFirmata 2.1 avec lecture de codeurs, à reporter sur Firmata 2.5. |
| `reseau/PachubeClient` | Envoi de mesures au service Pachube (fermé depuis) via un shield ENC28J60. Garde pour mémoire. |
| `duinos/` | Essais de DuinOS (FreeRTOS pour Arduino), projet abandonné : ne compile plus. |

## AVR (`avr/`)

Projets en C pour avr-gcc (WinAVR à l'époque), la plupart avec la Procyon
AVRlib. `DiversPobot.ppg` les ouvre dans Programmer's Notepad. Voir le README
racine pour compiler.

| Dossier | Microcontrôleur | Contenu |
|---|---|---|
| `TestHardware/` | ATmega8/32/168, ATtiny2313 | Tests des cartes du club : maître et esclave I2C, servo, carte odométrie, logique floue, carte myAVR. |
| `OpticalMouse/` | ATmega8515 | Lecture d'un capteur de souris optique pour l'odométrie ; images de capteur dans le zip. |
| `ServoHorloge/`, `ServoReveil/` | ATtiny2313, ATtiny13 | Servomoteur piloté par un petit AVR. |
| `TestISR/`, `TestOptimization/` | ATtiny13, ATmega8 | Interruptions, optimisation du code. |
| `TestBlinkM/`, `SD3225/`, `PolybotTest/` | ATmega8/32 | BlinkM, horloge temps réel SD3225, carte Polybot. |
| `EasyAVR4/` | ATmega16 | Démo LCD sur la carte de développement EasyAVR4. |
| `capteurs/` | — | Projet ICCAVR (autre compilateur), avec son `.hex`. |
| `AvrX_LCD/` | ? | Noyau temps réel AvrX + LCD. Ne compile pas : le Makefile vise un ATmega8, le code utilise le port A. |
| `TestMyAVR/` | ? | Même problème de port A. |
| `Ethernet/PachubeEthernet/` | ATmega644 | Portage inachevé d'un sketch Arduino Pachube ; ne compile pas. |
| `TextMaximus/` | — | Extrait de code d'odométrie recopié d'un tutoriel Instructables, sans `main`. |

## Processing (`processing/`)

Sketches `.pde` pour Processing (écrits pour Processing 1.x ; la plupart
s'ouvrent dans Processing 4, les bibliothèques de l'époque peuvent manquer).

| Dossier | Contenu |
|---|---|
| `outils/` | Oscilloscopes série (1 voie, 3D, Nunchuck), lecture analogique via adaptateur USB-I2C. |
| `capteurs/` | Visualisation d'accéléromètre ADXL311, suivi de luminosité à la webcam, souris optique, radar (`Radar_JHR`), piano au capteur Sharp, capture d'image Pob-Eye 2. |
| `environnement/` | Courbe de température, envoi vers Pachube/EEML (services fermés). |
| `xbee/` | Bibliothèque XBee en mode API : tests, télémètre, LED. |
| `divers/` | Clavier de commande, simulateur de PID, carte Velleman K8055, visualisation de profondeur 3D. |

## Autres plateformes

| Dossier | Plateforme | Contenu |
|---|---|---|
| `lego-nxt/NXT-G/` | Lego Mindstorms NXT-G | Suiveur de ligne, sumo, mesure d'angle, capteur couleur, blocs personnalisés (`Mes blocs`). |
| `lego-nxt/NXC/` | NXC / NBC | RFID, capteur de distance DIST-Nx, robot NXTway qui tient en équilibre et suit une ligne avec deux capteurs de lumière (`Brech2LSwayV3.nbc`). |
| `lego-nxt/DROD_Nx/` | NXT-G | Premier test (`DROD_Nx`). |
| `lego-robotc/` | RobotC | Legway (robot pendule). |
| `pob-eye/` | Caméra Pob-Eye (POB-Tools) | Premiers tests, reconnaissance de formes, I2C. Les `.hex` permettent de flasher sans la chaîne d'origine. |
| `puredata/` | PureData + Firmata | Découverte : servo, codeur, capteur Sharp, bras. |
| `rabbit/` | Rabbit RCM5700 (Dynamic C) | LED, BlinkM en I2C (`simple-led/simple_led.c` est vide). |
| `cinder/` | Cinder (C++) | Premier projet, profondeur 3D. |
| `opencv/` | OpenCV 1.x | Premier test. |
| `robocode/` | Robocode (Java) | Robots de combat virtuels, 2010. |
| `mobile-processing/` | Mobile Processing | Clignotement de couleurs sur téléphone. |
| `yenka/` | Yenka | Simulation d'un servo commandé par un NE555. |

Plusieurs de ces outils ont disparu (Mobile Processing, Dynamic C 2011,
OpenCV 1, NXT-G 2.0). Le code est gardé pour l'histoire du club.

Dans le livre Pobot, la partie 6 (« Le cerveau du robot ») et la partie 8
(« Programmer ») reprennent la plupart de ces essais.
