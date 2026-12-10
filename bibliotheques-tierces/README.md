# Bibliothèques tierces

Code écrit par d'autres que Pobot, copié ici à l'époque pour que nos projets
compilent sans connexion. Chacun garde la licence de son auteur (voir l'en-tête
des fichiers). Elles sont isolées pour ne pas être confondues avec notre code.

| Dossier | Auteur / origine | Utilisé par | Remplaçant actuel |
|---|---|---|---|
| `arduino/LCD4884` | DFRobot | `plateformes/arduino/tests-simples/TestLCD4884` | Toujours utilisable (portée vers Arduino 1.x en 2026 : `Arduino.h`, polices `const`). |
| `arduino/MsTimer2` | Javier Valencia | Pobot Easy, tourelle | `MsTimer2` du gestionnaire de bibliothèques. |
| `arduino/WiiChuck` | Flamingo EDA | Accessoires Wii (copie locale dans chaque sketch) | Code local des sketches. |
| `arduino/etherShield` | Xing Yu (Nuelectronics) | `reseau/PachubeClient` | Bibliothèques `EtherCard` ou `UIPEthernet`. |
| `arduino/BlinkMTester` | ThingM | Essais BlinkM | Exemples de la bibliothèque `BlinkM`. |
| `arduino/Rainbowduino` | Seeed Studio | Matrice de LED Rainbowduino | Firmware Seeed actuel. |
| `arduino/PPMMixerV6` | Francesco Ferrara | Mixage de signaux de radiocommande (PPM) | — |
| `processing/mtXcontrol` | Tobias Bielohlawek | Éditeur d'images pour matrice de LED | Projet `mtXcontrol` sur GitHub. |
| `processing/rainbowduino` | — | Pilotage du Rainbowduino depuis Processing | — |
| `processing/proxml` | Christian Riekoff | Lecture XML dans Processing 1.x | Classe `XML` intégrée à Processing 2+. |

Seule LCD4884 a été modifiée en 2026 ; les autres sont dans leur état
d'origine.

La Procyon AVRlib de Pascal Stang, utilisée par les projets AVR, n'est pas
copiée ici : une version maintenue existe
([kcozens/avrlib-2014](https://github.com/kcozens/avrlib-2014)).
