# Scrutiny: group C, transverse magnetoresistance and mobility

### C-01: MR values

**Claim (verbatim).** "The MR evolves non-monotonically with Ta content, it decreases from 22,379% in pristine WTe2 to 15,537% at x = 0.05, then rises sharply to 58,211% at x = 0.1." (Sec. III.C, p. 6; Abstract; Fig. 3)

**Internal evidence.** Values agree between Fig. 3, Table I and the (d) insets. They belong to the individual crystals measured; sample-to-sample spread is not given.

**Strongest reading.** The three crystals measured show these MR values at 5 K and 5 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Table I
- **Summary:** Consistent across figures and table; one crystal per composition.

### C-02: Non-saturation

**Check.** Curves rise without saturation to 5 T. The instrument reaches 8 T; why the data stop at 5 T is not said.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Fig. 3 shows it up to 5 T.

### C-03: Power-law exponents

**Claim (verbatim).** "The extracted exponent n at 5 K decreases monotonically with Ta content: n = 1.980 for WTe2, n = 1.945 for Ta0.05W0.95Te2, and n = 1.899 for Ta0.1W0.9Te2." (Sec. III.C, p. 7)

**Internal evidence.** Calculation: log-log fit of the traced 0 degree curves of Figs. 5a, 7a, 9a between 1.5 and 4.9 T gives n = 1.97, 1.94, 1.88 (tracing uncertainty about 0.02). The paper gives no fit range or uncertainty.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Figs. 5a, 7a, 9a
- **Summary:** Refitting the traced 0 degree curves gives the same ordering and similar values.

### C-04: Compensation degrades

**Claim (verbatim).** "The systematic deviation of n below 2 with increasing Ta content therefore signals a progressive degradation of electron-hole compensation across the doping series." (Sec. III.C, p. 7; Abstract)

**Internal evidence.** Calculation: Eq. (3) with mu_e = mu_h = mu and d = (n_h - n_e)/(n_h + n_e) gives MR = x^2/(1 + d^2 x^2), x = mu B, so the local exponent is n = 2/(1 + d^2 x^2). Deviation from 2 depends on d times mu B, not on d alone. Taking n from the paper and MR at 5 T: d x = (2/n - 1)^0.5 = 0.10, 0.17, 0.23; x = [MR(1 + d^2 x^2)]^0.5 = 15.0, 12.6, 24.8; so d = 0.0067, 0.013, 0.0093. The x = 0.1 crystal would be closer to compensation than x = 0.05. This uses a fitted exponent as a local one and equal mobilities, so it is an estimate, but it shows the inference does not follow.

**Alternatives.** Field-dependent mobility, more than two bands, a fit range reaching low fields, or misalignment also move n from 2; none is examined. Carrier densities of the doped crystals are not measured.

**Standard practice.** Joint two-band fit of rho_xx and rho_xy for each composition (P-5).

**Authors' best reply (checked in Phase 7).** In the two-band form n = 2 only without imbalance, so the fall of n (Sec. III.C) shows a growing departure from the compensated parabola, and the estimate above puts both doped crystals further from compensation than the pristine one.

**Strongest reading.** In a two-band reading both doped crystals are somewhat less compensated than the pristine one, not progressively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); paper: Sec. III.C
- **Would settle it:** Hall data and two-band fits for the doped crystals, or quantum oscillations.
- **Summary:** Under the paper's own two-band model n does not measure compensation alone; at most both doped crystals are less compensated than pristine, and the imbalance is not progressive.

### C-05: Effective mobilities

**Claim (verbatim).** "At 5 K, the effective mobility is ~31 × 104 cm2V-1s-1 for WTe2, ~29 × 104 cm2V-1s-1 for x = 0.05, and ~65 × 104 cm2V-1s-1 for x = 0.1." (Sec. III.C, p. 7; Fig. 4)

**Internal evidence.** mu_eff is never defined. Calculation: compensated two-band, MR = mu_e mu_h B^2 with MR as a ratio (Eq. 2 divided by 100): (223.8)^0.5/5 T = 3.0 m^2/Vs = 3.0 x 10^4 cm^2/Vs; x = 0.05: 2.5 x 10^4; x = 0.1: 4.8 x 10^4. Conversely 31 x 10^4 cm^2/Vs would give MR = (31 x 5)^2 = 2.4 x 10^4 as a ratio, i.e. 2.4 x 10^6 %, a hundred times the measured value.

**Literature.** Ali et al. found 1.67 x 10^5 cm^2/Vs, with MR 1.75 x 10^6 % at 9 T, for their best flux-grown crystal of RRR about 1250 [C-006].

**Alternatives.** A different definition of mu_eff could be intended; none is stated.

**Standard practice.** Definition, method and uncertainty (P-3, P-11).

**Strongest reading.** Mobilities of a few 10^4 cm^2/Vs, with x = 0.1 highest.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2); paper: Eq. (3); C-006
- **Would settle it:** State how mu_eff was computed and recompute.
- **Summary:** The measured MR implies mobilities about ten times smaller under the paper's own model.

### C-06: Comparison with literature mobility

**Claim (verbatim).** "The mobility at x = 0.1 is more than double that of pristine WTe2 and is comparable to the highest values reported for XMR-exhibiting WTe2 crystals in the literature [33]." (Sec. III.C, p. 7)

**Internal evidence.** The factor of two rests on C-05. Calculation from the MR values: (58211/22379)^0.5 = 1.6, not more than 2.

**Literature.** Thoutam et al. give no mobility value [C-001]. Ali et al. report 1.67 x 10^5 cm^2/Vs [C-006], below the quoted 65 x 10^4.

**Strongest reading.** The x = 0.1 crystal has the larger MR-derived mobility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-006; paper: Sec. III.C
- **Would settle it:** A reference that reports mobilities.
- **Summary:** The cited work reports no mobility.

### C-07: MR rise from mobility

**Claim (verbatim).** "the magnetoresistance rises sharply to ~58,211% at x = 0.1, which is assigned to a substantial enhancement in carrier mobility." (Abstract; Sec. IV)

**Internal evidence.** Two supports are offered: mu_eff (C-05), undefined, with ratios close to the square root of the MR ratios and so apparently not independent of the MR it explains; and rho0 (B-02), which conflicts with Fig. 2. No Hall data for the doped crystals are shown.

**Alternatives.** Change in carrier densities or balance with Ta, sample-to-sample variation, or misalignment. Only mobility from an independent measurement could separate these.

**Standard practice.** Carrier densities and mobilities from Hall plus MR for each crystal (P-5).

**Authors' best reply (checked in Phase 7).** With n close to 2 (Sec. III.C), Eq. (3) gives MR close to mu_e mu_h B^2, so the larger MR of Table I needs a larger mobility product: sqrt(mu_e mu_h) about 1.6 times the pristine value (x = mu B = 24.8 against 15.0 in the C-04 estimate).

**Strongest reading.** Within a two-band description the larger MR at x = 0.1 corresponds to a higher mobility, by about 1.6 rather than 2; it is a model inference, not a measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; paper: Fig. 4; paper: Table I
- **Would settle it:** Two-band fits of rho_xx and rho_xy on the doped crystals.
- **Summary:** A higher mobility follows only from the two-band model and one crystal per x; the quoted mobilities have no stated source and rho0 is inconsistent.

### C-08: Quadratic gain

**Claim (verbatim).** "a factor of ~2 increase in mobility produces a ~4 times increase in MR, overwhelming the compensation penalty and driving the record MR of 58,211%." (Sec. III.C, pp. 7-8)

**Internal evidence.** Calculation: 58211/22379 = 2.60 against pristine; 58211/15537 = 3.75 against x = 0.05. With the quoted mobilities (65/31)^2 = 4.4, so the model overshoots the data by 70 %.

**Strongest reading.** MR at x = 0.1 is 2.6 times the pristine value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; paper: Sec. III.C
- **Would settle it:** Consistent mobility values.
- **Summary:** The measured MR ratio is 2.6, not 4.

### C-09: Explanation of the x = 0.05 drop

**Claim (verbatim).** "At x = 0.05, both the mobility (29 × 104 cm2V-1s-1, slightly below pristine) and the compensation (n = 1.945, degraded from 1.980) decrease relative to WTe2. Both factors suppress MR, explaining the drop to 15,537%." (Sec. III.C, p. 7)

**Internal evidence.** The mobility is undefined and apparently MR-derived (C-05, C-07), so it restates the drop; n is not a measure of compensation (C-04).

**Alternatives.** Ordinary crystal-to-crystal variation can move MR by 30 %.

**Strongest reading.** MR is lower in the x = 0.05 crystal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04, C-05
- **Basis:** paper: Sec. III.C
- **Would settle it:** Independent n and mu on several crystals.
- **Summary:** Both inputs fail as independent measures.

### C-10: Record MR

**Claim (verbatim).** "driving the record MR of 58,211%." (Sec. III.C, p. 8)

**Internal evidence.** The introduction itself quotes about 10^5 % at 2 K and 9 T.

**Literature.** Ali et al. report 1.75 x 10^6 % at 9 T and 2 K [C-006]; scaled by (5/9)^1.95 this is about 5.6 x 10^5 % at 5 T, ten times the value here.

**Strongest reading.** The largest MR among the three crystals of this study.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: Sec. I
- **Would settle it:** Reword.
- **Summary:** Far larger values are published for WTe2.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: none
