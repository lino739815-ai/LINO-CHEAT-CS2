#!/usr/bin/env python3
"""LINO-CHEAT — menu interactif (simulation éducative de cheat FPS).

Usage :
    python main.py            # lance le menu interactif
    python main.py --demo     # enchaîne quelques ticks automatiques

⚠️ Projet 100 % simulé, pour apprendre. Ne triche jamais en ligne.
"""

from __future__ import annotations

import sys

from lino_cheat.entities import Player, Vec2, spawn_random_enemies
from lino_cheat.cheats import Config, aimbot_tick, triggerbot_tick, recoil_pattern
from lino_cheat.esp import esp_overlay, mini_radar

WORLD_W, WORLD_H = 400, 400


def render(player: Player, enemies: list, cfg: Config) -> None:
    print(f"\n--- joueur: pos=({player.pos.x:.0f},{player.pos.y:.0f}) "
          f"regard={player.view_angle:.1f}° ---")
    if cfg.esp_enabled:
        print(esp_overlay(player, enemies, cfg))
        print(mini_radar(player, enemies))


def shoot(player: Player, enemies: list, cfg: Config) -> None:
    """Tire sur la cible verrouillée par l'aimbot."""
    info = aimbot_tick(player, enemies, cfg)
    if info is None:
        print(">> pas de cible dans le FOV")
        return
    target = next(e for e in enemies if e.name == info["target"])
    dmg = 0.0 if not cfg.aimbot_enabled else 27.0 - recoil_pattern(not cfg.no_recoil) * 3
    target.health = max(0.0, target.health - dmg)
    status = "ELIMINÉ" if not target.alive else f"{int(target.health)} HP restants"
    print(f">> tir sur {info['target']} (dist {info['distance']}) -> {status}")


def menu() -> None:
    cfg = Config()
    player = Player(pos=Vec2(WORLD_W / 2, WORLD_H / 2))
    enemies = spawn_random_enemies(6, WORLD_W, WORLD_H)

    print("=" * 52)
    print("   LINO-CHEAT v0.1 — simulateur éducatif (console)")
    print("   Aucun jeu réel n'est touché. 100% local.")
    print("=" * 52)

    while True:
        print("""
[1] tick aimbot      [2] tirer (fire!)
[3] triggerbot       [4] afficher ESP + radar
[5] régler FOV       [6] régler smooth
[7] os visé (head/chest)
[8] toggle no-recoil [9] toggle wallhack/ESP
[0] quitter""")
        choice = input("choix > ").strip()

        if choice == "1":
            info = aimbot_tick(player, enemies, cfg)
            print(f">> visée: {info}" if info else ">> aucune cible dans le FOV")
        elif choice == "2":
            shoot(player, enemies, cfg)
        elif choice == "3":
            msg = triggerbot_tick(player, enemies, cfg)
            print(f">> {msg}" if msg else ">> rien dans le réticule")
        elif choice == "4":
            render(player, enemies, cfg)
        elif choice == "5":
            try:
                cfg.fov = float(input("nouveau FOV (ex: 150) > ") or cfg.fov)
            except ValueError:
                print("valeur invalide")
        elif choice == "6":
            try:
                cfg.smooth = float(input("nouveau smooth (ex: 3) > ") or cfg.smooth)
            except ValueError:
                print("valeur invalide")
        elif choice == "7":
            bone = input("os visé [head/chest] > ").strip().lower()
            if bone in ("head", "chest"):
                cfg.target_bone = bone
        elif choice == "8":
            cfg.no_recoil = not cfg.no_recoil
            print(f">> no-recoil: {'ON' if cfg.no_recoil else 'OFF'}")
        elif choice == "9":
            cfg.esp_enabled = not cfg.esp_enabled
            print(f">> ESP/wallhack: {'ON' if cfg.esp_enabled else 'OFF'}")
        elif choice == "0":
            print("bye ! (et joue fair-play 😉)")
            break


def demo() -> None:
    cfg = Config()
    cfg.triggerbot_enabled = True
    player = Player(pos=Vec2(WORLD_W / 2, WORLD_H / 2))
    enemies = spawn_random_enemies(6, WORLD_W, WORLD_H)
    render(player, enemies, cfg)
    for _ in range(12):
        aimbot_tick(player, enemies, cfg)
        shoot(player, enemies, cfg)
        if all(not e.alive for e in enemies):
            break
    render(player, enemies, cfg)
    print("\nrestants en vie :", sum(e.alive for e in enemies))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo()
    else:
        menu()
