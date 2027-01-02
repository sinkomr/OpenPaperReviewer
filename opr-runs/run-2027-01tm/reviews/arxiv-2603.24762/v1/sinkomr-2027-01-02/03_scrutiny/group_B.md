# Scrutiny, group B: Zero-field transport and gap

### B-01: Zero-field behaviour

**Check.** All four zero-field ρ(T) curves in Figs. 2a-d increase monotonically on cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a-d
- **Summary:** All four zero-field curves rise on cooling over the whole range.

### B-02: Insulating trend with x

**Claim (verbatim).** "GdPS1-xSex is more insulating with Se substitution" (Results, p. 8; Conclusion, p. 17)

**Internal evidence.** Zero-field ρ from Figs. 4c,d (Ω cm) at 2/5/10/50 K: x = 0.25: 6400/5000/3000/14.4; x = 0.35: 5000/1480/160/0.52. Figs. 2c,d give 300 K values of about 0.12 and 0.011. So x = 0.25 exceeds x = 0.35 by 1.3 to 28 times at all these temperatures. Only the ratio ρ(2 K)/ρ(300 K) rises with x: about 93, 830, 7×10^4, 5×10^5.

**Literature.** Undoped GdPS crystals span ρ(2 K) = 31-208 mΩ cm [C-001], which reaches the x = 0.1 values (0.12-0.28 Ω cm).

**Alternatives.** P-vacancy doping differing between growths, air degradation, or contact geometry could set the order; no measurement separates these from x.

**Standard practice.** No undoped crystal from the same growth campaign was measured (P-7), one crystal per x is shown (P-17). Checklist: P-3, P-5, P-7, P-17.

**Strongest reading.** The Se-containing crystals x ≥ 0.2 are far more resistive at low temperature than reported GdPS; the dependence on x among them is not monotonic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c,d, 4c,d; C-001
- **Would settle it:** ρ(T) of several crystals per x, plus x = 0 grown the same way.
- **Summary:** Se crystals are more insulating than literature GdPS, but x = 0.25 is more resistive than x = 0.35 from 2 to 300 K.

### B-03: Room-temperature resistivity

**Claim (verbatim).** "the room temperature resistivity only slightly rises from a few mΩ cm for GdPS[54] to ~10 mΩ cm for the x = 0.35 sample" (Results, p. 8)

**Internal evidence.** Reading the log axes at 300 K (about ±20%): x = 0.1: 3, x = 0.2: 1.2, x = 0.25: 120, x = 0.35: 11 mΩ cm. Fig. 4c,d at 50 K (14.4 against 0.52 Ω cm) confirms the order. The endpoints quoted are right (the GdPS value and x = 0.35). "Only slightly rises" does not describe the series between them, which is not monotonic.

**Literature.** GdPS: about 6 mΩ cm at 300 K in [C-001], Fig. 4a.

**Alternatives.** A geometry-factor error in the x = 0.25 crystal could shift its curve, but it could not explain its different temperature dependence.

**Standard practice.** Values for each x should be tabulated. Checklist: P-4, P-5.

**Strongest reading.** The sentence compares two endpoints, GdPS and x = 0.35 (p. 8), and both match (Fig. 2d; [C-001], Fig. 4a). It should not be read for x = 0.25.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Would settle it:** Check of the x = 0.25 geometry factor and a second x = 0.25 crystal.
- **Summary:** The GdPS and x = 0.35 endpoints are right, but the rise is not a series trend: x = 0.25 is about 120 mΩ cm at 300 K (Fig. 2c).

### B-04: Resistivity ratio

**Check.** From Figs. 2a-d the ratios are about 93, 830, 6.7×10^4 and 4.5×10^5, consistent with the statement to reading accuracy. Ref. [54], Fig. 4a, gives about 5 for one GdPS crystal [C-001]; its other crystals have higher ρ(2 K) (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a-d; C-001
- **Summary:** Ratios read from Fig. 2 rise from about 90 to 5×10^5; one crystal per x.

### B-05: Gap increase

**Claim (verbatim).** "This pronounced insulating behavior at high Se content implies an increasing bandgap, which is likely associated with the structure change as discussed above" (Results, p. 8)

**Internal evidence.** No activation fit, optical, tunnelling, ARPES or band calculation is given. An estimate from plotted values, Ea/kB = ln[ρ(50 K)/ρ(300 K)]/(1/50 - 1/300), gives ln(14.4/0.12)/0.01667 K^-1 = 287 K (25 meV) for x = 0.25 and ln(0.52/0.011)/0.01667 = 231 K (20 meV) for x = 0.35. These are apparent slopes, not band gaps, but they do not order with x.

**Literature.** The 0.5 eV gap of GdPS is a DFT value and the same work attributes conduction to P-vacancy doping [C-001].

**Alternatives.** A change in carrier density (P vacancies), in disorder and localization length, or in mobility from S/Se alloying raises ρ at low temperature with no gap change.

**Standard practice.** A gap claim needs an activation analysis with its fitting window, or a spectroscopic measurement (P-24). Checklist: P-9, P-11, P-24.

**Strongest reading.** A larger gap is a possible contributor in the Se-containing crystals; the data do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c,d, 4c,d; C-001
- **Would settle it:** ARPES, optical or tunnelling gap versus x, or DFT on the refined structures with activation fits.
- **Summary:** No gap is measured or fitted; the 50-300 K slope is larger for x = 0.25 than for x = 0.35.

### B-06: SOC sensitivity

**Check.** Schoop et al. [C-010] find a SOC gap of about 20 meV in ZrSiS; Hu et al. [C-009] compare SOC tuning across ZrGeM; Xu et al. [C-008] treat SOC in ZrSiO. "May also contribute" is appropriately tentative for GdPS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-009; C-010
- **Summary:** The cited studies discuss SOC gaps and SOC tuning of the nodal line; the extension to GdPS is hedged.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
