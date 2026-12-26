# Phase 3: Group B, Loss level, power dependence and low-temperature trends

### B-01: Qi at 70 mK

**Claim (verbatim).** "The resonators exhibit internal quality factors Qi in the range of 4×103to 104at 70 mK" (Abstract; Sec. II)

**Internal evidence.** Table A1 Qi,base: 4765 to 9996. The first points of Fig. 2(c), read from the figure's vector paths, equal these to the last digit (at 0.071 K for chip 2 and 0.086 K for chip 1).

**Literature.** Not needed.

**Alternatives.** Fit bias from impedance asymmetry is handled by the complex Qc (A-02).

**Standard practice.** Ten resonators on two chips is adequate for a range statement.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table A1, Fig. 2(c)
- **Summary:** Table A1 base values span 4765 to 9996 and match the first points of Fig. 2(c).

### B-02: Maximum Qi range

**Claim (verbatim).** "which increase to a maximum of approximately 8 × 103to 1.2 × 104 near 6 K." (Abstract; Sec. II, p. 3)

**Internal evidence.** Table A1 Qi,max: 8986, 12974, 7919, 9817, 6831 (chip 1) and 11052, 16564, 9698, 12074, 8415 (chip 2). Four of ten lie outside 8×10³ to 1.2×10⁴ (1C 7919 is marginal; 1B, 1E, 2B and 2D fall outside). Fig. 2(c) peaks at 5.6 to 6.3 K (chip 1) and 7.1 to 7.9 K (chip 2). Sec. V states 7×10³ to 1.7×10⁴ near 6 to 8 K, which matches the table.

**Literature.** Not needed.

**Alternatives.** The abstract may quote an interquartile or typical range; neither the abstract nor Sec. II says so.

**Standard practice.** One value per quantity throughout (P-3).

**Strongest reading.** Every resonator reaches a maximum Qi near 6 to 8 K, between about 6.8×10³ and 1.7×10⁴.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table A1, Fig. 2(c), Sec. V
- **Would settle it:** Replace the abstract and Sec. II numbers with those of Sec. V and Table A1.
- **Summary:** Table A1 and Fig. 2(c) give maxima of 6.8×10³ to 1.66×10⁴ at about 6 to 8 K, not 8×10³ to 1.2×10⁴ near 6 K.

### B-03: Agreement with similar films

**Claim (verbatim).** "consistent with devices fabricated with similar films [19, 21, 22]." (Sec. II, p. 3)

**Internal evidence.** The sentence compares Qi at 70 mK.

**Literature.** Velluire-Pellat et al. measured in a 4 K probe station (maximum Qint ≈ 9100) [C-006]. Fohmann et al. measured between 2.1 and 14 K [C-007]. Duthaluru et al. report a loaded Q of 6200 at 5 K [C-008]. None reports 70 mK data.

**Alternatives.** Not applicable.

**Standard practice.** Compare at matched temperature.

**Strongest reading.** Qi of order 10³ to 10⁴ agrees in order of magnitude with YBCO resonators measured at a few kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007; C-008
- **Would settle it:** A comparison with millikelvin YBCO data, for example Arzeo et al. [C-011].
- **Summary:** The three cited works report Q of similar order, but at 2 to 24 K, not at 70 mK.

### B-04: No power dependence

**Claim (verbatim).** "the loss exhibits no observable microwave-power dependence." (Abstract; Sec. II; Fig. 2(a))

**Internal evidence.** Read from the vector paths of Fig. 2(a), −130 to −80 dBm (×10³). Chip 1: changes of 1 to 7 %. Chip 2: 10.39→10.00 (−4 %), 7.97→7.48 (−6 %), 7.41→5.85 (−21 %), 6.69→7.91 (+18 %), 5.57→5.02 (−10 %). The two largest changes are about 4 to 6 times the −130 dBm error-bar half-height (0.35 and 0.26). In loss, 6.69→7.91 is a drop of 2.3×10⁻⁵ in 1/Qi, the sign expected for TLS saturation; 7.41→5.85 is a rise of 3.6×10⁻⁵, the opposite sign.

**Literature.** Not needed.

**Alternatives.** Drive-dependent background, Fano interference or heating could cause changes of either sign; none is tested.

**Standard practice.** Power sweeps are reported against photon number, down to about one photon (P-14). Photon number, Qc and the sweep temperature are not given.

**Strongest reading.** Most of the loss (at least about three quarters) does not change over 50 dB of drive, and there is no common TLS-like saturation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Qi against photon number with fit uncertainties at stated temperature, and an explanation of the chip 2 changes.
- **Summary:** Chip 1 is flat to within a few per cent, but several chip 2 resonators change Qi by 10 to 20 per cent, far beyond the error bars.

### B-05: Loss not TLS dominated

**Claim (verbatim).** "This indicates that the microwave loss of YBCO samples are likely not dominated by TLS loss in spite of a 10 nm thick CeO2 buffer layer." (Sec. II, p. 3)

**Internal evidence.** The changes with drive in Fig. 2(a) are at most about 4×10⁻⁵ in 1/Qi, against total losses of 1 to 2×10⁻⁴.

**Literature.** McRae et al. give the TLS power saturation law [C-001].

**Alternatives.** If the critical photon number were far below the photon number at −130 dBm, TLS would already be saturated everywhere; an estimate with assumed Qc ≈ 10⁴ gives only a few photons at −130 dBm, so this is unlikely but not excluded.

**Standard practice.** Photon numbers (P-14).

**Strongest reading.** As written, with the hedge 'likely'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** The power-independent part of the loss is much larger than any part that changes with drive.

### B-06: Both responses rise at low T

**Check.** Visible in all ten resonators of Fig. 2(b,c), with maxima at 6 to 8 K, and in the single-resonator plots Figs. 3(b) and 4(b). The curves of different resonators are not copies of one another.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(b,c)
- **Summary:** All ten resonators show both rises.

### B-07: No saturation at hf/k in the data

**Claim (verbatim).** "neither response saturates on the temperature scale set by the resonator frequency" (Abstract; Figs. 3(b), 4(b))

**Internal evidence.** hfr/kB = 0.20 K at 4.17 GHz and 0.24 K at 4.93 GHz. Both ∆fr/fr and Qi keep rising to about 6 K.

**Literature.** Not needed for the observation.

**Alternatives.** The observation itself has no alternative; what it implies for TLS is judged in C-03 and E-01.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(b,c), 3(b), 4(b)
- **Summary:** hf/k is about 0.2 to 0.3 K and both responses keep rising to about 6 K.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
