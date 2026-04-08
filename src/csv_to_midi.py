"""
Plant L-System CSV → MIDI Converter
=====================================
Converts a plant L-system CSV (output of lsystem_to_csv.py) into a MIDI file
that embodies the hierarchical, self-similar structure of the plant.

Musical Design Philosophy
--------------------------
The tree structure is traversed depth-first (DFS), so you "grow through" the
plant in the same order it branches: trunk first, then each sub-branch fully
explored before returning to the next sibling. This creates nested phrase
structures that mirror the plant's self-similarity.

Hierarchy is encoded via:
  - Depth level  → pitch register (trunk = low bass, leaves = high treble)
  - Depth group  → MIDI track & instrument (bass → strings → flute → piccolo)
  - DFS order    → time (when a branch appears in the exploration = when it sounds)
  - Branching factor → velocity accent (structural downbeats)
  - Leaf nodes   → short, quiet grace-note-like figures
  - Angle        → pitch class within a scale (direction = melodic character)

Scale choices:  pentatonic_minor, natural_minor, pentatonic_major, chromatic
                (pentatonic_minor gives an organic, non-dissonant ambient texture)

Usage
------
    python csv_to_midi.py                          # converts fern.csv → fern.mid
    python csv_to_midi.py sunflower.csv            # converts sunflower.csv
    python csv_to_midi.py fern.csv --bpm 72 --scale natural_minor --root 45
    python csv_to_midi.py fern.csv --list-scales   # show available scales
"""

import csv
import sys
import argparse
from collections import defaultdict
import mido
from mido import MidiFile, MidiTrack, Message, MetaMessage


# ─────────────────────────────────────────────────────────────────
# SCALE DEFINITIONS  (intervals in semitones from root)
# ─────────────────────────────────────────────────────────────────

SCALES = {
    "pentatonic_minor": [0, 3, 5, 7, 10],
    "pentatonic_major": [0, 2, 4, 7, 9],
    "natural_minor":    [0, 2, 3, 5, 7, 8, 10],
    "dorian":           [0, 2, 3, 5, 7, 9, 10],
    "chromatic":        list(range(12)),
}

# ─────────────────────────────────────────────────────────────────
# TRACK / INSTRUMENT LAYOUT  (by depth group)
# ─────────────────────────────────────────────────────────────────
# General MIDI program numbers (0-indexed)
DEPTH_GROUPS = [
    # (label,          max_depth, GM program,  MIDI channel)
    ("trunk",          0,         32,           0),   # Acoustic Bass
    ("main-branch",    2,         42,           1),   # Cello
    ("sub-branch",     4,         41,           2),   # Viola
    ("fine-branch",    6,         40,           3),   # Violin
    ("leaf-tips",      999,       73,           4),   # Flute
]

def depth_to_group(depth: int) -> int:
    for idx, (_, max_d, _, _) in enumerate(DEPTH_GROUPS):
        if depth <= max_d:
            return idx
    return len(DEPTH_GROUPS) - 1


# ─────────────────────────────────────────────────────────────────
# CSV LOADING
# ─────────────────────────────────────────────────────────────────

def load_csv(filepath: str) -> list[dict]:
    segments = []
    with open(filepath, newline="") as f:
        for row in csv.DictReader(f):
            segments.append({
                "segment_id":        int(row["segment_id"]),
                "parent_id":         int(row["parent_id"]),
                "depth":             int(row["depth"]),
                "angle_deg":         float(row["angle_deg"]),
                "x":                 float(row.get("x", 0)),
                "y":                 float(row.get("y", 0)),
                "branching_factor":  int(row["branching_factor"]),
                "is_leaf":           int(row["is_leaf"]),
                "music_pitch_class": int(row["music_pitch_class"]),
                "music_register":    int(row["music_register"]),
                "music_duration_unit": float(row["music_duration_unit"]),
                "music_velocity":    int(row["music_velocity"]),
                "music_accent":      int(row["music_accent"]),
            })
    return segments


# ─────────────────────────────────────────────────────────────────
# TREE CONSTRUCTION
# ─────────────────────────────────────────────────────────────────

def build_tree(segments: list[dict]) -> tuple[dict, dict, int]:
    """
    Return (seg_by_id, children_map, root_id).

    Handles two root conventions:
      - parent_id == -1  (standard L-system plants)
      - no -1 parent     (e.g. sunflower phyllotaxis, where segment 1 is self-parented)
        → root is the segment not referenced as a child by any other segment
    """
    seg_by_id = {s["segment_id"]: s for s in segments}
    children: dict[int, list[int]] = defaultdict(list)
    root_id = None

    for s in segments:
        if s["parent_id"] < 0:
            root_id = s["segment_id"]
        elif s["parent_id"] != s["segment_id"]:
            # Skip self-references (sunflower root pattern)
            children[s["parent_id"]].append(s["segment_id"])

    # If no explicit root, find the segment whose ID never appears as a child
    if root_id is None:
        all_children = {cid for cids in children.values() for cid in cids}
        candidates = [s["segment_id"] for s in segments
                      if s["segment_id"] not in all_children]
        root_id = min(candidates) if candidates else segments[0]["segment_id"]

    # Preserve original CSV order for children (deterministic)
    for pid in children:
        children[pid].sort()

    return seg_by_id, children, root_id


def dfs_traversal(seg_by_id: dict, children: dict, root_id: int) -> list[int]:
    """Return segment IDs in depth-first order (pre-order)."""
    order = []

    def _dfs(sid: int):
        order.append(sid)
        for child_id in children.get(sid, []):
            _dfs(child_id)

    _dfs(root_id)
    return order


# ─────────────────────────────────────────────────────────────────
# PITCH MAPPING
# ─────────────────────────────────────────────────────────────────

def pitch_to_midi(pitch_class: int, register: int, scale: list[int], root: int) -> int:
    """
    Map (pitch_class 0-11, register 1-7) → MIDI note number.

    pitch_class selects a scale degree; register selects the octave.
    root is the MIDI note for pitch_class=0, register=1.
    """
    scale_idx = pitch_class % len(scale)
    semitone_offset = scale[scale_idx]
    midi_note = root + (register - 1) * 12 + semitone_offset
    return max(0, min(127, midi_note))


# ─────────────────────────────────────────────────────────────────
# MAIN CONVERSION
# ─────────────────────────────────────────────────────────────────

def csv_to_midi(
    input_csv: str,
    output_midi: str,
    bpm: int = 90,
    ticks_per_beat: int = 480,
    time_scale: float = 0.5,
    scale_name: str = "pentatonic_minor",
    root_note: int = 40,         # E2 — earthy root
) -> None:
    """
    Convert an L-system plant CSV to a MIDI file.

    Parameters
    ----------
    input_csv    : path to the plant CSV
    output_midi  : output .mid path
    bpm          : tempo in beats per minute (default 90)
    ticks_per_beat : MIDI resolution (default 480)
    time_scale   : scales all note durations (0.5 → half length, keeps ~2–3 min)
    scale_name   : musical scale for pitch mapping (see SCALES dict)
    root_note    : MIDI note number for the lowest tonic (default 40 = E2)
    """
    scale = SCALES.get(scale_name, SCALES["pentatonic_minor"])

    print(f"\n🌿  Plant CSV → MIDI")
    print(f"    Input   : {input_csv}")
    print(f"    Output  : {output_midi}")
    print(f"    BPM     : {bpm}  |  Scale: {scale_name}  |  Root: {root_note} (MIDI)")
    print(f"    Time scale: {time_scale}x")

    # ── Load & build tree ──────────────────────────────────────────
    segments = load_csv(input_csv)
    print(f"    Segments: {len(segments):,}")

    seg_by_id, children, root_id = build_tree(segments)

    if root_id is None:
        raise ValueError("No root segment found (parent_id = -1 missing).")

    # ── DFS traversal → time assignment ───────────────────────────
    dfs_order = dfs_traversal(seg_by_id, children, root_id)

    base_tpb = ticks_per_beat  # 1.0 duration_unit = 1 beat = ticks_per_beat ticks
    time_positions: dict[int, int] = {}
    current_tick = 0

    for seg_id in dfs_order:
        time_positions[seg_id] = current_tick
        dur_unit = seg_by_id[seg_id]["music_duration_unit"]
        current_tick += int(dur_unit * base_tpb * time_scale)

    total_ticks = current_tick
    tempo_us = mido.bpm2tempo(bpm)
    total_seconds = (total_ticks / ticks_per_beat) * (tempo_us / 1_000_000)
    print(f"    Duration: ~{total_seconds:.0f}s ({total_seconds/60:.1f} min)")

    # ── Distribute notes to tracks by depth group ─────────────────
    # track_notes[group_idx] = [(start_tick, dur_ticks, midi_note, velocity), ...]
    track_notes: dict[int, list] = defaultdict(list)

    for seg_id in dfs_order:
        seg = seg_by_id[seg_id]
        group = depth_to_group(seg["depth"])
        start = time_positions[seg_id]
        dur = max(10, int(seg["music_duration_unit"] * base_tpb * time_scale))

        # Shorten leaves slightly so they don't blur into siblings
        if seg["is_leaf"]:
            dur = max(8, int(dur * 0.7))

        midi_note = pitch_to_midi(
            seg["music_pitch_class"],
            seg["music_register"],
            scale,
            root_note,
        )

        # Velocity: use CSV value, add a small accent boost at branch points
        vel = seg["music_velocity"]
        if seg["music_accent"]:
            vel = min(127, vel + 10)

        track_notes[group].append((start, dur, midi_note, vel))

    # ── Build MIDI file ────────────────────────────────────────────
    mid = MidiFile(type=1, ticks_per_beat=ticks_per_beat)

    # Track 0: tempo + metadata
    tempo_track = MidiTrack()
    mid.tracks.append(tempo_track)
    tempo_track.append(MetaMessage("set_tempo", tempo=tempo_us, time=0))
    tempo_track.append(MetaMessage("time_signature", numerator=4, denominator=4,
                                   clocks_per_click=24, notated_32nd_notes_per_beat=8,
                                   time=0))
    tempo_track.append(MetaMessage("end_of_track", time=0))

    # One note track per depth group
    for group_idx, (label, _, program, channel) in enumerate(DEPTH_GROUPS):
        track = MidiTrack()
        mid.tracks.append(track)

        track.append(MetaMessage("track_name", name=f"{label} (ch{channel})", time=0))
        track.append(Message("program_change", program=program, channel=channel, time=0))

        # Build event list: (abs_tick, event_type, note, velocity)
        events: list[tuple] = []
        for start, dur, note, vel in track_notes[group_idx]:
            events.append((start, "on",  note, vel))
            events.append((start + dur, "off", note, 0))

        # Sort: by tick; note_off before note_on at same tick to avoid stuck notes
        events.sort(key=lambda e: (e[0], 0 if e[1] == "off" else 1))

        current = 0
        for abs_tick, etype, note, vel in events:
            delta = abs_tick - current
            current = abs_tick
            if etype == "on":
                track.append(Message("note_on",  note=note, velocity=vel,
                                     channel=channel, time=delta))
            else:
                track.append(Message("note_off", note=note, velocity=0,
                                     channel=channel, time=delta))

        track.append(MetaMessage("end_of_track", time=0))

        n = len(track_notes[group_idx])
        print(f"    Track '{label:12s}' (ch {channel}, prog {program:3d}): {n:>5} notes")

    mid.save(output_midi)
    print(f"\n✅  Saved: {output_midi}\n")


# ─────────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Convert a plant L-system CSV to a MIDI file.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "input_csv",
        nargs="?",
        default="fern.csv",
        help="Path to the plant CSV file (default: fern.csv)",
    )
    parser.add_argument(
        "-o", "--output",
        default=None,
        help="Output MIDI file path (default: <plant_name>.mid)",
    )
    parser.add_argument(
        "--bpm",
        type=int,
        default=90,
        help="Tempo in BPM (default: 90)",
    )
    parser.add_argument(
        "--scale",
        default="pentatonic_minor",
        choices=list(SCALES.keys()),
        help="Musical scale (default: pentatonic_minor)",
    )
    parser.add_argument(
        "--root",
        type=int,
        default=40,
        help="MIDI root note for depth-0/pitch-class-0 (default: 40 = E2)",
    )
    parser.add_argument(
        "--time-scale",
        type=float,
        default=0.5,
        help="Duration multiplier for all notes (default: 0.5, giving ~2-3 min)",
    )
    parser.add_argument(
        "--list-scales",
        action="store_true",
        help="List available scales and exit",
    )

    args = parser.parse_args()

    if args.list_scales:
        print("\nAvailable scales:")
        for name, intervals in SCALES.items():
            print(f"  {name:20s} {intervals}")
        print()
        sys.exit(0)

    output = args.output
    if output is None:
        stem = args.input_csv.rsplit(".", 1)[0]
        output = stem + ".mid"

    csv_to_midi(
        input_csv=args.input_csv,
        output_midi=output,
        bpm=args.bpm,
        time_scale=args.time_scale,
        scale_name=args.scale,
        root_note=args.root,
    )


if __name__ == "__main__":
    main()
