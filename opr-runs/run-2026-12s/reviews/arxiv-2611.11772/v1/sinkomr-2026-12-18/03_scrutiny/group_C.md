# Group C: Heat capacity and entropy

### C-01: Two-component Debye lattice model

**Check.** Fig. 3a shows the 30–200 K data on the fitted curve at the scale of the plot (Cp up to 200 J mol-1 K-1). The parameters (ΘD1 = 251.13 K, ΘD2 = 731.45 K, N1 = 4.60, N2 = 6.67, sum 11.27 against 12 atoms per formula unit) are given without uncertainties. The lattice term matters little for the entropy at the temperatures used: with the paper's parameters I compute Clat = 0.005, 0.075 and 0.52 J mol-1 K-1 at 2, 5 and 9.57 K, and 0.17 J mol-1 K-1 for its entropy between 2 and 9.57 K (3 % of R ln 2). The Debye fit is therefore a sound and low-sensitivity choice for the quantity used. Not shown: the fit between 10 and 30 K, where magnetic heat capacity may still contribute.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Debye fit describes 30–200 K and contributes only 0.17 J mol-1 K-1 to the entropy between 2 and 9.57 K.

### C-02: Recovered entropy 4.848 J mol-1 K-1 (84 % of R ln 2)

**Check.** R ln 2 = 5.763 J mol-1 K-1, so 4.848/5.763 = 84.1 %, as stated. The value is read in Fig. 3d as 4.85 ± 0.05 at 9.6 K for 0 T. It is an integral from about 2 K, which the paper says; it carries no uncertainty (sample mass, lattice subtraction), and four significant figures overstate it. The paper words it as a lower bound for the total.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic and the Fig. 3d reading agree; no uncertainty is given.

### C-03: Entropy near R ln 2 and an effective doublet

**Claim (verbatim).** "The recovered entropy approaching R ln 2 suggests that the low-temperature magnetic degrees of freedom are dominated by an effective doublet" (Sec. III.C, p. 5)

**Internal evidence.** The entropy between 2 and 9.57 K is 4.85 J mol-1 K-1. The part below 2 K is not measured, and at 2 K Cmag/T is still 2.85 ± 0.05 J mol-1 K-2 (Fig. 3c), so Cmag(2 K) ≈ 5.7 J mol-1 K-1, near the maximum. For a power law C ∝ T^n below 2 K the missing entropy is 5.7/n: n = 3 gives 1.9 (total 6.75, 117 % of R ln 2), n = 5 gives 1.1 (6.0, 104 %), n = 8 gives 0.7 (96 %); the total stays below R ln 2 only for n ≳ 6.2. Cmag/T above 9.57 K adds further entropy. So the accounting cannot be closed from the data in hand: the entropy is compatible with a doublet only if the sub-2 K part is small, which requires a steep fall below a maximum at 2.2 K, or if the normalization and lattice subtraction overestimate Cmag by 5–20 %.

**Literature.** [30] integrates to 40 K and compares with 2R ln 2 [C-003].

**Alternatives.** More than two levels contribute; the molar normalization is high (see B-04).

**Strongest reading.** The entropy up to 9.57 K is compatible with a doublet but is not a test of it; a total near or above R ln 2 is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset, Fig. 3c,d; C-003
- **Would settle it:** Heat capacity below 2 K (dilution refrigerator) with the sample mass.
- **Summary:** 84 % of R ln 2 is recovered above 2 K; the unmeasured part below 2 K could take the total to 100–117 % under spin-wave-like power laws.

### C-04: Field suppresses the anomalies and reduces the recovered entropy

**Check.** Fig. 2d–f: the maxima in χ(T) are suppressed and the low-temperature values fall with field (H∥a: the 0.1–1 T maxima at 2.6–3.0 K are replaced at 2–4 T by a monotonic rise to the 2 K limit, and at 7–9 T by lower, flatter curves, χ(2 K) = 0.195 ± 0.005 emu mol-1 Oe-1 at 9 T against 0.21 at 0.1 T). Fig. 3c,d: Cmag/T at 2 K falls from about 2.85 (0 T) to 1.3 J mol-1 K-2 (4.5 T) and ΔSmag at 9.6 K from 4.85 to 4.3 J mol-1 K-1. The curves in Fig. 3c cross at about 4 K (Cmag/T ≈ 0.8). The statement is a plain description of the data, with the heat capacity measured for H∥c and the susceptibility for three orientations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both the χ and Cmag/T curves show the field suppression, and ΔSmag drops by 0.5 J mol-1 K-1 at 4.5 T.

### C-05: "Enhancement of frustration under field" from the reduced entropy

**Claim (verbatim).** "suggesting further enhancement of frustration under field" (Abstract; Sec. III.E: "the applied magnetic field suppresses the magnetic entropy, indicating an enhancement of magnetic frustration")

**Internal evidence.** What is shown is that the entropy recovered between 2 K and T is smaller in field (Fig. 3d). Field also polarizes the moments: M at 4.5 T for H∥c is about 1.7 ± 0.1 of 2.1 µB and the Zeeman energy g_eff µB B ≈ 4.2 × 0.67 K T-1 × 4.5 T ≈ 13 K is above the 2–4 K scale (calculation; µB/kB = 0.672 K T-1). A polarized state has fewer low-energy configurations, which lowers the entropy at fixed T for any doublet system without invoking frustration. The text takes the lowered entropy as the sign of increased frustration; a field-induced enhancement of frustration would show as retained or increased low-temperature entropy and a larger Cmag/T, which Fig. 3c does not show (Cmag/T falls with field below about 4 K). The paper offers no other test (for example the entropy at fixed T against M, or the magnetocaloric effect).

**Literature.** [30] reports the same decrease of entropy with field in an antiferromagnetically ordered magnet and reads it as persistent fluctuations, not as more frustration [C-003]. [31] not read [C-007].

**Alternatives.** Field polarization of a doublet (Schottky-like shift of entropy to higher temperature); suppression of the correlated state.

**Standard practice.** Compare with a non-frustrated reference or with the Zeeman expectation for independent doublets (P-7, P-11).

**Strongest reading.** Field suppresses the low-temperature correlations and entropy; this shows polarization, not that frustration increases.

- **Headline:** no (an abstract-level inference but not the title's claim; the frustration claim is D-05)
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, Fig. 2a; C-003
- **Would settle it:** The entropy at fixed temperature against the magnetization compared with the independent-doublet expectation, or ordered-phase and specific-heat measurements near the saturation field.
- **Summary:** A field-induced entropy decrease is the expected Zeeman polarization effect and not a frustration signature; the cited precedent reads it as fluctuations.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03 (B-02); C-04 (C-05, F-05)
- Registry changes made in this phase: none
