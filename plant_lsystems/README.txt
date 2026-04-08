PLANT L-SYSTEM CSV FILES — Column Reference
==================================================

STRUCTURAL COLUMNS
  segment_id         Unique ID for this branch segment
  parent_id          ID of parent segment (-1 = root)
  depth              How deep in the tree (0 = trunk)
  angle_deg          Turtle heading angle (0–360°)
  length             Segment length (step units)
  x, y               2D endpoint coordinates
  branching_factor   Number of child segments (0 = leaf)
  is_leaf            1 if terminal node, 0 otherwise

SUGGESTED MUSICAL MAPPINGS
  music_pitch_class  0–11  → chromatic pitch (C=0 … B=11)
  music_register     1–7   → octave number
  music_duration_unit 0.125–1.0 → note length (1.0 = whole)
  music_velocity     0–127 → MIDI velocity / dynamics
  music_accent       1 = structural accent (branch point)
  notes              Human-readable role description

PLANT FILES
  fern.csv  — Classic Barnsley-style fractal fern (Lindenmayer)
  binary_tree.csv  — Symmetric binary branching tree
  sierpinski_triangle.csv  — Sierpinski triangle / arrowhead curve
  dragon_curve.csv  — Dragon curve fractal
  plant_a.csv  — Organic branching plant A (from Algorithmic Beauty of Plants, Fig 1.24a)
  plant_b.csv  — Organic branching plant B (Fig 1.24b) - denser, more irregular
  plant_c.csv  — Organic branching plant C (Fig 1.24c) - sparse, asymmetric
  plant_d.csv  — Organic branching plant D (Fig 1.24d)
  plant_e.csv  — Organic branching plant E (Fig 1.24e) - shrub-like
  sunflower.csv — Phyllotaxis (golden angle spiral)

REMAPPING IDEAS
  depth          → pitch register, tempo subdivision
  angle_deg      → melodic interval, panning
  branching_factor → chord density, rhythmic complexity
  is_leaf        → note release / decay
  music_velocity → dynamics (pp to ff)
  x, y           → stereo field or 2D spatial audio
