from __future__ import annotations

import os
from itertools import zip_longest

from .sprites import get_frame, SPRITE_WIDTH, SPRITE_HEIGHT

BLOCK_WIDTH = 32


def _bar(value: float, ascii_mode: bool) -> str:
    width = 10
    filled = int((value / 100.0) * width)
    if ascii_mode:
        return "[" + ("#" * filled).ljust(width, "-") + "]"
    return "[" + ("█" * filled).ljust(width, "░") + "]"


def _render_pet_block(pet: dict, ascii_mode: bool, frame_tick: int = 0) -> list[str]:
    frame = get_frame(pet, frame_tick)
    block = [line.ljust(BLOCK_WIDTH)[:BLOCK_WIDTH] for line in frame]

    name_line = f"  {pet['name']} ({pet['species']})"
    block.append(name_line.ljust(BLOCK_WIDTH)[:BLOCK_WIDTH])

    h_bar = f"  H{_bar(pet['hunger'], ascii_mode)} E{_bar(pet['energy'], ascii_mode)}"
    block.append(h_bar.ljust(BLOCK_WIDTH)[:BLOCK_WIDTH])

    y_bar = f"  Y{_bar(pet['hygiene'], ascii_mode)} M{_bar(pet['mood'], ascii_mode)}"
    block.append(y_bar.ljust(BLOCK_WIDTH)[:BLOCK_WIDTH])

    he_bar = f"  He{_bar(pet['health'], ascii_mode)} T{_bar(pet['trust'], ascii_mode)}"
    block.append(he_bar.ljust(BLOCK_WIDTH)[:BLOCK_WIDTH])

    if not pet["alive"]:
        block.append("  ** DEAD **".ljust(BLOCK_WIDTH)[:BLOCK_WIDTH])

    return block


def _tile_pets(blocks: list[list[str]], terminal_width: int = 80) -> str:
    if not blocks:
        return ""

    gap = "  "
    col_width = BLOCK_WIDTH + len(gap)
    rows: list[list[list[str]]] = []
    current_row: list[list[str]] = []
    current_width = 0

    for block in blocks:
        needed = BLOCK_WIDTH if not current_row else col_width
        if current_row and current_width + needed > terminal_width:
            rows.append(current_row)
            current_row = [block]
            current_width = BLOCK_WIDTH
        else:
            current_row.append(block)
            current_width += needed

    if current_row:
        rows.append(current_row)

    output_lines: list[str] = []
    for row in rows:
        row_height = max(len(b) for b in row)
        for line_parts in zip_longest(*row, fillvalue=" " * BLOCK_WIDTH):
            output_lines.append(gap.join(line_parts))

    return "\n".join(output_lines)


def render_status(state: dict, ascii_mode: bool = False, frame_tick: int = 0) -> str:
    world = state["world"]
    pets = state["pets"]
    events = state["events"]
    lines = []
    mode = world["mode"]
    title = "Tomogachi World" if ascii_mode else "🐣 Tomogachi World"
    lines.append(f"{title} | mode={mode} ticks={world['tick_count']}")
    lines.append("=" * 72)
    if not pets:
        lines.append("No pets yet. Add one with: tomogachi add-pet --name N --species S")
    try:
        tw = os.get_terminal_size().columns
    except Exception:
        tw = 80
    blocks = [_render_pet_block(p, ascii_mode, frame_tick) for p in pets]
    if blocks:
        lines.append(_tile_pets(blocks, tw))
    lines.append("\nRecent events:")
    for e in events:
        lines.append(f"- [{e['level']}] {e['message']}")
    return "\n".join(lines)
