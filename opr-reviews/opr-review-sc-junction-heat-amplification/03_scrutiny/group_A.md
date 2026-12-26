# Group A: Device and equilibrium characterization

### A-01: Junction area and tunnel resistance

**Check.** App. A1 gives 15.4 × 3.4 µm² = 52.4 µm² (≈ 50 µm²) and a specific resistance of 2.9 × 10³ Ω µm²; 57 Ω × 50 µm² = 2.85 × 10³ Ω µm², consistent. RT is taken from the high-current branch at 100 mK; the branch itself is shown only up to ±270 µV (Fig. 2a, Fig. 6b), so the extraction is not displayed, which is acceptable for a routine parameter.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Gap values 87 and 185 µeV

**Claim (verbatim).** "fits to their temperature dependence in Fig. 2(b) give zero-temperature values of approximately 87 µeV for the bilayer and 185 µeV for Al." (Sec. II, p. 3)

**Internal evidence.** Fig. 2(a) inset shows VΣ ≈ 270 µV and Vm ≈ 100 µV at low temperature; Eq. B2 gives Δ1 ≈ 85 µeV and Δ2 ≈ 185 µeV, consistent with the fitted 87.4 and 185.0 µeV (Δ1 + Δ2 = 272.4, Δ2 - Δ1 = 97.6 µeV). The Al fit ties Tc,2 to Δ2(0)/1.764 kB: 185.0 µeV / (1.764 × 86.17 µeV/K) = 1.217 K, matching the stated 1.22 K. The bilayer uses a free Tc,1 (0.665 K), giving Δ1(0)/kBTc,1 ≈ 1.53, which the paper calls an empirical description (P-38, P-41). The paper notes that the two gaps are correlated reconstructions (P-39). No fit uncertainties or residuals are given (P-40, P-42).

**Literature.** Values are typical for thin Al and Cu/Al bilayers; the proposal [24] assumed 0.20 and 0.10 meV [C-001].

**Alternatives.** The matching peak at 25-100 mK should be very weak in equilibrium (kBT ≈ 2-9 µeV against Δ1 ≈ 87 µeV), yet Vm points are plotted from the lowest temperatures (Fig. 2a inset). Their extraction at those temperatures is not explained (Q-7); a residual non-thermal quasiparticle population or Dynes broadening could make the peak visible. This affects only the low-temperature points; the Δ(0) values are pinned by the full curves.

**Standard practice.** Fit uncertainties and the field at which spectra were taken (Q-6) would be good to have; they are optional for a value used only to show the gap asymmetry.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Eqs. B2-B3

### A-03: Gap ratio 0.47 near 0.5 and within the optimal range

**Check.** 87.4 / 185.0 = 0.472. The proposal [24] uses Δ1/Δ2 = 0.5 [C-001]; [17] states optimal performance for a small/large gap ratio of 0.2-0.5 [C-002]. Both citations say what they are cited for.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B; C-001; C-002

### A-04: S/I/NS configuration

**Check.** App. A1: Al is deposited first, oxidized, then Cu(11 nm)/Al(29 nm) "with Cu facing the barrier", so the barrier contacts the Cu side. [25] names this S/I/NS and finds it favourable [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. A1; C-004

### A-05: Josephson current suppressed in all amplification measurements

**Claim (verbatim).** "In all amplification measurements on both devices, the residual current near zero voltage remains well below 1 nA, compared to a maximum critical current of approximately 3.4 µA in separate current-ramp measurements at 25 mK." (Sec. II, p. 3)

**Internal evidence.** For Device A, Fig. 1(c) and Fig. 6(a) show currents of order 0.1-0.3 nA near zero voltage, with no vertical branch. The current-ramp measurement giving 3.4 µA is not shown, and no Device B characteristic is shown at all, so "both devices" rests on assertion for B. Recomputed: IcRT = 3.4 µA × 57 Ω ≈ 194 µV; the Ambegaokar-Baratoff value for gaps of 87.4 and 185 µeV is (2/e)·Δ1Δ2/(Δ1+Δ2)·K(k) with k = 97.6/272.4 = 0.358, giving 2 × 59.4 µV × 1.625 ≈ 193 µV. The quoted 3.4 µA is therefore consistent with the gaps and RT, which supports the value.

**Literature.** No outside source needed beyond the arithmetic.

**Alternatives.** A field large enough to suppress 3.4 µA also lowers the gaps; the field value is not stated (Q-6), so whether the amplification data and Fig. 2 share the same gaps is unclear.

**Standard practice.** Showing the zero-field critical current trace and Device B's heated I-V would close the gap (P-5, P-43).

**Strongest reading.** For Device A, the residual current near zero voltage is well below 1 nA in the data shown, against a critical current of about 3.4 µA that is consistent with the gaps. For Device B the statement is asserted.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 6(a); App. C (no Device B I-V)
- **Would settle it:** Device B's DC characteristic under the amplification heating, with the applied field value.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (gap asymmetry for E-01)
- Registry changes made in this phase: none
