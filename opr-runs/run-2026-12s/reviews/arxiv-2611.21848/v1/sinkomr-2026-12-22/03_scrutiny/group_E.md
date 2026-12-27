# Phase 3: Group E, THz spectroscopy

### E-01: Spectroscopic TC near 14 K

**Check.** ρs reaches zero near 14 K (pristine) and about 14.5 K (patterned). This is above the 12.2–12.9 K transport TC of other chips of thinner or unstated thickness; no transport TC of ZEP6 is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(e)
- **Summary:** Response vanishes near 14–14.5 K in both regions.

### E-02: Gap consistent with BCS

**Check.** Calculation: h × 1 THz = 4.14 meV; 3.5 kB × 14 K = 4.22 meV. At 9 K the BCS gap is about 10% below its T = 0 value (recollection), which the rough comparison absorbs. The thin-film peak-at-gap statement is attributed to [33]; only its abstract was read [C-010], which does not state it, so that step rests on established theory as recalled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a,b)
- **Summary:** 1 THz = 4.1 meV; BCS gives a similar value.

### E-03: Gap scale little changed

**Check.** Peaks near 1.01 THz (pristine) and 0.92 THz (patterned) at 9.2 K; pristine frequency spacing is about 0.11 THz. The wording is appropriately cautious.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a,b)
- **Summary:** Peak positions differ by about 10%.

### E-04: Reduced superfluid density

**Claim (verbatim).** "Cryogenic THz time-domain spectroscopy further reveals a reduced superfluid density in the nanopatterned region relative to pristine NbN" (Abstract; Sec. III.E, Fig. 7)

**Internal evidence.** The low-frequency phase at 9.2 K is visibly smaller for the patterned region (about 0.55 vs 0.80 rad at 0.23 THz). From the plotted |r| and phase I recomputed ω Im[1/r] over 0.3–0.6 THz: flat in both regions, ratio 0.68 before the 5% prefactor.

**Literature.** THz-TDS returns both parts of the conductivity of a thin film [C-011]; the thin-film transmission relation goes back to transmission studies [C-010], read in abstract only.

**Alternatives.** Different acquisition or processing between regions (the frequency grids differ, 0.11 vs 0.049 THz, and the patterned curves are much smoother), a substrate echo inside one time window, or local film thickness differences. A ratio this far below 1 in the phase itself is unlikely to be all processing, but the paper excludes none of these.

**Standard practice.** State time windows, padding and apertures; measure an unpatterned region pair as a control (P-5, P-21).

**Strongest reading.** The patterned region has a lower superfluid stiffness than the pristine region; its exact size is less certain (E-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(c–e)
- **Summary:** The smaller phase response of the patterned region implies lower stiffness; recomputation gives a ratio near 0.7.

### E-05: Stiffness at 62%

**Claim (verbatim).** "At the lowest measured temperatures, the superfluid stiffness of the nanopatterned region is approximately 62% of the pristine value." (Sec. III.E, Fig. 7(e))

**Internal evidence.** The plotted marker ratio at 9.2 K is 0.645 (0.65 at about 9.1 K over a pristine value normalised to 1), not 0.62; ratios at 10.1 and 11 K are 0.64 and 0.68. Recomputing from panels (a–d) gives 0.68, or 0.65/0.72 with the 5% prefactor applied either way. G_N and n are not given, so its direction cannot be checked.

**Literature.** Not needed.

**Alternatives.** See E-04.

**Standard practice.** Uncertainty and prefactor values (P-3, P-21).

**Strongest reading.** The ratio is about 0.65–0.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(c–e); Sec. III.E
- **Would settle it:** Tabulated conductivity with G_N, n and uncertainties.
- **Summary:** Fig. 7(e) plots 0.645 at 9.2 K and no uncertainty is given; recomputation allows 0.65–0.72.

### E-06: Larger than area reduction

**Claim (verbatim).** "This reduction is far larger than the estimated area reduction from the nanopatterned holes." (Sec. III.E)

**Internal evidence.** With d = 30 nm the hole area fraction is f = π(15 nm)²/(100 nm)² = 0.071, so 38% is indeed larger than 7%.

**Literature.** Calculation (dipole-level effective medium for insulating circles in a 2D sheet, assumed valid for dilute holes): σeff/σ = (1 − f)/(1 + f). It gives 0.87 for d = 30 nm and 0.70 for d = 47 nm (f = 0.17).

**Alternatives.** If the etched holes are near the resist size (B-03), geometry alone accounts for most of the measured reduction; edge damage of a few nm would add to the effective hole.

**Standard practice.** Compare with an effective-medium or current-flow calculation using measured hole sizes (P-6).

**Strongest reading.** The reduction exceeds the hole area; whether it exceeds what geometry predicts is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.E; Fig. 3
- **Would settle it:** Measured NbN hole size and a 2D current-flow calculation.
- **Summary:** Area fraction is not the right geometric baseline, and the hole size used is unestablished.

### E-07: Frequency-independent estimator

**Check.** 1/r = (1+n+Z0 Gs)/(1+n+Z0 GN), so Im[1/r] = Z0 G2/(1+n+Z0 GN) for real GN; ω G2 is proportional to ns. Recomputed values vary by a few percent over the window. Validity also requires the substrate echo to be excluded, which is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.E; Fig. 7
- **Summary:** Algebra checks, and the product from plotted data is flat over 0.35–0.57 THz.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
