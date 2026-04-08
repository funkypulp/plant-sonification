"""
L-System Plant to CSV Exporter
================================
Generates structured CSV data from L-system plant grammars (fern, sunflower, tree, etc.)
Each row represents one branch segment with musical mapping metadata included.

Usage:
    python lsystem_to_csv.py
    
Outputs CSV files for each plant type.
"""

import csv
import math
import os

# ─────────────────────────────────────────────
# 1. L-SYSTEM DEFINITIONS
# ─────────────────────────────────────────────

PLANTS = {
    "fern": {
        "description": "Classic Barnsley-style fractal fern (Lindenmayer)",
        "axiom": "X",
        "rules": {
            "X": "F+[[X]-X]-F[-FX]+X",
            "F": "FF"
        },
        "angle_deg": 25,
        "iterations": 5,
        "step_length": 1.0,
    },
    "binary_tree": {
        "description": "Symmetric binary branching tree",
        "axiom": "0",
        "rules": {
            "0": "1[0]0",
            "1": "11"
        },
        "angle_deg": 45,
        "iterations": 6,
        "step_length": 1.0,
    },
    "sierpinski_triangle": {
        "description": "Sierpinski triangle / arrowhead curve",
        "axiom": "F-G-G",
        "rules": {
            "F": "F-G+F+G-F",
            "G": "GG"
        },
        "angle_deg": 120,
        "iterations": 4,
        "step_length": 1.0,
    },
    "dragon_curve": {
        "description": "Dragon curve fractal",
        "axiom": "FX",
        "rules": {
            "X": "X+YF+",
            "Y": "-FX-Y"
        },
        "angle_deg": 90,
        "iterations": 10,
        "step_length": 1.0,
    },
    "plant_a": {
        "description": "Organic branching plant A (from Algorithmic Beauty of Plants, Fig 1.24a)",
        "axiom": "F",
        "rules": {
            "F": "F[+F]F[-F]F"
        },
        "angle_deg": 25.7,
        "iterations": 4,
        "step_length": 1.0,
    },
    "plant_b": {
        "description": "Organic branching plant B (Fig 1.24b) - denser, more irregular",
        "axiom": "F",
        "rules": {
            "F": "F[+F]F[-F][F]"
        },
        "angle_deg": 20,
        "iterations": 5,
        "step_length": 1.0,
    },
    "plant_c": {
        "description": "Organic branching plant C (Fig 1.24c) - sparse, asymmetric",
        "axiom": "F",
        "rules": {
            "F": "FF-[-F+F+F]+[+F-F-F]"
        },
        "angle_deg": 22.5,
        "iterations": 4,
        "step_length": 1.0,
    },
    "plant_d": {
        "description": "Organic branching plant D (Fig 1.24d)",
        "axiom": "X",
        "rules": {
            "X": "F[+X]F[-X]+X",
            "F": "FF"
        },
        "angle_deg": 20,
        "iterations": 7,
        "step_length": 1.0,
    },
    "plant_e": {
        "description": "Organic branching plant E (Fig 1.24e) - shrub-like",
        "axiom": "X",
        "rules": {
            "X": "F[+X][-X]FX",
            "F": "FF"
        },
        "angle_deg": 25.7,
        "iterations": 7,
        "step_length": 1.0,
    },
}


# ─────────────────────────────────────────────
# 2. SUNFLOWER PHYLLOTAXIS (special case)
# ─────────────────────────────────────────────

def generate_sunflower(n_florets=200):
    """
    Generate sunflower/daisy phyllotaxis using the golden angle.
    Each floret is placed at angle n * 137.5077... degrees, radius sqrt(n).
    Returns list of dicts with coordinate + musical mapping data.
    """
    GOLDEN_ANGLE = 137.50776405003785  # degrees
    rows = []
    for i in range(1, n_florets + 1):
        angle_deg = i * GOLDEN_ANGLE
        angle_rad = math.radians(angle_deg)
        radius = math.sqrt(i)
        x = radius * math.cos(angle_rad)
        y = radius * math.sin(angle_rad)

        # Normalize position in sequence [0,1]
        t = i / n_florets

        # Musical mappings
        # Ring / spiral number (approx) — maps to pitch register
        ring = int(radius)
        # Angular position normalized → pitch class (0–11 semitones)
        pitch_class = int((angle_deg % 360) / 30)  # 12 pitch classes
        # Distance from center → dynamics (louder further out)
        dynamics = min(127, int(radius / math.sqrt(n_florets) * 127))
        # Fibonacci-ish: florets near golden ratio multiples get accent
        fib_accent = 1 if abs((angle_deg % 360) - 137.5) < 10 else 0

        rows.append({
            "segment_id": i,
            "parent_id": max(1, i - 1),
            "depth": ring,
            "angle_deg": round(angle_deg % 360, 4),
            "cumulative_angle_deg": round(angle_deg, 4),
            "length": round(radius, 4),
            "x": round(x, 4),
            "y": round(y, 4),
            "branching_factor": 1,
            "is_leaf": 1 if i == n_florets else 0,
            # Musical mappings
            "music_pitch_class": pitch_class,
            "music_register": ring % 8,  # octave 0–7
            "music_duration_unit": round(1.0 / max(1, ring), 4),  # shorter at tips
            "music_velocity": dynamics,
            "music_accent": fib_accent,
            "notes": f"floret_{i}"
        })
    return rows


# ─────────────────────────────────────────────
# 3. L-SYSTEM STRING GENERATOR
# ─────────────────────────────────────────────

def apply_rules(axiom, rules, iterations):
    """Expand the L-system string for N iterations."""
    current = axiom
    for _ in range(iterations):
        next_str = []
        for ch in current:
            next_str.append(rules.get(ch, ch))
        current = "".join(next_str)
    return current


# ─────────────────────────────────────────────
# 4. L-STRING → SEGMENT DATA
# ─────────────────────────────────────────────

def lstring_to_segments(lstring, angle_deg, step_length=1.0):
    """
    Turtle-interpret an L-system string and record every drawn segment.
    
    Returns list of dicts, one per segment, with:
      - position, angle, depth, parent, branching info
      - musical mapping suggestions
    """
    angle_rad = math.radians(angle_deg)

    # Turtle state: (x, y, heading_rad)
    state = (0.0, 0.0, math.pi / 2)  # start facing up
    stack = []
    segments = []
    seg_id = 0

    # Track parent: stack of (segment_id, depth)
    parent_stack = [(-1, 0)]  # (parent_id, depth)
    current_parent = -1
    current_depth = 0

    # Count children per segment for branching_factor
    child_count = {}

    for ch in lstring:
        if ch in ('F', 'G', '0', '1'):
            x, y, h = state
            nx = x + step_length * math.cos(h)
            ny = y + step_length * math.sin(h)

            parent_id = parent_stack[-1][0]
            depth = parent_stack[-1][1]

            # Track children
            if parent_id >= 0:
                child_count[parent_id] = child_count.get(parent_id, 0) + 1

            segments.append({
                "segment_id": seg_id,
                "parent_id": parent_id,
                "depth": depth,
                "angle_deg": round(math.degrees(h) % 360, 4),
                "length": round(step_length, 4),
                "x": round(nx, 4),
                "y": round(ny, 4),
                "branching_factor": 0,  # filled in post-pass
                "is_leaf": 0,           # filled in post-pass
                # Musical mappings (filled below)
                "music_pitch_class": 0,
                "music_register": 0,
                "music_duration_unit": 0,
                "music_velocity": 0,
                "music_accent": 0,
                "notes": ""
            })

            # Advance current position
            state = (nx, ny, h)
            # Next segment's parent is this one, same depth
            parent_stack[-1] = (seg_id, depth)
            seg_id += 1

        elif ch == '+':
            x, y, h = state
            state = (x, y, h + angle_rad)

        elif ch == '-':
            x, y, h = state
            state = (x, y, h - angle_rad)

        elif ch == '[':
            stack.append(state)
            # Push current parent/depth, increase depth for branch
            current_par, current_dep = parent_stack[-1]
            parent_stack.append((current_par, current_dep + 1))

        elif ch == ']':
            state = stack.pop()
            parent_stack.pop()

    # ── Post-pass: fill branching_factor, is_leaf, musical mappings ──
    max_depth = max((s["depth"] for s in segments), default=1) or 1
    children_of = {}
    for s in segments:
        pid = s["parent_id"]
        if pid >= 0:
            children_of.setdefault(pid, 0)
            children_of[pid] += 1

    all_ids = {s["segment_id"] for s in segments}
    parent_ids = set(children_of.keys())
    leaf_ids = all_ids - parent_ids

    # Map depth → pitch class (12-note chromatic, cycling)
    # Shallow = low pitch classes, deep = high
    for s in segments:
        d = s["depth"]
        s["branching_factor"] = children_of.get(s["segment_id"], 0)
        s["is_leaf"] = 1 if s["segment_id"] in leaf_ids else 0

        # Pitch class: map angle to 0–11
        s["music_pitch_class"] = int((s["angle_deg"] / 360) * 12) % 12

        # Register (octave): depth-based, shallower = lower
        s["music_register"] = min(7, int((d / max_depth) * 6) + 1)

        # Duration: leaves get shorter notes, trunk gets longer
        s["music_duration_unit"] = round(max(0.125, 1.0 - (d / max_depth) * 0.875), 4)

        # Velocity: branching nodes louder (structural accents)
        bf = s["branching_factor"]
        if bf == 0:
            vel = 50  # leaf: soft
        elif bf == 1:
            vel = 75  # single child: medium
        else:
            vel = min(127, 90 + bf * 5)  # branching: loud
        s["music_velocity"] = vel

        # Accent: at branch points (structural downbeats)
        s["music_accent"] = 1 if bf >= 2 else 0

        # Notes field
        role = "leaf" if s["is_leaf"] else ("trunk" if d == 0 else "branch")
        s["notes"] = f"{role}_d{d}_bf{bf}"

    return segments


# ─────────────────────────────────────────────
# 5. WRITE CSV
# ─────────────────────────────────────────────

FIELDNAMES = [
    "segment_id", "parent_id", "depth", "angle_deg", "length",
    "x", "y", "branching_factor", "is_leaf",
    "music_pitch_class", "music_register", "music_duration_unit",
    "music_velocity", "music_accent", "notes"
]

def write_csv(rows, filepath, extra_fields=None):
    fields = FIELDNAMES if not extra_fields else extra_fields
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"  ✓ {len(rows):>6} rows → {filepath}")


# ─────────────────────────────────────────────
# 6. MAIN
# ─────────────────────────────────────────────

def main():
    out_dir = "plant_lsystems"
    os.makedirs(out_dir, exist_ok=True)

    print("\n🌿  L-System Plant → CSV Exporter\n" + "─" * 40)

    # ── L-system plants ──
    for name, cfg in PLANTS.items():
        print(f"\n[{name}]  {cfg['description']}")
        lstring = apply_rules(cfg["axiom"], cfg["rules"], cfg["iterations"])
        print(f"  L-string length after {cfg['iterations']} iterations: {len(lstring):,} chars")
        rows = lstring_to_segments(lstring, cfg["angle_deg"], cfg["step_length"])
        print(f"  Segments extracted: {len(rows):,}")
        write_csv(rows, os.path.join(out_dir, f"{name}.csv"))

    # ── Sunflower (phyllotaxis) ──
    print(f"\n[sunflower]  Phyllotaxis (golden angle) — 200 florets")
    sunflower_rows = generate_sunflower(200)
    sun_fields = [
        "segment_id", "parent_id", "depth", "angle_deg", "cumulative_angle_deg",
        "length", "x", "y", "branching_factor", "is_leaf",
        "music_pitch_class", "music_register", "music_duration_unit",
        "music_velocity", "music_accent", "notes"
    ]
    write_csv(sunflower_rows, os.path.join(out_dir, "sunflower.csv"), extra_fields=sun_fields)

    # ── Summary README ──
    readme_path = os.path.join(out_dir, "README.txt")
    with open(readme_path, "w") as f:
        f.write("PLANT L-SYSTEM CSV FILES — Column Reference\n")
        f.write("=" * 50 + "\n\n")
        f.write("STRUCTURAL COLUMNS\n")
        f.write("  segment_id         Unique ID for this branch segment\n")
        f.write("  parent_id          ID of parent segment (-1 = root)\n")
        f.write("  depth              How deep in the tree (0 = trunk)\n")
        f.write("  angle_deg          Turtle heading angle (0–360°)\n")
        f.write("  length             Segment length (step units)\n")
        f.write("  x, y               2D endpoint coordinates\n")
        f.write("  branching_factor   Number of child segments (0 = leaf)\n")
        f.write("  is_leaf            1 if terminal node, 0 otherwise\n\n")
        f.write("SUGGESTED MUSICAL MAPPINGS\n")
        f.write("  music_pitch_class  0–11  → chromatic pitch (C=0 … B=11)\n")
        f.write("  music_register     1–7   → octave number\n")
        f.write("  music_duration_unit 0.125–1.0 → note length (1.0 = whole)\n")
        f.write("  music_velocity     0–127 → MIDI velocity / dynamics\n")
        f.write("  music_accent       1 = structural accent (branch point)\n")
        f.write("  notes              Human-readable role description\n\n")
        f.write("PLANT FILES\n")
        for name, cfg in PLANTS.items():
            f.write(f"  {name}.csv  — {cfg['description']}\n")
        f.write("  sunflower.csv — Phyllotaxis (golden angle spiral)\n\n")
        f.write("REMAPPING IDEAS\n")
        f.write("  depth          → pitch register, tempo subdivision\n")
        f.write("  angle_deg      → melodic interval, panning\n")
        f.write("  branching_factor → chord density, rhythmic complexity\n")
        f.write("  is_leaf        → note release / decay\n")
        f.write("  music_velocity → dynamics (pp to ff)\n")
        f.write("  x, y           → stereo field or 2D spatial audio\n")
    print(f"\n  ✓ README.txt written")
    print(f"\n✅  All files saved to: {out_dir}/\n")


if __name__ == "__main__":
    main()
