# Group D: Temperature dependence and scaling

### D-01: Kink at T_N

**Check.** The 1ω trace of Fig. 2b has a clear kink at the dashed line (23.8 K), close to values for MnBi2Te4 [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The kink is plain in Fig. 2b.

### D-02: Odd harmonics rise below T_N

**Check.** They rise on cooling, but 3ω is clear of the noise only below about 15-20 K, 5ω below about 8 K and 7ω below about 4 K (Fig. 2b); "Below T_N ... increases sharply" holds for none of them just below T_N.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** the data on a log scale with noise floor.
- **Summary:** The rise is steep only well below T_N.

### D-03: Temperature dependence implies correlation with magnetisation

**Claim (verbatim).** "The temperature dependence thus suggests a strong correlation between the nonlinear transport and the magnetization of MBT." (pp. 4-5)

**Internal evidence.** No magnetisation is measured. The 1ω kink at T_N has no visible counterpart in 3ω, which stays near 0.1 µV from 15 to 25 K and grows smoothly below, long after the sublattice magnetisation has developed.

**Literature.** The third-order study of ref. 18 reports an abrupt change at T_N in its longitudinal 3ω signal (a peak near 23.7 K, then a sharp drop) [C-001]; nothing like this is seen here in V_xx.

**Defence.** The authors write "suggests", and the signals are clear only in the ordered state, as in the sister compound [C-006]. That orders the signal with temperature, but between 15 and 24 K, where magnetic order has set in, 3ω barely differs from its value above T_N.

**Alternatives.** Any mechanism that grows steeply at low T: a contact or localisation nonlinearity, temperature-dependent heating response, carrier freeze-out.

**Strongest reading.** The signals are larger in the ordered state than above it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001, C-006
- **Would settle it:** a non-magnetic or paramagnetic reference device, or a plot of V3ω against measured sublattice magnetisation.
- **Summary:** A low-temperature rise with no feature at T_N does not show a link to magnetisation.

### D-04: Even harmonics vanish at all temperatures

**Check.** The 2ω, 4ω, 6ω traces of Fig. 2b stay within about 0.1 µV of zero from 2 to 40 K, i.e. they vanish within noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Even traces are at noise level throughout.

### D-05: Why Berry curvature terms are absent in V_xx

**Check.** The conclusion is right but the reason is not C3: a Berry-curvature (anomalous velocity) current is perpendicular to the field, so it cannot appear in the longitudinal component. Ref. 18 states that Berry curvature quadrupoles contribute only to the Hall voltage [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** reword the reason.
- **Summary:** Absent in V_xx, but not because of C3.

### D-06: Drude and quantum-metric parts almost equal

**Claim (verbatim).** "The fit to the data indicates that both effects contribute almost equally to the nonlinear conductivity" (p. 6)

**Internal evidence.** Eq. (1) is fitted to Fig. 2c. From the vector coordinates of the 11 points: slope α = 1.66 ± 0.07 (y in 1e3 V^-2, x in 1e3 S²/cm²), intercept β = (-979 ± 42)e3 V^-2 (least-squares errors). At σ² = 613e3 S²/cm² the slope term is 1.02e6 V^-2 and the intercept -0.98e6 V^-2: "almost equal" means equal in size and opposite in sign, cancelling to 4 %. The data span σ² = 604-623 (3 %), so the intercept is an extrapolation over about 32 times the data range. Over that 3 % the ordinate rises by a factor 2.1 (local log-log slope about 24). For any such steep line, |β|/(ασ²) = 1 - 1/24, so near-equal opposite terms follow from the steepness alone. The residuals are curved (+2.0, -1.6, +2.0 in 1e3 V^-2 at start, middle, end); separate fits to the two halves give intercepts of -800 and -1225 (1e3). A form y ∝ (σ²)^24.4 with no offset fits better (rms 0.36 against 1.23), which is not a proposed law but shows that the data do not determine an intercept of this form.

**Defence.** A negative β is not unphysical: the two tensors can differ in sign, and with constant α and β the fitted line does turn a 1.5 % change of σ into a factor-2 change of the signal. But that rests on α and β being constant while the signal changes steeply with temperature, which is assumed, not tested.

**Literature.** Ref. 18 gives the scaling law and reports comparable magnitudes in its own devices [C-001]; that does not validate the fit here. Its Supplementary Note 9 was not obtained.

**Alternatives.** The temperature dependence of Fig. 2b may come from α, β or a further term rather than from τ; any of these would move the intercept. In addition the "3ω" signal does not scale as I³ (B-03), so it is not a clean σ^(3).

**Standard practice.** P-16: departs; P-3: no uncertainties given.

**Strongest reading.** V3ω/Vω³ and σ² both fall on warming from 2.6 to 5.3 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2c, Fig. 2b, Eq. (1), Fig. 1c
- **Would settle it:** σ varied over a wide range at fixed temperature and in the cubic regime (for example a thickness or gate series), with the fit's intercept and its uncertainty.
- **Summary:** A 3 % lever arm and a response not shown to be cubic cannot separate two terms.

### D-07: Same result in other devices

**Check.** Only in Supplementary Note 2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: p. 6
- **Would settle it:** the other devices' data with σ ranges, slopes, intercepts and I-dependence.
- **Summary:** The other devices are not shown.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06
- Registry changes made in this phase: none
