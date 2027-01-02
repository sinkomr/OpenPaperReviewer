# Phase 3: Group C, in-situ XRD and lattice analysis

### C-01: Reliability of the lattice parameters

**Claim (verbatim).** "Despite this phase coexistence, the diffraction peaks were sufficiently resolved to enable reliable determination of the lattice parameters of the individual phases." (Sec. 3, p.3)

**Internal evidence.** Only interpolated pole figures are shown. No 2θ profile, list of fitted reflections, fitting procedure, calibration standard or origin of the quoted uncertainties is given, and the state (low strain or 11 %) from which each parameter came is not said. The quoted uncertainty on aA (0.7 %) is large for a lattice parameter.

**Literature.** No outside value needed.

**Alternatives.** Sample displacement on a wire with a 2D detector shifts apparent 2θ; nothing shows it was corrected.

**Standard practice.** A lattice-parameter result states reflections, d-spacings, refinement and calibration (P-4, P-7, P-8).

**Strongest reading.** The phases are distinguished and parameters can be estimated to roughly the quoted uncertainties; how reliable they are cannot be judged from what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 p.2, Figs. 4-5
- **Would settle it:** Show the 2θ profiles with fitted positions, and a calibration on a standard.
- **Summary:** Phases are resolved, but no fit, calibration or diffraction profile backs the reliability.

### C-02: Small martensite fraction at low strain

**Claim (verbatim).** "a small fraction of martensite was still present in the low-strain condition (see Fig. 4 and pole figure {220}𝑀 )" (Sec. 3, p.3, Fig. 4b)

**Internal evidence.** Fig. 4b does show {220}M intensity at low strain, so martensite is present. Its amount is not estimated. The {220}M maximum is about 450 cps at low strain against about 1000 cps at 11 % strain (Figs. 4b, 5b).

**Literature.** No outside value needed.

**Alternatives.** The irradiated volume changes between measurements (C-03), so the intensity ratio is not a phase fraction.

**Standard practice.** A fraction needs intensities corrected for irradiated volume, or a statement that it was not estimated (P-5).

**Strongest reading.** Some martensite is present at low strain; that the fraction is small is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5b
- **Would settle it:** A volume-corrected phase fraction, or a length measurement of the preloaded wire.
- **Summary:** Martensite is visible, but "small" is not quantified.

### C-03: Cause of pole-figure intensity variation

**Check.** Changing illuminated volume on a thin wire is a plausible cause, but no correction or test is shown, and absorption, interpolation and variant fractions are not considered. To settle it: intensities normalised to computed illuminated volume.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p.3
- **Would settle it:** Normalise the intensities to the illuminated volume.
- **Summary:** The cause is asserted, not tested.

### C-04: Austenite lattice parameter

**Claim (verbatim).** "The austenitic phase was indexed as a cubic structure with a lattice parameter of 𝑎𝐴 = 5.72(4) Å." (Sec. 3, p.3)

**Internal evidence.** Stated with uncertainty 0.04 Å; no fit shown (C-01). With the martensite values the cell volume changes by 5.38² × 6.60 / 5.72³ − 1 = +2.1 %, uncertainty about 2.3 %.

**Literature.** Ref [21] parameters used for indexing give a = 5.77 Å, a computational paper whose abstract does not state the value [C-009]. Ni54Fe19Ga27 changes volume by about 1 % at the transformation [C-010]. Volume conservation with the martensite cell would give aA = 5.76 Å, inside the quoted uncertainty.

**Alternatives.** A low apparent value could come from sample displacement or elastic transverse contraction under preload; neither is tested.

**Standard practice.** P-2 is met (uncertainty quoted); P-4 is not (no calibration).

**Strongest reading.** The value is consistent with expectations within its quoted uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p.3; C-010
- **Summary:** Consistent with expectations within the quoted uncertainty.

### C-05: Martensite lattice parameters

**Claim (verbatim).** "The strain-induced martensitic phase exhibited a tetragonal structure with the lattice parameters 𝑎𝑀 = 5.38(1) Å and 𝑐𝑀 = 6.60(6) Å using coordinates inherited from austenite phase." (Sec. 3, p.3)

**Internal evidence.** Quoted with uncertainties; c/a = 6.60/5.38 = 1.227, matching the stated 1.23. The fit is not shown (C-01).

**Literature.** ICSD values used for indexing (a = 3.818, c = 6.496 Å, so √2a = 5.399 Å) are within about 2 standard uncertainties of 5.38(1) and 6.60(6) Å; ref [22] reports c/a about 1.20 for Ni54Fe19Ga27 [C-010], a different composition.

**Alternatives.** A modulated structure would show satellites that selected-reflection pole figures would not reveal; this does not alter the average cell.

**Standard practice.** Calibration and fit details are missing (P-4), which limits precision rather than the result.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-010
- **Summary:** Plausible values that agree with related compositions within uncertainty.

### C-06: Tetragonality consistent with large strain

**Check.** c/a = 1.23 implies a [001] tensile strain of (c/a)^(2/3) − 1 = 14.6 % at constant volume, of the size measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3 p.3
- **Summary:** The tetragonality predicts a strain of the measured size.

### C-07: XRD confirms [001] in both phases

**Claim (verbatim).** "In-situ tensile XRD measurement also confirms the preferred [001] orientation of the wire since the Bragg reflections 004 in both phases lie approximately along the wire direction" (Sec. 3, p.3-4)

**Internal evidence.** Fig. 4c ({400}A) and Fig. 5c ({004}M) show the 004 intensity at the top and bottom of the pole figure, along the wire axis.

**Literature.** No citation needed.

**Alternatives.** A second grain orientation could exist outside the beam; the text speaks of the dominant grain, and EBSD agrees.

**Standard practice.** Two methods agree (P-9).

**Strongest reading.** As written, for the measured volume.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4c, 5c
- **Summary:** The pole figures show 004 along the wire in both states.

### C-08: Lattice-derived strain 15.4 %

**Claim (verbatim).** "The axial transformation strain calculated from the measured lattice parameters is approximately 15.4 %." (abstract; Sec. 3, p.4)

**Internal evidence.** cM/aA − 1 = 6.60/5.72 − 1 = 0.1538, so the arithmetic is right. The paper gives no uncertainty; propagating the quoted ones gives sqrt((0.06/6.60)² + (0.04/5.72)²) × 1.154 = ±1.3 percentage points. A volume-conserving estimate, (6.60/5.38)^(2/3) − 1, gives 14.6 %, which does not use aA.

**Literature.** With a volume change of about 1 % of either sign [C-010] the same martensite cell gives 14.2 to 15.0 %. Lattice values for Ni54Fe19Ga27 (c/a about 1.20) give about 13 %.

**Alternatives.** A low aA (C-04) would raise the figure; this is inside its uncertainty.

**Standard practice.** The uncertainty should be carried into the derived strain (P-3, P-15).

**Strongest reading.** The calculation from the measured parameters gives about 15.4 %, good to roughly ±1.3 points; the decimal place carries no information. That is a missing caveat, not a failure of the statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p.4
- **Summary:** Arithmetic is correct; the unstated uncertainty is about ±1.3 points.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-08
- Registry changes made in this phase: none
