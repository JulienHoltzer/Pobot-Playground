# Simulateurs Pobot

Stratégies de robot compilées en DLL Windows, chargées par le simulateur de
match du club. Le point d'entrée est `StartMatch()` (voir
`robot_controller.h`).

| Dossier | Contenu |
|---|---|
| `SimuFuzzy/` | Stratégie à base de logique floue (`Fuzzy.c`). `Copie de Fuzzy.c` est une variante à 2 entrées au lieu de 4, gardée pour comparaison. |
| `SimuTurnGo/` | Stratégie « tourne puis avance » (`move.c` est vide). `simuturngo.dll` est la DLL compilée. |

Les projets `.ide`/`.mbt` sont ceux de Borland C++. Le simulateur lui-même
n'est pas dans ce dépôt : où est-il ?

**Correction de 2026** : les tableaux déclarés dans `Fuzzy.h` sont maintenant
`extern` (définis une seule fois dans `Fuzzy.c`).

**Dans le livre** : partie 5, « Simuler un robot ».
