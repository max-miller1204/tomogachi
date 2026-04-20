import sqlite3
from pathlib import Path

from tomogachi_terminal.app import TomogachiApp


def snapshot(state):
    out = []
    for p in state["pets"]:
        out.append((p["name"], round(p["health"], 2), round(p["mood"], 2), round(p["hunger"], 2), p["alive"]))
    return tuple(out)


def test_deterministic_ticks(tmp_path: Path):
    db1 = tmp_path / "a.db"
    db2 = tmp_path / "b.db"

    a = TomogachiApp(db1)
    b = TomogachiApp(db2)

    for app in (a, b):
        app.init_world("hardcore", seed=123, tick_seconds=60)
        app.add_pet("Mochi", "cat")
        app.add_pet("Byte", "fox")
        app.apply_elapsed_ticks(force_ticks=120)

    s1 = snapshot(a.status())
    s2 = snapshot(b.status())
    assert s1 == s2


def test_migrations_and_persistence(tmp_path: Path):
    db = tmp_path / "world.db"
    app = TomogachiApp(db)
    app.init_world("relaxed", seed=9, tick_seconds=60)
    app.add_pet("Nova", "owl")
    app.feed("Nova")
    app.apply_elapsed_ticks(force_ticks=30)

    reloaded = TomogachiApp(db)
    state = reloaded.status()
    assert len(state["pets"]) == 1
    assert state["pets"][0]["name"] == "Nova"
    assert state["world"]["tick_count"] >= 30


def test_status_can_read_while_another_connection_holds_write_lock(tmp_path: Path):
    db = tmp_path / "world.db"
    app = TomogachiApp(db)
    app.init_world("relaxed", seed=9, tick_seconds=60)
    app.add_pet("Nova", "owl")

    locker = sqlite3.connect(db)
    try:
        locker.execute("BEGIN IMMEDIATE")
        reopened = TomogachiApp(db)
        state = reopened.status()
        assert len(state["pets"]) == 1
        assert state["pets"][0]["name"] == "Nova"
    finally:
        locker.rollback()
        locker.close()
