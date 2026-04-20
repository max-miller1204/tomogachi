export const MODES = {
  relaxed: {
    hungerDecay: 1.3,
    hygieneDecay: 1.0,
    moodDecay: 0.9,
    energyDecay: 0.8,
    healthRecovery: 0.4,
    autoCare: true,
    permadeath: false
  },
  hardcore: {
    hungerDecay: 2.0,
    hygieneDecay: 1.6,
    moodDecay: 1.5,
    energyDecay: 1.2,
    healthRecovery: 0.1,
    autoCare: false,
    permadeath: true
  }
};

export const clamp = (v, lo = 0, hi = 100) => Math.max(lo, Math.min(hi, v));

function seededRandom(seed) {
  let x = (seed >>> 0) || 1;
  return () => {
    x ^= x << 13;
    x ^= x >>> 17;
    x ^= x << 5;
    return ((x >>> 0) / 4294967296);
  };
}

export function tickPet(pet, mode, seed, peers) {
  const cfg = MODES[mode];
  const rand = seededRandom(seed + pet.id * 101);
  const events = [];

  if (!pet.alive) return events;

  pet.hunger = clamp(pet.hunger - cfg.hungerDecay);
  pet.hygiene = clamp(pet.hygiene - cfg.hygieneDecay);
  pet.mood = clamp(pet.mood - cfg.moodDecay);
  pet.energy = clamp(pet.energy - cfg.energyDecay);

  if (pet.hunger < 25 || pet.hygiene < 20) pet.health = clamp(pet.health - 1.0);
  else pet.health = clamp(pet.health + cfg.healthRecovery);

  if (cfg.autoCare) {
    if (pet.hunger < 15) {
      pet.hunger = clamp(pet.hunger + 8);
      events.push(['info', `Helper fed ${pet.name}`]);
    }
    if (pet.hygiene < 12) {
      pet.hygiene = clamp(pet.hygiene + 8);
      events.push(['info', `Helper cleaned ${pet.name}`]);
    }
  }

  if (pet.health < 35) events.push(['warn', `${pet.name} looks sick soon; intervene.`]);

  if (pet.health < 30) {
    for (const peer of peers) {
      if (!peer.alive || peer.id === pet.id) continue;
      if (rand() < 0.06) {
        peer.health = clamp(peer.health - 2.0);
        events.push(['warn', `${pet.name} infected ${peer.name}`]);
      }
    }
  }

  if (peers.length > 1 && rand() < 0.05 && pet.mood < 40) {
    const options = peers.filter((p) => p.id !== pet.id && p.alive);
    if (options.length > 0) {
      const idx = Math.floor(rand() * options.length);
      const target = options[idx];
      target.mood = clamp(target.mood - 2.5);
      pet.trust = clamp(pet.trust - 1.5);
      events.push(['warn', `${pet.name} fought with ${target.name}`]);
    }
  }

  if (pet.health <= 0 && cfg.permadeath) {
    pet.alive = 0;
    events.push(['error', `${pet.name} has died (hardcore permadeath).`]);
  }

  return events;
}
