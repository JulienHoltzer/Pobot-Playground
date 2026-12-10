# Plateforme nautique et Soucoupe

Bateau autonome qui navigue en évitant les obstacles détectés par huit
capteurs infrarouges ; propulsion par relais, direction par gouvernail.
Le dossier `Soucoupe/` en est la version pour la Soucoupe.

| Dossier | Contenu |
|---|---|
| `PlateformeV1/plateforme.c` | Première version. |
| `Soucoupe/` | Version de la Soucoupe, avec Makefile (ATmega8, 3,6864 MHz). |

**Bugs corrigés en 2026** :
- `PORTB &= (0 << RUDDER)` met **tout** le port B à zéro (moteurs compris),
  pas seulement la broche du gouvernail : remplacé par
  `PORTB &= ~(1 << RUDDER)` ; même chose pour les relais du port C ;
- `(PINC & _BV(RELAY_1)) == 1` n'est vrai que si le relais est sur la broche
  0 : remplacé par un test non nul, sans quoi `Stop()` ne freinait jamais ;
- `_delay_ms(delay)` avec une variable ne compile plus : boucle de
  `_delay_ms(1)`.

Ces fonctions étaient marquées « faux » dans le code d'origine : les
corrections sont à valider sur le bateau.

**Dans le livre** : partie 1, « Soucoupe ».
