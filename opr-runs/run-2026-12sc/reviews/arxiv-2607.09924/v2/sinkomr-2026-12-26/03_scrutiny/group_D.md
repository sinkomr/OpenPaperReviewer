# Phase 3: Group D, Superconducting state

### D-01: bulk superconductivity near 0.6 K

**Check.** Zero resistance, a diamagnetic AC step and a heat-capacity jump all appear near 0.6 K, and 0.4 T removes the jump. The AC signal is shielding in arbitrary units rather than a Meissner fraction; the jump is what shows bulk superconductivity. The number of samples is not stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 3a–d
- **Summary:** Three probes agree and the Cp jump shows bulk.

### D-02: Hc2(0) and Tc

**Check.** Midpoint values in the Fig. 3a inset follow the (1−t²)/(1+t²) form. The errors are statistical; the criterion dependence and the extrapolation below 0.13 K are not included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.6; Fig. 3a
- **Summary:** Fit describes the midpoint data.

### D-03: coherence length ~35 nm

**Check.** WHH: 0.693×0.556 K×0.68 T/K = 0.262 T, giving ξ = (Φ0/2πHc2)^½ = 35.4 nm. The GL-fit value 0.307 T would give 33 nm. The Pauli limit 1.84Tc = 1.04 T is far above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6; Fig. S7, Disc. S7
- **Summary:** Recomputed value agrees.

### D-04: critical current

**Check.** Fig. 3b and S7b show Ic ≈ 0.85 mA at 50 mK for this sample; it is a sample-dependent value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 3b, S7b
- **Summary:** Read directly from the data.

### D-05: specific-heat jump ratio

**Check.** From the Fig. 3d inset, (≈0.24 − 0.115)/0.115 ≈ 1.09 by the entropy-balance construction, and the areas balance to within a few percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.7; Fig. 3d
- **Summary:** Construction reproduces the ratio.

### D-06: two-gap fit shows full gap

**Claim (verbatim).** "a better fitting is obtained with the two-gap BCS relation … Δ1 and Δ2 are ~0.15 (4) K and ~0.94 (3) K, indicating fully gapped superconductivity" (p.7; Fig. 3e)

**Internal evidence.** Cp/T read from Fig. 3d falls almost linearly from 0.18 J/mol/K² at 0.47 K to 0.036 at 0.11 K, extrapolating to about zero. A log–log fit gives C ∝ T^2.1 from 0.11 to 0.47 K. At T/Tc = 0.18 an isotropic BCS gap gives Ces/γT ≈ 0.016; the measured ratio to γ is about 0.31. The two-gap fit reaches this with Δ1 = 0.15(4) K, Δ1/kBTc ≈ 0.24, carrying weight 0.15. Over most of the fitted range T ≥ Δ1, where the activated form Ae^(−Δ/T) does not apply.

**Literature.** No source is needed: for line nodes the quasiparticle DOS is linear in energy and C ∝ T².

**What speaks for the paper.** The two-gap form follows the data, and NQR (Fig. 3f) shows a steep drop and a coherence peak, which disfavour line nodes in the powder sample. Neither turns the heat-capacity fit into evidence for a full gap.

**Alternatives.** Line nodes; a broad distribution of gaps or Tc in multidomain clusters; a small second gap. A residual normal fraction is disfavoured because Cp/T extrapolates to about zero. The paper does not test a power law.

**Standard practice.** Gap structure from Cp needs data to T well below the smallest gap and a comparison with power laws and a BCS-based two-band α model (P-10).

**Strongest reading.** Cp shows low-energy excitations far above an isotropic BCS gap; a sum of two exponentials can parametrize them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Would settle it:** Cp to about 50 mK on a single-domain sample, fitted with power-law, nodal and α-model forms, or thermal conductivity as T→0.
- **Summary:** Data are near T² and do not show a full gap.

### D-07: coherence peak and activated T1

**Claim (verbatim).** "Hebel-Slichter (HS) peak can be observed just below Tc in the 1/T1 (T) curve, followed by an exponential decrease at lower temperatures" (p.7; Fig. 3f)

**Internal evidence.** Fig. 3f shows 1/T1 falling over three decades below 0.4 K and a small zero-field maximum of 1/T1T (about 7.5 against 6.5 (sK)⁻¹), a ~15 % peak with few points. It is absent at 0.02 and 0.04 T.

**Literature.** A coherence peak is the usual sign of an s-wave-like gap; no outside source is relied on for the verdict.

**Alternatives.** Field-dependent suppression of a small peak could also reflect vortex or spin-diffusion effects; the zero-field peak is larger than its error bars.

**Standard practice.** Recovery-curve shape below Tc, where a distribution of T1 can appear, is not shown.

**Strongest reading.** In the powder sample 1/T1 has a small peak below Tc and then drops steeply.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Peak and steep drop are visible in the data.

### D-08: activated fit and reference 43

**Claim (verbatim).** "fitted by 1/T1 = Ae−Δ/T where A ~ 9.2 and Δ is ~0.60 (1) K, consistent with a fully gapped state.43" (p.7)

**Internal evidence.** The fit with A = 9.2 and Δ = 0.60 K follows the data below 0.4 K (0.0017 s⁻¹ predicted at 0.07 K).

**Literature.** Ref. 43 is a 31P NMR study of magnetism in Sr(Co1−xNix)2P2; the preprint read contains no analysis of superconducting gaps [C-004].

**Alternatives.** An activated form over a limited range does not by itself exclude small gaps below the lowest temperature.

**Standard practice.** A source for the gap analysis should concern superconducting relaxation.

**Strongest reading.** The NQR data below Tc are described by an activated law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.7; C-004
- **Would settle it:** Cite a source on T1 in gapped superconductors.
- **Summary:** The fit stands; the cited reference is about magnetism.

### D-09: reduced gap explained by disorder

**Claim (verbatim).** "Δ/kBTc ~ 1 is smaller than 1.76, expected from BCS theory, which can be explained by the potential chemical disorders in the powder samples" (p.8)

**Internal evidence.** Δ/kBTc = 0.60/0.6 ≈ 1. The paper offers no measurement of disorder or of a Tc distribution, and the NQR arrow marks Tc ≈ 0.6 K, the same as the crystals.

**Literature.** None cited.

**Alternatives.** Gap anisotropy, multiple gaps or nodes on part of the Fermi surface; the heat capacity (D-06) points to low-energy states in other samples too.

**Standard practice.** An explanation of this kind needs evidence for the Tc spread.

**Strongest reading.** Disorder is one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8, asserted without evidence
- **Would settle it:** Tc distribution of the NMR powder by AC susceptibility, and NQR linewidths.
- **Summary:** Disorder explanation is asserted, not tested.

### D-10: consistent full-gap s-wave picture

**Claim (verbatim).** "Given the consistent results between heat capacity and NMR measurements, Mo4PtGa17 is likely to be a fully gapped s-wave superconductor" (p.8)

**Internal evidence.** The two probes do not agree numerically: NQR gives one gap of 0.60 K, Cp gives 0.15 and 0.94 K, and Cp is near T² down to 0.11 K (D-06) while 1/T1 falls steeply. The NQR side of the argument does stand: 1/T1 drops by about three decades between 0.4 and 0.07 K, faster than the T³ of line nodes, after a small coherence peak (D-07).

**Literature.** Not citation-dependent.

**Alternatives.** Nodal or strongly anisotropic states, or different gap distributions in powder and clusters. With no inversion centre, singlet and triplet mixing is allowed and is not discussed.

**Standard practice.** Symmetry assignment normally uses more than one probe that agree (P-3, P-10).

**Strongest reading.** NQR on the powder indicates an s-wave-like, gapped state, stated by the paper only as likely; heat capacity on the other sample does not confirm it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d–f
- **Would settle it:** Low-temperature Cp, thermal conductivity or penetration depth on the same material.
- **Summary:** NQR supports an s-wave-like gap, but heat capacity does not confirm it.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-07
- Registry changes made in this phase: headline flags set to no where neither title nor abstract states the claim (among B-02, C-01, C-04, C-06, C-07, D-06, D-10, E-03, E-04); no splits or merges
