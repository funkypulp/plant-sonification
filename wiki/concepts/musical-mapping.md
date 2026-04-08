# Musical Mapping

## Definition

Musical mapping is the translation of botanical parameters to musical parameters. This is the core creative challenge of the plant sonification project.

## The two-layer architecture

See [[two-layer-architecture]] for the full decision record. Summary:

**Layer 1: Global parameters → Musical context**
| Botanical | Musical |
|-----------|---------|
| Fractal dimension | Tempo, texture density |
| Branching ratio | Key intervals, harmonic basis |
| Phyllotaxis angle | Melodic interval, scale structure |
| Plant family/taxonomy | Timbre palette, instrument choice |

**Layer 2: L-system traversal → Note events**
| Traversal state | Musical event |
|-----------------|---------------|
| Step number | Time position |
| Turtle angle | Pitch (absolute or relative) |
| Branch depth | Octave / register |
| Branch length | Note duration |
| Symbol type (`F`, `+`, `-`, `[`, `]`) | Articulation, rest, phrase boundary |

## Mapping strategies

### Direct mapping
Each parameter maps to exactly one musical dimension. Simple, transparent, but can be rigid.

### Weighted mapping  
Multiple parameters influence each musical dimension with weights. More organic, harder to understand causally.

### Constraint-based
Botanical parameters set constraints (e.g., "stay in this scale") and the note-level traversal fills in details.

### Generative
Use botanical parameters as seeds for algorithmic composition (e.g., Markov chains, grammars) rather than direct translation.

### Prior art: L-system string → music
Worth & Stepney ([[growing-music]]) map symbols **directly** to pitch and duration (sequential rendering) or use a **Schenker-inspired** reading where nested branches accumulate structural note length until a `]` “plays” the foreground—both are **monophonic in time**. That work is the closest academic precedent; our schema instead favors **many simultaneous voices** tied to **morphological components** ([[plant-morphology]]), not a single traversal-as-melody.

## Current implementation

`lsystem_to_csv.py` outputs 15 columns including pre-computed mapping suggestions:
- `suggested_pitch`: derived from angle
- `suggested_duration`: derived from branch length  
- `suggested_velocity`: derived from depth

These are suggestions; the MIDI converter can override or reinterpret.

## Cross-references

- [[l-systems]] — the source structures
- [[fractal-dimension]] — global complexity measure
- [[branching-ratio]] — hierarchical relationships
- [[phyllotaxis]] — spiral patterns
- [[two-layer-architecture]] — why we split global and local
- [[growing-music]] — sequential and Schenker-style L-system renderings
- [[plant-morphology]] — naming parts for component-to-voice design

## Open questions

- How literal vs. abstract should mappings be? (e.g., "branch = note" vs. "branch = phrase")
- Should mappings be consistent across all plants, or plant-specific?
- How to handle the exponential growth of L-systems without overwhelming the listener?
- What's the role of silence / negative space?
