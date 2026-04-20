from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

from .app import TomogachiApp
from .render import render_status


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="tomogachi")
    p.add_argument("--db", default=os.environ.get("TOMOGACHI_DB", str(Path.home() / ".local/state/tomogachi/world.db")))

    sub = p.add_subparsers(dest="cmd", required=True)

    init = sub.add_parser("init")
    init.add_argument("--mode", choices=["relaxed", "hardcore"], default="relaxed")
    init.add_argument("--seed", type=int, default=42)
    init.add_argument("--tick-seconds", type=int, default=60)

    add = sub.add_parser("add-pet")
    add.add_argument("--name", required=True)
    add.add_argument("--species", required=True)

    for name in ["feed", "clean", "play", "rest"]:
        sp = sub.add_parser(name)
        sp.add_argument("--name", required=True)

    ck = sub.add_parser("checkin")
    ck.add_argument("--note", required=True)
    ck.add_argument("--score", type=int, default=3)

    status = sub.add_parser("status")
    status.add_argument("--ascii", action="store_true")

    tick = sub.add_parser("tick")
    tick.add_argument("--count", type=int, required=True)

    tui = sub.add_parser("tui")
    tui.add_argument("--ascii", action="store_true")
    tui.add_argument("--interval", type=float, default=2.0)

    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    app = TomogachiApp(Path(args.db))

    if args.cmd == "init":
        app.init_world(args.mode, args.seed, args.tick_seconds)
        print(f"initialized world at {args.db} mode={args.mode}")
        return

    if args.cmd == "add-pet":
        app.apply_elapsed_ticks()
        app.add_pet(args.name, args.species)
        print(f"added pet {args.name}")
        return

    if args.cmd in {"feed", "clean", "play", "rest"}:
        app.apply_elapsed_ticks()
        getattr(app, args.cmd)(args.name)
        print(f"ok: {args.cmd} {args.name}")
        return

    if args.cmd == "checkin":
        app.apply_elapsed_ticks()
        app.checkin(args.note, args.score)
        print("check-in recorded")
        return

    if args.cmd == "status":
        state = app.status()
        print(render_status(state, ascii_mode=args.ascii))
        return

    if args.cmd == "tick":
        ticks = app.apply_elapsed_ticks(force_ticks=args.count)
        print(f"applied {ticks} ticks")
        return

    if args.cmd == "tui":
        frame_tick = 0
        while True:
            state = app.status()
            print("\x1bc", end="")
            print(render_status(state, ascii_mode=args.ascii, frame_tick=frame_tick))
            print("\nCtrl+C to exit")
            frame_tick += 1
            time.sleep(args.interval)


if __name__ == "__main__":
    main()
