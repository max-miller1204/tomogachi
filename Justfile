set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

db := env_var_or_default("DB", "/tmp/tomogachi.db")
mode := env_var_or_default("MODE", "relaxed")
seed := env_var_or_default("SEED", "42")
tick_seconds := env_var_or_default("TICK_SECONDS", "60")

default:
  @just --list

init mode_arg=mode seed_arg=seed tick_seconds_arg=tick_seconds:
  nix run .#python -- --db "{{db}}" init --mode "{{mode_arg}}" --seed "{{seed_arg}}" --tick-seconds "{{tick_seconds_arg}}"

add name species="blob":
  nix run .#python -- --db "{{db}}" add-pet --name "{{name}}" --species "{{species}}"

feed name:
  nix run .#python -- --db "{{db}}" feed --name "{{name}}"

clean name:
  nix run .#python -- --db "{{db}}" clean --name "{{name}}"

play name:
  nix run .#python -- --db "{{db}}" play --name "{{name}}"

rest name:
  nix run .#python -- --db "{{db}}" rest --name "{{name}}"

checkin note score="3":
  nix run .#python -- --db "{{db}}" checkin --note "{{note}}" --score "{{score}}"

tick count="1":
  nix run .#python -- --db "{{db}}" tick --count "{{count}}"

status:
  nix run .#python -- --db "{{db}}" status --ascii

tui interval="2":
  nix run .#python -- --db "{{db}}" tui --ascii --interval "{{interval}}"

list-pets:
  nix develop -c sqlite3 "{{db}}" 'SELECT id, name, species, alive FROM pets ORDER BY id;'

delete-pet name:
  nix develop -c sqlite3 "{{db}}" "DELETE FROM pets WHERE name = '{{name}}';"

purge-pet name:
  nix develop -c sqlite3 "{{db}}" "DELETE FROM pets WHERE name = '{{name}}'; DELETE FROM event_log WHERE message LIKE '%{{name}}%';"

species:
  @echo "Supported species with ASCII art:"
  @echo "  cat, dog, fox, owl, blob, fish, bunny, dragon"
  @echo ""
  @echo "Any other species name will use a generic fallback sprite."

reset-world:
  rm -f "{{db}}"
