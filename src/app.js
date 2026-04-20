import { connect } from './db.js';
import { MODES, clamp, tickPet } from './simulation.js';

const nowSec = () => Math.floor(Date.now() / 1000);

export class TomogachiApp {
  constructor(dbPath) {
    this.dbPath = dbPath;
  }

  _db() {
    return connect(this.dbPath);
  }

  initWorld(mode = 'relaxed', seed = 42, tickSeconds = 60) {
    if (!MODES[mode]) throw new Error(`unknown mode: ${mode}`);
    const db = this._db();
    db.prepare('DELETE FROM world').run();
    db.prepare('INSERT INTO world (id, mode, rng_seed, tick_seconds, last_tick_ts, tick_count) VALUES (1, ?, ?, ?, ?, 0)')
      .run(mode, seed, tickSeconds, nowSec());
    db.close();
  }

  _world(db) {
    const row = db.prepare('SELECT * FROM world WHERE id = 1').get();
    if (!row) throw new Error('world not initialized; run: tomogachi init');
    return row;
  }

  addPet(name, species) {
    const db = this._db();
    this._world(db);
    db.prepare('INSERT INTO pets(name, species, hunger, energy, hygiene, mood, health, trust) VALUES (?, ?, 70, 70, 70, 70, 85, 60)')
      .run(name, species);
    db.prepare('INSERT INTO event_log(created_ts, level, message) VALUES (?, ?, ?)').run(nowSec(), 'info', `${name} joined the world`);
    db.close();
  }

  _pets(db) {
    return db.prepare('SELECT * FROM pets ORDER BY id').all().map((r) => ({ ...r }));
  }

  applyElapsedTicks(forceTicks = null) {
    const db = this._db();
    const world = this._world(db);
    const elapsed = nowSec() - world.last_tick_ts;
    const ticks = forceTicks ?? Math.max(0, Math.floor(elapsed / world.tick_seconds));
    if (ticks <= 0) {
      db.close();
      return 0;
    }

    const pets = this._pets(db);
    for (let i = 0; i < ticks; i += 1) {
      const stepSeed = world.rng_seed + world.tick_count + i;
      for (const pet of pets) {
        const events = tickPet(pet, world.mode, stepSeed, pets);
        for (const [level, message] of events) {
          db.prepare('INSERT INTO event_log(created_ts, level, message) VALUES (?, ?, ?)').run(nowSec(), level, message);
        }
      }
    }

    const up = db.prepare('UPDATE pets SET alive=?, hunger=?, energy=?, hygiene=?, mood=?, health=?, trust=? WHERE id=?');
    for (const p of pets) {
      up.run(p.alive, p.hunger, p.energy, p.hygiene, p.mood, p.health, p.trust, p.id);
    }

    db.prepare('UPDATE world SET last_tick_ts=?, tick_count=tick_count + ? WHERE id = 1').run(nowSec(), ticks);
    db.close();
    return ticks;
  }

  _modify(name, field, amount, message) {
    const db = this._db();
    this._world(db);
    const pet = db.prepare('SELECT * FROM pets WHERE name = ?').get(name);
    if (!pet) throw new Error(`unknown pet: ${name}`);
    if (!pet.alive) throw new Error(`${name} is no longer alive`);

    const val = clamp(pet[field] + amount);
    db.prepare(`UPDATE pets SET ${field} = ? WHERE id = ?`).run(val, pet.id);
    if (['hunger', 'hygiene', 'mood', 'energy'].includes(field)) {
      db.prepare('UPDATE pets SET health = MIN(100, health + 0.5) WHERE id = ?').run(pet.id);
    }
    db.prepare('INSERT INTO event_log(created_ts, level, message) VALUES (?, ?, ?)').run(nowSec(), 'info', message);
    db.close();
  }

  feed(name) { this._modify(name, 'hunger', 20, `Fed ${name}`); }
  clean(name) { this._modify(name, 'hygiene', 20, `Cleaned ${name}`); }

  play(name) {
    this._modify(name, 'mood', 16, `Played with ${name}`);
    this._modify(name, 'energy', -6, `${name} is a bit tired after play`);
  }

  rest(name) { this._modify(name, 'energy', 18, `${name} had a rest`); }

  checkin(note, score = 3) {
    const bounded = Math.max(1, Math.min(5, Number(score)));
    const db = this._db();
    this._world(db);
    db.prepare('INSERT INTO productivity_checkins(created_ts, note, score) VALUES (?, ?, ?)').run(nowSec(), note, bounded);
    const moodBoost = (bounded - 2) * 1.5;
    const trustBoost = (bounded - 2) * 1.0;
    db.prepare('UPDATE pets SET mood = MAX(0, MIN(100, mood + ?)), trust = MAX(0, MIN(100, trust + ?)) WHERE alive = 1')
      .run(moodBoost, trustBoost);
    db.close();
  }

  status() {
    this.applyElapsedTicks();
    const db = this._db();
    const world = this._world(db);
    const pets = this._pets(db);
    const events = db.prepare('SELECT level, message FROM event_log ORDER BY id DESC LIMIT 8').all();
    db.close();
    return { world, pets, events };
  }
}
