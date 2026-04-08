# Decision: Two-Layer Architecture

**Date**: 2026-04  
**Status**: Active

## Context

We needed a structure for how botanical parameters translate to music. The naive approach — map every L-system state variable directly to a note — produces chaotic results without musical coherence.

## Decision

Split the mapping into two layers:

### Layer 1: Global parameters → Musical context

Computed once per plant/grammar:
- **Fractal dimension** → tempo, overall density
- **Branching ratio** → harmonic basis (which intervals dominate)
- **Phyllotaxis angle** → scale structure or melodic interval
- **Taxonomy / plant type** → timbre palette

These set the "key signature" and "feel" of the piece before any notes are generated.

### Layer 2: L-system traversal → Note-by-note events

Computed during string traversal:
- Step → time
- Angle → pitch
- Depth → register
- Length → duration
- Symbol → articulation

This generates the actual note stream within the context set by Layer 1.

## Rationale

1. **Mirrors human composition**: Composers choose key, tempo, instrumentation (global) before writing melodies (local)
2. **Prevents chaos**: Global constraints keep the note stream musically coherent
3. **Allows comparison**: Different plants share Layer 2 mechanics but sound distinct due to Layer 1
4. **Tractable implementation**: Layer 1 is computed once; Layer 2 is the CSV generation we've already built

## Alternatives considered

1. **Flat mapping**: Every parameter → some musical dimension. Rejected: too chaotic, no hierarchy.
2. **Pure constraint satisfaction**: Define musical rules, let L-system fill in. Rejected: loses the direct botanical→musical connection.
3. **Machine learning**: Train a model to produce "good" music from L-system features. Rejected: black box, loses interpretability.

## Consequences

- Need to implement fractal dimension calculation (not yet done)
- Need to decide specific mappings for Layer 1 (e.g., which branching ratio → which interval)
- CSV format must support both layers (currently handles Layer 2; Layer 1 needs header metadata or separate file)

## Cross-references

- [[musical-mapping]] — detailed mapping tables
- [[fractal-dimension]] — key Layer 1 parameter
- [[branching-ratio]] — key Layer 1 parameter
