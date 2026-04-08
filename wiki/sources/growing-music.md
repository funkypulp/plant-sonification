# Growing Music: musical interpretations of L-Systems

**Authors**: Peter Worth & Susan Stepney  
**Affiliation**: Department of Computer Science, University of York, UK  
**Status**: Ingested from `raw/Growing Music- musical interpretations of L-Systems .pdf` (short conference-style paper, 6 pages)

## Summary

The paper asks whether L-systems that are usually **interpreted as turtle graphics** can also yield **simultaneously pleasing graphical and musical** renderings. It situates L-systems as **parallel generative grammars** (axiom + productions applied in parallel each generation) and reviews prior work: mapping turtle paths to score (e.g., y → pitch, length → duration; angles → pitch changes; 3D turtle state → multiple musical dimensions), versus **McCormack’s** approach of using L-system grammars **directly** for pitch, duration, and timbre without going through graphics—the authors follow the latter separation of concerns.

They propose two main **musical readings** of classic “plant” L-system strings. **Sequential rendering**: `[` / `]` push/pop **state except time** (no temporal branching); `F` plays a unit note; **runs of `F`** merge into one longer note; pitch changes when pitch state changes, at a new branch, or when a branch ends—so the string becomes a **single time-ordered melody**. This is described as rhythmically and melodically effective for examples like the 4-generation “leaf” grammar from *Algorithmic Beauty of Plants*.

**Schenkerian rendering**: inspired by background / middleground / foreground hierarchy in tonal theory—analogy to plant parts where “only the ends” (leaves/flowers) might correspond to **audible foreground** while stem and branches supply structure. Concretely: `F` lengthens the current note by a quarter; `+` / `-` step up/down in a scale; `[` pushes state and **zeros** duration; `]` **plays** the accumulated note and pops; `X` is silent. Stochastic L-systems are shown to produce **varied but stylistically related** Schenkerian melodies. **Context-sensitive** L-systems (Hogeweg–Hesper style) yield longer, less strictly repetitive lines—described as somewhat “jazz-like,” with motif return and transposition.

The paper also runs the experiment **music → plants**: a **musical grammar** (recursive splitting of event space, insertion rules, optional stochastic weights) generates a pleasant tune under sequential rendering and a **plant-ish** turtle picture, but the graphics are **not** as attractive; branching for good visuals is **not intrinsic** to the musical grammar, and adding it is left open. Conclusions: short derivations (3–4 iterations) stay interesting; deeper iterations **repeat** too much unless stochastic or context-sensitive structure adds variety; **environment-interacting L-systems** (citing Prusinkiewicz & Mĕch) are suggested for future **multi-instrument** interaction.

Audio examples were linked from the authors’ York bibliography page (URL given in the PDF).

## Key takeaways for this project

- **Precedent**: explicit L-system → music mapping without requiring graphics as an intermediate—closest academic neighbor to our work.
- **Sequential L-system traversal as melody** is the default paradigm here; it **conflicts** with the project schema’s principle of **polyphonic, component-based** listening (`CLAUDE.md`)—useful as a **contrast** and as a technique for one **voice** among many.
- The **Schenkerian “only tips sound”** idea is a partial bridge toward **hierarchical** listening (structure vs. surface), still **sequential** in time rather than simultaneous layers.
- Their **failure mode** (musical grammar → weak plant pictures) reinforces that **graphics grammar ≠ perceptual organ segmentation**—aligned with our open question on representation.
- Stochastic and context-sensitive extensions match open questions on [[l-systems]] for variation and long-form interest.

## Cross-references

- [[musical-mapping]]
- [[l-systems]]
- [[algorithmic-beauty-of-plants]]
- [[two-layer-architecture]] — compare their string-level readings to our global + traversal split

## Notes

EuroGP-related short paper; treat as conceptual precedent rather than exhaustive music-theory treatment.
