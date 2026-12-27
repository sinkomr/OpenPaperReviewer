# Group B: Simulations of square arrays with and without a hole

### B-01: Hole geometry and vortex count

**Claim (verbatim).** "Hence, if for f = 1 all plaquettes would contain 1 vortex, the hole would contain M 2 vortices." (Sec. III, p. 3; hole area stated as (a M)^2 in the preceding sentence)

**Internal evidence.** Two conventions appear. (i) Fig. 1a caption: the hole is made by removing the middle M x M islands, and the innermost ring then has M + 2 islands per side (Sec. II). Removing M islands leaves a gap of M + 1 lattice spacings, so the hole spans (M + 1)^2 plaquettes. (ii) Sec. III: Ic(0) falls to 4/5 for M = 2 (N = 5) and 2/3 for M = 3 (N = 6), from "a single row of islands" missing for M = 2; Fig. 2b shows the n_hole = 0 branch peaking at 0.80 +- 0.02 and Fig. 2c a peak of 0.66 +- 0.02. With 2 x 2 islands removed from 5 x 5, a vertical cut crosses at most 3 of the 5 junction rows, so Ic(0) <= 0.6, which the figure exceeds. The 4/5 and 2/3 values fit a hole M plaquettes wide (M - 1 islands removed). Also N - M is odd in Fig. 2b, c, so a symmetric hole is impossible with M islands removed. The Fig. 2c inset shows a hole three plaquettes wide in a six-island array, i.e. convention (ii). Fig. 2c's black curve peaks at f = 0.0, 0.07, 0.135, 0.205 (spacing about 0.067, i.e. about 1/15), closer to 1/(M+1)^2 = 1/16 than to 1/M^2 = 1/9, consistent with the text's "8 oscillations over f ∈ [0, 1/2]". The legends list n_hole up to 6 (M = 2) and 10 (M = 3), beyond M^2 = 4 and 9. The experimental devices (N = 2R + M) have M islands removed.

**Literature.** Not applicable.

**Alternatives.** Not applicable: this is a definition.

**Standard practice.** One definition of M throughout, with the island coordinates of the hole (P-16, P-17).

**Strongest reading.** For the toy simulations of Fig. 2, M counts hole plaquettes and the hole holds M^2 of them; for the devices of Fig. 1 and Eq. (1), M counts removed islands and the hole spans (M + 1)^2 plaquettes. The two uses differ by one lattice spacing in the hole width; for M = 20 the hole-area period would be 1.17 G instead of 1.29 G, which does not change any later conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a caption; Sec. II; Sec. III, p. 3; Fig. 2b, 2c
- **Would settle it:** the island coordinates of the hole for every simulated and fabricated device.
- **Summary:** M is used for two different hole definitions; the vortex count M^2 holds only for the plaquette convention.

### B-02: Eight oscillations expected, four practical

**Check.** Fig. 2c, black ("only vortices in hole") curve: peaks at f = 0.0, 0.07, 0.135, 0.205, 0.27, 0.34, 0.40 and a small one near 0.45, i.e. about 8 over [0, 1/2] (reading +-0.01 in f). The coloured plaquette-populated branches (about 0.3-0.35 of Ic) exceed the black curve beyond f of about 0.25, so about 4 hole-only peaks (0.0 to 0.205) remain at the top of the envelope. This agrees with the sentence. The limits are the small array (N = 6), identical junctions and the 0 or 1 vortex per plaquette restriction (footnote [28]); the statement is about this simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Counting the black curve of Fig. 2c gives about 8 peaks, of which about 4 stay on the envelope.

### B-03: Crossover from hole-only to plaquette-populated states

**Claim (verbatim).** "We observe a crossover between oscillations due to the central hole to situations where plaquettes outside the hole also get populated with Josephson vortices." (Sec. VII; Sec. III; Figs. 2b, 2c)

**Internal evidence.** Figs. 2b and 2c show coloured regions for each n_hole and the envelope; at f above about 0.2 (2c) or 0.15 (2b) the envelope is formed by branches with vortices outside the hole and the hole-only curve (black) falls below it. Suppl. Fig. S10 shows the same for N = 40, M = 20, with a kink at f of about 0.012. Limits: tiny arrays in Fig. 2; the plaquette occupation is restricted to 0 or 1 ([28], argued in a footnote); junctions are identical; beta_L = 0.

**Literature.** Not needed beyond the paper's own simulation.

**Alternatives.** A different vortex-count restriction could move the crossover; the footnote argues multiple occupancy costs energy.

**Standard practice.** A simulation result is supported by showing it; it is not an experimental claim.

**Strongest reading.** In the simulated model (identical junctions, beta_L = 0, at most one vortex per plaquette) the envelope switches from hole-only to plaquette-populated states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 2b, 2c and S10 show the crossover in the simulated model.

### B-04: Period scales as the inverse hole area for large arrays

**Claim (verbatim).** "the oscillation period only scales with the inverse area of the hole, ∆f ∼ M −2, when the array is sufficiently large" (Sec. III, p. 3; Suppl. Fig. S1)

**Internal evidence.** Fig. S1 plots the simulated period f(0 to 1) against M^-2 for N = M + 10 (so R = 5 rings), M = 6 to 37. The points fall close to a straight line through the origin for M of about 13 and above, and below it (down to 20% at M = 8). The dashed fit line has a slope of 0.89 (pixel fit of the line, 0.892); the plotted dots themselves lie at about 0.88 / M^2 at M = 12, rising to about 0.95 / M^2 for M of about 25 and above (read +-0.02), so the period is close to, not exactly, 1 / M^2. This is a statement about proportionality to M^-2 and holds as stated. Its relation to the paper's later effective-area model (Eq. 1) is treated in C-02.

**Literature.** Not needed.

**Alternatives.** Not applicable (a simulation scaling).

**Standard practice.** The simulation is for R = 5, whereas the devices have R = 10; the paper says M of about 10 and above is needed, and all measured devices have M >= 16.

**Strongest reading.** In the paper's simulations with R = 5, the n_hole = 0 to 1 spacing is about 0.9 M^-2 (0.88 to 0.95) for M of about 13 and above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S1 shows a period proportional to M^-2, with a prefactor of 0.88 to 0.95, for large arrays.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
