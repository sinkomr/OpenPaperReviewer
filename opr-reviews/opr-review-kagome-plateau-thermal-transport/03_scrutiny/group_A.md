# Group A: Samples, setup and calibration

Re-read before judging: p. 2 col. 2 to p. 3 col. 1 (samples, setup, protocol), Appendix (p. 6), Fig. 3(b).

### A-01: Magnetization from the same growth batch

**Check.** A provenance statement, cited to [22] and [37]; [22] (C-002, full text) reports 1/9 and 1/3 plateaus on YCOB crystals grown at the same Wuhan group. That the transport crystal is from the same batch cannot be checked from outside and is accepted as stated. Note for later claims: the magnetization (Fig. 1a) was not measured on the transport crystal (P-33).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Free of Cu/Y antisite disorder

**Check.** [11] (C-005, full text) and [36] (C-001, full text) both describe Cu²⁺ fully occupying a regular kagome lattice with no Cu/Y mixing. Both also report strong OH/Br disorder that displaces about 70% of Y and produces exchange randomness (ΔJ/J1 ≈ 0.7 in [11]); the paper's statement is accurate as worded but does not mention this bond randomness, which bears on E-01 and E-09 (P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Calibration residuals

**Check.** The calibration procedure (Appendix) is described in enough detail to follow: magnetoresistance at fixed temperatures, ΔR(T,H) fitted and added to R0(T), tenth-degree polynomial of ln T in ln R. The residual values are stated, not shown, and are ordinary for Cernox calibrations. What is not stated is the reference temperature below 1.5 K: the bath is "held steady" by constant sorption-pump power, but how its temperature was known during each field sweep is not described (P-26, P-29). The claim as written (residual values) is accepted.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: ΔT/T versus residuals

**Check.** 2-4% against residuals "typically below 0.3%" (A-03) is about an order of magnitude, as stated (3%/0.3% = 10). The paper itself notes that differences in the two thermometers' calibration errors enter ΔT with a larger relative weight and that this "was not independently quantified" (Appendix). The claim is the ratio only, which holds; the unquantified ΔT uncertainty is taken up in Topic 2 of Phase 5.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: About 1% reproducibility characterizes the measurement

**Claim (verbatim).** "Fixed-field measurements of κxx(T) on this crystal agreed to within approximately 1% across different field histories. This value characterizes the relative reproducibility of the fixed-field measurements on this crystal." (p. 3, col. 1)

**Internal evidence.** The repeated fixed-field curves are not shown. The nearest evidence is Fig. 3(b), where field-sweep diamonds lie within about 1% of the temperature-sweep circles, and Fig. 2, where point-to-point scatter is about 0.5% (with an isolated excursion of about 2% at 10.5 T in the 0.58 K curve). Values read from Fig. 2 give κxx(18 T)/κxx(14 T) ≈ 1.02 at 0.81 K and ≈ 0.98 at 0.58 K, against ≈ 1.03 and ≈ 0.99 for the nearest field-sweep diamonds in Fig. 3(b) (about 0.79 K and 0.55-0.57 K); the temperatures do not coincide exactly, and the difference is of the 1% order. The 1% figure is therefore plausible as a repeatability of the same measurement.

**Literature.** Not applicable.

**Alternatives.** A repeat of the same measurement with the same calibration does not test the calibration itself. The paper's own Appendix says the contribution of calibration-error differences to ΔT was not quantified, and the effects of interest (2-4%) are only a few times larger than 1%.

**Standard practice.** A stated reproducibility should be backed by the repeated curves or a table of repeats, and the total uncertainty should include calibration (P-17, P-20, P-21). Repeats are claimed; the data are not shown; calibration is not included.

**Strongest reading.** Repeated fixed-field measurements are stated to agree within about 1%, and the T-sweep versus H-sweep comparison in Fig. 3(b) is consistent with that; this is a repeatability figure, not an estimate of the total uncertainty of the field-induced ratios.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 col. 1; Appendix; Figs. 2, 3(b)
- **Would settle it:** showing the repeated κxx(T) curves at 14 and 18 T, and an uncertainty budget for κxx(18 T)/κxx(14 T) that includes the calibration term.

### A-06: No cooling-protocol dependence

**Claim (verbatim).** "In YCOB, we observed no discernible cooling-protocol dependence of κxx under the conditions tested." (p. 3, col. 1)

**Internal evidence.** No data, cooling rates or conditions are given.

**Literature.** The paper's references [38, 39] (cooling-rate dependence in another material) only motivate the check; nothing in this verdict turns on them and they were not opened.

**Alternatives.** Not applicable to a null statement without data.

**Standard practice.** A null check is normally shown as two overlaid curves with the protocols stated (P-14).

**Strongest reading.** The authors state that they saw no dependence; the reader cannot judge which protocols were compared or at what resolution.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 col. 1 (no data)
- **Would settle it:** κxx(T) at 14 and 18 T after two stated cooling rates, overlaid.

### A-07: Lead heat leak 0.2%

**Check.** 14 nW/K ÷ 7.2 µW/K = 0.19%, as stated. The wire lengths follow from the stated resistances; the combined conductance implies a manganin conductivity of about 0.08 W K⁻¹ m⁻¹ at 1 K (Phase 7 shows the calculation), which is the order expected, but the cited value [41] was not opened (C-009, unverified). Even a several-fold error would leave the leak below 1%. The estimate is given at 1 K only; at 0.5 K both the sample and the manganin conductance fall roughly in proportion, so the conclusion is unlikely to change. Thermal contact resistance was "not independently determined" (P-27); for a steady-state measurement with thermometers on the sample side this matters less than the lead leak.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: Field sweeps agree with temperature sweeps

**Check.** In Fig. 3(b) the six open diamonds lie on the circles within about 1% across 0.5-1.7 K, as stated. The agreement shows consistency between two sweep protocols; because both presumably use the same in-field calibrations at 14 and 18 T, it does not test calibration error at a given field (Topic 2, Phase 5). The claim as worded (agreement) holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-09: d = 0.60 nm from [11]

**Check.** [11] (C-005, full text) gives c = 6.0093(3) Å for YCOB with one kagome layer per cell (P-3m1), i.e. 0.60 nm as used. As a consistency check, a Hall angle of 1×10⁻³ (the typical scatter of tan θH below 4 K in the Fig. 4 inset) with κxx/T ≈ 0.04 W K⁻² m⁻¹ near 1 K gives κxy^2D/K0 ≈ 0.025, matching the stated ±0.03; the 2×10⁻³ envelope corresponds to ≈ 0.05 (Phase 7, Numbers).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-08 (C-05 to C-08); A-09 (C-10)
- Registry changes made in this phase: none
