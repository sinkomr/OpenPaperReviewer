# Group C: Negative compressibility and mean-field model

### C-01: Negative compressibility near 5.5 T

**Claim (verbatim).** "those near B = 5.5 T and n = 0.3 × 1012 cm−2 stand out because dµ/ dn is negative over extended regions, while it remains small but positive at other crossings." (p. 3; Figs. 1d, 2a)

**Internal evidence.** Fig. 2a shows narrow ridges at the bottom of the colour scale (-1 x 10^-11 mV cm^2) crossing otherwise compressible regions; Fig. S2c shows the same in D2. No line cut with a zero level is given, so the depth and the sign at "other crossings" cannot be read accurately (P-25).

**Literature.** Negative compressibility at sub-band transitions was reported in twisted trilayer graphene [C-007].

**Alternatives.** A SET offset or gate-leak artefact would not form ridges that move with field and filling.

**Standard practice.** Line cuts would strengthen it; optional for the existence claim.

**Strongest reading.** As written for the region shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, S2c
- **Summary:** Dark ridges below zero are clear in two devices, though no line cuts are shown.

### C-02: Four-step staircase

**Claim (verbatim).** "Four pronounced features with dµ/ dn < 0 extend through the intervening compressible regions and form a staircase pattern that connects segments of quantum Hall states at successive fillings between νLL = −2 and +6." (p. 4; Fig. 2a; abstract)

**Internal evidence.** Read from Fig. 2a: four main diagonal ridges between about 4.4 and 6.4 T. Fig. 2g gives four transition densities at 5.5 T (nu about -0.7, 1.4, 2.6, 5.4) stable over 10 um. Fig. S2c shows the staircase in D2.

**Literature.** Analogous to [C-007], which found four such regions.

**Alternatives.** None that reproduces field-dependent ridges in two devices.

**Standard practice.** Two devices (P-17).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2g, S2c
- **Summary:** Four ridges forming a staircase are plainly visible and recur in a second device.

### C-03: Cause: sub-band redistribution

**Claim (verbatim).** "the observed negative compressibility arises from interaction-induced electron redistribution between the zeroth LL manifold of the light bilayer-like sub-band, comprising (b, −1) and (b, 0), and the first dispersive LL (B, 1) of the heavy bilayer-like sub-band." (p. 4; abstract; Fig. 2)

**Internal evidence.** The ridges move with field as expected for crossings with a dispersing level, which supports participation of two sets of levels with different field dependence. The specific assignment rests on a phenomenological model with W, U/W, J and two valley splittings chosen for best agreement; the authors note the origin of the splittings is unknown. In the model at 5.5 T (b,0) stays empty (Fig. 2d), so (b,0) does not take part there. The energy term as written cannot produce redistribution (C-05).

**Literature.** The mechanism parallels [C-007].

**Alternatives.** Isospin (spin or valley) transitions within one manifold, or other level assignments, are not tested against the data.

**Standard practice.** A sensitivity scan and an independent assignment, for example tilted field or D dependence in the SET device (P-9, P-29).

**Strongest reading.** The transitions occur where levels of different field dispersion cross, consistent with inter-sub-band redistribution.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-d, p. 4, p. 8
- **Would settle it:** A calculated single-particle spectrum plus model parameter scan showing that no other assignment reproduces the four ridges.
- **Summary:** Sub-band redistribution is plausible, but the specific level scheme rests on a tuned model whose equations as printed are inconsistent.

### C-04: Model reproduces the staircase

**Claim (verbatim).** "A phenomenological mean-field model that only retains the three LLs involved in the crossings reproduces the salient features of the staircase-like negative compressibility (Fig. 2b)." (p. 4; Fig. 2b)

**Internal evidence.** Fig. 2b shows diagonal minima forming a staircase similar to Fig. 2a. Its colour bar runs 0 to 10, while the data use -1 to 5, so any negative value is clipped to the bottom colour and neither sign nor depth can be read. The simulation also has broad low regions above nu = 2 at 6-7.5 T that are much larger than anything measured, and narrow vertical low lines at half-integer-like fillings at high field where the data show fewer.

**Literature.** Similar models were used in [C-007] with U about 20W, against U/W = 3 here.

**Alternatives.** Agreement was obtained by choosing parameters.

**Standard practice.** Same colour scale and line cuts for data and model; parameter sensitivity.

**Strongest reading.** The model reproduces the geometry of the staircase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Would settle it:** Replot Fig. 2b on the data's colour scale with line cuts at 5.5 and 7 T.
- **Summary:** The staircase geometry is reproduced; the colour scale starts at zero, so sign and depth cannot be read and a replot is needed.

### C-05: Interaction energy as written

**Claim (verbatim).** "The kinetic and interaction terms are given by Gk = ED(E) dE and GU = U i,j νi νj − J i νi2" (p. 8 Methods)

**Internal evidence.** Sum over all i,j of nu_i nu_j = (sum nu_i)^2 = nu^2. With J = 0, G_U = U nu^2 does not depend on how nu is divided, so minimising G at fixed nu gives the non-interacting occupations, and d2G/dnu2 = d2G_k/dnu2 + 2U. G_k is then the minimum single-particle energy, which is convex in nu, so dmu/dn >= 2U h/(eB) > 0. This contradicts both the stated negative compressibility and the parameter J = 0. A sum over i<j (or i != j), giving U (nu^2 - sum nu_i^2)/2, would favour polarisation and is presumably what the code does. The rendered page (p. 8) shows the sum over i,j with no restriction. Separately, if G is per flux quantum, as G_k = integral of E D(E) dE with nu = integral of D dE implies, then dmu/dn = (h/eB) d2G/dnu2 and the printed (h/eB)^2 has one factor too many (it would be right for G per unit area).

**Literature.** Ref. [25] describes the same kind of on-site model [C-007]; ref. [26] writes the interaction as a sum over distinct flavours, alpha not equal to beta [C-009].

**Alternatives.** A typographical error in the Methods is the likeliest reading.

**Standard practice.** Equations should reproduce the figure (P-29).

**Strongest reading.** A repulsion that depends on flavour polarisation was probably used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8 Methods; algebra above
- **Would settle it:** State the correct expression and release the code.
- **Summary:** With J = 0 a sum over all i,j equals U nu^2, constant at fixed filling, so no redistribution or negative compressibility can result.

### C-06: Occupation transfer at 5.5 T

**Claim (verbatim).** "The calculated occupations show that the intervals of negative dµ/ dn at B = 5.5 T coincide with the transfer of electron population between (b, −1) and (B, 1) (Fig. 2d)." (p. 4; Fig. 2d)

**Internal evidence.** Fig. 2d has two grey marks, near nu = -1.1 and 4.8, each with a small step in the two curves. Elsewhere both fillings rise together or one is flat, with no visible backward transfer. The measured transitions at 5.5 T (Fig. 2g) sit near nu = -0.7, 1.4, 2.6 and 5.4 (converted with nu = nh/eB). The text does not say which intervals are negative in the calculation.

**Literature.** None needed.

**Alternatives.** Weaker transfers may be hidden by the line width.

**Standard practice.** Show the calculated dmu/dn(nu) at 5.5 T beside the occupations.

**Strongest reading.** The model has occupation jumps between the two levels at some of its transitions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2g
- **Would settle it:** A 5.5 T line cut of model dmu/dn over measured data, with occupations.
- **Summary:** Fig. 2d marks only two small occupation jumps, while four negative features are measured at that field.

### C-07: Sequential filling at 7 T

**Check.** Fig. 2e shows (b,-1) filling first without jumps and no abrupt transfer; (b,0) and (B,1) overlap partly, so "sequential" is loose. The measured 7 T cut has no diagonal ridge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model output agrees with the absence of diagonal ridges at 7 T.

### C-08: Spatial reproducibility

**Check.** Four transition trajectories persist across the 10 um scan with small shifts. It is one line in one device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly by the line scan.

### C-09: Disorder offset and assignment

**Claim (verbatim).** "The nearly fixed positions of the transitions relative to the neighboring quantum Hall states further support their assignment to charge redistribution among the crossing LLs." (p. 4; Fig. 2g)

**Internal evidence.** In Fig. 2g the transition and Hall-state trajectories wander by similar small amounts; the correlation is judged by eye and not quantified.

**Literature.** [C-007] saw large spatial variation in a moire system.

**Alternatives.** Any transition set by filling, including a spin or valley one within a manifold, would shift with a density offset.

**Standard practice.** Quantify the correlation.

**Strongest reading.** The transitions occur at fixed filling across the scanned line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, 2g
- **Would settle it:** Plot transition filling against position with uncertainties.
- **Summary:** A common density offset shows the features are tied to filling, not which levels exchange charge.

### C-10: Second device with moire

**Check.** Fig. S2c shows the staircase in D2 over a similar field and filling window, and Fig. S2b shows moire states as evidence of alignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Replicated in the second device as shown.

### C-11: Comparison with twisted trilayer

**Claim (verbatim).** "In magic-angle twisted trilayer graphene, by contrast, the negative-compressibility features shift drastically relative to neighboring quantum Hall states, due to additional spatial variations in twist angle, strain, or other microscopic parameters [25]." (p. 4)

**Internal evidence.** Used only as a contrast.

**Literature.** The source states that filling factors of the transitions vary spatially and that "twist angle variations are not solely responsible", pointing to unspecified microscopic parameters [C-007]; the word strain does not occur in the text opened.

**Alternatives.** None.

**Standard practice.** Cite as reported.

**Strongest reading.** Transitions there vary spatially for reasons only partly tied to twist angle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Reword to match the source.
- **Summary:** The source reports spatial variation not solely explained by twist angle; it does not attribute it to strain.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
