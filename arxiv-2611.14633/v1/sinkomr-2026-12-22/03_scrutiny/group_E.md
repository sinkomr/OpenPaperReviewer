# Group E: Finite bias

### E-01: Tilted checkerboard

**Check.** The maps show a sheared checkerboard within about ±0.3 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4A, C, E
- **Summary:** Tilted alternating pattern is visible near zero bias in all three maps.

### E-02: Lobes and side lobes

**Claim (verbatim).** "exhibits a pronounced central lobe followed by rapidly decaying side lobes" (p.7)

Large and small: a deep minimum near +0.14 to +0.17 mV, then a side lobe; on the negative side only a shoulder (large: a very shallow dip near −0.13 mV). Medium: a very shallow dip near +0.17 mV and a shoulder on the negative side.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4B, D, F
- **Would settle it:** Repeat bias sweeps with a bipolar-symmetric bias scheme.
- **Summary:** Central peak and shoulders are present; clearly separated side lobes appear only on the positive side of two cavities.

### E-03: Central-lobe width

**Claim (verbatim).** "defined as the separation between the first visibility minima on either side of zero bias, increases as the cavity size decreases, from ∆V = 277 µV for the large cavity to ∆V = 296 µV for the small cavity" (p.7–8)

**Internal evidence.** Minima on both sides are readable only for the large cavity (the negative one very shallow); medium and small have only a positive-side minimum (E-02). Table S1 labels 277/295/296 µV as exponential-fit values. The Gaussian fit gives 289, 311, 302 µV. No uncertainties are given.

**Alternatives.** A 1/L scaling gives ΔV(small)/ΔV(large) = 0.439/0.371 = 1.18; the fits give 1.07 and 1.05.

**The authors' reply from the paper.** S5 and Table S1 (p.21–22) state that the values come from fits of the node model (Eq. 5, p.11), and the positive-side minima in Fig. 4 do move outward from the large (≈0.14 mV) to the small cavity (≈0.17 mV). The bias scale of about 0.3 mV therefore stands; what is needed is a statement that 277–296 µV are fit parameters.

**Strongest reading.** Envelope fits give a lobe scale of about 0.3 mV in all cavities; the positive-side minima suggest, without uncertainties, a wider lobe for smaller cavities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, D, F; Eq. 5; Table S1
- **Would settle it:** Bias data with resolved nodes on both sides, and fit uncertainties.
- **Summary:** The quoted widths are envelope-fit values, not measured node separations; positive-side minima do move outward, and the Gaussian fit order differs.

### E-04: π phase slips

**Claim (verbatim).** "The Fourier phase (bottom panels of Figures 4B, D, F) also changes by π at the visibility minima." (p.8)

**Internal evidence.** In all three panels the points run down in continuous ramps and wrap between +π/2 and −π/2, with no identifiable step at the dotted lines. The axis spans exactly π, so a step of π cannot be distinguished from no step: the panels neither show nor exclude it. The extraction method is not described (P-4).

**The authors' reply from the paper.** Their asymmetric model (Eqs. 4–5, p.11; x = 0.25, Fig. S4) has no true nodes: the phase then varies continuously, fastest near the minima. That explains the ramps, but it is not a π slip. No velocity, energy or headline conclusion rests on a slip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, D, F bottom panels; Eqs. 4–5
- **Would settle it:** Unwrapped phase on a 2π range, with the extraction described, compared with the x = 0.25 model.
- **Summary:** The phase ramps continuously and is plotted modulo π, so the stated π change at the minima is not shown.

### E-05: Bias-derived velocity

**Claim (verbatim).** "We can therefore independently determine an edge velocity v ≈ (5.6 ± 0.3) × 104 ms−1 from the bias dependence measurements." (p.8)

**Internal evidence.** v = 2eΔV L/h reproduces 5.88, 5.80, 5.30 (mean 5.66, quoted as 5.6). The Gaussian ΔV give 6.1, 6.1, 5.4. ±0.3 is the spread of three values, without fit, L or divider uncertainty. f = 137/312 is taken at zero bias, although G changes with bias (Fig 4), so f is not constant.

**Strongest reading.** Given L, the lobe-fit scale implies v of order 5–6×10⁴ m/s. v scales with L, which B-09 questions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; p.11
- **Would settle it:** Resolved nodes, bias-dependent divider correction and an independent L.
- **Summary:** A bias scale corresponding to about 5 to 6e4 m/s follows for the assumed L, but it rests on fit parameters and a length that is in question.

### E-06: Consistent velocity from T and bias

**Claim (verbatim).** "temperature and bias dependence measurements consistently yield an edge velocity v ≈ (4.9 ± 0.2) × 104 ms−1" (Abstract)

**Internal evidence.** The bias analysis gives 5.6 ± 0.3 (p.8), not 4.9 ± 0.2; the difference is 0.7, or about 2 standard deviations of the quoted errors. The abstract attributes the temperature number to both. Both velocities are proportional to L, so their agreement tests only that the thermal and bias energy scales match, not v itself.

**Strongest reading.** For the assumed L the two energy scales agree to within about 15–25 %, giving v of roughly 5×10⁴ m/s. The absolute value is uncertain by whatever L is uncertain.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6, p.8, Table S1
- **Would settle it:** Quote both values and an L uncertainty from B-09.
- **Summary:** 4.9 is the temperature value; bias gives 5.6, and both assume the same unverified length.

### E-07: Ballistic Thouless energy

**Claim (verbatim).** "supports the association of the measured bias scale with the ballistic Thouless energy" (p.8)

**Internal evidence.** E_Th from fits: 554, 589, 591 µeV; hv/L with one v predicts a ratio small/large of 1.18, observed 1.07. The thermal scale fits (D-02) also do not follow 1/L individually.

**The authors' reply from the paper.** p.8 says only that the agreement "supports" the association, and the agreement of the thermal and bias scales does not depend on L. The positive-side minima (E-03) also move roughly as 1/L. The paper goes further in excluding a disorder or charging scale, which no test here does, and calls the energy ballistic in the conclusion.

**Alternatives.** A charging scale (the paper's own estimate E_C ≈ 0.8 meV is of the same order) or bias-induced dephasing with a size-independent energy would give a weak size dependence. Neither is tested.

**Strongest reading.** The T and V_DC scales are of compatible size (a few hundred µeV).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; S3
- **Would settle it:** E_Th versus 1/L over a wider size range.
- **Summary:** Thermal and bias scales agree roughly, but the 1/L scaling that would identify a ballistic scale is not resolved.

### E-08: Envelope forms indistinguishable

**Check.** The Gaussian is closer for the medium cavity and the exponential overshoots its peak (4.8 vs 4.0 %); both miss the negative-side shoulders. The refusal to assign a mechanism is warranted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, D, F
- **Summary:** Neither envelope describes all panels; the data do not select a mechanism, as stated.

### E-09: Attribution to interaction dephasing in GaAs

**Claim (verbatim).** "Similar rapid decay was observed in GaAs QH FP interferometers and attributed to interaction-induced dephasing44." (p.8)

[C-003] reports a bias-exponential decay of visibility and suggests, by analogy with electron–electron-interaction dephasing in diffusive systems, that coupling to compressible bulk regions may cause it, stating that a theory of dephasing in this regime remains lacking. The attribution exists but is tentative, and concerns a different mechanism from the Coulomb-interaction mechanism the paper raises in its next sentence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Reword to what [44] states.
- **Summary:** The source attributes the decay only tentatively, to coupling to compressible bulk regions, and says a theory is lacking.

### E-10: Asymmetry simulation

**Claim (verbatim).** "confirming that an asymmetric voltage drop with x = 0.25 between the two QPCs accounts for the skew of the checkerboard pattern observed experimentally." (Fig S4 caption)

An asymmetric drop can produce a tilt. No fit, uncertainty or other value of x is shown, and the measured phase slope is not compared with the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** Fit x to the measured phase slope.
- **Summary:** The simulation reproduces tilt direction by eye; x is chosen rather than fitted.

## Group E summary

- Verdicts: 2 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
