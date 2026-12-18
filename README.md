# LINO-CHEAT-CS2

Mini **simulateur de cheat FPS** en Python (console) — projet 100 % éducatif et local.
Aucun jeu réel n'est touché : tout est simulé (ennemis, positions, tir).

⚠️ Tricher en ligne est interdit et nuit aux autres joueurs. Ce projet sert
seulement à comprendre comment fonctionnent aimbot / ESP / triggerbot… pour mieux les détecter.

## Lancer

```bash
python main.py          # menu interactif
python main.py --demo   # démon automatique
```

## Fonctionnalités simulées

- **Aimbot** avec FOV, smooth (lissage) et choix de l'os visé (tête / poitrine)
- **Triggerbot** (tir auto si une cible est dans le réticule)
- **ESP / wallhack** texte : liste des ennemis + distance, angle, HP
- **Mini radar ASCII**
- **No-recoil** activable

## Structure

```
main.py                 # menu + démo
lino_cheat/
  entities.py           # Vec2, Player, Enemy
  cheats.py             # Config, aimbot_tick, triggerbot_tick…
  esp.py                # overlay ESP + radar
```
