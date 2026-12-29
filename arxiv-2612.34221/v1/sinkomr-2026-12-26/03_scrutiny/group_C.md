# Phase 3: Group C: Zero-field traces and model

### C-01: Onset at -60 V

**Claim (verbatim).** "At VBG = -60 V, with electrons confined near the FOX interface, the capacitance rises sharply near VFG = -1.5 V" (p. 3)

**Internal evidence.** Fig. 3a shows the V_BG = -60 V trace rising at V_FG about -1.45 V. Fig. 2, at the same temperature, puts the accumulation onset at V_BG = -60 V at +1.5 ± 0.1 V (boundary of the black region). At V_BG = 60 V the two figures agree (-3.0 V). The magnetic field cannot move a threshold by 3 V. In Fig. 2 an onset near -1.5 V occurs at V_BG around +30 V.

**Literature.** No outside source is needed.

**Alternatives.** A sign or label error in the trace or axis, a different V_BG, or a large threshold drift between runs would each give this; the paper states none. A negative back bias should raise the front-gate threshold relative to V_BG = 0 (about +0.3 V in Fig. 2), as Fig. 2 shows.

**Standard practice.** P-15, P-18: one onset per bias across figures is required.

**Strongest reading.** A sharp rise to a flat plateau near 137 pF is shown for a trace labelled -60 V; its position disagrees with Fig. 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. 3a
- **Would settle it:** The raw -60 V sweep with its V_BG and the threshold-versus-V_BG curve.
- **Summary:** Fig. 2 places the -60 V onset near +1.5 V, not -1.5 V; the valley analysis does not use this trace's position.

### C-02: Onsets and gradual rise at positive bias

**Check.** Fig. 3a: onsets near -3.05 and -5.2 V, then a slow rise from about 129 pF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen directly.

### C-03: Front accumulation above 0.5 V

**Check.** Raw C_exp at -60 V is 137 pF, close to the computed ε_ox A/t_FOX = 138.1 pF; after subtracting the 3.7 pF pre-onset level it is 133.3 pF, 3.5% below. The comparison mixes raw and offset-corrected values, but the reading of front accumulation is the ordinary one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard front-channel accumulation.

### C-04: Quadratic background justified by SP

**Claim (verbatim).** "This quadratic form well approximates the background capacitance from numerical Schrödinger–Poisson (SP) calculations over the same voltage range." (p. 4)

**Internal evidence.** The SP background is not plotted and the fitted C_G, a, b are not given. The choice matters. In Fig. 3b the fit symbols cover the measured lines inside the fit windows, so the reviewer digitized the paper's plotted model curves, not the data. A linear-background model reproduces the 100 V curve to 0.020 pF rms (largest deviation 0.065 pF, less than the symbol half-height of about 0.09 pF) with R = 3.7 instead of 1.98; at 60 V the linear fit runs to the edge of the window (R about 20). So the figure cannot show that the data exclude a linear background, and R depends strongly on the choice. A cubic returns nearly the quadratic result (1.96, 1.76), as it must for curves generated with a quadratic, and is not evidence about the data.

**Literature.** None needed.

**Alternatives.** The curvature could come from the wave-function moving in the well, from front-channel occupation above 0 V, or from interaction terms in C_Q; only the first is claimed to be modelled.

**Standard practice.** P-2, P-10, P-22: the background that carries the extraction has to be shown.

**Strongest reading.** A quadratic background fits the data well; its agreement with the SP calculation is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Eq. 4; no SP capacitance figure
- **Would settle it:** A plot of the SP C(V_FG) over both fit windows with the fitted C_GM(V), and the fitted parameters.
- **Summary:** The calculation said to justify the quadratic background is not shown, and R depends on the background form.

### C-05: Sigmoid needed

**Check.** The step is visible in the measured 60 V trace of Fig. 4b, with a peak in its derivative at B. A reviewer refit of the plotted model curves without a sigmoid leaves rms 0.10 pF (100 V) and 0.07 pF (60 V), but those curves contain a sigmoid by construction and the data are hidden under them, so this is not an independent test of the paper's statement. That the step is in C_Q and not C_G rests on the SP argument (E-02, C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 3b
- **Summary:** A step in the measured capacitance is visible.

### C-06: Peak from interactions

**Check.** A possibility, worded as one. Refs. 30 (abstract) and 31 (arXiv copy) report compressibility-driven capacitance enhancement in other 2D systems [C-007, C-008]. A reviewer estimate (methods, Topic 4) finds exchange terms comparable to the kinetic term at these densities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Plausible mechanism, offered tentatively.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
