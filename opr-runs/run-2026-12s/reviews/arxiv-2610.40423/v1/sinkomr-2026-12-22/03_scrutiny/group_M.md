# Group M: Temperature dependence and magnon mechanism

### M-01: PMR below 40 K

**Check.** Fig. 2a crosses zero near 40 K. [C-002] reports positive MR below 40 K and [C-006] below about 30 K. [17] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-002; C-006
- **Summary:** Fig. 2a changes sign near 40 K, in line with the cited reports.

### M-02: 160 K as monolayer Curie temperature

**Claim (verbatim).** "a shallow parabola around 160 K, the Curie temperature of monolayer CrSBr." (Results, p.5)

**Internal evidence.** Fig. 2a has its minimum near 157 K.

**Literature.** [C-001], cited by the paper as [4], gives a monolayer TC = 146 ± 2 K and places the broad bulk intralayer feature near 160 K. [C-002] also uses 146 K.

**Strongest reading.** The bulk crystal shows an intralayer ferromagnetic crossover near 160 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Replace "monolayer" with the bulk intralayer correlation scale.
- **Summary:** The monolayer Curie temperature is 146 K; about 160 K is the bulk intralayer crossover.

### M-03: High-temperature NMR origin

**Check.** The peak of negative MR near the ordering temperature is the usual spin-disorder effect and [C-002] reports the same for CrSBr. [24,25] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-002
- **Summary:** Standard spin-disorder mechanism, reported for CrSBr.

### M-04: Field closes the gap and adds magnons

**Claim (verbatim).** "applying a field perpendicular to the easy axis reduces the spin-wave gap, thereby enhancing magnon population" (Results, p.7; Fig. 2b inset)

**Internal evidence.** The inset shows the gap falling from 0.22 to about 0.03 meV between 0 and 2 T. The text says accuracy "drops after saturation".

**Literature.** Resonance data give HE = 0.395 T, Ha = 0.383 T, Hc = 1.30 T at 5 K, with a mode that softens toward saturation for fields along the hard or intermediate axis [C-004]. The source gives no saturated-state expression for H∥a; solving its equation of motion (this review) gives a mode that rises again above 2HE + Ha.

**Alternatives.** Not applicable: the point is the range of validity.

**Standard practice.** P-16: the gap must be followed over the whole measured range.

**Strongest reading.** A hard-axis field lowers the gap up to the saturation field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-004
- **Would settle it:** Compute the gap and magnon number from 0 to 3 T for H∥a and H∥c, including the saturated state.
- **Summary:** True below saturation; above it the gap reopens, and the measurements extend to 3 T.

### M-05: Calculated magnetic-field dependence

**Claim (verbatim).** "First-principles magnon-electron scattering calculations quantitatively reproduce the positive magnetoresistance, capturing its magnetic-field" (Discussion, p.18; Fig. 2b)

**Internal evidence.** Fig. 2b gives about 28% at 2 T, close to H∥c in Figs. 1b (about 27%). It stops at 2 T and its temperature is not stated. Measured H∥a saturates near 1.1 T at about 50% and stays flat to 3 T. No calculated curve is overlaid on data.

**Literature.** With the fields of [C-004] (28 GHz/T) and its equation of motion, solved by this review for the saturated state (the source prints that case only for H∥b), for H∥a at 3 T the softest mode is γ·sqrt[(H−Ha−2HE)(H−Ha−2HE+Hc)] = 28 GHz/T × sqrt(1.83 T × 3.13 T) = 67 GHz = 0.28 meV, above the zero-field 25 GHz = 0.10 meV. For H∥c at 3 T a macrospin estimate by this review gives 30 GHz = 0.13 meV. So a gap-controlled mechanism predicts fewer low-energy magnons at 3 T than at 0 T.

**Alternatives.** Other scattering or band changes could hold the resistance up above saturation; none is tested.

**Standard practice.** P-8, P-16.

**Strongest reading.** The model gives a PMR of the observed order below about 2 T for H∥c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. 1b; C-004
- **Would settle it:** Calculate MRR to 3 T at the measurement temperature and overlay it on the H∥a and H∥c data.
- **Summary:** Size is similar for H∥c up to 2 T only; the 3 T saturated PMR is outside the calculation.

### M-06: Calculated temperature and anisotropy dependence

**Claim (verbatim).** "capturing its magnetic-field, temperature, and anisotropy dependence" (Discussion, p.18; Fig. 2c)

**Internal evidence.** Fig. 2c, the only calculated temperature dependence, falls from 390% to about 250% (x) and 295% (y) at 40 K and then levels off at 210 to 260% up to 175 K. The measured MRRa,c falls from above +30% to zero at 40 K (Fig. 2a). No calculated MRR(T) is shown. Fig. 2b is identical for I∥a and I∥b, whereas the measured high-field signs are opposite (Fig. 1b,c).

**Literature.** Positive MR below about 40 K is established experimentally [C-002].

**Alternatives.** The paper says the PMR is masked by the NMR background above 40 K (p.8); Fig. 2a shows only about −5% there. Fig. 2c is also a ratio of magnon-only resistivities, while MRR divides by the total resistance, so other scattering that grows with temperature could dilute the effect; the paper leaves the relative strength of the mechanisms open (pp.8–9). Neither is calculated.

**Standard practice.** P-8: a claim of quantitative reproduction needs calculated and measured curves on the same axes.

**Strongest reading.** The calculated gap effect weakens with temperature, by about a quarter to a third between 8 and 40 K, in the direction of the data; quantitative reproduction of the temperature or anisotropy dependence is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Fig. 2c; paper: Fig. 2b
- **Would settle it:** Compute MRR(T) at 3 T and compare with Fig. 2a, stating any background added.
- **Summary:** Only a qualitative weakening with temperature is shown; the calculated gap effect stays above 200% to 175 K, while the measured PMR is gone by 40 K.

### M-07: Magnon gap as the origin of PMR

**Claim (verbatim).** "our systematic study identifies magnetic-field modulation of the magnon band gap as the origin of the anisotropic positive magnetoresistance component." (Discussion, p.18)

**Internal evidence.** Support is the calculation of Fig. 2 and the absence of PMR for H∥b. The paper itself says further work is needed "to quantify the relative strength" against other mechanisms (p.9). The PMR is flat from saturation to 3 T, where the gap has reopened (see M-05).

**Literature.** [C-002], cited as [18], attributes the low-temperature positive MR of CrSBr, with the same a/c versus b anisotropy and gate tunability, to carrier-mediated ordering of magnetic defects. The paper calls the origin "debated" and does not test this. [C-004] gives the resonance fields used in M-05.

**Alternatives.** Defect ordering [C-002]; magnetization-direction dependence of the bands; anisotropic MR; contact resistance changes with canting. None is excluded by a measurement.

**Standard practice.** P-6, P-9: a test whose outcome differs between magnon and defect pictures, for example field dependence well above saturation (to 9 T, available on this cryostat) or a defect-controlled sample series.

**Strongest reading.** Magnon-gap modulation is a candidate contribution below saturation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. 1b; C-004; C-002
- **Would settle it:** MRR to 9 T at several temperatures compared with the calculated magnon MRR, plus samples of differing defect density.
- **Summary:** No measurement isolates the mechanism, it does not cover the saturated regime, and a published alternative is not tested.

### M-08: No PMR along easy axis explained

**Claim (verbatim).** "Note that this naturally explains the absence of PMR when H is applied along the easy axis" (Results, p.8)

**Internal evidence.** For H∥b the reversal is a spin flip, without a continuous hard-axis softening; no H∥b magnon calculation appears in the main text, and the gap also changes with H∥b before the flip [C-004].

**Strongest reading.** A hard-axis field softens a mode that an easy-axis field does not soften in the same way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8; C-004
- **Would settle it:** Show the calculated MRR for H∥b.
- **Summary:** Plausible qualitatively, but no H∥b calculation is shown.

### M-09: Calculated MRR independent of current direction

**Check.** Fig. 2b shows the two curves superimposed, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Fig. 2b shows superimposed curves.

### M-10: 19-fold resistivity anisotropy

**Claim (verbatim).** "this magnon-scattering contribution is strongly anisotropic, with the magnon-electron layer resistivity about 19× larger along a than along b (Figure S.32)" (Modelling, p.13)

**Internal evidence.** Stated with a supplementary figure that is not available.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.13
- **Would settle it:** Supply Fig. S.32 and the calculation.
- **Summary:** Fig. S.32 was not supplied.

### M-11: One anisotropy gives opposite signs

**Claim (verbatim).** "this single anisotropy is enough to produce an opposite magnetoresistance sign along the two directions (Figs. S.47 and S.48)" (Modelling, p.13)

**Internal evidence.** The sign-reproducing ladder calculation is in Figs. S.47 and S.48.

**Strongest reading.** A ladder network can in principle weight the two terms differently for two in-plane resistances.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.13
- **Would settle it:** Supply the calculation with all parameters.
- **Summary:** The ladder calculation is only in the supplement.

## Group M summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: M-04, M-07, M-10
- Registry changes made in this phase: none
