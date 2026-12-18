"""Fonctions de cheat (simulation) : aimbot, triggerbot, ESP, no-recoil."""

from __future__ import annotations

import math
import random

from .entities import Enemy, Player


class Config:
    """Réglages du cheat — modifiables dans le menu."""

    def __init__(self) -> None:
        self.aimbot_enabled: bool = True
        self.fov: float = 120.0          # rayon de détection (pixels simulés)
        self.smooth: float = 5.0         # lissage (plus grand = moins "snap")
        self.target_bone: str = "head"   # head | chest | closest
        self.triggerbot_enabled: bool = False
        self.esp_enabled: bool = True
        self.show_health: bool = True
        self.no_recoil: bool = False


def get_visible_enemies(player: Player, enemies: list[Enemy]) -> list[Enemy]:
    """Ennemis vivants et visibles par le joueur."""
    return [e for e in enemies if e.alive and e.visible]


def pick_target(player: Player, enemies: list[Enemy], cfg: Config) -> Enemy | None:
    """Choisit la meilleure cible selon le FOV et l'os visé."""
    candidates = []
    for e in get_visible_enemies(player, enemies):
        bone = e.head if cfg.target_bone == "head" else e.pos
        dist = player.pos.distance_to(bone)
        if dist <= cfg.fov:
            candidates.append((dist, e))
    if not candidates:
        return None
    candidates.sort(key=lambda t: t[0])
    return candidates[0][1]


def aimbot_tick(player: Player, enemies: list[Enemy], cfg: Config) -> dict | None:
    """Un 'tick' d'aimbot : renvoie les infos de visée corrigée."""
    if not cfg.aimbot_enabled:
        return None
    target = pick_target(player, enemies, cfg)
    if target is None:
        return None

    bone = target.head if cfg.target_bone == "head" else target.pos
    dx = bone.x - player.pos.x
    dy = bone.y - player.pos.y
    desired_angle = math.degrees(math.atan2(dy, dx))

    # Lissage : on ne se braque pas instantanément (smooth > 1)
    delta = (desired_angle - player.view_angle + 180) % 360 - 180
    step = delta / max(1.0, cfg.smooth)
    player.view_angle = (player.view_angle + step) % 360

    return {
        "target": target.name,
        "distance": round(math.hypot(dx, dy), 1),
        "angle": round(desired_angle, 1),
        "applied": round(step, 1),
    }


def triggerbot_tick(player: Player, enemies: list[Enemy], cfg: Config) -> str | None:
    """Déclenche le tir automatiquement si une cible est dans le réticule."""
    if not cfg.triggerbot_enabled:
        return None
    crosshair_tol = 8.0  # pixels simulés autour du réticule projeté
    rad = math.radians(player.view_angle)
    cx = player.pos.x + math.cos(rad) * 500
    cy = player.pos.y + math.sin(rad) * 500
    cross = type(player.pos)(cx, cy)
    for e in get_visible_enemies(player, enemies):
        if e.head.distance_to(cross) <= crosshair_tol or e.pos.distance_to(cross) <= crosshair_tol:
            return f"FIRE -> {e.name}"
    return None


def recoil_pattern(recoil_enabled: bool) -> float:
    """Retour de flamme simulé (0 si no-recoil)."""
    if recoil_enabled:
        return random.uniform(0.5, 3.0)
    return 0.0
