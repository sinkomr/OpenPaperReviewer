# Phase 3: Group B, static magnetic order and canting

### B-01: strictly collinear c-axis order

**Claim (verbatim).** "is strictly a c-axis aligned collinear antiferromagnet (C-type)" (Abstract)

**Internal evidence.** C-type order with the moment along c is clear: σ_x−σ_y is about 5500 counts/min at (1,0,0) and σ_x−σ_z stays near zero (Fig. 2e). "Strictly" rests on the in-plane bound of B-03, which the shown data do not reach. σ_x−σ_z at (1,0,0) dips to about −220 counts/min, 4% of the main signal, where it cannot be negative for an ideal experiment.

**Literature.** Ref. 37 gives c-axis moments to within about 3° at 95% confidence [C-004].

**Alternatives.** A uniform canting of 1–2° would leave Fig. 2d looking as it does.

**Standard practice.** A null measurement needs counting statistics and an injected-signal estimate (P-3, P-7).

**Strongest reading.** C-type antiferromagnets with moments along c, with any in-plane component below roughly 1–3°.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e; C-004
- **Would settle it:** Integrated (0,0,1) rocking scans with stated counting times and errors, converted to a moment bound.
- **Summary:** C-type c-axis order is shown; "strictly" is not shown to better than about 1–2°.

### B-02: Néel temperatures

**Check.** Order parameters on two YbMnBi2 crystals and one CaMnBi2 crystal vanish near 290 and 270 K (Fig. 2i, Extended Data Fig. 7t). No uncertainties or fit form are given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Results A, p. 10
- **Summary:** Order-parameter data support the quoted Néel temperatures.

### B-03: 0.3° canting bound

**Claim (verbatim).** "with no evidence for an in-plane canting angle larger than 0.3º" (Introduction, p. 7; Methods p. 24)

**Internal evidence.** The quoted integrated intensities do not reproduce the quoted moments. With M_z(0,0,1) = 3.02e-5 and M_y(1,0,0) = 1.17e5, sqrt(ratio) × 3.3 μB = 5e-5 μB, not 0.019 μB (form factor and angle factors change this by less than a factor of 2). So the numbers on p. 24 are not on one scale, or one is misprinted. From Fig. 2d,e instead: residuals of about ±20 counts/min at (0,0,1) against 5500 at (1,0,0), with sin2θ ratio 0.43 and Mn form-factor ratio 0.80 (peak-height estimate, widths ignored): m_ab/m_c = sqrt(0.34 × 20/5500) = 0.035, that is 0.12 μB or 2.0°. The σ_x−σ_y residual changes sign and may integrate to less; the one-sided σ_x−σ_z residual of about 10–15 counts/min still gives about 1.4–1.7°. A 0.33° bound would need about 0.5 counts/min.

**Literature.** Neither ref. 37 (about 3° at 95% confidence) [C-004] nor ref. 47 on CaMnBi2 (below about 2°) [C-005] provides 0.3°.

**Alternatives.** Flipping-ratio leakage of the (0,0,1) nuclear peak, about 500 counts/min, must cancel between channels to one part in a thousand.

**Standard practice.** State counting times, the error of the integrated difference and the confidence level (P-2, P-7).

**Strongest reading.** No in-plane uniform moment much above 0.1–0.2 μB is visible in the plotted data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e; paper: Methods p. 24; C-004; C-005
- **Would settle it:** Publish the integrated (0,0,1) and (1,0,0) intensities on one scale, with counting times and errors.
- **Summary:** Quoted intensities do not give the quoted limits; plotted residuals imply about 1–2°.

### B-04: no c-axis ferrimagnetism

**Claim (verbatim).** "indicating that the c-axis moments remain strictly AFM without ferrimagnetic component" (Results A, p. 9)

**Internal evidence.** σ_x−σ_y at (2,0,0) reaches about −80 counts/min on a 1100 count nuclear-leakage peak (Fig. 2f), an unphysical sign that shows a systematic of several per cent. Magnetization splits between zero-field and field cooling below about 250–270 K with a weak moment of order 4e-4 μB per formula unit (Extended Data Fig. 12).

**Literature.** None needed.

**Alternatives.** A weak ferromagnetic moment far below neutron sensitivity, intrinsic or from an impurity phase.

**Standard practice.** Quote the neutron sensitivity as a moment (P-2).

**Strongest reading.** No ferrimagnetic component large enough for neutrons to resolve; magnetization shows a small net moment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Extended Data Fig. 12
- **Would settle it:** Give the neutron moment bound at (2,0,0) and identify the origin of the weak moment.
- **Summary:** True at neutron sensitivity only; magnetization shows a weak net moment.

### B-05: canting Weyl scenario ruled out

**Claim (verbatim).** "our measurements rule out the previously proposed canting-induced bulk type-II Weyl scenario for AMnBi2" (Results A, p. 11)

**Internal evidence.** The ARPES proposal used a canting near 10°, which Fig. 2d excludes. Ref. 43 puts the Weyl threshold at 2° [C-003], about the size of the bound the plotted data support (B-03).

**Literature.** Borisenko et al. model a canted state [C-006]; refs. 37 and 47 had already excluded large canting [C-004, C-005].

**Alternatives.** Canting between 0.3° and about 2°, or canting confined near the surface, is not excluded.

**Standard practice.** A threshold argument needs a bound clearly below the threshold.

**Strongest reading.** Bulk canting of the size proposed from ARPES (about 10°) is excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2d; C-003; C-006
- **Would settle it:** The same integrated-intensity bound as for B-03.
- **Summary:** Large canting is excluded; the 2° threshold is not clearly beaten.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
