# Group B: Characterisation at 50 mK

Re-read before this group: Sec. 4 pp. 9-11, Fig. 3 (page image viewed), Table 2, Table 3, S1-S2.

### B-01: Punchout at 50 mK, 1.8 MHz shift

**Check.** Fig. 3a shows the low-power line at ≈5.7717 GHz and the high-power line at ≈5.7735 GHz, with the jump near −13 dBm; 5.7735 − 5.7717 = 1.8 MHz. As a cross-check, with Table 3's g/2π = 73.3 MHz and Δ/2π = 8755 − 5773.5 = 2981.5 MHz, g²/Δ = 5372.9 / 2981.5 = 1.80 MHz, equal to the measured shift. Powers are at the VNA output, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Two-tone spectroscopy and anharmonicity

**Check.** Fig. 3b shows the three lines at the stated frequencies. They are mutually consistent: α = f12 − f01 = 8.625 − 8.755 = −130 MHz, and the two-photon line should sit at (f01 + f12)/2 = 8.690 GHz, as observed. The "design expectations" are not given, but nothing rests on them. Drive powers are on the axis (P-27).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: T1 1.5-2.5 µs and T2* 2.0-3.0 µs at 50 mK

**Claim (verbatim).** "The extracted T1 and T2∗ values lie in the ranges 1.5-2.5 µs and 2.0-3.0 µs, respectively, depending on the measurement run." (Sec. 4, p. 11; Abstract)

**Internal evidence.** Fig. 3c shows a clean exponential, fit T1 = 2.13 µs, delays to 8 µs (about 4 T1); Fig. 3d shows Ramsey fringes with a decaying-cosine fit, T2* = 2.79 µs, delays to 6 µs. Both lie in the quoted ranges. Fig. 4 at 50 mK gives means of ≈1.93 µs (T1) and ≈2.1 µs (T2*), also in range. Table 2 states the ranges are over five runs. T2* ≤ 2T1 holds (2.79 ≤ 4.26 µs). The Ramsey detuning and π-pulse calibration are not stated (P-24, P-25), and no Purcell estimate is given; with κ/2π = fr/QL = 5.7735 GHz / 6.4 × 10⁴ ≈ 90 kHz and (g/Δ)² = (73.3/2981.5)² = 6.0 × 10⁻⁴, the Purcell limit 1/[κ(g/Δ)²] ≈ 1/(2π × 90 kHz × 6.0 × 10⁻⁴) ≈ 2.9 ms is far longer than T1, so readout coupling does not limit T1.

**Literature.** Not needed for a measured value.

**Alternatives.** Not applicable to a quoted range of measured values.

**Standard practice.** Quoting a range over runs (P-28) is appropriate. Residual excited-state population is not measured (P-26); it does not affect the decay constants.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c-d, Table 2, Fig. 4

### B-04: Three qubits characterised (Table 2)

**Check.** Table 2 gives frequencies, punchout shifts, anharmonicities and T1/T2* ranges for three qubits on one feedline. Only Qubit 3 has figures; the other rows are tabulated values without data shown. All three are on one chip (P-48). The values are routine and plausible, and the claim is only that they were characterised.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Signal-to-noise by averaging

**Check.** A method statement; the traces in Figs. 3 and 5 show adequate signal-to-noise except the 2 K low-power region (discussed in D-03). The shot numbers (4096 or 8192) are stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Later fabrication iterations have improved coherence

**Claim (verbatim).** "The devices investigated in this work were not specifically optimised for coherence, and subsequent fabrication iterations have achieved improved coherence times." (Sec. 4, p. 11)

**Internal evidence.** No data, device or value is given for the "subsequent fabrication iterations".

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A claim of improvement normally comes with the improved values or a reference to them.

**Strongest reading.** The devices reported were not optimised for coherence (a statement of intent the paper can make); the improvement is asserted only.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 11
- **Would settle it:** the T1 and T2* of the later devices, or a reference reporting them.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (F-02, through g and Δ), B-03 (C-01)
- Registry changes made in this phase: none
