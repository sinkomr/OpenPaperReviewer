# Phase 3: Group C

### C-01: Baseline fit to natural diamond and B1

**Claim (verbatim).** "jointly fitting the high-temperature thermal-conductivity data for a natural diamond (Nat) and B1."

**Internal evidence.** Fig. S6, the parameters, the fit range and the expressions are not supplied; the origin of the natural-diamond data is not stated; B1 temperature data are not shown.

**Literature.** Callaway fits of this kind are common (general knowledge; no source opened).

**Alternatives.** Two-sample fits with separate AU, Apd and roughness for each can leave the shared terms weakly constrained; nothing shown excludes this.

**Standard practice.** Fits and parameters for the reference samples should be shown (P-11).

**Strongest reading.** A baseline was built in the way described; its quality cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** The Supplementary Information with Fig. S6, parameters and the natural-diamond source.
- **Summary:** All model conclusions rest on a fit that cannot be seen.

### C-02: Strain field significant

**Claim (verbatim).** "mass perturbation alone is insufficient to account for the observed suppression, and strain-field contribution is significant."

**Internal evidence.** Model I gives 2529 with cV = cN; recomputing Eq. 3 (V0 5.67e-30 m3, v 13.3 km/s) gives Apd 1.82e-3, matching Fig. 3c. The inference that strain matters requires cV to be no larger than cN. A bound on NV concentration does not bound isolated vacancies, clusters or other vacancy complexes.

**Literature.** Ref. 20 does report that vacancies scatter much more than Born perturbation theory predicts [C-001], which favours a large effective strength.

**Alternatives.** More vacancy-type scatterers than N atoms, or other defects, could produce the shortfall with mass-only strength.

**Standard practice.** Vacancy content needs measurement, for example the GR1 line or positron annihilation (P-12).

**Strongest reading.** If vacancy-like scatterers number no more than the N atoms, mass contrast alone does not reproduce 2100.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-001
- **Would settle it:** A measured vacancy concentration in B14.
- **Summary:** The inference holds only if vacancies do not exceed nitrogen, which is not measured.

### C-03: Model II value

**Check.** Eq. 3 with S = -3.2 and cV = cN gives Apd 3.92e-3, matching Fig. 3c; the 2130 value itself depends on the unseen baseline but agrees with the plotted curve. The paper states the 100% assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated prediction follows from the stated inputs.

### C-04: Model III shows the 100% assumption is excessive

**Claim (verbatim).** "indicating that the 100% vacancy concentration produces excessive suppression in the predicted thermal conductivity."

**Internal evidence.** Model III (S = -6, cV = cN) gives 1593 against a measured 2100. A shortfall cannot separate too many vacancies from too large an S; Model II with the same concentration gives 2130.

**Literature.** An irradiation study of type-IIa diamond gives R = 2.4e-21 n_V cm K/W at 320 K [C-003], which implies κ of about 2490 for n_V = 7.1e17 on a 2600 baseline (computed here), far weaker than Model III. Its n_V is calculated from an assumed displacement energy and no recombination, not measured, so this is an indication only.

**Alternatives.** The S = -6 parameterization may be too strong or not from ref. 20 (C-05).

**Standard practice.** Compare the scattering strength with independent data before inferring concentration (P-12).

**Strongest reading.** With S = -6, cV = cN over-suppresses, so that pair of inputs cannot both be right; this alone does not show which is wrong. The paper presents -6 as an input and then varies cV (p. 15).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 15; C-003
- **Would settle it:** Independent measurement of vacancy concentration.
- **Summary:** Over-suppression holds for S = -6; the mismatch alone cannot say whether concentration or strength is wrong.

### C-05: S = -6 taken from first principles

**Claim (verbatim).** "Model III adopted the first-principles Green's-function and T-matrix vacancy-scattering result20. In this parameterization, the effective perturbation replaces the entire mass-and-strain term"

**Internal evidence.** The value is stated, not derived.

**Literature.** The abstract of ref. 20 says Born underestimates the vacancy cross section by a factor of 10 and gives no value of -6 [C-001]; the full text was not reachable. Whether -6 is in it, and with what baseline, could not be checked. A squared perturbation of 36 is not obviously the same as a tenfold cross-section.

**Alternatives.** The value may be a shortcut from later work rather than from ref. 20.

**Standard practice.** State where in the source the number appears and how it maps into Eq. 3 (P-12).

**Strongest reading.** Ref. 20 finds vacancy scattering about ten times the Born estimate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** The full text of ref. 20, with the line or figure giving -6.
- **Summary:** The source value could not be checked and drives Models III and IV.

### C-06: Model IV reproduces room-temperature value

**Claim (verbatim).** "first-principles-derived scattering parameters can reproduce room-temperature thermal conductivity of the high NV concentration sample under a vacancy concentration assumption (~30% of the total Nitrogen concentration)"

**Internal evidence.** The 30% was chosen to match the measured 2100 (p. 15), so agreement is a calibration, not a prediction. The paper says both of these (calibration on p. 15; Models II and IV both match, p. 16). Model II reproduces it with S = -3.2 and cV = cN: only the product cV S^2 is fixed. My Eq. 3 recomputation gives Apd 4.05e-3 at 30%, against 3.88e-3 in the text and about 4.0e-3 plotted.

**Literature.** The source of -6 is unchecked (C-05), so 'first-principles-derived' is not established here. The irradiation estimate gives about 2570 for n_V = 0.3 n_N [C-003], on a calculated vacancy yield (indication only).

**Alternatives.** Any pair with the same cV S^2 fits.

**Standard practice.** An independent value of cV is needed (P-12).

**Strongest reading.** With S set to -6 and cV fitted to 30% of N, the Callaway model matches the room-temperature value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 15-16, Fig. 3c; C-001
- **Would settle it:** Measure vacancy concentration and predict κ with no adjusted parameter.
- **Summary:** A fitted concentration gives the match; the first-principles origin of the scattering strength could not be checked.

### C-07: Temperature dependence not reproduced

**Claim (verbatim).** "none of the four models satisfactorily captures the measured temperature dependence over the full experimental range."

**Internal evidence.** Fig. 3d: II and IV agree within bars at 300-450 K and fall below the bars at 500 and 550 K; III is low throughout; I is high at 300 K and low at 550 K. Measured slope is about T^-0.86.

**Literature.** No outside data for B14.

**Alternatives.** The mismatch may come from the baseline or from TDTR inputs at high temperature, which affects the interpretation (C-08) but not this comparison.

**Standard practice.** Error bars are not defined (P-2).

**Strongest reading.** None of the four plotted curves passes through all six points within the bars.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** The plot shows each model missing at least one end.

### C-08: Misfit attributed to colour centres

**Claim (verbatim).** "the Callaway model adopted above maybe limited to describe the interaction between phonons and color centers."

**Internal evidence.** The only evidence is the misfit at 500-550 K and the low-strength Model I.

**Literature.** Ref. 20 computes defect scattering with a frequency dependence beyond omega^4 [C-001], so a limited model is plausible.

**Alternatives.** Unverified baseline above room temperature (no B1 temperature comparison shown), errors in the temperature dependence of Al or diamond properties in TDTR, or wrong N and U parameters would give the same misfit.

**Standard practice.** Show the same model against B1 versus temperature (P-3, P-11).

**Strongest reading.** The adopted parameter set does not describe B14 above 450 K. The sentence is hedged, and the abstract and Conclusions report only the misfit, not this cause, so no conclusion changes without it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 12
- **Would settle it:** B1 κ(T) measured the same way and compared with the baseline.
- **Summary:** The misfit is not isolated to colour centres.

### C-09: 30% fraction overestimated

**Claim (verbatim).** "Since 𝑓B1 ≤ 1, the fraction from Model IV in B14 is greatly overestimated."

**Internal evidence.** Eq. 7 recomputes to 3.88. It shows that 30%, 92, 7.12 and f_B1 ≤ 1 cannot all hold for NV fractions, implying NV/N in B14 of at most about 7.7%. The 92 is a lower bound, which strengthens this, but 7.12 is not established (A-07) and would need to exceed about 28 to remove the contradiction. The model's cV is total vacancies, not NV.

**Literature.** None opened that measures either fraction for these samples.

**Alternatives.** Vacancies not bound to N would make cV = 0.3 cN possible even with few NV centres.

**Standard practice.** Requires calibrated NV concentrations (P-9).

**Strongest reading.** If the optical ratio is near the concentration ratio, fewer than about 8% of B14's nitrogen atoms are in NV centres; the vacancy concentration is not thereby bounded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-07
- **Basis:** paper: Eq. 7, p. 18
- **Would settle it:** Absolute NV and total vacancy concentrations in B14.
- **Summary:** The arithmetic limits the NV fraction, not the vacancy fraction, and rests on the PL factor.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07, C-09
- Registry changes made in this phase: none
