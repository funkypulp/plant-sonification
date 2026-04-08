# Plant Sonification Wiki Schema

## What this project is

A creative project to translate plant structures into audio and music — "hearing what plants look like." The core concept maps plant geometry, morphology, and taxonomy onto musical parameters (pitch, rhythm, tempo, dynamics, melody, harmony, texture).

This is distinct from biodata sonification (PlantWave, MIDI Sprout, Data Garden Quartet) which reads live electrical signals. Our morphology-based approach occupies an underexplored niche.

## Core perceptual principle

**We hear plants the way we see them — as wholes, not as growth sequences.**

When you look at a sunflower, you don't start at the seed and trace outward. You perceive:
1. **The whole** — a sunflower, instantly recognized
2. **Components** — flower head, petals, stem, leaves
3. **Relationships** — how parts connect, proportions, arrangement

The sonification should mirror this. A sunflower isn't one melody — it's the flower head (dense spiral texture), the petals (rhythmic fringe), the stem (bass drone), and the leaves (mid-register accents) sounding *together*.

This means:
- **Components → voices/layers**, not traversal → melody
- **Polyphonic**, not sequential
- **Time follows attention/scanning**, not growth
- **The whole is composed from parts**, not emergent from rules

## Representation agnosticism

We're not committed to any single way of representing plant structure. Possible approaches include:

| Approach | Strengths | Limitations |
|----------|-----------|-------------|
| L-systems | Well-studied, tractable, parametric | Bottom-up/generative, not perceptual |
| Image segmentation | Matches how we see | Requires ML or manual work |
| 3D scans / point clouds | Rich spatial data | Complex pipeline |
| Botanical measurements | Grounded in real specimens | Manual data collection |
| Taxonomic descriptions | Universal, structured | Abstract, not visual |

The wiki should explore and compare these without assuming one is correct.

## What this wiki is

A persistent, compounding knowledge base maintained collaboratively between you (Claude) and me. You do the grunt work — summarizing, cross-referencing, filing, bookkeeping. I provide sources, ask questions, and guide direction.

The wiki is the artifact. Cross-references are already there. Contradictions have already been flagged. It keeps getting richer with every source and every question.

## Directory structure

```
project/
├── CLAUDE.md                    # This file — the schema
├── wiki/
│   ├── index.md                 # Catalog of all pages
│   ├── concepts/                # Concept pages
│   ├── sources/                 # Summary pages for ingested references
│   ├── decisions/               # Design decisions and rationale
│   └── log.md                   # Chronological append-only log
├── raw/                         # Source documents (PDFs, papers, notes)
└── src/                         # Code and experiments
```

## Workflows

### Ingest a new source

When I add a paper, reference, or document to `raw/`:

1. Read the source, extract key information relevant to plant sonification
2. Create a summary page in `wiki/sources/` (10-15 wiki paragraphs max)
3. Update relevant concept pages with new information and cross-references
4. Update `wiki/index.md` with the new page
5. Append an entry to `wiki/log.md` with date and what changed

### Answer a question

1. Search relevant wiki pages first
2. Synthesize an answer, citing wiki pages where relevant
3. If I discover something new worth keeping, offer to add it to the wiki
4. Good answers can be filed back into the wiki — they shouldn't disappear into chat history

### Record a design decision

When we make a non-obvious choice:

1. Create or update a page in `wiki/decisions/`
2. Document: what we decided, why, alternatives considered, date
3. Cross-reference from relevant concept pages

### Lint (periodic health check)

When I ask you to lint the wiki:

1. Check for contradictions between pages
2. Find orphan pages (no incoming links)
3. Find mentioned concepts that lack their own page
4. Identify data gaps that could be filled with web search
5. Suggest new sources to look for

## Conventions

- Use `[[page-name]]` syntax for internal wiki links
- Filenames: lowercase, hyphens for spaces (e.g., `component-sonification.md`)
- Each concept page should have:
  - **Definition**: What is this?
  - **Relevance**: Why does it matter for plant sonification?
  - **Cross-references**: Links to related concepts
  - **Open questions**: What we don't know yet
- Source summaries: Key takeaways only, not exhaustive
- Log entries: One line per change, prefixed with date

## Current state

- **Core insight**: Sonification should be perceptual (whole → components → relationships), not generative (seed → rules → emergent structure)
- **Exploration phase**: Evaluating different representation approaches
- **L-systems work**: Completed `lsystem_to_csv.py` as an experiment; may or may not be the final approach
- **Open question**: What representation best captures "plant as perceived whole"?

## Key references

- *The Algorithmic Beauty of Plants* — Prusinkiewicz & Lindenmayer (L-systems reference, useful even if we move beyond L-systems)
- "Growing Music" — Worth & Stepney (academic precedent for L-system sonification)
- *(more to be added as we explore)*

## Guiding questions

These are the big questions the wiki should help us answer:

1. **Representation**: How do we capture plant morphology in a way that matches perception?
2. **Segmentation**: How do we identify components (flower, stem, leaf, etc.)?
3. **Mapping**: What musical parameters correspond to what botanical features?
4. **Composition**: How do component voices combine into a coherent piece?
5. **Universality vs. specificity**: Should all plants use the same mapping, or should each species have its own?
