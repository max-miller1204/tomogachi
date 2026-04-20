import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import os from 'node:os';
import fs from 'node:fs';

import { TomogachiApp } from '../src/app.js';
import { connect } from '../src/db.js';

function snap(state) {
  return state.pets.map((p) => [p.name, Number(p.health.toFixed(2)), Number(p.mood.toFixed(2)), Number(p.hunger.toFixed(2)), p.alive]);
}

test('deterministic simulation with same seed', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tomogachi-'));
  const a = new TomogachiApp(path.join(tmp, 'a.db'));
  const b = new TomogachiApp(path.join(tmp, 'b.db'));

  for (const app of [a, b]) {
    app.initWorld('hardcore', 123, 60);
    app.addPet('Mochi', 'cat');
    app.addPet('Byte', 'fox');
    app.applyElapsedTicks(120);
  }

  assert.deepEqual(snap(a.status()), snap(b.status()));
});

test('persistence survives reopen', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tomogachi-'));
  const db = path.join(tmp, 'world.db');
  const app = new TomogachiApp(db);
  app.initWorld('relaxed', 9, 60);
  app.addPet('Nova', 'owl');
  app.feed('Nova');
  app.applyElapsedTicks(30);

  const reopened = new TomogachiApp(db);
  const state = reopened.status();
  assert.equal(state.pets.length, 1);
  assert.equal(state.pets[0].name, 'Nova');
  assert.ok(state.world.tick_count >= 30);
});

test('status can read while another connection holds a write lock', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tomogachi-'));
  const dbPath = path.join(tmp, 'world.db');

  const app = new TomogachiApp(dbPath);
  app.initWorld('relaxed', 9, 60);
  app.addPet('Nova', 'owl');

  const locker = connect(dbPath);
  locker.exec('BEGIN IMMEDIATE');

  try {
    const reopened = new TomogachiApp(dbPath);
    const state = reopened.status();
    assert.equal(state.pets.length, 1);
    assert.equal(state.pets[0].name, 'Nova');
  } finally {
    locker.exec('ROLLBACK');
    locker.close();
  }
});
