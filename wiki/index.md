# Plant Sonification Wiki Index

> A knowledge base for translating plant morphology into music — representation-agnostic, with L-systems as one experiment.

## Concepts

| Page | Summary |
|------|---------|
| [[plant-morphology]] | External form of plants (organs, branching, architecture); grounds component-based listening |
| [[l-systems]] | Parametric grammars that generate plant-like structures through rewriting rules |
| [[phyllotaxis]] | Spiral arrangements in plants (sunflower heads, pinecones) governed by the golden angle |
| [[fractal-dimension]] | Measure of structural complexity; maps to musical tempo/density |
| [[branching-ratio]] | Relationship between parent and child branches; maps to harmonic intervals |
| [[musical-mapping]] | Strategies for translating botanical parameters to musical parameters |

## Sources

| Page | Source | Date Added |
|------|--------|------------|
| [[algorithmic-beauty-of-plants]] | Prusinkiewicz & Lindenmayer (1990) | 2026-04-08 |
| [[growing-music]] | Worth & Stepney, *Growing Music* (EuroGP-related short paper) | 2026-04-08 |
| [[kaplans-principles-plant-morphology]] | Kaplan & Specht, *Principles of Plant Morphology* (CRC, 2022) | 2026-04-08 |
| [[bell-plant-form]] | Bell, *Plant Form* (Oxford, 1991) | 2026-04-08 |

## Decisions

| Page | Summary | Date |
|------|---------|------|
| [[two-layer-architecture]] | Global params set context; L-system traversal generates events | 2026-04 |

## Project Artifacts

| File | Description |
|------|-------------|
| `src/lsystem_to_csv.py` | Generates structured CSVs from L-system grammars |
| `plant_lsystems/*.csv` | Generated data: fern, sunflower, binary tree, dragon curve, 5 organic variants |

---

*Last updated: 2026-04-08*
