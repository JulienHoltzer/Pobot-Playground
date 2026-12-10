# Pobot Playground

Les codes sources ouverts de l'association **Pobot**, club de robotique de
Sophia Antipolis (<http://www.pobot.org>), écrits entre 2005 et 2011 :
robots de la Coupe de France, robots pédagogiques, démonstrateurs pour la
Fête de la Science, tests de capteurs et d'actionneurs, outils de
visualisation.

Ce dépôt est un fork de [pobot/Pobot-Playground](https://github.com/pobot/Pobot-Playground).
À l'origine, ces fichiers circulaient entre les membres sur une clé USB, la
« PobotKey », d'où l'ancien dossier `PobotKey/Projects`.

> **Réorganisation de décembre 2026.** L'arborescence a été refaite pour être
> lisible sur GitHub. Le code d'origine est intact dans l'historique git (le
> dernier état avant réorganisation est le commit `3d09b4d`). Voir
> [Historique des choix](#historique-des-choix) pour les raisons et les
> alternatives écartées.

## Arborescence

| Dossier | Contenu |
|---|---|
| [`projets/`](projets/) | Une réalisation par dossier, avec tout son code quel que soit l'outil (Arduino, AVR, Processing, PureData, CAO). C'est le point d'entrée pour un robot ou une démo. |
| [`plateformes/`](plateformes/) | Tests, outils et petites démos, rangés par plateforme : Arduino, AVR, Processing, Lego NXT, caméra Pob-Eye… |
| [`cao/`](cao/) | Modèles 3D Sketchup, schémas Fritzing, fichiers CNC Galaad qui ne dépendent d'aucun projet. |
| [`bibliotheques-tierces/`](bibliotheques-tierces/) | Bibliothèques écrites par d'autres que nous et copiées ici pour que les projets compilent. |
| [`outils/`](outils/) | Script de vérification de la compilation AVR. |

## Les projets

| Projet | Années | Matériel | Plateformes | Dans le livre Pobot |
|---|---|---|---|---|
| [Coupe de France 2005](projets/coupe-de-france-2005/) | 2005 | PC embarqué Linux, webcam | C, RTLinux, Video4Linux | Robot 2005 « Snipper » |
| [Coupe de France 2006](projets/coupe-de-france-2006/) | 2006 | ATmega8 | AVR + AVRlib | Robot 2006 : conception, programmation |
| [Coupe de France 2008](projets/coupe-de-france-2008/) | 2008 | ATmega32 + 3 × ATmega8, bus I2C | AVR + AVRlib | Robot 2008 : conception, programmation |
| [Yeux à LED](projets/yeux-leds/) | 2008 | ATmega8 + ATtiny2313, matrices 8×8 | AVR + AVRlib | Robot 2008 (expression du robot) |
| [Simulateurs Pobot](projets/simu-pobot/) | ~2008 | PC (DLL Windows) | C, Borland | Simuler un robot |
| [Pobot Easy](projets/pobot-easy/) | 2009-2010 | Arduino, servos à rotation continue, XBee | Arduino, Processing, PureData | Pobot Easy, odométrie, Coupe méditerranéenne |
| [Easy Bipède](projets/easy-bipede/) | 2009-2010 | Arduino, 4 servos | Arduino, Processing | Pobot fait le show |
| [Mario Chuck](projets/mario-chuck/) | 2009 | Arduino, Nunchuck, servos | Arduino, Processing | Chronique 2009 (marionnette) |
| [Accessoires Wii](projets/accessoires-wii/) | 2009-2011 | Nunchuck, Wii Motion Plus, caméra IR de la Wiimote | Arduino, Processing | Nunchuck Wii, caméra infrarouge de la Wiimote |
| [Cube capacitif 3D](projets/cube-capacitif-3d/) | 2010 | Arduino, plaques capacitives | Arduino, Processing | Contrôleur 3D sans contact |
| [Tourelle servo](projets/tourelle-servo/) | 2010 | Arduino, servo, capteur US ou IR | Arduino (+ radar Processing) | Un radar avec Processing |
| [MA-VIN](projets/ma-vin/) | 2008-2010 | Robot MA-VIN (ATmega64) | AVR | MA-VIN, courses MA-VIN |
| [Medusa (radeau PSMed)](projets/medusa-radeau-psmed/) | 2009-2010 | ATmega128, GPS, sondes 1-Wire | AVR, Delphi | Chronique 2009, Trophées robotiques |
| [Plateforme nautique / Soucoupe](projets/plateforme-nautique/) | 2011 | ATmega8, relais, capteurs IR | AVR | Soucoupe |
| [Démo bras MATLOG](projets/demo-bras-matlog/) | 2011 | Arduino, servos | Arduino, Sketchup | Banc de simulation dynamique |
| [Lampadaire XBee](projets/lampadaire-xbee/) | 2011 | XBee ZB programmable (Freescale HCS08) | CodeWarrior | XBee séries 2 (ZigBee) |
| [ZAR RP5](projets/zar-rp5/) | 2011 | Châssis à chenilles RP5, carte Roméo | Arduino | — |
| [Circuits Robot Race](projets/tiles-race-circuit/) | 2010 | PC | Processing | Championnat Robot Race |

Le livre Pobot (reprise des articles de pobot.org) est en cours de rédaction
dans le dépôt LeCubeMedia, dossier `livre-pobot/`.

**Dépôts liés** : [NichoirConnecte](https://github.com/JulienHoltzer/NichoirConnecte)
(nichoir à mésanges instrumenté, 2014-2015) et
[PyLeapDelta](https://github.com/JulienHoltzer/PyLeapDelta) (robot delta piloté
par un Leap Motion, 2013).

## Compiler aujourd'hui

### Sketches Arduino

Les 90 sketches Arduino ont été portés vers l'API actuelle (fichiers `.ino`,
`Wire.write/read`, `Serial.write`, `Arduino.h`). Ils s'ouvrent dans l'IDE
Arduino 2.x ou se compilent avec `arduino-cli` :

```sh
arduino-cli core install arduino:avr
arduino-cli lib install Servo MsTimer2 LiquidCrystal "LiquidCrystal I2C" Stepper
arduino-cli compile -b arduino:avr:uno projets/pobot-easy/arduino/TelecommandePobotEasy
```

Les fichiers `.pde` restants sont des sketches **Processing** (ouvrir avec
Processing 4 ; certains utilisent des bibliothèques de l'époque, voir les
README de chaque dossier).

### Projets AVR (avr-gcc)

La plupart des projets AVR utilisent la **Procyon AVRlib** de Pascal Stang.
Elle n'est pas copiée ici ; la version maintenue
[kcozens/avrlib-2014](https://github.com/kcozens/avrlib-2014) compile avec
les avr-gcc récents :

```sh
sudo apt install gcc-avr avr-libc binutils-avr
git clone https://github.com/kcozens/avrlib-2014 ~/avrlib
cd projets/coupe-de-france-2008/CarteOdo
make AVRLIB=~/avrlib          # Makefile d'origine (WinAVR)
# ou, pour seulement vérifier que ça compile :
python3 ../../../outils/verifier-avr.py ~/avrlib .
```

Les anciens Makefile WinAVR ciblent parfois des outils Windows (programmateur
sur `COM9`, `avrdude` avec un programmateur précis) : adaptez
`AVRDUDE_PORT` et `AVRDUDE_PROGRAMMER` à votre matériel.

### État de la compilation

La CI GitHub (`.github/workflows/compilation.yml`) recompile tout à chaque
push.

| Ensemble | Compile | Ne compile pas (et pourquoi) |
|---|---|---|
| Sketches Arduino | 85 sur 90 | `duinos/*` (nécessitent le cœur DuinOS, abandonné), `PIDSample` (bibliothèque PID_Beta6, remplacée par PID v1 avec une autre API), `reseau/PachubeClient` (service Pachube fermé, bibliothèque etherShield d'avant Arduino 1.0), `outils/FirmataInterrupt` (StandardFirmata 2.1 modifié, à reporter sur Firmata 2.5). |
| Projets AVR | 28 sur 32 | `AvrX_LCD` et `TestMyAVR` (le Makefile vise un ATmega8 mais le code utilise le port A : quel microcontrôleur ?), `Ethernet/PachubeEthernet` (portage inachevé d'un sketch Arduino, `timerx8.c` vide), `TextMaximus` (extrait de code sans `main`, recopié d'un tutoriel). |
| Non vérifiés | — | Code Linux 2005 (RTLinux, Video4Linux 1), Delphi (Medusa), Lego NXT-G/NXC/RobotC, Pob-Eye, Rabbit, CodeWarrior (XBee), Cinder, OpenCV 1.x, Robocode, PureData : outils propriétaires ou disparus. |

## Ce qui a été corrigé

Les corrections sont détaillées dans les messages de commit. En résumé :

- **Nettoyage** : dossiers `applet/` et `application.*` générés par les
  anciens IDE, `Thumbs.db`, sauvegardes `.bak`, fichiers objets ; ajout d'un
  `.gitignore`.
- **Encodage** : les sources étaient en Windows-1252 et s'affichaient mal sur
  GitHub ; elles sont en UTF-8 (sauf les `.pas` Delphi). Les commentaires
  coréens du MA-VIN (EUC-KR) sont lisibles.
- **Portage Arduino 1.x/2.x** et remplacement de MegaServo/SoftwareServo par
  la bibliothèque Servo standard.
- **Portage avr-libc 2.x / avr-gcc 14** : `ISR(xxx_vect)`, `PROGMEM`,
  `static inline`, déclarations manquantes.
- **Bugs** :
  - plateforme nautique : `PORTB &= (0 << RUDDER)` éteignait tout le port
    (moteurs compris) au lieu d'un seul bit, et un test `== 1` sur un bit
    masqué était toujours faux ;
  - Pobot Easy : `EasyRobot.cpp` avait été écrasé par des espaces en avril
    2010, il est restauré depuis l'historique ;
  - carte odométrie de test : variable globale définie deux fois ;
  - yeux à LED : appel d'une fonction AVRlib qui n'existe pas ;
  - carte principale 2008 : un module de logique floue inutilisé faisait
    déborder la RAM de l'ATmega32 ;
  - Makefiles : mauvaise casse d'un nom de fichier, dossier `build/` jamais
    créé.

## Questions ouvertes

1. `plateformes/avr/TestMyAVR` et `plateformes/avr/AvrX_LCD` : quel
   microcontrôleur visaient-ils (le Makefile dit ATmega8, le code utilise le
   port A d'un ATmega16/32) ?
2. Faut-il proposer ces changements au dépôt de l'association
   (pobot/Pobot-Playground) ? Ce dépôt n'a plus bougé depuis novembre 2011 ;
   l'organisation GitHub `pobot` a eu une dernière activité en novembre 2022
   (`nono_2022`). À voir avec l'association, joignable par le formulaire de
   contact de <https://www.pobot.org>.

## Licence

Le code écrit par Pobot est publié sous licence MIT (voir [LICENSE](LICENSE)),
décision de Julien Holtzer, président de l'association à l'époque et auteur
de la plupart des programmes. Les bibliothèques tierces et les fichiers
recopiés d'autres auteurs gardent leur propre licence (liste dans `LICENSE`).

## Historique des choix

Réorganisation demandée par Julien Holtzer en décembre 2026 pour accompagner
le livre Pobot.

**Où réorganiser.** Trois options ont été proposées :

- *retenue* : réorganiser ce fork de Pobot-Playground, qui contient l'essentiel
  du code, en gardant l'historique et le lien avec le dépôt de l'association ;
- *écartée* : créer un nouveau dépôt unique fusionnant Pobot-Playground,
  NichoirConnecte et PyLeapDelta. Plus complet, mais coupe le lien avec le
  dépôt de l'association et duplique deux dépôts déjà propres ;
- *écartée* : ranger le code dans LeCubeMedia à côté du livre, par chapitre.
  Pratique pour le livre, mais mélange un dépôt de produit et des archives.

**Comment classer.** Trois classements ont été envisagés :

- *écarté* : par outil seulement (l'organisation d'origine). Un robot comme
  Pobot Easy était éclaté entre `Arduino/`, `Processing/` et `PureData/`, et
  les sketches Arduino des accessoires Wii étaient rangés dans `Processing/` ;
- *écarté* : par chapitre du livre. Un même projet touche plusieurs chapitres
  (capteurs, moteurs, programmation), et le livre n'est pas figé ;
- *retenu* : un mélange. Les réalisations complètes dans `projets/`, les
  essais isolés dans `plateformes/<outil>/`, avec le lien vers les chapitres
  du livre dans le tableau ci-dessus.

**Noms de dossiers.** Les espaces et accents ont été retirés des dossiers
conteneurs, mais pas des dossiers de sketch : l'IDE Arduino et Processing
exigent que le dossier porte le nom du fichier principal.

**Bibliothèques tierces.** Les supprimer au profit de liens aurait allégé le
dépôt, mais plusieurs ont disparu du web ; elles restent, isolées dans
`bibliotheques-tierces/`. AVRlib, elle, n'est pas copiée car une version
maintenue existe.

**Vérification Arduino.** Compiler localement n'a pas été possible dans
l'environnement de travail ; la vérification passe par la CI GitHub
(`arduino/compile-sketches`), qui fait aussi foi pour les contributeurs.
