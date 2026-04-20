from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class ModeConfig:
    hunger_decay: float
    hygiene_decay: float
    mood_decay: float
    energy_decay: float
    health_recovery: float
    auto_care: bool
    permadeath: bool


MODES: dict[str, ModeConfig] = {
    "relaxed": ModeConfig(1.3, 1.0, 0.9, 0.8, 0.4, True, False),
    "hardcore": ModeConfig(2.0, 1.6, 1.5, 1.2, 0.1, False, True),
}


def clamp(value: float, low: float = 0.0, high: float = 100.0) -> float:
    return max(low, min(high, value))


def tick_pet(pet: dict, mode: str, rng: random.Random, peers: list[dict]) -> list[tuple[str, str]]:
    cfg = MODES[mode]
    events: list[tuple[str, str]] = []

    if not pet["alive"]:
        return events

    pet["hunger"] = clamp(pet["hunger"] - cfg.hunger_decay)
    pet["hygiene"] = clamp(pet["hygiene"] - cfg.hygiene_decay)
    pet["mood"] = clamp(pet["mood"] - cfg.mood_decay)
    pet["energy"] = clamp(pet["energy"] - cfg.energy_decay)

    if pet["hunger"] < 25 or pet["hygiene"] < 20:
        pet["health"] = clamp(pet["health"] - 1.0)
    else:
        pet["health"] = clamp(pet["health"] + cfg.health_recovery)

    if cfg.auto_care:
        if pet["hunger"] < 15:
            pet["hunger"] = clamp(pet["hunger"] + 8)
            events.append(("info", f"Helper fed {pet['name']}"))
        if pet["hygiene"] < 12:
            pet["hygiene"] = clamp(pet["hygiene"] + 8)
            events.append(("info", f"Helper cleaned {pet['name']}"))

    if pet["health"] < 35:
        events.append(("warn", f"{pet['name']} looks sick soon; intervene."))

    sick = pet["health"] < 30
    if sick and peers:
        for peer in peers:
            if peer["id"] == pet["id"] or not peer["alive"]:
                continue
            if rng.random() < 0.06:
                peer["health"] = clamp(peer["health"] - 2.0)
                events.append(("warn", f"{pet['name']} infected {peer['name']}"))

    if peers and rng.random() < 0.05:
        target = peers[rng.randrange(0, len(peers))]
        if target["id"] != pet["id"] and target["alive"] and pet["mood"] < 40:
            target["mood"] = clamp(target["mood"] - 2.5)
            pet["trust"] = clamp(pet["trust"] - 1.5)
            events.append(("warn", f"{pet['name']} fought with {target['name']}"))

    if pet["health"] <= 0 and cfg.permadeath:
        pet["alive"] = 0
        events.append(("error", f"{pet['name']} has died (hardcore permadeath)."))

    return events
