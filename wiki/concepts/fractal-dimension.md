# Fractal Dimension

## Definition

Fractal dimension quantifies the complexity or "roughness" of a self-similar structure. Unlike topological dimension (a line is 1D, a plane is 2D), fractal dimension can be non-integer. A fern frond might have fractal dimension ~1.7 — more space-filling than a line, less than a plane.

Common measures:
- **Box-counting dimension**: How does the number of boxes needed to cover the shape scale with box size?
- **Hausdorff dimension**: Rigorous mathematical definition
- **Correlation dimension**: Based on point distributions

## Relevance to plant sonification

Fractal dimension captures *overall structural complexity* independent of specific branching patterns. This makes it ideal for setting **global musical context** rather than note-by-note events:

| Fractal dimension | Plant type | Musical mapping |
|-------------------|------------|-----------------|
| ~1.2 | Simple grass blade | Slow tempo, sparse texture |
| ~1.5 | Binary tree | Moderate tempo, clear structure |
| ~1.8 | Dense fern | Fast tempo, dense polyphony |
| ~2.0 | Space-filling curve | Maximum density, textural noise |

## How to compute

For L-system output, box-counting is straightforward:
1. Render the L-system to 2D coordinates
2. Overlay grids of decreasing box size
3. Count occupied boxes at each scale
4. Fractal dimension = slope of log(count) vs log(1/box_size)

Libraries: `numpy` + custom implementation, or `fractaltools` if available.

## Cross-references

- [[l-systems]] — the structures we're measuring
- [[two-layer-architecture]] — fractal dimension is a global parameter
- [[musical-mapping]] — how dimension maps to tempo/density
- [[algorithmic-beauty-of-plants]] — fractal properties and self-similarity of plant models

## Open questions

- Should fractal dimension be computed once per grammar, or dynamically as the structure grows?
- What's the perceptual threshold for hearing the difference between, say, D=1.5 and D=1.6?
