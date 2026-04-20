from __future__ import annotations

from tomogachi_terminal.sprites import (
    SPRITES,
    SPRITE_HEIGHT,
    SPRITE_WIDTH,
    get_all_species,
    get_frame,
    resolve_state,
)

STATES = ["idle", "happy", "sad", "sleeping", "sick", "dead"]


def test_resolve_state_priority():
    # Dead overrides everything
    assert resolve_state({"alive": 0, "energy": 10, "health": 10, "mood": 10}) == "dead"
    # Sleeping beats sick/sad/happy
    assert resolve_state({"alive": 1, "energy": 10, "health": 20, "mood": 10}) == "sleeping"
    # Sick beats sad/happy
    assert resolve_state({"alive": 1, "energy": 50, "health": 20, "mood": 10}) == "sick"
    # Sad beats happy (mood < 30 checked before > 70)
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 10}) == "sad"
    # Happy
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 80}) == "happy"
    # Idle is default
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 50}) == "idle"


def test_resolve_state_boundary_values():
    # energy exactly 20 is NOT sleeping (< 20)
    assert resolve_state({"alive": 1, "energy": 20, "health": 50, "mood": 50}) == "idle"
    # energy 19 IS sleeping
    assert resolve_state({"alive": 1, "energy": 19, "health": 50, "mood": 50}) == "sleeping"
    # health exactly 35 is NOT sick
    assert resolve_state({"alive": 1, "energy": 50, "health": 35, "mood": 50}) == "idle"
    # health 34 IS sick
    assert resolve_state({"alive": 1, "energy": 50, "health": 34, "mood": 50}) == "sick"
    # mood exactly 30 is NOT sad
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 30}) == "idle"
    # mood 29 IS sad
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 29}) == "sad"
    # mood exactly 70 is NOT happy (> 70)
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 70}) == "idle"
    # mood 71 IS happy
    assert resolve_state({"alive": 1, "energy": 50, "health": 50, "mood": 71}) == "happy"


def test_all_known_species_have_all_states():
    for species in get_all_species():
        for state in STATES:
            assert state in SPRITES[species], f"{species} missing state {state}"


def test_all_frames_uniform_dimensions():
    for species in get_all_species():
        for state in STATES:
            for i, frame in enumerate(SPRITES[species][state]):
                assert len(frame) == SPRITE_HEIGHT, (
                    f"{species}/{state}/frame{i}: height={len(frame)} != {SPRITE_HEIGHT}"
                )
                for j, line in enumerate(frame):
                    assert len(line) == SPRITE_WIDTH, (
                        f"{species}/{state}/frame{i}/line{j}: width={len(line)} != {SPRITE_WIDTH}"
                    )


def test_dead_state_single_frame():
    for species in get_all_species():
        assert len(SPRITES[species]["dead"]) == 1, (
            f"{species}/dead: expected 1 frame, got {len(SPRITES[species]['dead'])}"
        )


def test_non_dead_states_have_multiple_frames():
    for species in get_all_species():
        for state in STATES:
            if state == "dead":
                continue
            assert len(SPRITES[species][state]) >= 2, (
                f"{species}/{state}: expected >= 2 frames, got {len(SPRITES[species][state])}"
            )


def test_unknown_species_fallback():
    pet = {"species": "unicorn", "alive": 1, "energy": 50, "health": 50, "mood": 50}
    frame = get_frame(pet, 0)
    assert len(frame) == SPRITE_HEIGHT
    assert all(len(line) == SPRITE_WIDTH for line in frame)
    # Should use the "unknown" sprite
    unknown_idle = SPRITES["unknown"]["idle"][0]
    assert frame == unknown_idle


def test_frame_cycling():
    pet = {"species": "cat", "alive": 1, "energy": 50, "health": 50, "mood": 50}
    frame0 = get_frame(pet, 0)
    frame1 = get_frame(pet, 1)
    assert frame0 != frame1, "Frame 0 and frame 1 should differ for animation"
    # Cycling wraps around
    frame2 = get_frame(pet, 2)
    assert frame0 == frame2, "Frame 2 should wrap back to frame 0"


def test_get_all_species():
    species = get_all_species()
    assert "cat" in species
    assert "dog" in species
    assert "dragon" in species
    assert "unknown" in species
    assert len(species) == 9
