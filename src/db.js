import fs from 'node:fs';
import path from 'node:path';
import { DatabaseSync } from 'node:sqlite';

export const SCHEMA_VERSION = 1;
const BUSY_TIMEOUT_MS = 5000;

export function connect(dbPath) {
  fs.mkdirSync(path.dirname(dbPath), { recursive: true });
  const db = new DatabaseSync(dbPath, { timeout: BUSY_TIMEOUT_MS });
  db.exec('PRAGMA foreign_keys = ON;');
  migrate(db);
  return db;
}

function getMeta(db, key) {
  const row = db.prepare('SELECT value FROM meta WHERE key = ?').get(key);
  return row ? row.value : null;
}

export function migrate(db) {
  db.exec(`
    CREATE TABLE IF NOT EXISTS meta (
      key TEXT PRIMARY KEY,
      value TEXT NOT NULL
    );
  `);

  const current = Number(getMeta(db, 'schema_version') || 0);
  let changed = current !== SCHEMA_VERSION;

  if (current < 1) {
    db.exec(`
      CREATE TABLE IF NOT EXISTS world (
        id INTEGER PRIMARY KEY CHECK (id = 1),
        mode TEXT NOT NULL,
        rng_seed INTEGER NOT NULL,
        tick_seconds INTEGER NOT NULL,
        last_tick_ts INTEGER NOT NULL,
        tick_count INTEGER NOT NULL DEFAULT 0
      );

      CREATE TABLE IF NOT EXISTS pets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        species TEXT NOT NULL,
        alive INTEGER NOT NULL DEFAULT 1,
        hunger REAL NOT NULL,
        energy REAL NOT NULL,
        hygiene REAL NOT NULL,
        mood REAL NOT NULL,
        health REAL NOT NULL,
        trust REAL NOT NULL
      );

      CREATE TABLE IF NOT EXISTS event_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_ts INTEGER NOT NULL,
        level TEXT NOT NULL,
        message TEXT NOT NULL
      );

      CREATE TABLE IF NOT EXISTS productivity_checkins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        created_ts INTEGER NOT NULL,
        note TEXT NOT NULL,
        score INTEGER NOT NULL
      );
    `);
  }

  if (changed) {
    db.prepare('INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)').run('schema_version', String(SCHEMA_VERSION));
  }
}
