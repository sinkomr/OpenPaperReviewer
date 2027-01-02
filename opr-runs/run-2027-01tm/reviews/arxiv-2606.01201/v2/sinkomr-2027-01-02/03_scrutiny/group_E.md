# Group E: Spin pumping voltage

### E-01: Polarity reversal

**Claim (verbatim).** "The observed reversal in the voltage polarity at equal magnitudes of the applied magnetic field in sample A12 confirms the characteristic signature of the ISHE" (p.9-10)

**Internal evidence.** Not shown in the paper.

**Literature.** Harder et al. (C-014): rectification terms can also reverse with field.

**Alternatives.** Reversal alone does not separate ISHE from rectification.

**Standard practice.** P-2 departs.

**Strongest reading.** The main figures show one field polarity.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9-10
- **Would settle it:** Supply S5.
- **Summary:** The reversed-field data are only in the missing supplement.

### E-02: Lineshape separation

**Claim (verbatim).** "The symmetric component predominantly reflects the spin-pumping contribution to the ISHE signal, whereas the anti-symmetric component arises from the anomalous Hall effect (AHE)." (p.10, Eq. 4)

**Internal evidence.** Angular analysis is mentioned, data in S5/S6.

**Literature.** Harder et al. (C-014): the lineshape of rectification depends on the microwave phase, so it can be symmetric. Tsukahara et al. (C-013) measured a self-induced ISHE voltage of 19.7 µV in 10 nm permalloy (other geometry, 200 mW; the size does not transfer).

**Alternatives.** These are not removed by a Lorentzian fit. No A0/B0 voltages are shown.

**Standard practice.** P-6 and P-18 depart.

**Strongest reading.** Part of the symmetric voltage can come from spin pumping into Bi2Se3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.10; C-013; C-014
- **Would settle it:** Voltages of A0 and B0 at the same drive, out-of-plane angle dependence and power dependence.
- **Summary:** A symmetric line can also hold rectification, thermal and NiFe self-induced voltages that are not excluded.

### E-03: Voltage vs thickness

**Claim (verbatim).** "It clearly shows that the voltage peak decreases sharply from 2 nm to 4 nm of Bi2Se3 layer thickness, due to the decoupling of the surface states. It then nearly saturates at approximately 8 nm" (p.10, Fig. 3c)

**Internal evidence.** Dips 8.4, 6.1, 8.7, 8.0, 9.0 µV at 2-16 nm.

**Literature.** None needed beyond Eq. 5.

**Alternatives.** Estimate with Eq. 5, Js ∝ Δα/α², ρ from Fig. 1c and assumed NiFe/Ti resistivities (20/40 to 150/300 µΩ·cm), relative to 8 nm (ρ(4 nm) is too uncertain to use): V(2), V(12), V(16) over V(8) are predicted 0.24-0.44, 0.39-0.51, 0.31-0.45; observed 0.97, 0.92, 1.03. Dip depth is a rough proxy for the symmetric part. So voltage does not track pumped current: θ_SH varies strongly with t, or other sources (E-02) contribute.

**Standard practice.** P-14: no repeats.

**Strongest reading.** The 4 nm dip is shallower than its neighbours and the 8-16 nm dips are similar, as the paper says; the surface-state reading of this is what is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, Eq. 5
- **Would settle it:** Replicates at each thickness with measured stack resistance and drive, compared with Eq. 5.
- **Summary:** One low point at 4 nm; the trend does not follow the paper's own Eq. 5.

### E-04: V_SP values

**Claim (verbatim).** "The value of 𝑉𝑠𝑝 obtained for A12 is 15.3232 𝜇V. / The value of 𝑉𝑠𝑝 obtained for the sample B12 is 9.7491 𝜇V" (p.10; Table 1)

**Internal evidence.** Fig. 3d dips are 8.1 ± 0.2 (A12) and 5.4 ± 0.2 µV (B12) at 9 GHz.

**Literature.** Mosendz et al. (C-015) obtain the ISHE part as the symmetric component of the measured voltage.

**Alternatives.** Ratios 15.32/8.1 = 1.9 and 9.75/5.4 = 1.8. A V_SP above the measured peak needs an opposing symmetric term of similar size, or a different power or geometry; neither is stated. A difference between +H and −H peaks not halved would give about a factor 2; the paper does not say. The fits are in the missing S5/S6.

**Standard practice.** P-11 departs.

**Strongest reading.** Both dips exist; their ratio, 1.5, is close to the V_SP ratio 1.57.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Table 1
- **Would settle it:** The angle-dependent data, fit formula, drive power and A0/B0 voltages.
- **Summary:** V_SP is nearly twice the total voltage dip shown for each sample, and the fits are missing.

### E-05: Larger voltage as evidence

**Claim (verbatim).** "The value of 𝑉𝑠𝑝 obtained for the sample B12 is 9.7491 V, which is less than that of A12. This is evidence of increased spin-to-charge conversion by introducing a Ti spacer layer." (p.10)

**Internal evidence.** A12 dip 8.1 µV, B12 5.4 µV.

**Literature.** Eq. 5 (C-015 form) shows voltage depends on resistance, j_s and θ_SH.

**Alternatives.** Stack conductance, drive field and non-ISHE parts differ between samples.

**Standard practice.** One thickness pair; P-7 departs.

**Strongest reading.** A12 gives a larger voltage than B12 at 9 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d
- **Would settle it:** The same comparison at each thickness with resistances and absorbed spin current measured.
- **Summary:** A 1.5-fold larger voltage at one thickness is shown; conversion efficiency is a separate inference.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
