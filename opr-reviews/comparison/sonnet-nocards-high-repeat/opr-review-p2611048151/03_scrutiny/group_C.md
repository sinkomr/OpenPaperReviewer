# Group C: Intra-unit-cell modulation of the zero-bias conductance

### C-01: Pronounced intra-unit-cell modulation, O maxima and Cu suppression (headline)

**Claim (verbatim).** "Remarkably, the zero-bias conductance exhibits a pronounced intra-unit-cell modulation, with enhanced intensity near the O sites and a substantially suppressed response near the Cu sites." (pp. 3-4, Fig. 2(a,b))

**Internal evidence.** Fig. 2(b) is a zero-bias conductance map of about 1.4 nm by 1.4 nm (about 3.5 by 3.5 Cu-Cu spacings, from the 2 Angstrom scale bar), colour scale 0.02 to 12.51 nS, with the assigned Cu (red) and O (blue) positions overlaid; the bright blobs sit between neighbouring Cu sites on the Cu-O bonds and the Cu sites and plaquette centres are dark. The profiles of Fig. 2(c) quantify it: along A the maxima at the O markers are about 7, 8, 5.6 and 10 nS, against about 2.3, 1.8 and 2.2 nS at the Cu markers (pairwise contrast of about 2.4 to 5.6, mean of the O maxima over mean of the Cu minima about 3.6, with an undetermined background in both). The map, profiles and line scans of Fig. 3(c-g) are consistent with each other. The paper does not show the same map at a second setpoint, a second region, a second tip or the topography-correlation, and no error bar is given (P-3, P-20, P-22). The registry of the Cu and O sites on the topography is called "assigned" and not described (P-26): the surface layer imaged is a BiO layer, and the assignment of the buried CuO2 sites to the atomic maxima is the step that turns "bond-centred" into "oxygen-centred". The companion study [46] (C-006) states for the same surface that the imaged Bi atoms "reside right above the Cu atoms in the CuO2 plane", which fixes the Cu positions on the topograph; the present paper does not say so.

**Literature.** The pattern was predicted in [38] (C-001, opened in full): for an s-wave tip on a d-wave Bi2212 sample "the critical current ... has largest magnitude above O sites and it vanishes above Cu sites", with the quasiparticle LDOS in contrast "exhibiting maxima in the vicinity of Cu positions". The concurrent study [46] (C-006) reports the same on Bi2212 (its Supplementary Fig. S11, measured at 50 mK): "the Josephson tunneling signal is maximized above the O sites ... but almost vanishes above the lines connecting the next-nearest-neighbor Cu sites". Two independent groups therefore see the same pattern. The paper's introduction does not cite [38] for the pattern itself, so a reader does not learn that this is a test of a published prediction.

**Alternatives.** (i) A tip-height or matrix-element effect that is unrelated to pairing: at fixed junction resistance the tip height follows the integrated LDOS, which varies by site (the calculation in Fig. 4(a) gives a factor of about 2.5 in zero-energy LDOS across the cell), and g0 depends on the square of the local tunneling conductance. The size of this effect is not tested; it would peak at the Cu sites in the calculation of Fig. 4(a), the opposite of the observed pattern, and a factor of 2.5 in G would move g0 by about 6, so the effect is unlikely to produce an O-centred pattern, but this is my reasoning from the paper's own calculation. (ii) A mis-assigned registry (half a cell): the symmetric pattern cannot tell O sites from other bond-centred points without the topography assignment; [46] supports the assignment used. (iii) A non-Josephson background that varies with position: it is small (about 2 nS) against the peaks (see A-06). (iv) Tip asymmetry: the stronger A-path maxima (5.6-10 nS) than B-path maxima (4.4-6.4 nS) hint at some anisotropy (Q-12), which does not alter the site contrast.

**Standard practice.** An atomic-resolution claim normally shows the pattern reproduced in a second region or with a second tip, states how the lattice is registered, and separates peak from background (P-20, P-26, P-27). The first two are not in the paper; the third is addressed in A-06.

**Strongest reading.** In the region mapped, at 30 mV and 85 nA, the zero-bias conductance is highest near the sites assigned to O on the Cu-O bonds and lowest at the Cu sites, by a factor of roughly 2.5 to 5.5; this agrees with the published prediction and with an independent measurement. That the same pattern holds across the sample, tips and settings is not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c), Fig. 3(c-g); C-001; C-006

### C-02: Maxima near O sites, suppression near Cu sites along A and B

**Check.** Fig. 2(c) shows the profiles with O (circles) and Cu (diamonds) markers: the A-path maxima coincide with the O markers and its minima with the Cu markers; the B-path profile (which runs through the O sites on the other bond direction) has its maxima at the O markers (4.4-6.4 nS) and minima near 2.4 nS. "Predominantly" is accurate, since the peak heights differ by up to a factor of 1.8 along A.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Observed over multiple unit cells

**Check.** Along each path about four O sites and three Cu sites appear in Fig. 2(c), and Fig. 3(d,g) shows four O maxima. "Systematic" is justified within this one map; it says nothing about other regions, tips or samples, which the sentence does not claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Much weaker response along the diagonals (headline)

**Claim (verbatim).** "In contrast to the pronounced modulation along the Cu–O bond directions, the corresponding conductance profiles in Fig. 2(d) exhibit a much weaker response, without the prominent maxima observed near the O sites along paths A and B." (p. 4)

**Internal evidence.** In Fig. 2(d) profile C stays between about 0.8 and 3.0 nS and profile D between about 1.4 and 4.7 nS over 1.35 nm; the O-site maxima along A and B are 5.6-10 nS and 4.4-6.4 nS. The diagonal values are comparable to the Cu-site minima of the bond paths (1.8-2.5 nS), as expected for a path that goes through Cu sites and plaquette centres. The noise on the diagonal curves is about +-0.5-1 nS. Neither diagonal profile has a peak above about 4.7 nS, so "without the prominent maxima" is correct.

**Literature.** The vanishing of the critical current along the diagonals is the central prediction of [38] (C-001, conclusions: the continuum critical current "remains finite everywhere except along Cu-Cu directions", the diagonals in the paper's language) and is reported in [46] (C-006: "almost vanishes above the lines connecting the next-nearest-neighbor Cu sites").

**Alternatives.** The diagonals pass through Cu sites, where the response is low anyway; the diagonal result is therefore not independent of the Cu-site suppression of C-01, though the plaquette-centre points on the diagonals also test it. No diagonal profile through an O site exists in a four-fold-symmetric cell, so there is no better control. Residual signal: see C-05, C-06.

**Standard practice.** A symmetry-based null is normally shown on a map with enough pixels along the diagonals and a stated noise floor (P-3, P-23); the noise floor is visible but not stated.

**Strongest reading.** Along the two diagonal paths the zero-bias conductance is at or below about 4.7 nS and has no O-like maxima, whereas along the bond paths it reaches 5.6-10 nS; the diagonal signal is not shown to be zero.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c,d); C-001; C-006

### C-05: Conductance along the diagonals remains finite

**Check.** Fig. 2(d) shows 1 to 4.7 nS along C and D, above the noise; the statement is an observation and the figure shows it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Residual quasiparticle background

**Claim (verbatim).** "which may be attributed to a residual quasiparticle tunneling background." (p. 4; Fig. 2 caption: "attributed to quasiparticle background")

**Internal evidence.** Asserted without evidence. No measurement separates a quasiparticle part from a pair-tunneling part on the diagonals: no 1/R_J scaling there, no background level taken at nonzero bias, no temperature dependence. The wording in the text is "may be attributed", in the figure caption "attributed". In the calculation of [38] (C-001) the junction conductance has a full gap for |omega| < Delta_t, so a quasiparticle conductance at zero bias needs sub-gap tip states or thermal excitation, which the paper does not discuss. Cu-site spectra (Fig. 3(b)) and diagonal values are of the same size (about 2 nS), which fits a common non-Josephson floor, but also fits a residual Josephson term from tip or lattice asymmetry.

**Literature.** [46] (C-006) offers the same explanation, hedged ("may originate from other tunneling processes, considering that there are residual single-particle states near the nodes"), and handles it by subtracting the conductance at +-140 microvolt.

**Alternatives.** Residual pair tunneling from a small symmetry breaking of the junction (the calculation is for an ideal reflection-symmetric junction; [38] treats the point-like tip); instrumental noise floor; sub-gap conductance of the tip.

**Standard practice.** Test the 1/R_J scaling at a diagonal and a Cu site, or subtract a background taken at nonzero bias (P-27).

**Strongest reading.** The diagonal signal is small and unexplained by the paper's own evidence; "quasiparticle background" is a suggestion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d) caption and p. 4, no test shown; C-006
- **Would settle it:** the zero-bias conductance versus 1/R_J (or 1/R_J^2) at a diagonal point, and a peak-minus-background analysis there.

### C-07: Zero-bias peak at selected O sites, suppressed at Cu sites

**Claim (verbatim).** "As highlighted in the insets, a pronounced zero-bias conductance peak is observed at the selected O sites, whereas the corresponding feature is strongly suppressed at the Cu sites." (p. 4, Fig. 3(a,b))

**Internal evidence.** In the main panel of Fig. 3(a) only O-2 shows a clear peak (about 1.9 a.u. against a surrounding level of about 0.5-0.9); O-1, O-3 and O-4 show weaker bumps (about 1.0-1.3 a.u.). The insets (over +-2 mV) show the peaks only as small features on the gap, and O-2 is the same site that the text lists with the others. The four Cu spectra of Fig. 3(b) are flat at about 0.5 a.u. (Cu-3 slightly higher). The contrast between O and Cu is real; "pronounced" fits one of four O spectra, and the sites are "selected" without a rule given (P-7, P-22). The spectra are in arbitrary units, so they cannot be compared with the nS values of Figs. 1 and 2 (P-16). The 5.6-10 nS peaks of Fig. 2(c) at O sites correspond to a larger effect than most of the O spectra of Fig. 3(a) show.

**Literature.** None needed.

**Alternatives.** Representative-spectrum selection bias.

**Standard practice.** Show all spectra at all O and Cu sites of the map, or the mean and spread by site type (P-7, P-22).

**Strongest reading.** The Josephson peak is clear at one of the four O sites shown and smaller at the other three; it is absent or smaller at the four Cu sites.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b), Fig. 2(c)
- **Would settle it:** the full set of spectra of the map sorted by site, with the mean and spread for O and Cu sites.

### C-08: Line scan A, maxima at O sites

**Check.** Fig. 3(d) shows the distance-bias map along A with four zero-bias maxima aligned with the four O labels and none at the Cu labels; the maxima are not equal (the strongest, about 10 nS, at the topmost O). The statement agrees with Fig. 2(c). Fig. 3(c-e) is the same path as Fig. 2(c); whether it is a separate acquisition is not stated (P-19), so it is not independent evidence of reproducibility.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Reproducible across multiple lattice periods

**Check.** Paths A and B, and the maps of Fig. 3(d) and 3(g), show the recurring contrast over several periods. Amplitude differences between paths are acknowledged. As worded (across lattice periods) the claim is met by one map; it does not claim reproducibility across tips, samples or sessions, and none is shown (P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-10: Consistent with a strongly site-dependent Josephson contribution

**Claim (verbatim).** "In particular, the oxygen-centered enhancement and copper-site suppression are associated with the spatial evolution of the narrow zero-bias peak, consistent with a strongly site-dependent Josephson contribution." (p. 4)

**Internal evidence.** The line scans of Fig. 3(c-g) show that the site-dependent signal is the narrow zero-bias peak, not a broad conductance change, which is what the sentence says, and the peak was tied to Cooper-pair tunneling in B-03. The caveats of A-06 and C-07 (background not separated; only one of four O spectra is strongly peaked) apply.

**Literature.** [38] and [46] predict and report the same dependence (C-001, C-006).

**Alternatives.** A site-dependent tip-sample distance or matrix element would change the peak height as G^2 (so would also vary the quasiparticle background linearly); the pattern of the calculation (Fig. 4(a)) argues against it, see C-01.

**Standard practice.** Show that the narrow peak, and not the background, carries the site contrast (P-27); partly done by Fig. 3(c,d).

**Strongest reading.** The site contrast is carried by the narrow zero-bias peak, which is a Josephson feature by B-03; the wording "consistent with" is as much as is claimed.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c-g); C-001; C-006

## Group C summary

- Verdicts: 8 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04 (D-05, D-06, E-04)
- Registry changes made in this phase: none
