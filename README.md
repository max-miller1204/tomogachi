# tomogachi-terminal

Terminal Tamagotchi with a realtime SQLite-backed simulation.

This repo contains two implementations of the same idea:

- Python in `tomogachi_terminal/`
- Node in `src/`

The Nix flake treats the Python CLI as the default app. That is the best-supported way to run the project locally.

## What It Does

`tomogachi-terminal` stores a small world in SQLite:

- a single world config
- one or more pets
- recent event logs
- productivity check-ins that affect pet mood/trust

The CLI lets you initialize a world, add pets, care for them, advance time, and watch the current state in a terminal UI with animated ASCII art pets.

## Pet Visuals

Each pet renders as ASCII art in the terminal. The art changes based on the pet's current state:

| State | Condition | Visual |
|-------|-----------|--------|
| Happy | mood > 70 | Sparkles, smile, bouncy posture |
| Idle | default | Neutral expression, subtle breathing animation |
| Sad | mood < 30 | Droopy eyes, tears, slumped posture |
| Sleeping | energy < 20 | Closed eyes, Zzz floating above |
| Sick | health < 35 | Dizzy eyes, sweat drops |
| Dead | alive = 0 | X eyes, halo, `** DEAD **` label |

### Supported Species

`cat` `dog` `fox` `owl` `blob` `fish` `bunny` `dragon`

Any other species name will use a generic fallback sprite. List them with `just species`.

### TUI Mode

The `tui` command opens a live-updating view where pets animate by cycling between frames:

```bash
just tui
```

The `status` command shows a static snapshot with art:

```bash
just status
```

## Quick Start

Preferred path: use the flake dev shell or `nix run`.

### Shortcuts With `just`

This repo now includes a `Justfile` so you do not have to type the full `nix run` command each time.

List commands:

```bash
just
```

Common examples:

```bash
just init
just add Mochi cat
just add Smaug dragon
just status
just feed Mochi
just play Mochi
just checkin "finished a task" 4
just tick 10
just tui
just species
just list-pets
just delete-pet Mochi
```

By default, the shortcuts use:

```text
/tmp/tomogachi.db
```

To use a different database file:

```bash
DB=/tmp/my-world.db just init
DB=/tmp/my-world.db just add Nova owl
DB=/tmp/my-world.db just status
```

### Run The Python CLI

Initialize a world:

```bash
nix run .#python -- --db /tmp/tomogachi.db init --mode relaxed --seed 42 --tick-seconds 60
```

Add a pet:

```bash
nix run .#python -- --db /tmp/tomogachi.db add-pet --name Mochi --species cat
```

Show status:

```bash
nix run .#python -- --db /tmp/tomogachi.db status --ascii
```

Open the live TUI:

```bash
nix run .#python -- --db /tmp/tomogachi.db tui --ascii --interval 2
```

### Use The Dev Shell

```bash
nix develop
```

Inside the shell:

```bash
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db init --mode relaxed
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db add-pet --name Mochi --species cat
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db feed --name Mochi
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db play --name Mochi
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db checkin --note "finished a task" --score 4
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db tick --count 10
python -m tomogachi_terminal.cli --db /tmp/tomogachi.db status --ascii
```

## CLI Commands

Global option:

- `--db PATH` chooses the SQLite database file

Commands:

- `init --mode relaxed|hardcore --seed N --tick-seconds N`
- `add-pet --name NAME --species SPECIES`
- `feed --name NAME`
- `clean --name NAME`
- `play --name NAME`
- `rest --name NAME`
- `checkin --note TEXT --score 1..5`
- `status [--ascii]`
- `tick --count N`
- `tui [--ascii] [--interval SECONDS]`

If you do not pass `--db`, the Python CLI defaults to:

```text
~/.local/state/tomogachi/world.db
```

## Testing

### Node Tests

The Node tests run directly in this repo:

```bash
npm test
```

This executes:

```bash
node --test
```

### Python Tests

Run the Python tests through the Nix dev shell and set `PYTHONPATH` to the repo root:

```bash
env PYTHONPATH=$PWD nix develop -c pytest -q tests/test_simulation.py tests/test_sprites.py
```

### Full Flake Checks

To run the checks declared in `flake.nix`:

```bash
nix flake check
```

That runs both:

- Python tests
- Node tests

## Node Implementation

The Node version mirrors the same concepts and lives under `src/`.

Run it directly with Node 24+:

```bash
node src/cli.js --db /tmp/tomogachi.db init --mode relaxed
node src/cli.js --db /tmp/tomogachi.db add-pet --name Mochi --species cat
```

Notes:

- the Node CLI uses `node:sqlite`, which is still marked experimental by Node
- the flake exposes a separate Node app as `.#node`
- for normal interactive use, prefer the Python/Nix path above

## Repository Layout

```text
tomogachi_terminal/           Python implementation
  cli.py                      CLI entry point (argparse)
  app.py                      Command handlers
  db.py                       SQLite schema and queries
  simulation.py               Tick engine (stat decay, events)
  render.py                   Status/TUI renderer with ASCII art tiling
  sprites.py                  ASCII art registry (species × state × frame)
src/                          Node implementation (mirrors Python)
  cli.js  app.js  db.js
  simulation.js  render.js  sprites.js
tests/
  test_simulation.py          Python simulation tests
  test_sprites.py             Python sprite tests
  app.test.js                 Node app tests
  sprites.test.js             Node sprite tests
flake.nix                     Nix apps, dev shell, and checks
Justfile                      Shortcut commands
package.json                  Node test script
pyproject.toml                Python package metadata
```
