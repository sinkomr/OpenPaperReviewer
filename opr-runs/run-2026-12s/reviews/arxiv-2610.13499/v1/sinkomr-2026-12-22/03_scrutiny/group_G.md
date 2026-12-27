# Group G: Magnetoresistance, magnetoelectric effect and significance

### G-01: Room-temperature magnetoresistance

**Claim (verbatim).** "In the longitudinal mode, all samples exhibit negative magnetoresistance, with the largest magnitude observed for the B10E02 sample (- 51.36 %)" (Sec. 3.6 (magneto-electric), p.23; Fig. 13; Table 6)

**Internal evidence.** Fig. 13 and Table 6 agree. One sweep from 0 to 8 kOe at 2 V is shown. The two samples with the largest effects (BM, B10E02) are the two with the largest 300 K J-E hysteresis in Fig. 10, so their current depends on history by factors larger than the MR.

**Alternatives.** Polarization relaxation or charging during the sweep; heating; contact drift.

**Standard practice.** Zero-field time trace and field reversal (P-3).

**Strongest reading.** The measured current changed by up to about 50 % while the field was swept.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 10 and 13
- **Would settle it:** Current against time at zero field, field sweeps up and down and of both signs, repeated.
- **Summary:** The current changes are shown; attribution to field is not separated from drift.

### G-02: MR mechanism

**Claim (verbatim).** "confirm the strong coupling between charge transport and magnetic ordering in Eu-doped BaFe12O19." (Sec. 3.6, p.24)

**Internal evidence.** alpha H^2 + beta H^gamma/(1+(H0/H)^n) is flexible; beta spans about 17 orders of magnitude between samples (its units change with gamma). Crossover fields in the text (1124, 664, 2803 Oe) differ from the Fig. 13 labels (1.0, 1.18, 3.69 kOe). Lorentz-force MR is not estimated against hopping mobility.

**Alternatives.** Drift (G-01).

**Strongest reading.** MR curves differ in shape between samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, Table 6
- **Would settle it:** G-01 controls, then MR against measured M(H).
- **Summary:** A six-parameter empirical fit and one sweep do not test a mechanism.

### G-03: Super-linear exponent

**Check.** Table 6 has gamma of 0.54, 0.42, 0.64 and 0.44 in four entries and negative values in two; super-linearity needs gamma above 1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 6
- **Summary:** Positive but below one is sub-linear.

### G-04: Magnetoelectric coupling peaks

**Claim (verbatim).** "exhibits a peak at a characteristic Hdc field, corresponding to the field at which the ME coupling is maximum" (Sec. 3.6, p.24; Fig. 14)

**Internal evidence.** alpha/alpha_min stays within about 1.00 to 1.14, so over 85 % of the signal does not depend on Hdc. alpha_min rises with frequency (B09E01 0.24, 0.64, 1.12; B07E02 0.52, 1.26, 2.19 mV cm-1 Oe-1). BM peaks only at 973 Hz, not at 1973 or 3173 Hz; other samples have multiple or shifting maxima. An induced emf 2 pi f B A with B = 4e-4 T at 973 Hz and a stray loop area of 0.2 to 7 cm2 would give the whole 0.05 to 1.7 mV signal at 973 Hz. Sec. 2.2 says the geometry is "effectively minimizing inductance effects", but no measurement shows the residual pickup.

**Alternatives.** Inductive pickup in leads, electrode eddy currents, vibration, and magnetoresistive or impedance changes of the sample loading the pickup.

**Standard practice.** P-13.

**Strongest reading.** The lock-in voltage has small dc-field-dependent features; their origin is untested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 14, Sec. 2.2
- **Would settle it:** Lock-in signal with no sample and with a dummy capacitor, in- and out-of-phase parts, and linearity in Hac.
- **Summary:** Most of the signal is field independent, rises with frequency, and no null is shown.

### G-05: ME grows with Eu/Ba

**Claim (verbatim).** "The magnitude of the normalized peak increases with Eu/Ba ratio, from 1.06 for BM to more than 1.10 – 1.14 for Eu-doped samples" (Sec. 3.6, p.25; Fig. 14)

**Internal evidence.** Largest maxima read from Fig. 14 (+-0.005): BM 1.05, B09E01 1.07, B10E02 1.09, B08E02 1.14, B07E02 1.07, B06E02 1.11. The companion statement that alpha_min increases with Eu/Ba also fails: at 973 Hz it is 3.37, 0.24, 8.38, 1.95, 0.52, 4.73.

**Alternatives.** Sample-to-sample pickup differences.

**Strongest reading.** Peak heights differ between samples.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 14
- **Would settle it:** As G-04.
- **Summary:** Two Eu samples stay near 1.07 and no monotonic trend exists.

### G-06: Non-stoichiometry as tuning strategy

**Claim (verbatim).** "non-stoichiometric lattice structure can be an effective strategy to suitably modify the magnetic and electrical properties in M-type Ba hexaferrite material." (Abstract; Conclusions)

**Internal evidence.** Magnetization, coercivity and current differ between the six samples. Several stated trends fail (D-02, G-05, F-01).

**Alternatives.** Hematite content, grain size, density and batch variation.

**Standard practice.** One pellet per composition (P-7).

**Strongest reading.** Changing the Ba:Eu:Fe recipe changes phase content and measured properties.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables 1, 4, 5
- **Would settle it:** Eu-free Ba-deficient series, repeated batches and microstructure.
- **Summary:** Properties differ between recipes, but second phases confound and no controlled trend is shown.

### G-07: Applications outlook

**Claim (verbatim).** "opens promising pathways for designing high-performance materials for spintronics, magneto-electronics, and multifunctional applications." (Conclusions)

**Internal evidence.** No comparison with other magnetoresistive or magnetoelectric materials.

**Alternatives.** Not applicable.

**Strongest reading.** The materials are worth further measurement.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. 3.6
- **Would settle it:** Benchmarked figures of merit after the G-01 and G-04 controls.
- **Summary:** No figure of merit or device-relevant test is given, and the underlying effects are unverified.

## Group G summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
