# Coupe de France de robotique 2005

Le code du robot de la Coupe de France 2005 (thème : renverser des quilles et
franchir des ponts). Le robot embarquait un PC sous Linux avec une webcam et
une souris optique pour l'odométrie ; la vitesse des moteurs était régulée par
un module temps réel RTLinux.

| Dossier | Contenu |
|---|---|
| `robot-control/robot/` | Programme principal (`robot.c`), navigation par logique floue (`fuzzy*.c`, `mbrship.c`), traitement d'image (`image_processing.c`, `detection_quilles.c`), tests. |
| `robot-control/robot/thomas/`, `thomas2/` | Capture vidéo Video4Linux et détection des quilles, des ponts et des distances, versions successives. |
| `rtlinux-module/` | Module noyau RTLinux d'asservissement de vitesse (`speed_ctrl.c`) et commande en espace utilisateur (`set_speed.c`). |

**Compiler aujourd'hui** : non. RTLinux et Video4Linux 1 n'existent plus dans
les noyaux actuels. Le code reste lisible pour comprendre les algorithmes
(logique floue, détection de quilles par couleur). Les exécutables compilés à
l'époque ont été retirés du dépôt (ils sont dans l'historique git).

**Dans le livre** : partie 1, « Robot 2005 : Snipper » ; partie 4, vision.
