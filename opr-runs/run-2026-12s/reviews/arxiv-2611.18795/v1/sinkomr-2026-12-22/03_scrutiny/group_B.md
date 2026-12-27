# Group B: Thermal transport measurement

### B-01: R_total linear in L above 30 K

**Check.** Figs. 2c,d and S2c–l show linear trends; residual sample-to-sample spread is about ±7% at 300 K. R² > 0.95 is stated for 90 K and above and is plausible from the plots; raw values are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear trend is evident at 90 K and above.

### B-02: 30 K fit only 'slightly inferior'

**Claim (verbatim).** "Except for a slightly inferior linear fit at the low temperature of 30 K caused by larger data fluctuations" (Results, p4)

**Internal evidence.** At 30 K (Figs. 2b, S2a) points at one length differ by up to about a factor of 13 (L = 15 µm: about 9 to 120 ×10^7 K/W), many error bars are tens of percent, and the line misses most points. 'Slightly inferior' does not describe this. Fig. 2f error bars on R_c at 30–75 K span an order of magnitude.

**Literature.** Not applicable.

**Alternatives.** Such scatter indicates that the 30 K values are at or beyond the usable sensitivity (see B-12), or that samples differ strongly at low T.

**Standard practice.** A fit this poor would normally be flagged and κ(30 K) not quoted, or quoted with a much wider uncertainty (P-20).

**Strongest reading.** The fit at 30 K is poor and the data do not constrain κ or R_c well there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2f, S2a
- **Would settle it:** R² and a scatter-weighted uncertainty for κ and R_c at 30–75 K.
- **Summary:** The 30 K data scatter by about an order of magnitude, not slightly.

### B-03: κ independent of length

**Claim (verbatim).** "Suspended BLG with unavoidable polymer residues exhibits length-independent thermal conductivity" (Abstract)

**Internal evidence.** R_total(L) is linear from 1 to 30.5 µm (Fig. 2d). A constant slope means constant differential κ; the intercept absorbs R_c. Calculation: with G_ball/A ≈ 4.2×10^9 W/(m²·K) at 300 K for graphene [C-007], the effective mean free path κ/(G_ball/A) ≈ 573/4.2×10^9 ≈ 0.14 µm (about 0.2 µm with the 2D angular factor), much smaller than 1 µm. The ballistic resistance for A = 4 µm × 0.68 nm is about 9×10^4 K/W, under 5% of the intercept 2.05×10^6 K/W.

**Literature.** Xu et al. saw length-dependent κ in clean suspended single-layer CVD graphene up to 9 µm [C-008]; Jo et al. argue that linear R(L) with an intercept is consistent with diffusive transport [C-002]. Different samples from here, so no conflict.

**Alternatives.** A quasi-ballistic term also gives a linear R(L) with an intercept, so linearity alone cannot exclude it; the estimate above shows it is small for this κ.

**Standard practice.** Length series with intercept extraction is standard (P-24). It assumes the same R_c for every device.

**Strongest reading.** Residue-covered BLG behaves diffusively from 1 to 30 µm within the sample-to-sample scatter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-007
- **Summary:** Linear R(L) and a short estimated mean free path support length independence.

### B-04: κ ≈ 570 W/(m·K) at 300 K

**Claim (verbatim).** "thermal conductivity of ~570 W/(m·K) at room temperature" (Abstract; p4; Conclusions)

**Internal evidence.** Calculation from Fig. 2d: slope ≈ 6.41×10^11 K/(W·m); κ = 1/(slope·W·h) = 1/(6.41×10^11 × 4×10^-6 × 0.68×10^-9) ≈ 574 W/(m·K), matching 572.7. It scales as 1/h and 1/W.

**Literature.** Pettes et al. measured 620±80 and 560±70 for residue-bearing suspended BLG [C-001]; Jo et al. later give 730±60 (re-analysis) and 880±60 (new sample) [C-002]. The present value is within the range for contaminated BLG but not universal.

**Alternatives.** An unrecognised common-mode error (TCR, heating power, beam conductance) would shift all points; see Topic 1.

**Standard practice.** Meets normal practice for a length series. Systematics of thermometry are not budgeted (see B-05).

**Strongest reading.** κ ≈ 570 W/(m·K) for this group of PMMA-transferred, nominally bilayer ribbons, with h = 0.68 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Summary:** Value recomputes from the plotted slope.

### B-05: 572.7 ± 10.3 W/(m·K)

**Claim (verbatim).** "At 300 K, the thermal conductivity of the BLG is determined to be 572.7±10.3 W/(m·K)" (Results, p4; SI 3.4)

**Internal evidence.** SI 3.4 combines the slope standard error with ΔW/W = 0.0122 and sets Δh/h = 0. The quoted 1.8% implies Δm/m ≈ 1.3%.

**Literature.** No external comparison needed.

**Alternatives.** Points at equal L differ by more than their repeat error bars, so device-to-device variation enters only through the fit standard error.

**Standard practice.** A combined uncertainty would also include TCR calibration, heating power (including lead heating), beam conductance and the thickness convention (P-21, P-23). None is given.

**Strongest reading.** The fit-plus-width uncertainty is about ±10; the total uncertainty is larger and not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 3.4
- **Would settle it:** A budget including TCR, Q and G_beam uncertainties.
- **Summary:** Quoted ±10.3 omits thermometry, power and thickness systematics.

### B-06: nearly constant 250–350 K

**Check.** Fig. 2e: about 550–577 W/(m·K) between 240 and 345 K; flat within about ±3% over 250–350 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plotted values are flat within a few percent.

### B-07: R_c = 2.05±0.13×10^6 K/W

**Check.** The intercept in Fig. 2d reads 0.21±0.02 ×10^7 K/W, consistent. The paper states R_c lumps contact and device parasitic resistance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Intercept agrees with the plot.

### B-08: R_c ≈ 24% of R_total at 10 µm

**Check.** 2.05 + 10 × 0.642 = 8.47 ×10^6 K/W; 2.05/8.47 = 24%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees.

### B-09: intercept method decouples R_c

**Check.** A length series with the intercept as R_c is the standard approach [C-002]. 'Rigorous' rests on equal R_c for all devices, which is not separately tested (contact length and geometry per device are not listed).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard method, with a common-R_c assumption.

### B-10: below theory of ~2000

**Check.** The paper's cited predictions were not opened; Bae et al. quote about 2000 W/(m·K) for isolated graphene at 300 K [C-007], and the measured 573 is far below it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** Measured value is far below the usual clean-graphene figure.

### B-11: gas and radiation negligible

**Check.** SI 3.3 reports no signal on a bare device (data not shown) and estimates gas conduction near 10^-10 W/K. The radiation upper bound for a 30 µm ribbon with emissivity 1, 2.6×10^-9 W/K, is about 6% of the sample conductance (4.5×10^-8 W/K); real emissivity of a few-layer sheet is far below 1. Showing the bare-device trace would be optional.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Estimates and a bare-device test make parasitics small.

### B-12: sensitivity analysis

**Claim (verbatim).** "This is in the range of the measurement sensitivity" (SI 3.1)

**Internal evidence.** SI Eq. S8 defines i as the AC excitation current. Methods give i = 0.5 µA, and S9 uses 2.5 mV = 0.5 µA × 5 kΩ. Eq. S10 then uses δi/i = 0.5 nA / 15 µA, the DC heater current. Calculation with i = 0.5 µA and the same δi: δi/i = 1×10^-3, NER/R ≈ 1×10^-3, NET ≈ 0.14 K (30 K) and 0.5 K (300 K), NEG_s ≈ 1.4×10^-9 and 1.6×10^-8 W/K, about 30 times the quoted values. At 30 K this exceeds the quoted 30 µm sample conductance (6.7×10^-10 W/K).

**Literature.** Not applicable.

**Alternatives.** The current-source figure may not be the noise relevant to a lock-in measurement (correlated AC noise largely cancels); the small 300 K error bars suggest real noise is lower than this recalculation. δi itself is not sourced beyond the manual.

**Standard practice.** A measured noise floor from the bare device would replace the estimate (P-25).

**Strongest reading.** Parasitics aside, the 300 K data are clearly above the noise; the stated NEG is not established, especially at 30 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eqs. S8–S11, Methods p10
- **Would settle it:** A measured noise-equivalent conductance from the bare device at 30 and 300 K.
- **Summary:** Eq. S10 divides by the DC current where the AC current is defined.

## Group B summary

- Verdicts: 9 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04
- Registry changes made in this phase: none
