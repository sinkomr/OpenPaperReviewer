# Group C: Harmonic Hall torque quantities

### C-01: Harmonic formula

**Claim (verbatim).** "The damping-like and field-like effective field HDL and HFL can be extracted using [37]" (p.6, Eq. (1))

**Internal evidence.** Eq. (1) is the form without planar Hall correction. No planar Hall resistance is reported. The V2ω traces have large field-independent offsets (about ±3.4 µV, odd in Mz) that may include thermal or other terms; they are not discussed.

**Literature.** [C-001] gives HDL = -2(B_X ± 2ξ B_Y)/(1-4ξ²) with ξ the planar-to-anomalous Hall ratio, reducing to Eq. (1) only when the planar Hall effect is negligible.

**Alternatives.** Thermal (anomalous Nernst) signals.

**Standard practice.** Report ξ or show it negligible; state AC amplitude convention (P-13).

**Strongest reading.** Eq. (1) is valid if the planar Hall ratio is small, which is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), p.6; C-001
- **Would settle it:** Angle-dependent planar Hall measurement.
- **Summary:** Correct formula only for negligible planar Hall effect, which is not demonstrated.

### C-02: DL dominance

**Claim (verbatim).** "The calculated χDL in MCG single layers is larger than the χFL, indicating that the SOT is dominated by the DL component." (p.6)

**Internal evidence.** No χFL value or HFL plot appears. Fig. 3(b) shows raw Hy slopes about a quarter of the Hx slopes, for one film (20 nm presumably).

**Literature.** Not needed.

**Alternatives.** With a planar Hall ratio of order 0.1 or more, the DL and FL slopes mix [C-001].

**Standard practice.** Tabulate χFL for each thickness.

**Strongest reading.** For the one film shown the raw Hx response exceeds the Hy response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 3; C-001
- **Would settle it:** HFL versus J for every thickness with planar Hall correction.
- **Summary:** No field-like values are shown for any thickness.

### C-03: χDL sign reversal

**Claim (verbatim).** "A clear sign reversal of the χDL is observed as a function of thickness." (p.6, Fig. 3(c), (d))

**Internal evidence.** Fig. 3(c) slopes recompute to about -23e-7 (3 nm), +9.8 (6), +10.2 (10) and +18.3e-7 Oe cm2/A (20), matching Fig. 3(d) and the text. The sign matches the switching polarity (Fig. 2c).

**Literature.** Sign changes of self-induced torque with crystal axis are reported in Co2MnGa [C-002], so sign reversals in single layers are not unprecedented.

**Alternatives.** A planar Hall or thermal artefact could affect magnitudes, but it would not explain the matching reversal of switching polarity.

**Standard practice.** Planar Hall correction (C-01) and replicate devices would be good.

**Strongest reading.** The damping-like torque has opposite sign at 3 nm and at 6-20 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), Fig. 3(c); C-002
- **Summary:** Two independent measurements give the same sign change.

### C-04: χDL values

**Claim (verbatim).** "The 3 nm film exhibits a negative χDL of -22.71×10-7 Oe·cm2/A, while χDL becomes positive for thicker films and increases from 9.82 to 18.23×10-7 Oe·cm2/A" (p.6)

**Internal evidence.** Values match the slopes of the origin-constrained fits. No uncertainties are given in the text; error bars in Fig. 3(d) are not defined. The 10 nm points (about 1.5, 3, 7, 12 Oe at 3, 5, 7, 10e6 A/cm2) rise faster than linearly, and 6 and 10 nm have 4 points each.

**Literature.** [C-001] gives the planar Hall correction.

**Alternatives.** Planar Hall mixing or heating would change magnitudes.

**Standard practice.** Uncertainties, planar Hall correction, repeated devices.

**Strongest reading.** Values of the stated size, without quantified accuracy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), (d); C-001
- **Would settle it:** Planar-Hall-corrected fits with uncertainties.
- **Summary:** Numbers match the plots; uncertainty and corrections are absent.

### C-05: ξDL values

**Claim (verbatim).** "ξDL increases with film thickness, rising from -0.042 at tMCG=3 nm to 0.303 at tMCG=20 nm." (p.7, Eq. (2), Fig. 3(d))

**Internal evidence.** Fig. 3(d) plots about 0.33 at 20 nm, not 0.303. The text's own ξDL/t gives 0.01657 × 20 = 0.331 and -0.01339 × 3 = -0.040. Eq. (2) with Ms = 300 kA/m, t = 20 nm, χ = 18.23e-7: (2e/ħ = 3.04e15) × 3e5 × 2e-8 × 18.23e-15 T m2/A = 0.33.

**Literature.** Not needed.

**Alternatives.** Typographical error.

**Standard practice.** Consistent values.

**Strongest reading.** ξDL rises from about -0.040 to about 0.33.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7, Fig. 3(d), Eq. (2)
- **Would settle it:** Correct the two quoted values.
- **Summary:** Quoted 0.303 and -0.042 disagree with the paper's own figure and ratios (0.33, -0.040).

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
