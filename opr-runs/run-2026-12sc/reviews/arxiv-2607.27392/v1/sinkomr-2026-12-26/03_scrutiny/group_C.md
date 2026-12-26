# Phase 3: Group C, Frequency shift versus temperature

### C-01: TLS plus quasiparticle fit fails

**Claim (verbatim).** "it fails to reproduce the low-T features." (Sec. III, p. 4; Fig. 3(b))

**Internal evidence.** Over 54 points to 10 K the dashed curve has rms residual 0.037×10⁻³ and the solid curve 0.0081×10⁻³ (vector data). Reviewer refit, y = y0 + A·gTLS(T) − bT² with y0, A, b free, f = 4.17 to 5.67 GHz: rms 0.025 to 0.028×10⁻³, still three times the solid curve.

**Literature.** The TLS expression is the standard one [C-001].

**Alternatives.** A free offset, resonator frequency or T² coefficient does not rescue the TLS form.

**Standard practice.** Residuals and fit ranges would help (P-11).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); C-001
- **Summary:** The TLS curve misses the data systematically, and an independent refit with free amplitude does so too.

### C-02: TLS minimum would be seen

**Claim (verbatim).** "For a TLS bath large enough to produce the observed upturn, the accompanying minimum near 100 mK would be clearly resolved in our data." (Sec. III, p. 4)

**Internal evidence.** The fitted TLS curve reaches −0.044×10⁻³ near 0.085 K and returns to zero near 0.25 K, while the data change by less than 0.01×10⁻³ between 0.085 and 0.3 K. Evaluating Eq. 2 gives a minimum at 0.104 K for 4.93 GHz.

**Literature.** None needed.

**Alternatives.** Poor thermalization below 0.2 K would hide a minimum; the continuing change of Qi down to 0.085 K (Fig. 4(b), another resonator) argues against it.

**Standard practice.** Data start at 0.085 K, barely below the predicted minimum, so the evidence is the flatness between 0.085 and 0.3 K rather than a missing turn-up.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, Fig. 3(b)
- **Summary:** Eq. 2 has a minimum near 0.1 K whose depth exceeds the point-to-point scatter.

### C-03: Trend beyond hf/k excludes TLS (frequency)

**Claim (verbatim).** "their low-temperature trend extends considerably beyond the temperature scale of hfr/kB expected from a TLS bath." (Sec. VI, p. 5 (also Sec. I))

**Internal evidence.** For T ≫ hf/kB, Re Ψ(½ + ix) → Ψ(½) and Eq. 2 becomes (FδTLS/π)[ln(2πkBT/hfr) + Ψ(½)], unbounded in T. Evaluated at 4.93 GHz, Eq. 2 in units of FδTLS is 0.42 at 1 K, 1.15 at 10 K and 1.59 at 40 K. The paper's own dashed curve in Fig. 3(b) rises to about 5 K and turns over only because of the quasiparticle term.

**Literature.** McRae et al. give the same expression (their Eq. 8) [C-001].

**Alternatives.** TLS theory could fail at several kelvin for other reasons, but the paper's argument is that the TLS bath predicts saturation at hf/k.

**Standard practice.** The valid argument against TLS is the shape (C-01, C-02), which Sec. III (p. 4) already gives; the conclusion against TLS stands on it, so this is a correction only.

**Strongest reading.** For the frequency shift, nothing: rising above hf/kB is what a TLS bath does. The loss half of the sentence is judged in E-01. Not marked headline: the headline that TLS alone cannot explain the data rests on C-01, C-02, B-04 and E-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Fig. 3; C-001
- **Would settle it:** Remove the saturation argument for ∆fr/fr and rest the case on the measured line shape.
- **Summary:** For the frequency shift this is wrong: the paper's own Eq. 2 keeps rising as ln T far above hf/k.

### C-04: Paramagnetic term describes the shift better

**Claim (verbatim).** "We show that low-temperature frequency upturn may be better described by an additional paramagnetic response" (Abstract; Sec. III; Fig. 3)

**Internal evidence.** rms residual 0.0081×10⁻³ against 0.037×10⁻³ for the TLS curve; the paramagnetic model has two more free parameters. Small systematic deviations remain (−0.012×10⁻³ at 0.085 K, +0.008×10⁻³ at 1 K). Fit parameters are tabulated for all ten resonators, residuals for none.

**Literature.** Prozorov and Giannetta give λ_eff = √µ λ for a paramagnetic superconductor [C-002].

**Alternatives.** Another function with a similar shape could fit as well; this claim is about description, not mechanism (see D-01 to D-03). A combined TLS plus paramagnetic fit is not shown.

**Standard practice.** Show fits or residuals for more than one resonator (P-12).

**Strongest reading.** As written: an added term of this shape describes the data better than TLS.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table A1
- **Summary:** The added Curie-Weiss-shaped term fits far better than the TLS form on the resonator shown.

### C-05: Exponent β

**Check.** Means of the Table A1 β values are 2.08 (chip 1) and 2.26 (chip 2). A near-quadratic law agrees with Hirschfeld and Goldenfeld's impurity regime [C-013] and with an exponent 2.09 reported for YBCO resonators [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table A1; C-006; C-013
- **Summary:** The means of the tabulated values are 2.08 and 2.26.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
