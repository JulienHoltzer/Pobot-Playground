# Coupe de France de robotique 2008

Le robot 2008 était découpé en cartes reliées par un bus I2C, chacune avec son
microcontrôleur AVR. `Robot2008.ppg` ouvre les quatre projets dans
Programmer's Notepad.

| Dossier | Microcontrôleur | Rôle |
|---|---|---|
| `CartePrincipale/` | ATmega32 | Cerveau : boucle de 50 ms, lecture des odomètres, consignes de vitesse, servos, ligne de commande série (`servo`, `moteurs`, `odo`), afficheur LCD03. |
| `CarteMoteurs/` | ATmega8 | Commande des deux moteurs (esclave I2C). |
| `CarteOdo/` | ATmega8 | Comptage des codeurs incrémentaux et calcul d'odométrie. |
| `CarteTelecommande/` | ATmega32 | Banc de test : ligne de commande série (`setVitesse`, `getVitesse`, `envoi`) qui envoie des consignes en I2C, pour essayer la carte moteurs seule. |

**Compiler** : `make AVRLIB=chemin/vers/avrlib` dans chaque dossier. Les
quatre cartes compilent avec avr-gcc 14.

**Corrections de 2026** :
- `CarteOdo` : noms de vecteurs d'interruption `SIG_INTERRUPTx` remplacés par
  `INTx_vect` ;
- `CartePrincipale` : `Fuzzy.c` (logique floue, testée à part dans
  `testfuzzy.c`) n'était pas utilisé mais ses tableaux faisaient déborder les
  2 Ko de RAM ; il est retiré du Makefile. Fonctions `inline` rendues
  `static inline`.

**Dans le livre** : partie 1, « Robot 2008 : conception » et « programmation » ;
partie 8, odométrie.
