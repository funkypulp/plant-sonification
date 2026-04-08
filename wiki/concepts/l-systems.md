# L-Systems

## Definition

L-systems (Lindenmayer systems) are parallel rewriting grammars invented by biologist Aristid Lindenmayer in 1968 to model plant development. They consist of:

- **Alphabet**: Symbols (e.g., `F`, `+`, `-`, `[`, `]`)
- **Axiom**: Starting string (e.g., `F`)
- **Production rules**: Rewriting rules applied in parallel (e.g., `F → F[+F]F[-F]F`)

Each iteration rewrites every symbol simultaneously, producing exponential growth in string length — mimicking how plants grow by cell division everywhere at once, not sequentially.

## Relevance to plant sonification

L-systems are the most tractable computational representation of plant structure for our purposes:

1. **They're parametric grammars, not datasets** — the output of traversal is structured numerical event tuples (position, angle, depth, branch-length) at each step, not single compressed values
2. **They capture morphology** — branching patterns, angles, self-similarity
3. **They're deterministic** — same grammar → same structure → reproducible music
4. **Rich existing literature** — *Algorithmic Beauty of Plants* provides ready-made grammars for dozens of plant types

The L-system string itself is meaningless for sonification. What matters is the **traversal**: interpreting the string as turtle graphics commands and extracting the state at each step.

## How we use them

Our `lsystem_to_csv.py` script:
1. Defines L-system grammars (axiom + rules)
2. Iterates n generations
3. Traverses the result string, tracking turtle state
4. Outputs CSV with columns: step, symbol, x, y, angle, depth, branch_length, plus pre-computed musical mapping suggestions

The CSV becomes input for MIDI generation.

## Key parameters for musical mapping

| L-system property | Musical mapping candidate |
|-------------------|---------------------------|
| Branching depth | Register / octave |
| Angle delta | Interval size |
| Branch length | Note duration |
| Symbol type | Articulation / timbre |
| Position in sequence | Time |

## Cross-references

- [[phyllotaxis]] — L-systems can model spiral phyllotaxis using the golden angle
- [[fractal-dimension]] — L-system complexity correlates with fractal dimension
- [[musical-mapping]] — detailed mapping strategies
- [[algorithmic-beauty-of-plants]] — canonical reference for plant L-system grammars
- [[growing-music]] — musical interpretations of L-system strings
- [[plant-morphology]] — botanical form as seen, vs. generative strings

## Open questions

- Should stochastic L-systems (probabilistic rules) be used for variation, or keep deterministic for reproducibility? (Worth & Stepney note stylistic variety from stochastic rules; see [[growing-music]].)
- How to handle context-sensitive L-systems where rules depend on neighboring symbols? ([[growing-music]] suggests they reduce short-loop monotony in sequential musical renderings.)
- What's the right number of iterations before the structure becomes too dense to hear?
- How do string-based models relate to **organ-level** descriptions in [[plant-morphology]]?
