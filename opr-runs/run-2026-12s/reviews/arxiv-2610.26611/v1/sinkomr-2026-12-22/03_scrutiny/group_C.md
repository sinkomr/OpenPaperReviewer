# Group C: Ferroelectric measurements

### C-01: The plotted currents are 34–51 times too small to produce the plotted

**Claim (verbatim).** "the heterostructure retains a polarization comparable to that of BaTiO3 (16.39 vs 15.80 µC cm−2 at zero field)" (Abstract)

**Internal evidence.** Polarization in this measurement is the time integral of current density, P = ∫J dt, so over half a period |ΔP| ≤ Jmax T/2. BTO: T = 0.8 s, Jmax = 2.3 µA/cm2, so |ΔP| ≤ 0.92 µC/cm2; the loop swings 31.6 (34×). Heterostructure: 1.8 × 0.4 = 0.72 µC/cm2 against 36.9 (51×). HFO: 0.58 × 0.333 = 0.19 against 8.9 (46×). The bound uses only Fig. 6 and the stated frequencies and needs no curve fitting. One of current scale, polarization scale or frequency is wrong. A labelling error on an axis could reconcile them and restore the comparison (as an upper bound, C-04); the paper gives nothing that shows which scale is wrong. The leakage caveat in the text does not address this mismatch. Also the heterostructure loop sits near +17.6 and −19.3 at zero field, not 16.39.

**Literature.** Leaky dielectrics give loops that mimic switching [C-016].

**Alternatives.** A uniform unit error on one axis; loops measured at a much lower frequency than stated.

**Standard practice.** P-3, P-11, P-13, P-14.

**Strongest reading.** No polarization value can be taken from Fig. 6 until the scales are reconciled. If the currents are right, P is below about 1 µC/cm2.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Experimental (1.25 Hz, 1.5 Hz)
- **Would settle it:** Raw I(t), V(t), electrode area and thickness, then PUND measurements.
- **Summary:** The plotted currents are 34–51 times too small to produce the plotted polarizations.

### C-02: The local current peak is at about 7 versus 3.5

**Claim (verbatim).** "its switching-current maximum moves to a higher field (~7 vs ~3.5 kV cm−1)" (Abstract)

**Internal evidence.** Fig. 6 shows local maxima at about ±3.5 (BTO) and ±7 kV/cm (heterostructure). The heterostructure current at ±20 kV/cm is slightly higher than at 7, so this is a local maximum. Field positions do not depend on the scale problem in C-01. Whether the peak is switching is judged in C-03. One specimen each.

**Literature.** No outside source needed.

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-13.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, 6c
- **Summary:** The local current peak is at about 7 versus 3.5 kV/cm.

### C-03: A shifted peak in a leaky powder does not show stabilized

**Claim (verbatim).** "consistent with strain-stabilized ferroelectric domains" (Abstract)

**Internal evidence.** The paper itself states that the loops are leaky, that non-ferroelectric HFO shows similar current peaks, and that PUND would be needed. It nevertheless reads the peak shift as domain clamping. No domain imaging and no strain measurement (B-01). The title states stabilization.

**Literature.** Closed loops without ferroelectricity are well documented [C-016] [C-007].

**Alternatives.** Different porosity, conductivity and dielectric contrast in a two-phase compact change the field on BaTiO3 grains and move a current peak; space charge does the same. None is excluded.

**Standard practice.** P-6, P-14.

**Strongest reading.** The heterostructure compact has a current peak at higher applied field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 6; paper: P–E discussion; C-016
- **Would settle it:** PUND and frequency-dependent loops on dense electroded specimens of known thickness, plus PFM on single fibres.
- **Summary:** A shifted peak in a leaky powder does not show stabilized domains.

### C-04: The caveat is correct and supported by the HFO

**Check.** HFO, centrosymmetric, shows a comparable kind of loop. The caveat is weaker than what C-01 requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** The caveat is correct and supported by the HFO loop.

### C-05: Centrosymmetry is standard; the value shares the scale problem of

**Claim (verbatim).** "HoFeO3 is centrosymmetric at room temperature, yet it shows an apparent zero-field polarization of 4.44 µC cm−2" (Results, ferroelectric)

**Internal evidence.** Pbnm is centrosymmetric. The 4.44 µC/cm2 value is subject to the current–polarization mismatch in C-01. The cited Pintilie paper concerns Schottky contacts, not HoFeO3 [C-007].

**Literature.** No outside source needed.

**Alternatives.** None beyond those in the internal check.

**Standard practice.** P-11.

**Strongest reading.** A centrosymmetric specimen gives a hysteresis-like loop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; C-007
- **Would settle it:** Same as C-01.
- **Summary:** Centrosymmetry is standard; the value shares the scale problem of C-01.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
