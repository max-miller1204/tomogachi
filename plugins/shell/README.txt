Optional shell integration scaffold:

- Bash prompt hook example:
  export TOMOGACHI_DB="$HOME/.local/state/tomogachi/world.db"
  function tomogachi_prompt() {
    tomogachi --db "$TOMOGACHI_DB" status --ascii | head -n 2
  }

Wire into PS1/PROMPT_COMMAND as desired.
