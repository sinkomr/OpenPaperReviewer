# Group E: µSR

### E-01: nodeless gap

**Claim (verbatim).** "σF LL becomes nearly constant, suggesting a fully gapped superconducting energy gap consistent with conventional pairing symmetry. This behavior excludes the presence of nodes in the gap structure." (§III.c)

**Internal evidence.** Fig. 4(c): σ_FLL ≈ 0.325 µs⁻¹, flat within about 0.005 from 0.05 K to about 0.7 K (t ≈ 0.3), with an s-wave fit that follows the data. The raw spectra and MaxEnt distributions are shown.

**Literature.** Isotropic s-wave behaviour is reported in other HEAs [C-015], not needed for the verdict.

**Alternatives.** Line nodes give a linear (clean) or quadratic (dirty) fall at low T; the flat region argues against both at this precision. Very small gap weight below the noise cannot be excluded.

**Standard practice.** Fit competing models and compare χ² (P-15). Not done; optional given the plateau.

**Strongest reading.** No sign of gap nodes within the precision of the data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Low-temperature plateau is visible in the data.

### E-02: gap ratio

**Check.** The fit in Fig. 4(c) follows the data with Δ/k_BT_c = 1.78. With T_c = 2.2(1) K the ±0.04 is probably statistical only; the value is still close to 1.76.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fit is consistent with a BCS-like single gap.

### E-03: isotropic s-wave

**Claim (verbatim).** "confirming the presence of weakly coupled isotropic s-wave superconductivity in Cr-V-Ti-Nb-Ta." (§III.c)

**Internal evidence.** One single-gap s-wave model is fitted to a polycrystalline average.

**Literature.** None needed.

**Alternatives.** An anisotropic nodeless gap or two gaps of similar size give nearly the same σ(T); a powder average does not resolve anisotropy.

**Standard practice.** Compare s, s+s, anisotropic s and nodal forms (P-15).

**Strongest reading.** Consistent with a single nodeless gap close to the BCS value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), Eqs. 15-16
- **Would settle it:** Single-crystal or directional data, or a stated model comparison.
- **Summary:** Isotropy is not tested by a powder single-model fit.

### E-04: µSR penetration depth

**Claim (verbatim).** "the magnetic penetration depth at absolute zero is estimated to be λ(0) = 5720(27) Å." (§III.c)

**Internal evidence.** σ_FLL = 0.325 µs⁻¹ in Eq. 14 gives 574 nm. The quoted σ_N = 0.27(6) µs⁻¹ would, if taken at face value, allow λ from about 540 to 630 nm. The inset of Fig. 4(c) shows the normal-state σ scattering by only about 0.003 around 0.275, so the (6) is probably a digit error. The quoted ±0.5% also has no systematic term for Eq. 14 or powder averaging.

**Literature.** Eq. 14 is attributed to [56], [57]; [56] was not read [C-016] and [57] only as an abstract [C-014].

**Alternatives.** Background asymmetry correlation; disorder broadening, which would make the true λ longer.

**Standard practice.** State σ_N correctly and the validity range of the relation (P-13, P-15).

**Strongest reading.** λ(0) ≈ 570 nm with an uncertainty of at least a few per cent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), Eqs. 13-14
- **Would settle it:** σ_N with its correct uncertainty and the propagated error on λ.
- **Summary:** Value reproduces; quoted uncertainty does not follow from the inputs.

### E-05: why the two λ differ

**Claim (verbatim).** "The larger penetration depth obtained from µSR than from magnetization can be attributed to the sensitivity of µSR to the local field distribution in the vortex state, which is affected by vortex pinning and disorder, thereby enhancing the effective λ." (§III.c)

**Internal evidence.** No test is offered. In Eq. 14, extra field broadening raises σ and so lowers the apparent λ; random pinning of a three-dimensional vortex lattice generally broadens the distribution. The paper's own normal-state numbers give a dirty-limit λ of about 500 nm (C-05), and its γ_n and T_c agree with the µSR value through H_c (C-07).

**Literature.** Brandt [C-014, abstract] states that a Gaussian fit gives λ too small for a lattice strongly distorted by pinning (and too large for a perfect one), opposite to the mechanism offered. The other cited works [33], [38], [56], [58] were not read [C-019, C-020, C-016, C-021].

**Alternatives.** The magnetization λ is too small because H_c1 is too high (C-01). This fits the other numbers.

**Standard practice.** Cross-check with independent estimates (P-7, P-8).

**Strongest reading.** The two values disagree; the paper's other data favour the µSR one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 14, 19-22; C-014
- **Would settle it:** An H_c1 or λ measurement by a third method.
- **Summary:** The mechanism offered would push λ the other way, and the H_c1 value is the likelier cause.

### E-06: no long-range order

**Check.** The ZF spectra in Fig. 5 show a Kubo-Toyabe form with no oscillation down to 0.1 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No precession is seen.

### E-07: ZF parameters unchanged

**Claim (verbatim).** "Within the sensitivity of the ZF-µSR measurements, the fitting parameters exhibit negligible change (Λ = 0.0023 µs−1 and ∆ = 0.00007 µs−1) across the superconducting transition" (§III.c)

**Internal evidence.** Fig. 5 inset: Λ = 0.109 and 0.107 µs⁻¹ with errors about 0.0012, Δ = 0.276 µs⁻¹ at both. The numbers in the sentence are the differences, printed without the δ. The caption gives 0.25 K and 5.0 K, the text and legend 0.1 K and 3.5 K. The difference in Λ is about 1.4 combined standard errors.

**Literature.** µSR resolves internal fields down to about 10⁻⁵ T [C-010].

**Alternatives.** None for a null difference.

**Standard practice.** Several temperatures through T_c and a stated upper bound (P-16).

**Strongest reading.** No change in Λ or Δ between two temperatures, at the level of a few 10⁻³ µs⁻¹.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two parameter sets agree within errors.

### E-08: ZF-µSR suggests preserved time-reversal symmetry

**Claim (verbatim).** "zero-field µSR suggests preserved time-reversal symmetry." (Abstract)

**Internal evidence.** Fig. 5: Λ and Δ agree within errors at two temperatures (E-07).

**Literature.** ZF-µSR detects spontaneous fields down to about 10 µT [C-010].

**Alternatives.** A field below the sensitivity; a symmetry-breaking state with no net field at the muon site. "Suggests" allows for both.

**Standard practice.** A temperature series and a quoted bound would be better (P-16).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged null result that the data allow.

### E-09: "confirming" preserved time-reversal symmetry

**Claim (verbatim).** "zero-field µSR measurements show no evidence of spontaneous internal fields, confirming that the time-reversal symmetry is preserved in the superconducting state." (§IV)

**Internal evidence.** Two temperatures. δΛ plus twice its error, about 0.0057 µs⁻¹, corresponds to B ≲ 0.0057e6/8.52e8 T ≈ 7 µT.

**Literature.** As E-08 [C-010].

**Alternatives.** A spontaneous field below the bound.

**Standard practice.** State the bound (P-9, P-16).

**Strongest reading.** No spontaneous field above about 7 µT was detected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-010
- **Would settle it:** Λ(T) at many temperatures with a quoted field bound.
- **Summary:** A null result bounds the field; it does not confirm the symmetry.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-07
- Registry changes made in this phase: none
