# MA-VIN

Programmes pour le robot éducatif coréen MA-VIN (ATmega64), utilisé pour la
Fête de la Science 2008 et les courses MA-VIN.

| Dossier | Contenu |
|---|---|
| `Mavin_TestSimple/` | Premier test : moteurs et capteurs de ligne. |
| `Mavin_FdS2008/` | Programme de démonstration de la Fête de la Science 2008 (suivi de ligne, mélodies). |
| `UserCode/` | Modèle de projet fourni par le constructeur. |
| `*/mavin.h` | Bibliothèque du constructeur (commentaires en coréen). |

Les `.hex` sont conservés pour flasher sans recompiler.

**Compiler** : `make` dans `Mavin_TestSimple` ou `Mavin_FdS2008` ; les deux
compilent avec avr-gcc 14 depuis 2026 (`prog_char` → `PROGMEM`,
`SIGNAL(SIG_…)` → `ISR(…_vect)`, includes manquants). Les commentaires
coréens, encodés en EUC-KR, sont maintenant lisibles en UTF-8.

**Dans le livre** : partie 1, « MA-VIN », « MA-VIN : programmer »,
« Courses MA-VIN ».
