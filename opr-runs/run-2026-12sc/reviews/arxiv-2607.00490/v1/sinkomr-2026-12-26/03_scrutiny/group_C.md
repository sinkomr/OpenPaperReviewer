# Phase 3: Group C, Model against 3D simulation

### C-01: f_r against simulation

**Check.** Differences read 28-63 MHz, below 0.82%. Evidence: Fig. 7(a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(a)
- **Summary:** Differences read 28-63 MHz, below 0.82%.

### C-02: Q_c against simulation, sweep

**Claim (verbatim).** "the difference remains within 5 × 103 (∆Qc/Qc,sim < 20%), and the trend of Qc as ls increases is consistent between the simulation and the model." (Sec. III-B, p. 9)

**Internal evidence.** Read at 600 dpi: largest |ΔQ_c| 4.4×10³ (l_s = 500 µm, 13%); at l_s = 3000 µm, model 11.6 and simulation 9.4 ×10³, 23 ± 3%.

**Literature.** Not needed.

**Alternatives.** Reading error cannot bring 23% below 20% except at its extreme.

**Standard practice.** P-10.

**Strongest reading.** |ΔQ_c| < 5×10³, relative error up to about 23%, same trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(b)
- **Would settle it:** Give the tabulated values behind Fig. 7.
- **Summary:** The absolute bound and the trend hold; the relative error reaches about 23% at l_s = 3000 µm.

### C-03: f_r within 1% of simulation

**Check.** All ten Table II cases and the Fig. 7 sweep are below 0.82%. Evidence: Table II, Fig. 7(a).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 7(a)
- **Summary:** All ten Table II cases and the Fig. 7 sweep are below 0.82%.

### C-04: Q_c within 20% of simulation

**Claim (verbatim).** "and ∆Qc /Qc,sim < 20 %, respectively." (Sec. V, p. 12)

**Internal evidence.** Table II, (model - sim)/sim for Res. 1-10: 4.3, 11.6, 10.9, 10.4, 15.6, 1.7, 24.9, 5.7, 2.8, 6.1%. Res. 7: (54.1 - 43.3)/43.3 = 24.9%. Fig. 7(b) also exceeds 20% at l_s = 3000 µm (C-02).

**Literature.** Li et al. report under 20% for h_s ≥ 7 µm for their method [C-001].

**Alternatives.** A misprint in Res. 7 (43.3) would not remove the Fig. 7 point. Using model as denominator gives 20.0% for Res. 7, but the paper defines the simulation as reference.

**Standard practice.** State the maximum from the tabulated data (P-10).

**Strongest reading.** ΔQ_c/Q_c,sim ≤ 25% over the cases shown; nine of ten Table II cases are below 16%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II Res. 7, Fig. 7(b)
- **Would settle it:** Recheck Res. 7 and restate the bound.
- **Summary:** Table II gives 25% for Res. 7, above the stated 20%; the bound that holds is 25%.

### C-05: one-directional shift

**Claim (verbatim).** "However, the shift is systematic in one direction and can therefore be adjusted with an empirical parameter." (Sec. III-B, p. 9)

**Internal evidence.** Fig. 7(b) at l_s = 3800 µm: model 10.5, simulation 11.9 ×10³ (sign reversed). Table II model/sim ratios run from 1.017 to 1.249, so one constant would leave up to about ±10%. No empirical parameter is given or tested.

**Literature.** Not needed.

**Alternatives.** The l_o = 0 point may be a simulation artefact; not tested.

**Standard practice.** Fit the parameter and show residuals.

**Strongest reading.** The model tends to overestimate Q_c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(b), Table II
- **Would settle it:** Fit the correction on part of the data and test it on the rest.
- **Summary:** Model exceeds simulation in most cases but not at l_o = 0, and by a factor that varies from 1.02 to 1.25.

### C-06: sensitivity to coupler position

**Check.** f_r varies by under 0.5% and Q_c by a factor of about 4 in both model and HFSS. Evidence: Fig. 7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** f_r varies by under 0.5% and Q_c by a factor of about 4 in both model and HFSS.

### C-07: capacitive against inductive coupling

**Check.** Q_c falls about fourfold from the short end to the open end; the wording is already tentative and applies to this geometry. Evidence: Fig. 7(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(b)
- **Summary:** Q_c falls about fourfold from the short end to the open end; the wording is already tentative and applies to this geometry.

### C-08: causes of the Q_c differences

**Claim (verbatim).** "Together, these factors account for the observed differences in Qc" (Sec. III-B, p. 9)

**Internal evidence.** No simulation removes the spurious mode, extends l_c for the arcs, or substitutes the Q2D impedances into the model. The sizes of the three contributions are therefore unknown.

**Literature.** Besedin and Menushenkov attribute a similar bias to arc coupling [C-002]; that makes factor three plausible, not quantified.

**Alternatives.** Differences in mode electrical lengths between Q2D and the analytic ε_eff would also change Q_c strongly (see A-02).

**Standard practice.** One-at-a-time tests (P-6).

**Strongest reading.** These are candidate causes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III-B
- **Would settle it:** Run the model with Q2D impedances and ε_eff, and HFSS with a straight coupler.
- **Summary:** Spurious modes, impedance error and arc length are each plausible but none is quantified.

### C-09: comparison with [15]

**Claim (verbatim).** "This discrepancy falls within the same range as demonstrated in [15]" (Sec. III-B, p. 9)

**Internal evidence.** The paper's maximum is 25% (C-04).

**Literature.** [15] shows less than 20% between 2D-derived and 3D Q_c for h_s ≥ 7 µm [C-001].

**Alternatives.** 'Same range' in a loose sense is fair.

**Standard practice.** P-9.

**Strongest reading.** Comparable magnitude, slightly larger maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; C-001
- **Would settle it:** State both maxima.
- **Summary:** [15] reports under 20% for h_s ≥ 7 µm; this paper reaches 25%.

### C-10: cause of the f_r offset

**Check.** No simulated ε_eff is reported for comparison. Evidence: asserted without evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III-B
- **Would settle it:** The missing test or number, shown in the paper.
- **Summary:** No simulated ε_eff is reported for comparison.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
