# Lampadaire XBee

Firmware pour module XBee ZB programmable (microcontrôleur Freescale HCS08
intégré au module) : commande d'un relais à distance, pour le lampadaire de
Quentin. Le code part des exemples de Digi.

| Dossier | Contenu |
|---|---|
| `firmware-xbee/AppTransparent/` | Application (mode transparent + commande du relais). |
| `firmware-xbee/Bootloader/` | Bootloader Digi. |
| `firmware-xbee/Shared/` | Fichiers communs. |
| `cao/` | Schémas Fritzing du relais et du montage avec Arduino. |

**Compiler** : avec CodeWarrior pour HCS08 (projets `.mcp`), non vérifié. Les
fichiers `.s19` dans `bin/` sont les firmwares compilés.

**Dans le livre** : partie 7, « XBee séries 2 (ZigBee) ».
