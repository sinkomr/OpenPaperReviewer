# Group E: Critical fields and Ginzburg–Landau parameters

### E-01: Hc2(0) from heat capacity

**Claim (verbatim).** "the corresponding values of µ0 Hc2 (0) are 6.57(7), 2.50(5) and 1.92(2) T" (p. 7)

**Internal evidence.** The specific-heat Hc2 points cover T/Tc ≳ 0.7 for the V alloy (≈ 3.3–4.5 K), ≳ 0.5 for the Nb alloy (≥ 1.2 K) and ≳ 0.55 for the Ta alloy (≥ 1.0 K) (Fig. 4d–f, ± 0.1 K); Hc2(0) is an extrapolation by the GL-type form of Eq. (6). The three probes give Hc2(0) = 5.38, 6.09, 6.57 T (V), 2.84, 2.71, 2.50 T (Nb) and 2.17, –, 1.92 T (Ta): spreads of 20 %, 13 % and 13 %, while each is quoted with ±0.02–0.09 T (fit statistics only). Heat capacity is chosen as "more reliable" but gives the largest value for the V alloy, and its extrapolation spans the widest range. For the Nb alloy the fit Tc quoted (4.44 K) differs from the heat-capacity Tc (2.28 K). Hc2(0) < Pauli field in all cases.

**Strongest reading.** μ0Hc2(0) ≈ 6.0 ± 0.6 T (V), 2.6 ± 0.2 T (Nb), 2.0 ± 0.2 T (Ta); the precision of Table I is not supported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d–f; p. 7
- **Would settle it:** Hc2 data at lower T/Tc (PPMS to 9 T, 0.4 K) and an uncertainty including the spread between probes.
- **Summary:** Hc2(0) is an extrapolation with a probe-to-probe spread of 13–20 %.

### E-02: Pauli limiting fields

**Check.** μ0Hp = 1.86 Tc gives 8.3, 4.2, 3.3, 3.1 T for Tc = 4.46, 2.28, 1.76, 1.64 K; the paper gives 8.4, 4.5, 3.3, 3.1 T. The values 8.4 and 4.5 correspond to Tc = 4.52 and 2.42 K, i.e. the Tc of the Hc2 fit and of the Fig. 3e label, not the Tc of Table I. The differences (1–7 %) do not change the comparison Hc2(0) < Hp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Summary:** Pauli fields follow 1.86 Tc but with a Tc other than that of Table I for two samples.

### E-03: Coherence lengths

**Check.** ξGL = (Φ0/2πHc2)^(1/2) with Hc2 = 6.57, 2.50, 1.92, 2.24 T gives 70.8, 114.7, 130.9, 121.2 Å (paper: 71, 114, 131, 121 Å). They inherit the Hc2 uncertainty (E-01: ≈ 5–10 % in ξ).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ξGL recomputed from Hc2 within 1 %.

### E-04: Penetration depth and κGL

**Claim (verbatim).** "The resulting Ginzburg-Landau penetration depth λGL (0) were determined to be 3550 Å for Re0.76 V0.24 and 2980 Å for Re0.56 Nb0.44 ." (p. 7)

**Internal evidence.** Solving Eq. (7) self-consistently with Hc1 = 5.1 and 6.0 mT and ξ = 71 and 114 Å gives λ = 3555 and 2990 Å (κ = 50 and 26): the arithmetic is right. With the +½ term of the cited source [C-003], λ would be 3800 and 3250 Å (+7 %, +9 %). The result is only as good as Hc1 (B-05). A cross-check by thermodynamics: weak-coupling BCS gives Hc(0) = [0.2365 γV Tc² · 2μ0]^(1/2) with γV = γn/Vm (Vm = Vcell NA/30 for 30 atoms per cell: 8.80 and 9.75 cm³ mol⁻¹), i.e. 70 mT (V alloy) and 29 mT (Nb alloy) with Tc = 4.46 and 2.28 K (about ± 15 % allowing for ΔC/γTc ≠ 1.43 and for Vm). Then κ = Hc2/(√2 Hc) ≈ 66 and 61, against 50 and 26 in Table I. For the Nb alloy the two values of λ differ by a factor of ≈ 2.3 (κ = 61 gives λ ≈ 7000 Å, which corresponds to Hc1 ≈ 14 Oe rather than 60 Oe).

**Alternatives.** The measured Hc1 is too high (flux-penetration delay from pinning and N ≈ 0.5), or the thermodynamic estimate is off by the unknown number of atoms in a formula unit (n = 1 as used for ΘD).

**Strongest reading.** κ ≫ 1 holds in all readings; λ is 3000–7000 Å for the Nb alloy and 3500–4000 Å for the V alloy, depending on the method.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Eq. 7, Table I, Fig. 2e, f; C-003
- **Would settle it:** an independent λ (µSR, TDR or Hc1 on a bar-shaped sample) and the sample mass for the heat capacity.
- **Summary:** The arithmetic holds, but the Hc1-based λ and κ disagree with thermodynamic Hc.

### E-05: Type-II class

**Check.** κ = 50 and 26 ≫ 1/√2 (and the thermodynamic estimate gives ≈ 60); M(H) of both samples is type-II (B-04). The statement says "all cases", but κ is only given for two of the four samples; for the Ta alloy (γ = 2.44, Tc = 1.76 K, Vcell = 483.6 Å3) the thermodynamic estimate Hc ≈ 22 mT gives κ ≈ 63, and for the MEA Hc ≈ 21 mT gives κ ≈ 76 (reviewer's calculation, same assumptions as E-04), so the statement is true in fact even though the paper does not demonstrate it for them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** κ ≫ 1/√2 for the two samples with κ; consistent with thermodynamics for all four.

### E-06: Thermodynamic critical field

**Check.** Hc = (Hc1Hc2/ln κ)^(1/2) gives 92.6 and 67.9 mT from Table I (paper: 92 and 68), but those inputs are inconsistent with specific heat: the condensation-energy estimate gives 70 mT and 29 mT (E-04), a factor 1.3 (V alloy) and 2.3 (Nb alloy) lower. For the V alloy the difference is of the order of the uncertainty of the estimate (± 15 %) plus the Hc1 issue; for the Nb alloy it is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table I; E-04 calculation
- **Would settle it:** Hc from the integral of the measured Cel against the normal-state line, with the sample mass.
- **Summary:** Arithmetic holds; the Hc1-derived value is not consistent with the specific-heat energy.

## Group E summary

- Verdicts: 2 Supported (E-03, E-05), 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-03, E-04), E-04
- Registry changes made in this phase: none
