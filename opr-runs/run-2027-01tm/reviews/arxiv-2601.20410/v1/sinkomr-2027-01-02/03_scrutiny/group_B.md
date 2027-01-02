# Group B: Current-phase relation

### B-01: Eq. 1 prefactor

**Claim (verbatim).** "The supercurrent can be obtained as 𝐼 (𝜑) = 𝜙10 𝜕𝐸/𝜕𝜑" (p. 2, Eq. 1)

**Internal evidence.** With E = Δ√(1 − τ sin²(φ/2)), ∂E/∂φ = −Δτ sin φ / (4√(1 − τ sin²(φ/2))). So (1/φ0)∂E/∂φ has magnitude Δτ sin φ / (4φ0√…). Eq. 1 prints 2φ0 in the denominator: a factor 2 larger. With φ0 = ħ/2e, a spin-degenerate short channel carries eΔτ sin φ/(2ħ√…) = Δτ sin φ/(4φ0√…), and the supplement's I0 = n eΔ*/ħ with a 2 in the denominator (p. 24) agrees with that, not with Eq. 1.

**Literature.** Not needed; follows from the paper's own E(φ).

**Alternatives.** Normalisation convention: none stated that gives the factor.

**Standard practice.** P-10.

**Strongest reading.** The CPR shape in Eq. 1 is right; the prefactor is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Eq. 1 and the E(φ) above it; p. 24
- **Would settle it:** correct the prefactor and state which was used in fits of Δ* and channel number.
- **Summary:** Eq. 1 is a factor 2 above what the paper's own E(φ) and supplement give; the CPR shape is unaffected.

### B-02: Transmissions

**Check.** Fig. 2b shows strongly skewed CPRs, A more than B, as τ = 0.94 and 0.82 imply. The self-inductance correction (S VI) changes τ by at most about 0.01. The quoted ±0.01 is from that range; no fit residuals are shown. A single-τ short-junction form is an effective description of a multichannel junction of unstated length, and the paper calls τ "effective". Skewed CPRs in HgTe junctions were reported before (C-010).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; S VI; C-010
- **Summary:** Skewness and harmonic decay support high effective transmissions.

### B-03: Harmonic decay

**Check.** Fig. 2c: data and model agree up to n = 8 (A) and 6 (B) on a log scale, within the marker size except at the highest n. This is a consistency check of the same one-parameter fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c shows the stated agreement.

### B-04: Skewness is not from inductance

**Check.** Fig. 2d: the CPR goes from skewed to nearly sinusoidal between 0.1 and 0.7 K, while an Al loop's inductance barely changes below 0.7 K. Together with β ≈ 0.01 this supports the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Temperature dependence and small β exclude inductive skew.

### B-05: Screening parameters

**Check.** Recomputed with I0 = 250 nA and the geometric-mean inductances: A, sqrt(27.2 × 70.8) = 43.9 pH gives β = 2 × 250 nA × 43.9 pH / 2.07e-15 Wb = 1.06e-2; B, 32.6 pH gives 7.9e-3. Both agree. The reference-arm β_b is not small (7 µA and 24.5 µA give about 0.3 and 0.8); S VI.A notes the resulting offset but averages both bias directions only for Fig. 2b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Junction-arm β values recompute correctly.

### B-06: Induced gap

**Claim (verbatim).** "the gap induced in the surface states underneath Nb, Δ∗A (B) = 150 µeV (130 µeV)." (p. 3)

**Internal evidence.** S VIII gives the fit function with tanh[(Δ*/kBT)√…] (p. 24), whereas Eq. 1 has tanh(E/2kBT). If the printed S VIII form was used, the thermal factor is off by 2 and Δ*, the only free parameter, is biased (toward half its value where temperature dependence sets it). S VIII also writes Δ* ≪ kBT for 30-40 mK, where the opposite holds (kBT ≈ 3 µeV). No uncertainty, channel number or variance analysis is reported. The simulation uses Δ* = 0.3 meV.

**Literature.** Not applicable.

**Alternatives.** The factor may be a typo in S VIII only; the paper does not allow this to be decided.

**Standard practice.** P-2, P-10: fit function, n_channels and uncertainty stated.

**Strongest reading.** An effective induced gap of order 0.1 meV, uncertain by up to about a factor 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 24, S VIII; Eq. 1
- **Would settle it:** the fit code or corrected formula, n_channels and the fitted Δ*(T) values.
- **Summary:** The printed fit formula lacks a factor 1/2 in tanh and no uncertainty or channel number is given.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
