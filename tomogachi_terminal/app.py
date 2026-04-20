from __future__ import annotations

import random
import time
from pathlib import Path

from .db import connect, migrate
from .simulation import MODES, clamp, tick_pet


class TomogachiApp:
    def __init__(self, db_path: Path):
        self.db_path = db_path

    def _conn(self):
        conn = connect(self.db_path)
        migrate(conn)
        return conn

    def init_world(self, mode: str, seed: int, tick_seconds: int) -> None:
        if mode not in MODES:
            raise ValueError(f"unknown mode: {mode}")
        with self._conn() as conn:
            now = int(time.time())
            conn.execute("DELETE FROM world")
            conn.execute(
                "INSERT INTO world (id, mode, rng_seed, tick_seconds, last_tick_ts, tick_count) VALUES (1, ?, ?, ?, ?, 0)",
                (mode, seed, tick_seconds, now),
            )
            conn.commit()

    def _world(self, conn):
        row = conn.execute("SELECT * FROM world WHERE id = 1").fetchone()
        if not row:
            raise RuntimeError("world not initialized; run: tomogachi init")
        return row

    def add_pet(self, name: str, species: str) -> None:
        with self._conn() as conn:
            self._world(conn)
            conn.execute(
                """
                INSERT INTO pets(name, species, hunger, energy, hygiene, mood, health, trust)
                VALUES (?, ?, 70, 70, 70, 70, 85, 60)
                """,
                (name, species),
            )
            conn.execute(
                "INSERT INTO event_log(created_ts, level, message) VALUES (?, 'info', ?)",
                (int(time.time()), f"{name} joined the world"),
            )
            conn.commit()

    def _load_pets(self, conn):
        return [dict(r) for r in conn.execute("SELECT * FROM pets ORDER BY id").fetchall()]

    def apply_elapsed_ticks(self, force_ticks: int | None = None) -> int:
        with self._conn() as conn:
            world = self._world(conn)
            now = int(time.time())
            elapsed = now - int(world["last_tick_ts"])
            ticks = force_ticks if force_ticks is not None else max(0, elapsed // int(world["tick_seconds"]))
            if ticks <= 0:
                return 0

            pets = self._load_pets(conn)
            mode = world["mode"]
            base_seed = int(world["rng_seed"])
            tick_count = int(world["tick_count"])

            for i in range(ticks):
                rng = random.Random(base_seed + tick_count + i)
                for pet in pets:
                    events = tick_pet(pet, mode, rng, pets)
                    for level, msg in events:
                        conn.execute(
                            "INSERT INTO event_log(created_ts, level, message) VALUES (?, ?, ?)",
                            (int(time.time()), level, msg),
                        )

            for pet in pets:
                conn.execute(
                    """
                    UPDATE pets SET alive=?, hunger=?, energy=?, hygiene=?, mood=?, health=?, trust=? WHERE id=?
                    """,
                    (
                        pet["alive"],
                        pet["hunger"],
                        pet["energy"],
                        pet["hygiene"],
                        pet["mood"],
                        pet["health"],
                        pet["trust"],
                        pet["id"],
                    ),
                )

            conn.execute(
                "UPDATE world SET last_tick_ts=?, tick_count=tick_count + ? WHERE id = 1",
                (now, ticks),
            )
            conn.commit()
            return ticks

    def _modify(self, name: str, field: str, amount: float, message: str) -> None:
        with self._conn() as conn:
            self._world(conn)
            pet = conn.execute("SELECT * FROM pets WHERE name = ?", (name,)).fetchone()
            if not pet:
                raise RuntimeError(f"unknown pet: {name}")
            if not pet["alive"]:
                raise RuntimeError(f"{name} is no longer alive")
            new_value = clamp(float(pet[field]) + amount)
            conn.execute(f"UPDATE pets SET {field} = ? WHERE id = ?", (new_value, pet["id"]))
            if field in {"hunger", "hygiene", "mood", "energy"}:
                conn.execute("UPDATE pets SET health = MIN(100, health + 0.5) WHERE id = ?", (pet["id"],))
            conn.execute(
                "INSERT INTO event_log(created_ts, level, message) VALUES (?, 'info', ?)",
                (int(time.time()), message),
            )
            conn.commit()

    def feed(self, name: str) -> None:
        self._modify(name, "hunger", 20, f"Fed {name}")

    def clean(self, name: str) -> None:
        self._modify(name, "hygiene", 20, f"Cleaned {name}")

    def play(self, name: str) -> None:
        self._modify(name, "mood", 16, f"Played with {name}")
        self._modify(name, "energy", -6, f"{name} is a bit tired after play")

    def rest(self, name: str) -> None:
        self._modify(name, "energy", 18, f"{name} had a rest")

    def checkin(self, note: str, score: int) -> None:
        score = max(1, min(5, score))
        with self._conn() as conn:
            self._world(conn)
            conn.execute(
                "INSERT INTO productivity_checkins(created_ts, note, score) VALUES (?, ?, ?)",
                (int(time.time()), note, score),
            )
            mood_boost = (score - 2) * 1.5
            trust_boost = (score - 2) * 1.0
            conn.execute(
                "UPDATE pets SET mood = MAX(0, MIN(100, mood + ?)), trust = MAX(0, MIN(100, trust + ?)) WHERE alive = 1",
                (mood_boost, trust_boost),
            )
            conn.commit()

    def status(self):
        self.apply_elapsed_ticks()
        with self._conn() as conn:
            world = self._world(conn)
            pets = self._load_pets(conn)
            events = conn.execute(
                "SELECT level, message FROM event_log ORDER BY id DESC LIMIT 8"
            ).fetchall()
            return dict(world=dict(world), pets=pets, events=[dict(e) for e in events])
