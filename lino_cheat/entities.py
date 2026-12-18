"""Structures de données : joueurs / ennemis."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass, field


@dataclass
class Vec2:
    """Vecteur 2D simple (x = horizontal, y = vertical)."""

    x: float = 0.0
    y: float = 0.0

    def distance_to(self, other: "Vec2") -> float:
        return math.hypot(other.x - self.x, other.y - self.y)

    def angle_to(self, other: "Vec2") -> float:
        """Angle (en degrés) depuis ce point vers un autre."""
        return math.degrees(math.atan2(other.y - self.y, other.x - self.x))


@dataclass
class Player:
    """Joueur local (celui qui utilise le cheat)."""

    name: str = "you"
    pos: Vec2 = field(default_factory=Vec2)
    health: float = 100.0
    armor: float = 0.0
    view_angle: float = 0.0  # degrés

    @property
    def alive(self) -> bool:
        return self.health > 0


@dataclass
class Enemy:
    """Ennemi détecté par le 'memory reading' simulé."""

    name: str
    pos: Vec2
    health: float = 100.0
    head_offset: float = 12.0  # hauteur de la tête (pixels simulés)
    visible: bool = True
    team: str = "T"

    @property
    def head(self) -> Vec2:
        return Vec2(self.pos.x, self.pos.y - self.head_offset)

    @property
    def alive(self) -> bool:
        return self.health > 0


def spawn_random_enemies(count: int, width: int, height: int) -> list[Enemy]:
    """Génère des ennemis aléatoires (simulation d'une partie locale)."""
    enemies = []
    for i in range(count):
        enemies.append(
            Enemy(
                name=f"bot_{i + 1:02d}",
                pos=Vec2(random.uniform(20, width - 20), random.uniform(20, height - 20)),
                health=random.choice([100, 100, 73, 45, 12]),
                visible=random.random() > 0.25,
            )
        )
    return enemies
