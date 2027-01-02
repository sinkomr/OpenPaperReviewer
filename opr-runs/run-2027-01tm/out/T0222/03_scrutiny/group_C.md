# Phase 3: Group C, Resistivity and magnetoresistance

### C-01: Residual resistivity ratio

**Claim (verbatim).** "The residual resistivity ratio (RRR) of bulk single crystal sample is 1.55 which is comparable with the previous report [24]." (p. 8, Fig. 3)

**Internal evidence.** ρ(300 K) read from Fig. 3 is 0.499 ± 0.001 mΩ cm; ρ(2 K) is 0.336. The ratio is 1.49; 1.55 needs ρ(300 K) = 0.521, off the axis range of 0.51.

**Literature.** [C-001] reports RRR 1.84 and ρ0 750 μΩ cm for its crystal.

**Alternatives.** A different 300 K measurement not shown.

**Standard practice.** None.

**Strongest reading.** A low RRR of about 1.5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 8
- **Would settle it:** Correct the value.
- **Summary:** Fig. 3 gives ρ(300 K) ≈ 0.499 and ρ0 = 0.3358 mΩ cm, a ratio of 1.49.

### C-02: T^(3/2) term dominates T²

**Claim (verbatim).** "Analysis of the temperature dependent resistivity reveals a dominant T3/2 contribution over the typical T2 behaviour" (abstract)

**Internal evidence.** With the quoted coefficients, aT^(3/2) exceeds bT² up to (a/b)² ≈ 480 K, so the T^(3/2) term is numerically larger in the fitted window (0.027 against 0.012 mΩ cm at 100 K). The stated reason, "coefficient of T3/2 is greater than the T2", compares numbers with different units. The three-parameter model necessarily fits at least as well as the nested-free T² model; no T^(3/2)-only, T^(5/3), free-exponent or phonon term is tried. A free-exponent fit to the ρxx values in Fig. 5d gives n = 1.61 (2-90 K) and 1.65 (2-150 K), with lower residual for 5/3 than for 3/2.

**Literature.** [C-005] derives T^α with 1 < α < 1.5 for dirty metals near an antiferromagnetic quantum critical point, a different situation from a ferromagnet far below TC.

**Alternatives.** Electron-magnon T² plus electron-phonon scattering (Bloch-Grüneisen, between T^5 and T) would give an intermediate exponent without any T^(3/2) mechanism. Not tested.

**Standard practice.** Free exponent with uncertainties, fit-window variation, and a phonon term (P-17).

**Strongest reading.** Between 2 and 150 K the resistivity rises more slowly than T²; a T^(3/2)+T² sum describes it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 3; C-005
- **Would settle it:** Fits with a free exponent and an explicit phonon term over several windows.
- **Summary:** The exponent is below 2 (free fit 1.6-1.65), but the split into T^(3/2) and T² parts is one choice among several, and comparing the coefficients a and b is not meaningful.

### C-03: Electron-spin coupling

**Claim (verbatim).** "signalling substantial coupling between conduction electrons and localized spins." (abstract)

**Internal evidence.** No coupling strength, mass enhancement or magnetic part of ρ is extracted. The text adds "strong electron correlation" and prohibits a free-electron description.

**Literature.** [C-004] makes the same statement for FeCr2Te4 from the same two-term fit. [C-005] concerns an antiferromagnetic critical point.

**Alternatives.** Disorder plus phonons and magnons, as in C-02.

**Standard practice.** Separation of the magnetic resistivity, for example with a non-magnetic analogue or field dependence.

**Strongest reading.** Scattering from magnetic disorder contributes to ρ (change of slope at TC, negative MR).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 9; C-004; C-005
- **Would settle it:** Quantify the magnetic resistivity independently of the exponent.
- **Summary:** Negative MR and the kink at TC show magnetic scattering exists; the exponent does not measure its strength or show strong correlation.

### C-04: Paramagnetic electron-phonon scattering

**Claim (verbatim).** "In paramagnetic region resistivity becomes almost linear with temperature indicating the dominance of the electron phonon scattering in the high temperature regime." (p. 9, Fig. 3)

**Internal evidence.** The line runs from about 0.487 mΩ cm (242 K) to 0.499 (300 K), so the linear part is about 2.5 % of ρ. The legend gives ρ(T) = eT: with e fixed by the 300 K point that would give 0.40 mΩ cm at 240 K, not 0.487.

**Literature.** No source needed.

**Alternatives.** Decaying spin-disorder scattering above TC and saturation in a high-resistivity metal also give a weak, near-linear T dependence.

**Standard practice.** A fit with offset and an estimate of the spin-disorder part.

**Strongest reading.** ρ is nearly linear with a small slope above 240 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Refit with ρ = ρ1 + eT and quote e.
- **Summary:** The 240-300 K slope is small and spin-disorder scattering is not separated; the fit labelled ρ = eT cannot describe a line with a large offset.

### C-05: Linear negative MR below TC

**Check.** Fig. 4 shows straight negative branches from above the saturation field to 5 T at 20, 40, 50, 90, 130 and 150 K (-0.5 % to -1.35 % at 5 T). No MR below 20 K is shown; the low-field region is positive, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** From about 0.5 to 5 T, MR at 20-150 K is negative, close to linear and not saturated.

### C-06: MR from suppressed spin fluctuations

**Check.** The claim says "compatible with". Negative MR growing from -0.5 % (20 K) to -3.6 % (190 K) at 5 T is what suppression of magnetic scattering gives. The sources cited for this mechanism were not read.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The sign, the linearity and the growth of the magnitude towards TC fit suppression of spin-disorder scattering, which the claim states only as compatibility.

### C-07: Low-field positive MR and domains

**Claim (verbatim).** "thus electron are easily scattered from these domains and this results in a positive MR [56]." (p. 10)

**Internal evidence.** The inset shows structured positive MR of up to 0.26 % below about 0.35 T, the field where M saturates.

**Literature.** [54]-[56] were not read.

**Alternatives.** AMR arises from changes in the angle between M and current; in-plane moments in domain walls and during reversal change that angle even with H⊥J, so the argument that H⊥J excludes AMR is incomplete. Mixing of the large anomalous Hall voltage through contact misalignment is removed by Eq. 1 only for reversible data.

**Standard practice.** Angle-dependent MR and both sweep directions.

**Strongest reading.** The feature is tied to the unsaturated, multidomain region.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9-10, Fig. 4
- **Would settle it:** Angular MR below saturation.
- **Summary:** The low-field feature ends near the saturation field, but domain scattering is not distinguished from AMR or current redistribution.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
