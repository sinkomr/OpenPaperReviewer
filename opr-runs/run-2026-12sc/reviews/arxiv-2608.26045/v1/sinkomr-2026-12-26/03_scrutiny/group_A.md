# Phase 3: Group A, devices and methods

### A-01: Devices behave alike

**Check.** Several devices appear across Figs. 2, 4b, 5, S1 and S3 and behave alike in kind, which supports qualitative repeatability. No count, table or spread of thresholds is given (P-9). The statement holds for the devices shown, not for an unstated population.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Would settle it:** A table of devices with Tc, threshold current and resistance change.
- **Summary:** Data come from several devices, but their number and the similarity are not shown.

### A-02: Low-current probe

**Check.** (100 µA)² × 700 Ω = 7 µW, against (3 mA)² × 700 Ω = 6 mW during a pulse: a factor of about 900. The probe does not heat or drive the sample appreciably.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 7 µW in 700 Ω against milliampere pulses.

### A-03: Optical contrast

**Check.** Ref. [30] (abstract) reports the dependence of the dielectric tensor on oxygen content and offers it for optical determination of content [C-014]; Ref. [50] (arXiv full text) correlates reflectivity with c-axis expansion, with stated exceptions after repeated runs [C-006]. The sign at 550 nm was not re-derived.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established optical contrast; consistent with the cited abstracts and the XRD correlation in Ref. [50].

### A-04: History independence

**Claim (verbatim).** "A single new device was used for the relaxation measurements, as relaxation was found to be history-independent (see Supplementary Material S1)" (Sec. 3.2, p. 6; S1)

**Internal evidence.** Fig. S1e shows nine τ values between about 16 and 23 min with no trend across cutoffs of 5–9 %. Arrhenius extrapolation of the main-text fit (13.75 min at 300 K, 0.53 eV) gives 19.5 min at 295 K, so S1 agrees with Fig. 2f if room temperature was about 295 K (not stated).

**Alternatives.** A weak history dependence below the 10 % scatter is not excluded.

**Strongest reading.** τ does not depend on history within about 10 %, on one device, for this range. Amplitudes are a separate matter and do vary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1d,e
- **Summary:** Nine time constants on one device show no trend (19.2 ± 1.9 min).

### A-05: Diffusion parameters

**Claim (verbatim).** "using D0 = 1.4 · 10−8 m2 /s from Ref. [17] and an activation energy Ea = 0.5 eV, supported by the experimental findings in Sec. 3.2." (Sec. 2.6, p. 4)

**Internal evidence.** Z*, which sets the drift term of Eq. (1), is not stated anywhere, so the simulation cannot be repeated.

**Literature.** The tracer study of oxygen in YBCO gives 0.97 ± 0.03 eV for ab-plane diffusion [C-001]. The same D0 = 1.4·10⁻⁸ m²/s is quoted together with 0.97 eV in Ref. [18] [C-004] and in Ref. [32] [C-005]. The abstract of Ref. [17] gives no prefactor [C-002].

**Calculation.** D(300 K) = D0 exp(−Ea/kBT): 7·10⁻²⁵ m²/s with 0.97 eV, 5.6·10⁻¹⁷ m²/s with 0.5 eV, a ratio of 8·10⁷. At 500 K the ratio is about 5·10⁴.

**Alternatives.** An effective barrier near 0.4–0.5 eV in films or underdoped material is possible [C-003; C-008], but then D0 has to be determined with it.

**Reply from the paper.** Sec. 3.5 (p. 10) says exact quantitative agreement is not expected, given "possible deviations from the literature-reported transport parameters used in the simulation", and the model results are claimed only qualitatively (abstract). That does not make the pair a measured one, but no conclusion drawn from the model's qualitative patterns is overturned by it.

**Strongest reading.** (D0, Ea) is a chosen effective pair, not a measured one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.6, Eq. (2); C-001; C-004; C-005
- **Would settle it:** A D(T) fitted as a pair to data (the relaxation or tracer data), with Z* stated and a sensitivity scan.
- **Summary:** The prefactor belongs to a 0.97 eV fit; pairing it with 0.5 eV raises D at 300 K about 10^8 times.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
