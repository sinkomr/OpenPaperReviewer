# Group C: Negative-compressibility phase transitions

### C-01: Extended negative compressibility near 5.5 T

**Check.** In Fig. 1d (colour scale −1 to 5 ×10^-11 mV cm²), the only extended blue (negative) features lie near B ≈ 5-6.5 T and n ≈ 0.1-0.5 ×10^12 cm^-2. At the other visible crossings the compressibility stays white to light blue. Recomputed check: νLL = nh/eB at n = 0.3 ×10^12 cm^-2 and B = 5.5 T is 0.3×10^12 / (5.5 × 2.418×10^10) ≈ 2.3, inside the −2 to 6 window of Fig. 2a. The claim is consistent with the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Four-step staircase between νLL = −2 and +6

**Check.** Fig. 2a shows four dark-blue diagonal bands with negative dµ/dn. They cross compressible regions and join interrupted segments of integer states between νLL = −2 and about 6 over 4.5-6.5 T. Fig. S2c shows the same pattern in D2. Because the features stay fixed in νLL as B changes, they are not tip-induced quantum dots, which would follow density instead (P-31).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Similar features in MATTG [25]

**Check.** Pierce et al. [C-004] report "four pronounced regions of giant negative compressibility" interrupting the integer states near charge neutrality in MATTG. They attribute these to transitions at which "the population of Dirac LLs, nD, abruptly jumps" between the Dirac and flat-band LLs near zero energy. The paper describes the source accurately.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Redistribution between (b,−1)/(b,0) and (B,1)

**Claim (verbatim).** "The experimentally reconstructed LL spectrum in Fig. 1f suggests that the observed negative compressibility arises from interaction-induced electron redistribution between the zeroth LL manifold of the light bilayer-like sub-band, comprising (b, −1) and (b, 0), and the first dispersive LL (B, 1) of the heavy bilayer-like sub-band." (p. 4)

**Internal evidence.** The evidence comes from two sources. (i) The labelled crossings in Fig. 1f near 5.5 T, whose labels are not independently tested (B-05) and whose energy axis is altered in this region (B-04). (ii) The three-level mean-field model (Fig. 2b-e), which reproduces the staircase once the level diagram of Fig. 2c is chosen: (b,−1) valley-degenerate, valley splittings of 1 meV for (b,0) and 3 meV for (B,1). These splittings were chosen to match the data and have no independent basis; the paper says "the microscopic origin of the differences in valley splitting within each subband remains unknown". A zeroth LL that is octet-like (b,−1),(b,0) crossing a fourfold (B,1) LL does naturally give several steps within −2 < ν < 6, so the identification is plausible. The claim is worded as "suggests".

**Literature.** The analogous MATTG analysis [C-004] also assigned the levels from a single-particle level scheme constrained by the interruption fields. The approach is standard. Here, though, the scheme rests on the band model rather than on independently fitted g-factors.

**Alternatives.** (a) Transitions among flavours of a single subband, such as valley or spin reordering within the b zeroth-LL octet, which can also produce negative compressibility. The fact that the features cross between integer states connected to different slopes argues against this, but no model with this alternative was tested. (b) A different subband assignment (B-05). Nothing in the paper excludes either.

**Standard practice.** Testing the level scheme against an independent observable, such as the magnetic-field slope of each feature or a computed LL fan (P-29, P-32).

**Strongest reading.** The negative-compressibility staircase is consistent with interaction-driven transfer between the b zeroth-LL manifold and a heavier-band LL identified as (B,1). The identification of the specific levels is plausible but not unique.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, 2a-c; Methods mean-field parameters; C-004
- **Would settle it:** a computed single-particle LL fan with the Methods band parameters showing that (b,−1)/(b,0) and (B,1) cross at the fields of the staircase, and the staircase field-slopes compared with that fan.

### C-05: Mean-field model reproduces the staircase

**Claim (verbatim).** "A phenomenological mean-field model that only retains the three LLs involved in the crossings reproduces the salient features of the staircase-like negative compressibility (Fig. 2b)." (p. 4)

**Internal evidence.** Fig. 2b reproduces the staircase seen in Fig. 2a: diagonal negative features joining interrupted integer states, with similar slopes and a similar field range (about 4.5 to 6.3 T in the simulation, 4.5 to 6.5 T in the data). The model has W, U/W, J, two valley splittings and the level offsets, all chosen for agreement. Agreement is judged by eye, with no measure of misfit and no test of how sensitive the result is to the parameters. The Methods formula dµ/dn = (h²/e²B²) ∂²G/∂ν² is dimensionally consistent only if G is an energy per unit area. G is defined from a dimensionless filling, Gk = ∫E D(E) dE, so its normalization is unclear (cosmetic; P-4). The colour scale of Fig. 2b (0 to 10) differs from that of Fig. 2a (−1 to 5).

**Literature.** The model form follows [26], which minimizes a mean-field energy over flavour fillings [C-006], and [25], which used on-site U to reproduce the analogous MATTG staircase with U ≈ 20W [C-004]. The value U/W = 3 used here is smaller. The difference is not discussed, but it is not inconsistent, since W is a fitted broadening.

**Alternatives.** A phenomenological model with this many tunable inputs could reproduce a staircase from other level schemes (see C-04). That is a limit on what the model shows, not on whether it reproduces the data.

**Strongest reading.** For the chosen level scheme, the three-level model reproduces the qualitative staircase. The claim says no more than that.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; Methods; C-004; C-006

### C-06: Occupations in the model

**Check.** Fig. 2d (B = 5.5 T) shows the (B,1) population rising while (b,−1) stays at a plateau, followed by transfers at the ν where negative dµ/dn appears. Fig. 2e (7 T) shows sequential filling. This describes the model output correctly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: The subband degree of freedom "plays a key role"

**Claim (verbatim).** "the remarkable correspondence establishes that the subband degree of freedom, like spin and valley, plays a key role in the electronic phase transitions." (p. 4)

**Internal evidence.** The "correspondence" is between the data and a model whose level scheme and splittings were chosen to produce it (C-05). Agreement is therefore evidence that such a scheme can account for the data, not that it must. The paper itself leaves the origin of the valley splittings open. That the transitions involve LLs of different subbands follows only if the labelling (B-05) is correct.

**Literature.** [C-004] drew the analogous conclusion for MATTG ("the Dirac sector can be viewed as a new flavor"), but worded it as "suggests".

**Alternatives.** See C-04 (single-subband flavour transitions; other labelling).

**Strongest reading.** The data are consistent with transitions in which subband occupation changes, and this is the most natural reading given the band structure. "Establishes" is stronger than the evidence.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2
- **Would settle it:** the same as C-04, plus a model comparison showing that a single-subband level scheme cannot reproduce Fig. 2a.

### C-08: Spatial reproducibility over 10 µm

**Check.** Fig. 2f,g show, over 10 µm at 5.5 T, transition trajectories (blue) that wiggle together with the neighbouring integer-state trajectories (grey) by a few ×10^10 cm^-2. The colour scale in Fig. 2f starts at 0, so negative values are saturated, but the trajectories are marked in 2g. The figures show what the text says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Correlated shifts reflect a density offset

**Check.** The co-moving trajectories in Fig. 2g are what a local doping offset would produce. A fixed spacing relative to the neighbouring QH states fits charge transfer among LLs locked to filling. The claim is hedged ("consistent with", "further support") and is supported to that degree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-10: Contrast with MATTG

**Check.** [C-004] reports that in MATTG "the filling factors at which these transitions appear, νi, exhibit spatial variation", and that twist-angle variations are not solely responsible ("microscopic parameters other than the twist angle contribute"). The paper's paraphrase "twist angle, strain, or other microscopic parameters" fits this. "Drastically" is the paper's own adjective. Fig. 4b of the source was not inspected, so the size of the shifts was not checked.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-11: Second device D2 with moiré

**Check.** Fig. S2c shows a staircase of negative compressibility in D2 between νLL ≈ −1 and 6 over 4.5-7 T, very similar to Fig. 2a but not identical (different field range and contrast), so the two panels are separate data (P-6). The moiré potential is evidenced by the CI/ChI lines in Fig. S2b at 8-9 T. "Remain intact" is shown for one aligned device.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-12: Phase transitions at subband LL crossings with interaction-driven redistribution

**Claim (verbatim).** "a sequence of phase transitions that occur when Landau levels of different sub-bands cross, at which strong interactions redistribute the occupation among flavors." (Abstract)

**Internal evidence.** Extended regions of negative dµ/dn that cut across compressible regions (Fig. 2a; reproduced in D2, Fig. S2c; spatially robust, Fig. 2f,g) occur where interrupted integer states of different slopes meet. Negative compressibility over an extended region of (ν, B) is a thermodynamic signature of interaction-driven abrupt changes in flavour occupation, as in [26] [C-006] and [25] [C-004]. That the crossing levels belong to different subbands follows from the different dispersions in the fan (B-03). Which levels they are is the narrower question treated in C-04.

**Literature.** [C-006]: "the population occurs through a sequence of sharp phase transitions, which appear as strong asymmetric jumps of the electronic compressibility". [C-004] gives the same interpretation in MATTG.

**Alternatives.** Negative compressibility in a single LL from exchange alone (an ordinary effect at low filling of any LL) would be confined within each LL rather than cutting across compressible regions in a staircase. The pattern seen therefore points to redistribution. Whether the features are true transitions or sharp crossovers in a finite system cannot be decided from compressibility alone (P-21), but the abrupt, extended negative regions are the accepted signature.

**Standard practice.** Two devices, spatial mapping and a model. This meets what comparable SET studies show ([C-004], [C-006]).

**Strongest reading.** As written. The abstract does not name the levels.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 2a, 2f-g, S2c; C-004; C-006

### C-13: Negative compressibility only on the electron side near CNP

**Check.** In Fig. 1d, extended negative regions appear only at small positive n. On the hole side, crossings show no comparable blue regions on this colour scale. Consistent with the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 11 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-12, C-04 (D-04, D-05)
- Registry changes made in this phase: none
