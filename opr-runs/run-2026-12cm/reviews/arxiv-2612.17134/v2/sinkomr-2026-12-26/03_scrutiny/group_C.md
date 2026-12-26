# Phase 3: Group C, THz measurement and film properties

### C-01: Two-sided film increases sensitivity

**Check.** Sound in principle: two reflecting films raise the finesse of the substrate etalon. The inversion with one σ1 assumes the two films are identical, which the paper does not state or test (P-8). The sentence introducing the samples, "two spectrometers, each comprising two parallel NbN films", does not say how many samples were measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: supplement p. 8
- **Summary:** Films on both faces of a transparent substrate form a higher-finesse etalon.

### C-02: Conductivity extraction and range

**Claim (verbatim).** "The real part of the optical conductivity was extracted from the complex transmission coefficient measured by time-domain THz spectroscopy over the frequency range 5 − 60 cm−1" (p. 3)

**Internal evidence.** The full Fresnel inversion is standard. Fig. 4 experimental points overlay the 2.5 K points of Fig. S1(a) for Δ0 = 17.45 cm^-1 (rms difference 85 S/cm over ω/Δ0 = 1.4-3.0), so its points out to ω/Δ0 = 3.75 correspond to about 65 cm^-1, above the stated 60 cm^-1. No error bars, film-thickness uncertainty or treatment of the low-frequency scatter is given. Two spectrometers are mentioned but not identified.

**Strongest reading.** σ1 was obtained by a standard inversion; its uncertainty is not reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S1
- **Would settle it:** State ranges of both instruments and the uncertainty on σ1 against frequency.
- **Summary:** Method is standard; no uncertainties are given and Fig. 4 reaches beyond the stated range.

### C-03: Residual resistivity ratio

**Claim (verbatim).** "A slight decrease in conductivity upon cooling down to Tc, with a residual resistivity ratio RRR = 1.05, is typically observed in NbN films." (Supplement, p. 8)

**Internal evidence.** Inset of Fig. S1(b): ρ_THz ≈ 1.94×10^-4 Ω cm at 300 K and 2.11×10^-4 Ω cm at low T, so ρ(300 K)/ρ(low T) = 0.92 (±0.01). Fig. S1(a): σ1 ≈ 4.8×10^3 (14 K) over 5.25×10^3 S/cm (300 K) = 0.91. The inverse ratio is 1.09. Neither is 1.05. The direction stated in the sentence (conductivity falls on cooling) agrees with the data.

**Strongest reading.** The films have a weak negative temperature coefficient of resistance, ρ(low T)/ρ(300 K) ≈ 1.09.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Would settle it:** Give the two resistivities and the definition of RRR used.
- **Summary:** The plotted values give a room-to-low-temperature ratio near 0.92.

### C-04: Thermal quasiparticles negligible at 2.5 K

**Check.** Δ = 2.2 meV and k_BT = 0.215 meV give exp(−Δ/k_BT) ≈ 4×10^-5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2(c)
- **Summary:** Δ/k_BT is about 10.

### C-05: Measured subgap tail

**Claim (verbatim).** "the measured absorption remains finite below the threshold, forming a gradually decaying subgap tail." (p. 4)

**Internal evidence.** σ1 falls from about 750 S/cm at 35 cm^-1 to 200-300 S/cm at 20-27 cm^-1 (±50) with little scatter. Below about 20 cm^-1 the scatter grows to the size of the normal-state fraction, which the supplement ascribes to the very negative ε'; Fig. 4 stops near 22 cm^-1, so "decaying" is established only down to there. The threshold itself (34.9 cm^-1) comes from the Zimmermann fit.

**Alternatives.** Leakage, a difference between the two films, or an inversion artefact could contribute; a normal-state or bare-substrate reference level is not used to bound them. Independent NbN work finds similar excess weight (C-008, C-006), which makes a real effect likely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S1(a)
- **Summary:** Fig. S1(a) shows σ1 of a few hundred S/cm from about 20 to 35 cm^-1.

### C-06: Zimmermann comparison

**Check.** Fig. 4: the black curve runs through the data above ω/Δ0 ≈ 2.6, lies below them between 2.0 and 2.6, and is zero below 2.0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Curve and data agree above about 2.6 Δ0 and separate below.

### C-07: Superfluid response follows two-fluid forms

**Check.** λ_L = 1/(2πν_pl) = 1/(2π·3450 cm^-1) = 0.461 µm, matching 0.460 µm. Independent check: the dirty-limit estimate λ = [ħ/(πµ0σ_nΔ)]^(1/2) with σ_n = 4.8×10^5 S/m and Δ = 2.2 meV gives 0.40 µm, within 15 percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** Points follow Eqs. (S1), (S2) within their error bars and the numbers are mutually consistent.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: C-05
- Registry changes made in this phase: none
