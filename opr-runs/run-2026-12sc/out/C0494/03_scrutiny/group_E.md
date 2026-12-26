# Phase 3, group E: Seed-thickness series and loss location

### E-01: 3 nm seeds do not nucleate alpha

**Check.** The Nb and TaN 3 nm spectra show beta reflections. It holds for this process; Alegria et al. nucleate alpha-Ta with 2 nm Nb on sapphire (C-003).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Beta-rich pattern at 3 nm for this process.

### E-02: TaN thickness series values

**Claim (verbatim).** "we record values of 𝑄 𝑖,𝑇 𝑎𝑁 10𝑛𝑚 of 1.31 · 105 , 𝑄 𝑖,𝑇 𝑎𝑁 15𝑛𝑚 of 1.36 · 105 and 𝑄 𝑖,𝑇 𝑎𝑁 20𝑛𝑚 of 1.52 · 105 ." (Sec. II.D, p.6, Fig. 5d)

**Internal evidence.** Read from the markers at <n> ≈ 0.2 (±0.05e5): 10 nm 1.47e5, 15 nm 1.36e5, 20 nm 1.75e5. The printed values at <n> = 1 are 1.31, 1.36 and 1.52e5, which would need Qi to fall between <n> = 0.2 and 1, while the plotted curves are flat or rising there.

**Literature.** Not applicable.

**Alternatives.** The printed numbers may come from a fit or another data set; the paper does not say.

**Standard practice.** State how values at <n> = 1 are obtained (P-4).

**Strongest reading.** All three are about 1.3-1.8e5 with no large thickness dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Would settle it:** Tabulate the values and the interpolation used, and check the 10/15 nm labels.
- **Summary:** Plotted markers order 20 > 10 > 15 nm and sit above some printed values.

### E-03: Nb thickness series

**Check.** Markers agree with the printed values and the bands overlap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Means 1.51, 1.35, 1.18e6 with overlapping bands.

### E-04: Seed bulk not limiting

**Claim (verbatim).** "we here conclude that intrinsic losses from the seed layers are not dictating the RF-performance in either of the two cases (Nb or TaN)." (Sec. II.D, p.6-7)

**Internal evidence.** Fig. 5 shows no thickness effect outside the bands. The seeds are thin, so a uniform loss inside the seed would be expected to grow with its thickness, as the authors argue; the data disfavour that. The paper itself notes (p.6) that TaN film quality may improve with thickness, which could offset such a growth.

**Literature.** Participation-ratio analysis (C-004) applies to dielectric layers in an electric field.

**Alternatives.** A TaN structure or composition that changes with thickness, or a seed-related loss that does not scale with thickness (exposed seed edges).

**Standard practice.** A model of loss versus thickness, or a geometry series (P-11).

**Strongest reading.** Between 10 and 20 nm, a seed loss proportional to thickness is not seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D; paper: Fig. 5
- **Would settle it:** A participation or surface-impedance model of the metallic seed, or a CPW width series on the TaN and Nb stacks.
- **Summary:** No loss growing with seed thickness is seen; a thickness-dependent change of the TaN film could mask one, as the paper partly notes.

### E-05: Loss located at buried interfaces

**Claim (verbatim).** "this finding suggests that the dominating TLS losses are originating from the various involved interfaces between substrate, seed and superconductor" (Sec. II.D, p.7)

**Internal evidence.** The argument is the elimination of seed bulk (E-04, largely holds) and of surface oxides (E-06). It points to loss at surfaces or interfaces tied to the seed, but not to the buried ones in particular.

**Literature.** Metal-substrate and substrate-air interfaces dominate surface loss in simulations (C-004).

**Alternatives.** Seed-dependent etch profile or residue at the trench edge, a lossy seed edge exposed by the etch and 10 min BOE, ion-damaged Si in the exposed trench, or a lossy seed material. None is inspected.

**Standard practice.** Trench SEM and a CPW width series (P-11); TLS-model fits (P-10).

**Strongest reading.** The seed-dependent loss does not scale with seed thickness, so interfaces or surfaces tied to the seed are the likely location; buried ones are one candidate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D
- **Would settle it:** CPW width/gap series on TaN and Nb stacks with TLS fits, and SEM/TEM of the etched edges.
- **Summary:** Interfaces or surfaces are a reasonable location; no measurement separates buried interfaces from sidewalls, trench surfaces or exposed seed edges.

### E-06: Surface oxide loss the same

**Claim (verbatim).** "losses from the Ta surface oxides are supposedly the same for all samples, due to same surface treatment steps" (Sec. II.D, p.7)

**Internal evidence.** Same BOE and etch recipe; the film top is the same material.

**Literature.** The paper itself invokes Nb oxide at exposed edges (p.6).

**Alternatives.** Sidewall composition and etch profile differ with seed.

**Standard practice.** Not checked.

**Strongest reading.** Top-surface Ta oxide is likely similar across chips.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.D
- **Would settle it:** Cross-sections of the resonator edge for each stack.
- **Summary:** Plausible for the top Ta oxide, not shown for sidewalls where the seed is exposed.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-04
- Registry changes made in this phase: none
