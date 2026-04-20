from __future__ import annotations

SPRITE_WIDTH = 20
SPRITE_HEIGHT = 7

def _f(s: str) -> list[str]:
    """Parse a raw string into a list of exactly SPRITE_HEIGHT padded strings."""
    lines = s.strip("\n").split("\n")
    while len(lines) < SPRITE_HEIGHT:
        lines.append("")
    return [line.ljust(SPRITE_WIDTH)[:SPRITE_WIDTH] for line in lines[:SPRITE_HEIGHT]]

SPRITES: dict[str, dict[str, list[list[str]]]] = {
    "cat": {
        "idle": [
            _f("\n  /\\_/\\\n ( o.o )\n  > ^ <\n /  |  \\__\n(___|___) )"),
            _f("\n  /\\_/\\\n ( o.o )\n  > ^ <\n /  |  \\\n(___|___)_/")
        ],
        "happy": [
            _f("   *\n  /\\_/\\   *\n ( ^.^ )\n  > ^ <\n /  |  \\__\n(___|___) )"),
            _f("\n   *      *\n  /\\_/\\\n ( ^.^ )\n  > ^ <\n /  |  \\__\n(___|___)_/")
        ],
        "sad": [
            _f("\n  /._.\\\n ( T.T )\n  > ^ <\n /  |  \\\n(___|___)--"),
            _f("\n  /._.\\\n ( T.T )\n  > ^ <\n /  |  \\\n(___|___)__")
        ],
        "sleeping": [
            _f("     Z\n    z\n  /\\_/\\\n ( -.- )\n  > ^ <\n(___|___)--"),
            _f("      Z\n     z\n  /\\_/\\\n ( =.= )\n  > ^ <\n(___|___)--")
        ],
        "sick": [
            _f("\n  /\\_/\\  ~\n ( @.@ )\n  > ~ <\n /  |  \\__\n(___|___) )"),
            _f("   ~\n  /\\_/\\\n ( x.x )\n  > ~ <\n /  |  \\__\n(___|___) )")
        ],
        "dead": [
            _f("   ( )\n  /\\|/\\\n ( x.x )\n  > ^ <\n /  |  \\\n(___|___)--")
        ]
    },
    "dog": {
        "idle": [
            _f("\n   .--.\n  /    \\\n | o  o |\n  \\  ~ /\n / |  | \\__\n(__|____) _)"),
            _f("\n   .--.\n  /    \\\n | o  o |\n  \\  ~ /\n / |  | \\__\n(__|____)  )")
        ],
        "happy": [
            _f("   *\n   .--.   *\n  /    \\\n | ^  ^ |\n  \\  v /\n / |  | \\__\n(__|____) _)"),
            _f("\n   *      *\n   .--.\n  /    \\\n | ^  ^ |\n  \\  v /\n / |  | \\__\n(__|____)  )")
        ],
        "sad": [
            _f("\n   .--.\n  /    \\\n | T  T |\n  \\  - /\n / |  | \\\n(__|____)--"),
            _f("\n   .--.\n  /    \\\n | T  T |\n  \\  - /\n / |  | \\\n(__|____)__")
        ],
        "sleeping": [
            _f("     Z\n    z\n   .--.\n  /    \\\n | -  - |\n  \\  ~ /\n(__|____)--"),
            _f("      Z\n     z\n   .--.\n  /    \\\n | =  = |\n  \\  ~ /\n(__|____)--")
        ],
        "sick": [
            _f("\n   .--.  ~\n  /    \\\n | @  @ |\n  \\  ~ /\n / |  | \\__\n(__|____) _)"),
            _f("   ~\n   .--.\n  /    \\\n | x  x |\n  \\  ~ /\n / |  | \\__\n(__|____) _)")
        ],
        "dead": [
            _f("   ( )\n   .--.\n  /    \\\n | x  x |\n  \\  - /\n / |  | \\\n(__|____)--")
        ]
    },
    "fox": {
        "idle": [
            _f("\n  /\\_/\\\n ( o_o )\n /     \\\n( (   ) )\n_\\_|_|_/___==3"),
            _f("\n  /\\_/\\\n ( o_o )\n /     \\\n( (   ) )\n_\\_|_|_/__==3 ")
        ],
        "happy": [
            _f("   *\n  /\\_/\\   *\n ( ^_^ )\n /     \\\n( (   ) )\n_\\_|_|_/___==3"),
            _f("\n   *      *\n  /\\_/\\\n ( ^_^ )\n /     \\\n( (   ) )\n_\\_|_|_/__==3 ")
        ],
        "sad": [
            _f("\n  /._.\\\n ( T_T )\n /     \\\n( (   ) )\n_\\_|_|_/__---"),
            _f("\n  /._.\\\n ( T_T )\n /     \\\n( (   ) )\n_\\_|_|_/____ ")
        ],
        "sleeping": [
            _f("     Z\n    z\n  /\\_/\\\n ( -_- )\n /     \\\n_\\_|_|_/__---"),
            _f("      Z\n     z\n  /\\_/\\\n ( =_= )\n /     \\\n_\\_|_|_/__---")
        ],
        "sick": [
            _f("\n  /\\_/\\  ~\n ( @_@ )\n /     \\\n( (   ) )\n_\\_|_|_/___==3"),
            _f("   ~\n  /\\_/\\\n ( x_x )\n /     \\\n( (   ) )\n_\\_|_|_/___==3")
        ],
        "dead": [
            _f("   ( )\n  /\\|/\\\n ( x_x )\n /     \\\n( (   ) )\n_\\_|_|_/__---")
        ]
    },
    "owl": {
        "idle": [
            _f("\n  /\\___/\\\n (  o_o  )\n  >  v  <\n (       )\n --m---m--"),
            _f("\n  /\\___/\\\n (  O_O  )\n  >  v  <\n (       )\n --m---m--")
        ],
        "happy": [
            _f("   *\n  /\\___/\\ *\n (  ^_^  )\n  >  v  <\n (       )\n --m---m--"),
            _f("\n   *     *\n  /\\___/\\\n (  ^_^  )\n  >  v  <\n (       )\n --m---m--")
        ],
        "sad": [
            _f("\n  /\\___/\\\n (  T_T  )\n  >  -  <\n (       )\n --m---m--"),
            _f("\n  /\\___/\\\n (  t_t  )\n  >  -  <\n (       )\n --m---m--")
        ],
        "sleeping": [
            _f("     Z\n    z\n  /\\___/\\\n (  -_-  )\n  >  v  <\n --m---m--"),
            _f("      Z\n     z\n  /\\___/\\\n (  =_=  )\n  >  v  <\n --m---m--")
        ],
        "sick": [
            _f("\n  /\\___/\\ ~\n (  @_@  )\n  >  ~  <\n (       )\n --m---m--"),
            _f("   ~\n  /\\___/\\\n (  x_x  )\n  >  ~  <\n (       )\n --m---m--")
        ],
        "dead": [
            _f("   ( )\n  /\\___/\\\n (  x_x  )\n  >  -  <\n (       )\n --m---m--")
        ]
    },
    "blob": {
        "idle": [
            _f("\n   .--.\n  /    \\\n | o  o |\n  \\____/"),
            _f("\n\n  .----.\n /      \\\n| o    o |\n \\______/")
        ],
        "happy": [
            _f("   *\n   .--.   *\n  /    \\\n | ^  ^ |\n  \\____/"),
            _f("\n   *      *\n  .----.\n /      \\\n| ^    ^ |\n \\______/")
        ],
        "sad": [
            _f("\n   .--.\n  /    \\\n | T  T |\n  \\____/"),
            _f("\n\n  .----.\n /      \\\n| T    T |\n \\______/")
        ],
        "sleeping": [
            _f("     Z\n    z\n   .--.\n  /    \\\n | -  - |\n  \\____/"),
            _f("      Z\n     z\n  .----.\n /      \\\n| =    = |\n \\______/")
        ],
        "sick": [
            _f("\n   .--.  ~\n  /    \\\n | @  @ |\n  \\____/"),
            _f("   ~\n  .----.\n /      \\\n| x    x |\n \\______/")
        ],
        "dead": [
            _f("   ( )\n   .--.\n  /    \\\n | x  x |\n  \\____/")
        ]
    },
    "fish": {
        "idle": [
            _f("\n      O\n    o   |\\\n       /  \\\n  ><> ( o  ) \\\n       \\__/  /\n        |/"),
            _f("\n       O\n     o   |\\\n       /  \\\n  ><> ( o  )/\n       \\__/ \\\n        |/")
        ],
        "happy": [
            _f("   *  O\n    o   |\\  *\n       /  \\\n  ><> ( ^  ) \\\n       \\__/  /\n        |/"),
            _f("\n   *   O   *\n     o   |\\\n       /  \\\n  ><> ( ^  )/\n       \\__/ \\\n        |/")
        ],
        "sad": [
            _f("\n      O\n    o   |\\\n       /  \\\n  ><> ( T  ) \\\n       \\__/  /\n        |/"),
            _f("\n       O\n     o   |\\\n       /  \\\n  ><> ( T  )/\n       \\__/ \\\n        |/")
        ],
        "sleeping": [
            _f("      Z\n     z   |\\\n       /  \\\n  ><> ( -  ) \\\n       \\__/  /\n        |/"),
            _f("       Z\n      z  |\\\n       /  \\\n  ><> ( =  )/\n       \\__/ \\\n        |/")
        ],
        "sick": [
            _f("\n      O  ~\n    o   |\\\n       /  \\\n  ><> ( @  ) \\\n       \\__/  /\n        |/"),
            _f("   ~\n       O\n     o   |\\\n       /  \\\n  ><> ( x  )/\n       \\__/ \\\n        |/")
        ],
        "dead": [
            _f("    ( )\n         |\\\n       /  \\\n  ><> ( x  ) \\\n       \\__/  /\n        |/")
        ]
    },
    "bunny": {
        "idle": [
            _f("\n   (\\_/)\n   (o.o)\n  /     \\\n ( (   ) )\n(__(___)__)&"),
            _f("\n   (\\ /)\n   (o.o)\n  /     \\\n ( (   ) )\n(__(___)__)&")
        ],
        "happy": [
            _f("   *\n   (\\_/)  *\n   (^.^)\n  /     \\\n ( (   ) )\n(__(___)__)&"),
            _f("\n   *      *\n   (\\ /)\n   (^.^)\n  /     \\\n ( (   ) )\n(__(___)__)&")
        ],
        "sad": [
            _f("\n   /\\_/\\\n   (T.T)\n  /     \\\n ( (   ) )\n(__(___)__)_"),
            _f("\n   /\\ /\\\n   (T.T)\n  /     \\\n ( (   ) )\n(__(___)__)_")
        ],
        "sleeping": [
            _f("     Z\n    z\n   (\\_/)\n   (-.-)\n  /     \\\n(__(___)__)_"),
            _f("      Z\n     z\n   (\\ /)\n   (=.=)\n  /     \\\n(__(___)__)_")
        ],
        "sick": [
            _f("\n   (\\_/) ~\n   (@.@)\n  /     \\\n ( (   ) )\n(__(___)__)&"),
            _f("   ~\n   (\\ /)\n   (x.x)\n  /     \\\n ( (   ) )\n(__(___)__)&")
        ],
        "dead": [
            _f("   ( )\n   (\\_/)\n   (x.x)\n  /     \\\n ( (   ) )\n(__(___)__)_")
        ]
    },
    "dragon": {
        "idle": [
            _f("\n   |\\___/|\n   ) o_o (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/->"),
            _f("\n   |\\___/|\n   ) o_o (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/- >")
        ],
        "happy": [
            _f("   *\n   |\\___/|*\n   ) ^_^ (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/->"),
            _f("\n   *      *\n   |\\___/|\n   ) ^_^ (\n  =\\  ^  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/- >")
        ],
        "sad": [
            _f("\n   /\\___/\\\n   ) T_T (\n  =\\  -  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/--"),
            _f("\n   /\\___/\\\n   ) T_T (\n  =\\  -  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/-- ")
        ],
        "sleeping": [
            _f("     Z\n    z\n   |\\___/|\n   ) -_- (\n  =\\  -  /=\n   /     \\\n   \\_\\_|_/_/--"),
            _f("      Z\n     z\n   |\\___/|\n   ) =_= (\n  =\\  -  /=\n   /     \\\n   \\_\\_|_/_/--")
        ],
        "sick": [
            _f("\n   |\\___/|~\n   ) @_@ (\n  =\\  ~  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/->"),
            _f("   ~\n   |\\___/|\n   ) x_x (\n  =\\  ~  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/- >")
        ],
        "dead": [
            _f("   ( )\n   /\\___/\\\n   ) x_x (\n  =\\  -  /=\n \\~ )   ( ~/\n   /     \\\n   \\_\\_|_/_/--")
        ]
    },
    "unknown": {
        "idle": [
            _f("\n   +----+\n   |  ? |\n   |    |\n   +----+"),
            _f("\n   +----+\n   | ?  |\n   |    |\n   +----+")
        ],
        "happy": [
            _f("   *\n   +----+ *\n   | ^?^|\n   |    |\n   +----+"),
            _f("\n   *      *\n   +----+\n   | ^?^|\n   |    |\n   +----+")
        ],
        "sad": [
            _f("\n   +----+\n   | T?T|\n   |    |\n   +----+"),
            _f("\n   +----+\n   | t?t|\n   |    |\n   +----+")
        ],
        "sleeping": [
            _f("     Z\n    z\n   +----+\n   | -?-|\n   +----+"),
            _f("      Z\n     z\n   +----+\n   | =?=|\n   +----+")
        ],
        "sick": [
            _f("\n   +----+ ~\n   | @?@|\n   |    |\n   +----+"),
            _f("   ~\n   +----+\n   | x?x|\n   |    |\n   +----+")
        ],
        "dead": [
            _f("   ( )\n   +----+\n   | x?x|\n   |    |\n   +----+")
        ]
    }
}

def resolve_state(pet: dict) -> str:
    """Resolve the visual state based on pet's current stats."""
    if pet.get("alive", 1) == 0:
        return "dead"
    if pet.get("energy", 100) < 20:
        return "sleeping"
    if pet.get("health", 100) < 35:
        return "sick"
    if pet.get("mood", 50) < 30:
        return "sad"
    if pet.get("mood", 50) > 70:
        return "happy"
    return "idle"

def get_frame(pet: dict, frame_tick: int) -> list[str]:
    """Retrieve the appropriate frame for a pet based on state and tick."""
    species = pet.get("species", "unknown").lower()
    if species not in SPRITES:
        species = "unknown"
        
    state = resolve_state(pet)
    
    # fallback to idle if state somehow missing
    frames = SPRITES.get(species, {}).get(state, SPRITES.get(species, {}).get("idle", []))
    
    if not frames:
        return ["".ljust(SPRITE_WIDTH) for _ in range(SPRITE_HEIGHT)]
        
    idx = frame_tick % len(frames)
    return frames[idx]

def get_all_species() -> list[str]:
    """Return a list of all supported species."""
    return list(SPRITES.keys())
