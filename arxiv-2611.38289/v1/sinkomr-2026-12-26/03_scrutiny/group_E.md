# Group E: simulated pathways

### E-01: Collapse nucleates Type-II

**Claim (verbatim).** "Simulations show that stripe collapse initially nucleates trivial bubbles" (Abstract)

**Internal evidence.** Fig. 5(k,l) show Type-II appearing first and every nucleation labelled stripe→II (55 events). One run, 0 K, α = 1, fixed sweep protocol.

**Literature.** Montoya et al. saw both chiral and zero-winding bubbles emerge in their equilibrium simulations [C-001]; that is not a time-resolved test.

**Alternatives.** Pinch-off of a stripe with parallel wall moments topologically gives two Bloch lines, so the result is expected for such stripes.

**Standard practice.** More than one seed; report damping dependence.

**Strongest reading.** In this simulation, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5k,l
- **Summary:** Fig. 5(l) shows all nucleations as stripe to Type-II in the run analyzed.

### E-02: Two relaxation routes

**Claim (verbatim).** "which subsequently relax either by Bloch-line rotation or through a mixed-topology intermediate containing a topologically trivial Bloch-like interior and skyrmion Néel-like surface layers." (Abstract)

**Internal evidence.** Fig. 6(e,f) and Sec. IV.D show both outcomes; Sec. IV.D notes that rotating bubbles either rotate directly or pass briefly through Type-III. Relative frequencies come from one run at α = 1 and 0 K; the 273 K run is not shown.

**Literature.** Bloch-point-mediated transformation is established in simulation [C-005], [C-006].

**Alternatives.** Branching ratios could change with damping and temperature (see F-03).

**Standard practice.** Several seeds and damping values.

**Strongest reading.** Both routes occur in the simulation as run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a-j, 6
- **Summary:** Tracked trajectories show both routes in the run analyzed.

### E-03: No direct II-I transitions

**Claim (verbatim).** "No direct Type-II to Type-I transitions (or vice versa) were observed within the simulated ensemble; topological conversion proceeded through Type-III bubbles." (Sec. IV.C, p. 6)

**Internal evidence.** Fig. 5(l) has no II→I or I→II category. With Type-III defined as any mixture of layer types, a conversion that proceeds layer by layer must pass through it unless all 25 layers switch within one 0.25 ns frame, so the result says more about depth-sequential switching than about a distinct metastable phase.

**Literature.** Consistent with the Type-III route of [C-006].

**Alternatives.** None for the observation itself.

**Standard practice.** Report Type-III residence times relative to the frame interval.

**Strongest reading.** As written, for this ensemble.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5l
- **Summary:** Consistent with the transition histogram, and expected when layers change sequentially.

### E-04: Ensemble counts

**Claim (verbatim).** "Across 48 tracked post-collapse bubbles and 96 classified transition events" (Sec. IV.C, p. 6)

**Internal evidence.** Fig. 5(k) at about 240 mT: 34 Type-I + 18 Type-II + 6 Type-III = 58 bubbles. Fig. 5(l): 55 stripe→II, 6 I→III, 47 II→III, 40 III→I, 13 III→II, 3 rotations = 164 (±1 per bar segment). The panels agree closely (III→I minus I→III = 34 = final Type-I count; 55 nucleations against 58 bubbles). 96 equals 6+47+40+3, which drops the nucleations and the III→II events; 48 is not explained.

**Literature.** None needed.

**Alternatives.** A filtered subset may be meant (for example, bubbles tracked for 4-5 ns); the paper states no filter.

**Standard practice.** One count, with the filter stated.

**Strongest reading.** There are several tens of tracked bubbles; conclusions do not depend on the exact number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5k; Fig. 5l
- **Would settle it:** The filtering rule that gives 48 and 96, or corrected numbers.
- **Summary:** Fig. 5 shows about 58 bubbles, 55 nucleations and about 164 events.

### E-05: Temperature check

**Claim (verbatim).** "Simulations were carried out at both 0 K and 273 K (see supplementary materials). Both runs showed similar behavior." (Sec. III.C, p. 4)

**Internal evidence.** No 273 K result appears in the paper. The measurements are at room temperature, above 273 K.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the finite-temperature transition counts.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C
- **Would settle it:** The supplementary transition counts at 273 K (and near 295 K).
- **Summary:** The supplement was not supplied and is not on arXiv.

### E-06: Single-layer collapse and regrowth

**Check.** Fig. 6(f) highlighted traces: near-zero extent at 1 ns, about 58 − 19 = 39 nm after 4 ns, against an 80 nm slab.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6f
- **Summary:** The highlighted traces shrink to about one layer at 1 ns and recover to about 38 nm of 80 nm.

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
