# Branching Ratio

## Definition

Branching ratio describes the relationship between parent and child branches in a plant structure. It can refer to:

1. **Length ratio**: child branch length / parent branch length
2. **Diameter ratio**: follows Murray's law for vascular efficiency (cube of diameters sum)
3. **Count ratio**: number of child branches per parent node

In L-systems, branching ratio is typically encoded in the production rules — e.g., if `F` produces `F[+f]F[-f]F` where `f` is shorter than `F`, the length ratio is implicit.

## Relevance to plant sonification

Branching ratio captures **hierarchical relationships** — how the whole relates to its parts. This maps naturally to:

| Branching property | Musical mapping |
|--------------------|-----------------|
| Length ratio | Interval ratio (e.g., 2:1 → octave, 3:2 → fifth) |
| Diameter ratio | Dynamics (thick = loud, thin = soft) |
| Branching count | Chord density / polyphony |
| Ratio consistency | Harmonic stability (consistent ratios = consonance) |

A plant with 2:1 length ratios might generate octave-heavy music; 3:2 ratios → fifth-based; irrational ratios → microtonal or dissonant.

## Connection to self-similarity

Plants with consistent branching ratios exhibit self-similarity — zooming in reveals the same patterns. This can create musical **motivic development**: the same interval relationships at different time scales.

## Cross-references

- [[l-systems]] — where branching ratios are encoded
- [[fractal-dimension]] — related complexity measure
- [[musical-mapping]] — detailed mapping strategies
- [[phyllotaxis]] — angular equivalent of branching structure
- [[plant-morphology]] — shoot branching and architectural patterns in botany

## Open questions

- Should we extract explicit ratios from L-system rules, or measure them from rendered output?
- How do variable branching ratios (within one plant) map to harmonic modulation?
