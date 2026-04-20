export const SPRITE_WIDTH = 20;
export const SPRITE_HEIGHT = 7;

function f(s) {
  const lines = s.replace(/^\n/, '').split('\n');
  while (lines.length < SPRITE_HEIGHT) lines.push('');
  return lines.slice(0, SPRITE_HEIGHT).map(l => l.padEnd(SPRITE_WIDTH).slice(0, SPRITE_WIDTH));
}

export const SPRITES = {
  cat: {
    idle: [
      f("\n  /\\_/\\\n ( o.o )\n  > ^ <\n /  |  \\__\n(___|___) )"),
      f("\n  /\\_/\\\n ( o.o )\n  > ^ <\n /  |  \\\n(___|___)_/")
    ],
    happy: [
      f("   *\n  /\\_/\\   *\n ( ^.^ )\n  > ^ <\n /  |  \\__\n(___|___) )"),
      f("\n   *      *\n  /\\_/\\\n ( ^.^ )\n  > ^ <\n /  |  \\__\n(___|___)_/")
    ],
    sad: [
      f("\n  /._.\\\n ( T.T )\n  > ^ <\n /  |  \\\n(___|___)--"),
      f("\n  /._.\\\n ( T.T )\n  > ^ <\n /  |  \\\n(___|___)__")
    ],
    sleeping: [
      f("     Z\n    z\n  /\\_/\\\n ( -.- )\n  > ^ <\n(___|___)--"),
      f("      Z\n     z\n  /\\_/\\\n ( =.= )\n  > ^ <\n(___|___)--")
    ],
    sick: [
      f("\n  /\\_/\\  ~\n ( @.@ )\n  > ~ <\n /  |  \\__\n(___|___) )"),
      f("   ~\n  /\\_/\\\n ( x.x )\n  > ~ <\n /  |  \\__\n(___|___) )")
    ],
    dead: [
      f("   ( )\n  /\\|/\\\n ( x.x )\n  > ^ <\n /  |  \\\n(___|___)--")
    ]
  },
  dog: {
    idle: [
      f("\n   .--.\n  /    \\\n | o  o |\n  \\  ~ /\n / |  | \\__\n(__|____) _)"),
      f("\n   .--.\n  /    \\\n | o  o |\n  \\  ~ /\n / |  | \\__\n(__|____)  )")
    ],
    happy: [
      f("   *\n   .--.   *\n  /    \\\n | ^  ^ |\n  \\  v /\n / |  | \\__\n(__|____) _)"),
      f("\n   *      *\n   .--.\n  /    \\\n | ^  ^ |\n  \\  v /\n / |  | \\__\n(__|____)  )")
    ],
    sad: [
      f("\n   .--.\n  /    \\\n | T  T |\n  \\  - /\n / |  | \\\n(__|____)--"),
      f("\n   .--.\n  /    \\\n | T  T |\n  \\  - /\n / |  | \\\n(__|____)__")
    ],
    sleeping: [
      f("     Z\n    z\n   .--.\n  /    \\\n | -  - |\n  \\  ~ /\n(__|____)--"),
      f("      Z\n     z\n   .--.\n  /    \\\n | =  = |\n  \\  ~ /\n(__|____)--")
    ],
    sick: [
      f("\n   .--.  ~\n  /    \\\n | @  @ |\n  \\  ~ /\n / |  | \\__\n(__|____) _)"),
      f("   ~\n   .--.\n  /    \\\n | x  x |\n  \\  ~ /\n / |  | \\__\n(__|____) _)")
    ],
    dead: [
      f("   ( )\n   .--.\n  /    \\\n | x  x |\n  \\  - /\n / |  | \\\n(__|____)--")
    ]
  },
  fox: {
    idle: [
      f("\n  /\\_/\\\n ( o_o )\n /     \\\n( (   ) )\n_\\_|_|_/___==3"),
      f("\n  /\\_/\\\n ( o_o )\n /     \\\n( (   ) )\n_\\_|_|_/__==3 ")
    ],
    happy: [
      f("   *\n  /\\_/\\   *\n ( ^_^ )\n /     \\\n( (   ) )\n_\\_|_|_/___==3"),
      f("\n   *      *\n  /\\_/\\\n ( ^_^ )\n /     \\\n( (   ) )\n_\\_|_|_/__==3 ")
    ],
    sad: [
      f("\n  /._.\\\n ( T_T )\n /     \\\n( (   ) )\n_\\_|_|_/__---"),
      f("\n  /._.\\\n ( T_T )\n /     \\\n( (   ) )\n_\\_|_|_/____ ")
    ],
    sleeping: [
      f("     Z\n    z\n  /\\_/\\\n ( -_- )\n /     \\\n_\\_|_|_/__---"),
      f("      Z\n     z\n  /\\_/\\\n ( =_= )\n /     \\\n_\\_|_|_/__---")
    ],
    sick: [
      f("\n  /\\_/\\  ~\n ( @_@ )\n /     \\\n( (   ) )\n_\\_|_|_/___==3"),
      f("   ~\n  /\\_/\\\n ( x_x )\n /     \\\n( (   ) )\n_\\_|_|_/___==3")
    ],
    dead: [
      f("   ( )\n  /\\|/\\\n ( x_x )\n /     \\\n( (   ) )\n_\\_|_|_/__---")
    ]
  },
  owl: {
    idle: [
      f("\n  /\\___/\\\n (  o_o  )\n  >  v  <\n (       )\n --m---m--"),
      f("\n  /\\___/\\\n (  O_O  )\n  >  v  <\n (       )\n --m---m--")
    ],
    happy: [
      f("   *\n  /\\___/\\ *\n (  ^_^  )\n  >  v  <\n (       )\n --m---m--"),
      f("\n   *     *\n  /\\___/\\\n (  ^_^  )\n  >  v  <\n (       )\n --m---m--")
    ],
    sad: [
      f("\n  /\\___/\\\n (  T_T  )\n  >  -  <\n (       )\n --m---m--"),
      f("\n  /\\___/\\\n (  t_t  )\n  >  -  <\n (       )\n --m---m--")
    ],
    sleeping: [
      f("     Z\n    z\n  /\\___/\\\n (  -_-  )\n  >  v  <\n --m---m--"),
      f("      Z\n     z\n  /\\___/\\\n (  =_=  )\n  >  v  <\n --m---m--")
    ],
    sick: [
      f("\n  /\\___/\\ ~\n (  @_@  )\n  >  ~  <\n (       )\n --m---m--"),
      f("   ~\n  /\\___/\\\n (  x_x  )\n  >  ~  <\n (       )\n --m---m--")
    ],
    dead: [
      f("   ( )\n  /\\___/\\\n (  x_x  )\n  >  -  <\n (       )\n --m---m--")
    ]
  },
  blob: {
    idle: [
      f("\n   .--.\n  /    \\\n | o  o |\n  \\____/"),
      f("\n\n  .----.\n /      \\\n| o    o |\n \\______/")
    ],
    happy: [
      f("   *\n   .--.   *\n  /    \\\n | ^  ^ |\n  \\____/"),
      f("\n   *      *\n  .----.\n /      \\\n| ^    ^ |\n \\______/")
    ],
    sad: [
      f("\n   .--.\n  /    \\\n | T  T |\n  \\____/"),
      f("\n\n  .----.\n /      \\\n| T    T |\n \\______/")
    ],
    sleeping: [
      f("     Z\n    z\n   .--.\n  /    \\\n | -  - |\n  \\____/"),
      f("      Z\n     z\n  .----.\n /      \\\n| =    = |\n \\______/")
    ],
    sick: [
      f("\n   .--.  ~\n  /    \\\n | @  @ |\n  \\____/"),
      f("   ~\n  .----.\n /      \\\n| x    x |\n \\______/")
    ],
    dead: [
      f("   ( )\n   .--.\n  /    \\\n | x  x |\n  \\____/")
    ]
  },
  fish: {
    idle: [
      f("\n      O\n    o   |\\\n       /  \\\n  ><> ( o  ) \\\n       \\__/  /\n        |/"),
      f("\n       O\n     o   |\\\n       /  \\\n  ><> ( o  )/\n       \\__/ \\\n        |/")
    ],
    happy: [
      f("   *  O\n    o   |\\  *\n       /  \\\n  ><> ( ^  ) \\\n       \\__/  /\n        |/"),
      f("\n   *   O   *\n     o   |\\\n       /  \\\n  ><> ( ^  )/\n       \\__/ \\\n        |/")
    ],
    sad: [
      f("\n      O\n    o   |\\\n       /  \\\n  ><> ( T  ) \\\n       \\__/  /\n        |/"),
      f("\n       O\n     o   |\\\n       /  \\\n  ><> ( T  )/\n       \\__/ \\\n        |/")
    ],
    sleeping: [
      f("      Z\n     z   |\\\n       /  \\\n  ><> ( -  ) \\\n       \\__/  /\n        |/"),
      f("       Z\n      z  |\\\n       /  \\\n  ><> ( =  )/\n       \\__/ \\\n        |/")
    ],
    sick: [
      f("\n      O  ~\n    o   |\\\n       /  \\\n  ><> ( @  ) \\\n       \\__/  /\n        |/"),
      f("   ~\n       O\n     o   |\\\n       /  \\\n  ><> ( x  )/\n       \\__/ \\\n        |/")
    ],
    dead: [
      f("    ( )\n         |\\\n       /  \\\n  ><> ( x  ) \\\n       \\__/  /\n        |/")
    ]
  },
  bunny: {
    idle: [
      f("\n   (\\_/)\n   (o.o)\n  /     \\\n ( (   ) )\n(__(___)__)&"),
      f("\n   (\\ /)\n   (o.o)\n  /     \\\n ( (   ) )\n(__(___)__)&")
    ],
    happy: [
      f("   *\n   (\\_/)  *\n   (^.^)\n  /     \\\n ( (   ) )\n(__(___)__)&"),
      f("\n   *      *\n   (\\ /)\n   (^.^)\n  /     \\\n ( (   ) )\n(__(___)__)&")
    ],
    sad: [
      f("\n   /\\_/\\\n   (T.T)\n  /     \\\n ( (   ) )\n(__(___)__)_"),
      f("\n   /\\ /\\\n   (T.T)\n  /     \\\n ( (   ) )\n(__(___)__)_")
    ],
    sleeping: [
      f("     Z\n    z\n   (\\_/)\n   (-.-)\n  /     \\\n(__(___)__)_"),
      f("      Z\n     z\n   (\\ /)\n   (=.=)\n  /     \\\n(__(___)__)_")
    ],
    sick: [
      f("\n   (\\_/) ~\n   (@.@)\n  /     \\\n ( (   ) )\n(__(___)__)&"),
      f("   ~\n   (\\ /)\n   (x.x)\n  /     \\\n ( (   ) )\n(__(___)__)&")
    ],
    dead: [
      f("   ( )\n   (\\_/)\n   (x.x)\n  /     \\\n ( (   ) )\n(__(___)__)_")
    ]
  },
  dragon: {
    idle: [
      f("\n   |\\___/|\n   ) o_o (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/->"),
      f("\n   |\\___/|\n   ) o_o (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/- >")
    ],
    happy: [
      f("   *\n   |\\___/|*\n   ) ^_^ (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/->"),
      f("\n   *      *\n   |\\___/|\n   ) ^_^ (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/- >")
    ],
    sad: [
      f("\n   /\\___/\\\n   ) T_T (\n  =\\  -  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/--"),
      f("\n   /\\___/\\\n   ) T_T (\n  =\\  -  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/-- ")
    ],
    sleeping: [
      f("     Z\n    z\n   |\\___/|\n   ) -_- (\n  =\\  -  /=\n   /     \\\n   \\_\\_|_/_/--"),
      f("      Z\n     z\n   |\\___/|\n   ) =_= (\n  =\\  -  /=\n   /     \\\n   \\_\\_|_/_/--")
    ],
    sick: [
      f("\n   |\\___/|~\n   ) @_@ (\n  =\\  ~  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/->"),
      f("   ~\n   |\\___/|\n   ) x_x (\n  =\\  ~  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/- >")
    ],
    dead: [
      f("   ( )\n   /\\___/\\\n   ) x_x (\n  =\\  -  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/--")
    ]
  },
  unknown: {
    idle: [
      f("\n   +----+\n   |  ? |\n   |    |\n   +----+"),
      f("\n   +----+\n   | ?  |\n   |    |\n   +----+")
    ],
    happy: [
      f("   *\n   +----+ *\n   | ^?^|\n   |    |\n   +----+"),
      f("\n   *      *\n   +----+\n   | ^?^|\n   |    |\n   +----+")
    ],
    sad: [
      f("\n   +----+\n   | T?T|\n   |    |\n   +----+"),
      f("\n   +----+\n   | t?t|\n   |    |\n   +----+")
    ],
    sleeping: [
      f("     Z\n    z\n   +----+\n   | -?-|\n   +----+"),
      f("      Z\n     z\n   +----+\n   | =?=|\n   +----+")
    ],
    sick: [
      f("\n   +----+ ~\n   | @?@|\n   |    |\n   +----+"),
      f("   ~\n   +----+\n   | x?x|\n   |    |\n   +----+")
    ],
    dead: [
      f("   ( )\n   +----+\n   | x?x|\n   |    |\n   +----+")
    ]
  }
};

export function resolveState(pet) {
  if ((pet.alive ?? 1) === 0) return 'dead';
  if ((pet.energy ?? 100) < 20) return 'sleeping';
  if ((pet.health ?? 100) < 35) return 'sick';
  if ((pet.mood ?? 50) < 30) return 'sad';
  if ((pet.mood ?? 50) > 70) return 'happy';
  return 'idle';
}

export function getFrame(pet, frameTick) {
  let species = (pet.species ?? 'unknown').toLowerCase();
  if (!(species in SPRITES)) species = 'unknown';

  const state = resolveState(pet);
  const speciesSprites = SPRITES[species] ?? {};
  const frames = speciesSprites[state] ?? speciesSprites.idle ?? [];

  if (!frames.length) {
    return Array.from({ length: SPRITE_HEIGHT }, () => ''.padEnd(SPRITE_WIDTH));
  }

  const idx = frameTick % frames.length;
  return frames[idx];
}

export function getAllSpecies() {
  return Object.keys(SPRITES);
}
