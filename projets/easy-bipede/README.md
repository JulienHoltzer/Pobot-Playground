# Easy Bipède

Robot bipède à quatre servomoteurs (deux par jambe) piloté par Arduino. Il
enchaîne seul une séquence de pas, ou suit les ordres envoyés depuis un PC.

| Dossier | Contenu |
|---|---|
| `arduino/EasyBipedeSequence` | Programme du robot : mode automatique après 5 s sans ordre, sinon mode commandé (trames de 4 octets). |
| `processing/EasyBipedeFirst`, `EasyBipedeSecond` | Premiers essais de commande des servos. |
| `processing/EasyBipedeControl` | Commande directe des quatre servos. |
| `processing/EasyBipedeControlSequence` | Éditeur de séquences de pas (`BipedeSequence.java`). |

**Compiler** : le sketch Arduino compile (Uno, bibliothèque Servo). Des
accents illisibles dans les commentaires ont été restaurés.

**Dans le livre** : partie 1, « Pobot fait le show ».
