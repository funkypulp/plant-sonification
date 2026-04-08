# Phyllotaxis

## Definition

Phyllotaxis is the arrangement of leaves, seeds, or florets on a plant stem, most famously the spiral patterns in sunflower heads, pinecones, and succulents. These patterns follow the **golden angle** (~137.5°) and produce Fibonacci-numbered spirals.

## Relevance to plant sonification

Phyllotaxis is one of the most recognizable and mathematically elegant patterns in botany. It offers:

1. **A natural rhythm** — the golden angle creates a non-repeating but self-similar sequence
2. **Visual-to-auditory analogy** — spirals in space can become spirals in pitch or time
3. **Universality** — appears across plant families, offering a unifying musical motif

## Mathematical basis

Each new primordium (leaf/seed bud) emerges at the golden angle from the previous one:

```
θ = 137.507764° = 360° / φ²
```

where φ (phi) is the golden ratio. This angle maximizes packing efficiency and avoids alignment — no two seeds are ever in the same radial line.

## Musical mapping candidates

| Phyllotaxis property | Musical mapping |
|----------------------|-----------------|
| Golden angle (137.5°) | Interval of ~7 semitones (fifth-ish) or irrational microtonal interval |
| Spiral number (Fibonacci) | Meter groupings (3+5, 5+8, etc.) |
| Radial distance from center | Dynamics (center = loud, edge = soft) or pitch (center = low) |
| Divergence angle | Melodic contour |

## Cross-references

- [[l-systems]] — L-systems can generate phyllotactic patterns
- [[fractal-dimension]] — phyllotactic spirals have measurable fractal properties
- [[algorithmic-beauty-of-plants]] — planar and cylindrical phyllotaxis models (book ch. 4)
- [[kaplans-principles-plant-morphology]] — dedicated morphology chapter (Kaplan textbook)

## Open questions

- Should the golden angle map to a just-intonation interval, an equal-tempered approximation, or a true irrational microtonal interval?
- How to sonify the *density gradient* from center to edge of a sunflower?
