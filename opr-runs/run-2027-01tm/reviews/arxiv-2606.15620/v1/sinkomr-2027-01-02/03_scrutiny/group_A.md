# Scrutiny: group A, samples and structure

### A-01: Composition of the crystals

**Claim (verbatim).** "Single crystals of Ta-substituted tungsten ditelluride, TaxW1-xTe2, with compositions x = 0, 0.05, and 0.10, were grown by the chemical vapor transport (CVT) method" (Sec. II, p. 2)

**Internal evidence.** The growth is described. No EDS, WDS, ICP or XPS result is given, and the number of crystals and their dimensions are not stated. Every doping trend in the paper is plotted against nominal x.

**Alternatives.** Ta may enter the crystals at a different level than loaded, or not uniformly. Nothing in the paper excludes this; the (006) shift (A-03) shows only that the three specimens differ.

**Standard practice.** Composition measured on the crystals that were contacted (P-9).

**Strongest reading.** Crystals were grown from charges of nominal x = 0, 0.05, 0.10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; paper: Fig. 1b
- **Would settle it:** EDS or WDS on the measured crystals.
- **Summary:** Crystals were grown; the stated Ta contents are nominal and never measured.

### A-02: Phase purity

**Claim (verbatim).** "The observed reflections are fully indexed to the orthorhombic structure with no additional peaks detected, confirming single-phase purity across the entire doping range." (Sec. III.A, p. 3)

**Internal evidence.** Fig. 1a overlays the three patterns on one linear scale; the x = 0.1 trace is weak and sits on a broad hump near 25 degrees. No indices are marked and no difference curve is shown.

**Alternatives.** Minor phases below powder-XRD sensitivity, or hidden by the overlay.

**Standard practice.** Separate, indexed patterns with a refinement residual (P-10).

**Strongest reading.** The strong reflections are consistent with the Td cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a
- **Would settle it:** Individual indexed patterns with Rietveld residuals.
- **Summary:** No obvious impurity peaks, but weak doped patterns and no refinement plot limit the purity statement.

### A-03: Peak shift

**Claim (verbatim).** "A systematic shift toward higher 2θ values is clearly observed with increasing Ta content. By Bragg's law, this indicates a progressive contraction of the c-axis lattice parameter with doping." (Sec. III.A, p. 4; Fig. 1b)

**Internal evidence.** Read from Fig. 1b: (006) at 38.17, 38.32 and 38.40 degrees (each about 0.02). Calculation: dc/c = -cot(theta) d(theta) = -2.89 x 0.00201 rad = -0.58 % from x = 0 to 0.1. The refined c = 14.054 A for x = 0 predicts (006) at 38.40 degrees, which is where x = 0.1 sits, not x = 0 (38.17 corresponds to c = 14.13 A).

**Alternatives.** Sample-height displacement in a crushed-powder mount shifts all peaks and can differ between mounts by an amount of this size. No internal standard or zero-shift refinement is reported.

**Standard practice.** Internal standard or refined displacement, and several reflections (P-10).

**Strongest reading.** The (006) maxima of the three specimens are ordered with nominal x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** Repeat scans with a Si standard.
- **Summary:** The shift is visible, but without a zero-shift standard a displacement artefact is not excluded.

### A-04: Rietveld confirmation

**Claim (verbatim).** "Rietveld refinement confirms a systematic c-axis contraction with Ta content" (Abstract)

**Internal evidence.** Only x = 0 has lattice parameters (a = 6.278, b = 3.483, c = 14.054 A), without uncertainties. No refined c for x = 0.05 or 0.1, no fit profile and no agreement factors appear anywhere. The quoted c disagrees with the x = 0 peak position in Fig. 1b by 0.08 A (0.6 %), as large as the whole doping shift (A-03).

**Literature.** Rietveld reporting practice is cited from recollection only [C-012].

**Alternatives.** A specimen-displacement offset would reconcile the numbers only if it were refined and reported; it is not.

**Standard practice.** Refined parameters with uncertainties for every composition, profile plot, residuals (P-10, P-11).

**Strongest reading.** The (006) peak moves to higher angle with nominal Ta content, which suggests a smaller c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.A; paper: Fig. 1b
- **Would settle it:** Table of refined a, b, c with uncertainties for all three samples, with profile plots.
- **Summary:** No refined parameters for doped samples and no refinement are shown; the quoted pristine c conflicts with Fig. 1b.

### A-05: Structural origin of anisotropy

**Claim (verbatim).** "Rietveld refinement confirms a systematic c-axis contraction with Ta content, identifying the structural origin of the enhanced anisotropy." (Abstract; Sec. IV)

**Internal evidence.** The link is asserted. gamma(30 K) falls from 4.901 (x = 0) to 4.592 (x = 0.05), and no gamma is given for x = 0.1, so there is no established trend to explain (D-07). No calculation or pressure/strain control connects a 0.6 % change in c to a change in gamma.

**Alternatives.** Changes in carrier density, scattering anisotropy, mobility or angle alignment could change the angular ratio; none is tested.

**Standard practice.** Independent measure of anisotropy or a band-structure calculation for the doped cell (P-7).

**Strongest reading.** Nominal Ta content and the (006) position change together.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Sec. III.D; paper: Fig. 6a; paper: Fig. 8a
- **Would settle it:** Angle-resolved quantum oscillations or DFT for the measured structures.
- **Summary:** The anisotropy increase is not established and nothing links it to the c-axis change.

### A-06: Ionic-radius mechanism

**Claim (verbatim).** "This is consistent with the substitution of Ta5+ (ionic radius ~0.64 Å) at W4+ sites (ionic radius ~0.66 Å) [38] the smaller ionic radius of Ta drives a reduction in the interlayer spacing." (Sec. III.A, p. 4)

**Internal evidence.** The radius difference is 3 %, and it is a cation-site quantity inside a covalently bonded Te-W-Te slab; the c axis is set largely by the van der Waals gap. No valence measurement is reported. The Shannon table was not opened.

**Alternatives.** Electron-count change, Te vacancies or stacking disorder can alter c.

**Strongest reading.** Ta substitution could change c; the mechanism is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A
- **Would settle it:** XPS for the Ta valence and a DFT relaxation.
- **Summary:** A 0.02 A radius difference is not shown to drive an interlayer contraction; the Ta valence is not measured.

## Group A summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
