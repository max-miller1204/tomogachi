#!/usr/bin/env node
import os from 'node:os';
import path from 'node:path';

import { TomogachiApp } from './app.js';
import { renderStatus } from './render.js';

const argv = process.argv.slice(2);
const defaultDb = path.join(os.homedir(), '.local/state/tomogachi/world.db');

function popOpt(name, fallback = null) {
  const idx = argv.indexOf(name);
  if (idx === -1) return fallback;
  const val = argv[idx + 1] && !argv[idx + 1].startsWith('--') ? argv[idx + 1] : true;
  argv.splice(idx, val === true ? 1 : 2);
  return val;
}

const dbPath = String(popOpt('--db', process.env.TOMOGACHI_DB || defaultDb));
const cmd = argv[0];
const app = new TomogachiApp(dbPath);

try {
  if (cmd === 'init') {
    app.initWorld(String(popOpt('--mode', 'relaxed')), Number(popOpt('--seed', 42)), Number(popOpt('--tick-seconds', 60)));
    console.log(`initialized world at ${dbPath}`);
  } else if (cmd === 'add-pet') {
    app.applyElapsedTicks();
    app.addPet(String(popOpt('--name')), String(popOpt('--species', 'blob')));
    console.log('pet added');
  } else if (['feed', 'clean', 'play', 'rest'].includes(cmd)) {
    app.applyElapsedTicks();
    app[cmd](String(popOpt('--name')));
    console.log(`ok: ${cmd}`);
  } else if (cmd === 'checkin') {
    app.applyElapsedTicks();
    app.checkin(String(popOpt('--note', '')), Number(popOpt('--score', 3)));
    console.log('check-in recorded');
  } else if (cmd === 'status') {
    console.log(renderStatus(app.status(), argv.includes('--ascii')));
  } else if (cmd === 'tick') {
    const ticks = app.applyElapsedTicks(Number(popOpt('--count', 1)));
    console.log(`applied ${ticks} ticks`);
  } else if (cmd === 'tui') {
    const ascii = argv.includes('--ascii');
    const interval = Number(popOpt('--interval', 2));
    let frameTick = 0;
    setInterval(() => {
      process.stdout.write('\x1bc');
      process.stdout.write(`${renderStatus(app.status(), ascii, frameTick)}\n\nCtrl+C to exit\n`);
      frameTick += 1;
    }, interval * 1000);
  } else {
    console.log('Usage: tomogachi [--db PATH] <init|add-pet|feed|clean|play|rest|checkin|status|tick|tui>');
    process.exitCode = 1;
  }
} catch (err) {
  console.error(`Error: ${err.message}`);
  process.exitCode = 1;
}
