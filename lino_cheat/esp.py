"""ESP (Extra Sensory Perception) : rendu console type 'wallhack' + mini radar."""

from __future__ import annotations

import math

from .entities import Enemy, Player
from .cheats import Config, get_visible_enemies


def esp_overlay(player: Player, enemies: list[Enemy], cfg: Config) -> str:
    """Liste des ennemis avec distance / angle / vie (style ESP texte)."""
    lines = ["", "=== [ ESP ] ====================================="]
    vis = get_visible_enemies(player, enemies)
    hidden = [e for e in enemies if e.alive and not e.visible]

    for e in sorted(vis, key=lambda e: player.pos.distance_to(e.pos)):
        dist = player.pos.distance_to(e.pos)
        ang = player.pos.angle_to(e.pos)
        hp = f" HP:{int(e.health):>3}" if cfg.show_health else ""
        lines.append(f"  [{e.team}] {e.name:<8} dist={dist:6.1f}m  ang={ang:6.1f}{hp}  *VISIBLE*")

    if cfg.esp_enabled:  # le wallhack textuel montre aussi les cachés
        for e in sorted(hidden, key=lambda e: player.pos.distance_to(e.pos)):
            dist = player.pos.distance_to(e.pos)
            ang = player.pos.angle_to(e.pos)
            hp = f" HP:{int(e.health):>3}" if cfg.show_health else ""
            lines.append(f"  [{e.team}] {e.name:<8} dist={dist:6.1f}m  ang={ang:6.1f}{hp}  (wallhack)")

    if not vis and not hidden:
        lines.append("  aucun ennemi en vie")
    lines.append("==================================================")
    return "\n".join(lines)


def mini_radar(player: Player, enemies: list[Enemy], size: int = 21) -> str:
    """Petit radar ASCII centré sur le joueur (portée 200 unités)."""
    rng = 200.0
    grid = [["." for _ in range(size)] for _ in range(size)]
    c = size // 2
    grid[c][c] = "@"  # joueur

    for e in enemies:
        if not e.alive:
            continue
        dx = e.pos.x - player.pos.x
        dy = e.pos.y - player.pos.y
        if abs(dx) > rng or abs(dy) > rng:
            continue
        gx = c + int(round(dx / rng * c))
        gy = c + int(round(dy / rng * c))
        gx = max(0, min(size - 1, gx))
        gy = max(0, min(size - 1, gy))
        grid[gy][gx] = "X" if e.visible else "x"

    # direction du regard
    rad = math.radians(player.view_angle)
    ax = c + int(round(math.cos(rad) * (c - 1)))
    ay = c + int(round(math.sin(rad) * (c - 1)))
    if grid[ay][ax] == ".":
        grid[ay][ax] = ">"

    header = "  radar (X=visible, x=walled, @=toi, >=regard)"
    return header + "\n" + "\n".join("   " + "".join(row) for row in grid)
