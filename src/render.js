import { getFrame, SPRITE_WIDTH, SPRITE_HEIGHT } from './sprites.js';

const BLOCK_WIDTH = 32;

function bar(value, asciiMode) {
  const width = 10;
  const filled = Math.floor((value / 100) * width);
  const on = asciiMode ? '#' : '█';
  const off = asciiMode ? '-' : '░';
  return `[${on.repeat(filled)}${off.repeat(width - filled)}]`;
}

function renderPetBlock(pet, asciiMode, frameTick = 0) {
  const frame = getFrame(pet, frameTick);
  const block = frame.map(line => line.padEnd(BLOCK_WIDTH).slice(0, BLOCK_WIDTH));

  const nameLine = `  ${pet.name} (${pet.species})`;
  block.push(nameLine.padEnd(BLOCK_WIDTH).slice(0, BLOCK_WIDTH));

  const hLine = `  H${bar(pet.hunger, asciiMode)} E${bar(pet.energy, asciiMode)}`;
  block.push(hLine.padEnd(BLOCK_WIDTH).slice(0, BLOCK_WIDTH));

  const yLine = `  Y${bar(pet.hygiene, asciiMode)} M${bar(pet.mood, asciiMode)}`;
  block.push(yLine.padEnd(BLOCK_WIDTH).slice(0, BLOCK_WIDTH));

  const heLine = `  He${bar(pet.health, asciiMode)} T${bar(pet.trust, asciiMode)}`;
  block.push(heLine.padEnd(BLOCK_WIDTH).slice(0, BLOCK_WIDTH));

  if (!pet.alive) {
    block.push('  ** DEAD **'.padEnd(BLOCK_WIDTH).slice(0, BLOCK_WIDTH));
  }

  return block;
}

function tilePets(blocks, terminalWidth = 80) {
  if (!blocks.length) return '';

  const gap = '  ';
  const colWidth = BLOCK_WIDTH + gap.length;
  const rows = [];
  let currentRow = [];
  let currentWidth = 0;

  for (const block of blocks) {
    const needed = currentRow.length === 0 ? BLOCK_WIDTH : colWidth;
    if (currentRow.length > 0 && currentWidth + needed > terminalWidth) {
      rows.push(currentRow);
      currentRow = [block];
      currentWidth = BLOCK_WIDTH;
    } else {
      currentRow.push(block);
      currentWidth += needed;
    }
  }
  if (currentRow.length) rows.push(currentRow);

  const outputLines = [];
  const empty = ' '.repeat(BLOCK_WIDTH);

  for (const row of rows) {
    const rowHeight = Math.max(...row.map(b => b.length));
    for (let i = 0; i < rowHeight; i++) {
      outputLines.push(row.map(b => b[i] ?? empty).join(gap));
    }
  }

  return outputLines.join('\n');
}

export function renderStatus(state, asciiMode = false, frameTick = 0) {
  const title = asciiMode ? 'Tomogachi World' : '🐣 Tomogachi World';
  const lines = [`${title} | mode=${state.world.mode} ticks=${state.world.tick_count}`, '='.repeat(72)];

  if (state.pets.length === 0) {
    lines.push('No pets yet. Add one with: tomogachi add-pet --name N --species S');
  }

  const terminalWidth = (typeof process !== 'undefined' && process.stdout?.columns) || 80;
  const blocks = state.pets.map(p => renderPetBlock(p, asciiMode, frameTick));
  if (blocks.length) {
    lines.push(tilePets(blocks, terminalWidth));
  }

  lines.push('', 'Recent events:');
  for (const e of state.events) lines.push(`- [${e.level}] ${e.message}`);
  return lines.join('\n');
}
