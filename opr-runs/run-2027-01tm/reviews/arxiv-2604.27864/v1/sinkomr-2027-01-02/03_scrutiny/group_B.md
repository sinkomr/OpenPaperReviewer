# Phase 3: Group B, Resonators and linear optics

### B-01: Quality after transfer

**Check.** Fig. 1f shows the expected modes after transfer. "Not affected" needs a before/after comparison on the same film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Before/after Raman linewidths on one film.
- **Summary:** The Raman modes survive processing, but no pre-processing spectrum or linewidth comparison is shown, and transport or surface quality is not tested.

### B-02: Polarization sensitivity

**Check.** Fig. 1g: the dip near 3.6 THz is present in the two parallel traces and absent in the two crossed ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The resonance appears for parallel and not for perpendicular polarization in Fig. 1g.

### B-03: Loaded resonance shift

**Check.** The dotted line in Fig. 1g runs from about 3.6 to 3.7 THz (0.11 ± 0.05 THz). The bare-array dip is several times deeper than the loaded feature. Both figures quoted, ~22% and 0.20 THz, are identical to those reference 27 reports for its graphene device [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; C-003
- **Would settle it:** Fitted centre, depth and width of both measured dips.
- **Summary:** A weaker, blue-shifted feature is visible, but the marked shift is about 0.1 THz and the dip depth falls by much more than 22% by eye; no definition is given.

### B-04: Simulation matches data

**Claim (verbatim).** "The frequency shift and resonance broadening of the optical response is clearly visible in Fig.1h, which shows the simulated transmittances, in broad agreement with the experimental data (Fig.1g)." (Section 2.1, p. 6)

**Internal evidence.** Read from the panels: measured bare minimum 0.08 ± 0.02 at 3.6 ± 0.1 THz; simulated bare minimum about 0.00 at 3.25 THz. The simulated loaded trace dips only from 0.43 to 0.40 near 3.5 THz, while Fig. 1a, also described as the simulated Bi2Se3-SSRR, dips from 0.68 to 0.22 at 3.3 THz. The crossed traces disagree in slope below 2 THz.

**Literature.** Not a literature matter.

**Alternatives.** A substrate or Fabry-Perot effect could explain baseline differences, not the two simulations of one structure differing.

**Standard practice.** One model, one geometry, one result, with the comparison overlaid.

**Authors' reply.** Section 2.4 (p. 12) attributes a ~0.3 THz shift to fabrication; that concerns the sapphire design and not the disagreement between Figs. 1a and 1h.

**Strongest reading.** Both simulation and data show a polarization-dependent resonance in the 3-4 THz region.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 1g, 1h
- **Would settle it:** Overlay simulation and TDS data and state which conductivity produced Figs. 1a and 1h.
- **Summary:** Simulated bare dip reaches zero at 3.25 THz against a measured 0.08 at 3.6 THz; the loaded simulation shows almost no resonance and disagrees with Fig. 1a for the same structure.

### B-05: Film barely changes enhancement

**Claim (verbatim).** "the field enhancement is also slightly affected by the presence of the TI film, in both its frequency behavior and magnitude" (Section 2.1, p. 6)

**Internal evidence.** SI Fig. S3: bare SSRR peak about 19 at 3.0 THz; with Bi2Se3 about 9 to 10 at 3.0 to 3.2 THz, with no peak there and a broad maximum of about 11.5 at 3.6 THz (at 3.22 THz about 10 against about 17 bare). SI S3 itself says the peak is "slightly blue-shifted and decreased"; the plot shows more than that. Fig. 1d, for the loaded structure, instead peaks at about 10 near 2.7 THz. The pointer "SI, S2" leads to a film-bending test.

**Literature.** Not a literature matter.

**Alternatives.** None; both curves are the authors' simulations.

**Standard practice.** Consistent simulations of bare and loaded structures.

**Strongest reading.** With the film the gap field is still enhanced by about 10 at the pump frequency, without a sharp resonance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. S3
- **Would settle it:** One consistent set of bare and loaded amplification spectra.
- **Summary:** The SI comparison shows the film removing the resonance peak: gap amplification near 3 THz falls from about 19 to about 9.

### B-06: SSRR amplification size

**Check.** AG is defined as a gap-average field ratio. Fig. 1d gives about 7 at 3.25 THz and SI Fig. S3 about 10; neither is more than one order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, SI Fig. S3
- **Would settle it:** State the average and peak values separately.
- **Summary:** The plotted gap-average amplification is at most about 10 and about 7 at 3.25 THz; only local colour-map values exceed ten. A field ratio is also compared with an absorption.

### B-07: DSRR enhancement of two orders

**Claim (verbatim).** "which induce a two order-of-magnitude field enhancement factor." (Conclusion, p. 16; also Section 2.4, p. 13)

**Internal evidence.** Fig. 4e colour scale ends at 60; SI Fig. S5b at 40; SI Fig. S5c gap amplification peaks at about 13 (3.65 THz) and 10.5 (BiSe/InBiSe, 3.95 THz). If "factor" meant intensity, as in SI S3 ("field intensity is up to two orders of magnitude higher"), a field ratio near 10 would do; but Section 2.4 and Fig. 4e give E/E0. The S5c peaks also sit well away from the 3.25-3.26 THz given in Fig. 4.

**Literature.** Not a literature matter.

**Alternatives.** A corner singularity of a perfect conductor can give large mesh-dependent local values; these are not an effective field.

**Standard practice.** Gap-averaged field ratio at the measured pump frequency, with mesh convergence. None is given.

**Strongest reading.** Simulated field enhancement of order ten in the gaps, with local maxima of a few tens.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4e, SI Figs. S5b, S5c
- **Would settle it:** Gap-averaged |E/E0| at 3.22 THz with mesh convergence for the DSRR on H1 and H2.
- **Summary:** The DSRR maps top out at 40 to 60 and the plotted gap amplification at about 13, so an enhancement of order ten, not one hundred, is what the simulations show.

### B-08: H1 transmission

**Check.** Fig. 4 shows H2 only; the SI shows bare sapphire arrays.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** Show the H1 transmittance.
- **Summary:** No H1 transmission data are shown.

### B-09: SSRR on sapphire

**Check.** Fig. 4a saturates at 15; Fig. 1b reaches about 30 to 40 in the gap: a factor of two to three.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 4a
- **Would settle it:** Quote gap averages for both.
- **Summary:** The colour scale is 0 to 15 on sapphire against 0 to about 45 on SiO2.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
