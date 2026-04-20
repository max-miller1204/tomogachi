import test from 'node:test';
import assert from 'node:assert/strict';

import { SPRITES, SPRITE_WIDTH, SPRITE_HEIGHT, resolveState, getFrame, getAllSpecies } from '../src/sprites.js';

const STATES = ['idle', 'happy', 'sad', 'sleeping', 'sick', 'dead'];

test('resolveState priority chain', () => {
  assert.equal(resolveState({ alive: 0, energy: 10, health: 10, mood: 10 }), 'dead');
  assert.equal(resolveState({ alive: 1, energy: 10, health: 20, mood: 10 }), 'sleeping');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 20, mood: 10 }), 'sick');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 10 }), 'sad');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 80 }), 'happy');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 50 }), 'idle');
});

test('resolveState boundary values', () => {
  assert.equal(resolveState({ alive: 1, energy: 20, health: 50, mood: 50 }), 'idle');
  assert.equal(resolveState({ alive: 1, energy: 19, health: 50, mood: 50 }), 'sleeping');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 35, mood: 50 }), 'idle');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 34, mood: 50 }), 'sick');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 30 }), 'idle');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 29 }), 'sad');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 70 }), 'idle');
  assert.equal(resolveState({ alive: 1, energy: 50, health: 50, mood: 71 }), 'happy');
});

test('all species have all states', () => {
  for (const species of getAllSpecies()) {
    for (const state of STATES) {
      assert.ok(SPRITES[species][state], `${species} missing state ${state}`);
    }
  }
});

test('all frames have uniform dimensions', () => {
  for (const species of getAllSpecies()) {
    for (const state of STATES) {
      for (let i = 0; i < SPRITES[species][state].length; i++) {
        const frame = SPRITES[species][state][i];
        assert.equal(frame.length, SPRITE_HEIGHT, `${species}/${state}/frame${i} height`);
        for (let j = 0; j < frame.length; j++) {
          assert.equal(frame[j].length, SPRITE_WIDTH, `${species}/${state}/frame${i}/line${j} width`);
        }
      }
    }
  }
});

test('dead state has exactly 1 frame', () => {
  for (const species of getAllSpecies()) {
    assert.equal(SPRITES[species].dead.length, 1, `${species}/dead frame count`);
  }
});

test('non-dead states have multiple frames', () => {
  for (const species of getAllSpecies()) {
    for (const state of STATES) {
      if (state === 'dead') continue;
      assert.ok(SPRITES[species][state].length >= 2, `${species}/${state} needs >= 2 frames`);
    }
  }
});

test('unknown species falls back', () => {
  const pet = { species: 'unicorn', alive: 1, energy: 50, health: 50, mood: 50 };
  const frame = getFrame(pet, 0);
  assert.equal(frame.length, SPRITE_HEIGHT);
  assert.deepEqual(frame, SPRITES.unknown.idle[0]);
});

test('frame cycling', () => {
  const pet = { species: 'cat', alive: 1, energy: 50, health: 50, mood: 50 };
  const f0 = getFrame(pet, 0);
  const f1 = getFrame(pet, 1);
  assert.notDeepEqual(f0, f1);
  const f2 = getFrame(pet, 2);
  assert.deepEqual(f0, f2);
});

test('getAllSpecies returns 9 species', () => {
  const species = getAllSpecies();
  assert.equal(species.length, 9);
  assert.ok(species.includes('cat'));
  assert.ok(species.includes('dragon'));
  assert.ok(species.includes('unknown'));
});
