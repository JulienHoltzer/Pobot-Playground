# Outils

| Fichier | Rôle |
|---|---|
| `verifier-avr.py` | Compile chaque projet AVR avec avr-gcc à partir des variables de son Makefile (sans l'exécuter) et signale les erreurs. Les avertissements devenus fatals dans GCC 14 sont traités comme des erreurs quel que soit le compilateur. |
| `projets-avr.txt` | Liste des projets AVR vérifiés par la CI. Ajouter un dossier ici quand un projet est réparé. |

Exemple :

```sh
git clone --depth 1 https://github.com/kcozens/avrlib-2014 /tmp/avrlib
python3 outils/verifier-avr.py /tmp/avrlib $(cat outils/projets-avr.txt)
```
