# Medusa, le radeau instrumenté PSMed

Radeau autonome de mesure (température de l'eau, position GPS) conçu par
Eric Pascual pour Pobot. Une carte ATmega128 pilote moteurs, treuil et
relais, lit les sondes 1-Wire et le GPS, et dialogue par radio avec un PC.

| Dossier | Contenu |
|---|---|
| `avr/src/medusa.c` | Programme principal de la carte (ATmega128, 16 MHz). |
| `avr/src/servo_ctl.c`, `gps_simple.c`, `onewire.c`, `ds18x20.c` | Servos, GPS NMEA, sondes de température DS18x20. |
| `delphi/Medusa1.dpr` | Poste de pilotage Windows (Delphi) : carte, joystick, capteurs. |
| `delphi/MedusaMissionEditor.dpr` | Éditeur de missions (suite de points GPS). |

**Compiler** : la partie AVR compile (`make AVRLIB=…`). La partie Delphi
demande Delphi 7 ou équivalent ; ses sources restent en Windows-1252.

**Dans le livre** : chronique 2009 ; partie 1, « Trophées robotiques PACA ».
