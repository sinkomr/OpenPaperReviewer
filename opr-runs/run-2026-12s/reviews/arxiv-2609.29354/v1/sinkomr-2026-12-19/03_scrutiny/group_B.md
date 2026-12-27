# Group B: Magnetization and lower critical field

### B-01: Diamagnetic response

**Check.** Fig. 2a, b show ZFC susceptibility dropping to ≈ −1.05 (V alloy) and ≈ −0.9 (Nb alloy), read ± 0.02 from the 300 dpi crop, below ≈ 4.5 K and ≈ 2.4 K, with a much smaller FC signal. The onset temperatures agree with the heat-capacity transitions within the scatter discussed in C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear ZFC diamagnetic transitions in the V and Nb alloys.

### B-02: Complete shielding

**Claim (verbatim).** "Following correction, the ZFC susceptibility χV (T ) approaches −1 at low temperatures, indicating complete magnetic shielding." (p. 3)

**Internal evidence.** The correction uses −4πχV = 1/(1−N) with N = 0.49 and 0.46 "estimated from low-temperature isothermal M(H) measurements" of the same samples (p. 3). If N is taken from the initial slope of M(H) at 1.8 K, then the corrected shielding at 1.8 K is unity by construction, since both come from the same Meissner-state slope; the check is then not independent of the choice of N. The text says N is "consistent with those expected from the sample geometry" but gives no dimensions. Typical N for a plate in perpendicular field is of order 0.5–0.9 and for a cube ≈ 0.33 [C-005 gives the approach for calculating it].

**Literature.** C-005 explains that correcting for the field distortion around a finite sample "is not trivial".

**Alternatives.** An error in N moves the plateau; a partial volume fraction would be hidden by a mismatch of N.

**Standard practice.** N from the geometry, with the measured slope as a cross-check (P-24).

**Strongest reading.** The ZFC response is a strong diamagnetic shielding, consistent with a large superconducting volume; the plateau value after correction does not by itself quantify the fraction, because it follows from how N was fixed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 2a, b; Fig. 2e, f insets; C-005
- **Would settle it:** sample dimensions and a geometric N, compared with the N from the M(H) slope.
- **Summary:** The ZFC plateau after correction is partly set by how N was chosen.

### B-03: FC signal and flux pinning

**Check.** FC plateaus of ≈ −0.15 (V) and ≈ −0.05 (Nb) after the same correction (Fig. 2a, b, ± 0.02) correspond to Meissner fractions of ≈ 15 % and ≈ 5 %. Such small FC fractions are common in polycrystalline superconductors with pinning, and pinning is the usual explanation. No measurement separates pinning from a small superconducting volume fraction; the heat-capacity jump (C-06) bears on the latter. As a general statement it is conventional.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A small FC fraction is the usual signature of pinning; not tested here.

### B-04: Type-II from field-dependent magnetization

**Check.** The 1.8 K loops (Fig. 2c, d) are hysteretic with a large virgin curve peak (±5 kOe and ±3 kOe sweeps), at fields far above the 25–60 Oe Hc1*, so the samples are type-II in the practical sense. Only the V and Nb samples have such data (B-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hysteretic M(H) to kOe fields in the V and Nb alloys.

### B-05: Hc1(0) values

**Claim (verbatim).** "the intrinsic lower critical fields were determined to be Hc1 (0) = 51.0(2) Oe for Re0.76 V0.24 and 60.1(5) Oe for Re0.56 Nb0.44" (p. 4)

**Internal evidence.** The values come from the field of first deviation of M(H) from a linear fit (insets Fig. 2e, f), temperature-fitted with H*c1(0)[1−(T/Tc)²], then divided by 1−N. (1) The Tc in the fits (Fig. 2e, f) is 4.73(3) and 2.37(1) K, whereas the caption says the heat-capacity Tc was used (4.46 and 2.28 K); the last V data point is at ≈ 4.65 K, above the ZFC Tc of ≈ 4.5 K. (2) For the Nb alloy the panel gives H*c1(0) = 29.7(6) Oe but the text gives 32.0(2) Oe; with N = 0.46 the corrected values are 55 Oe and 59 Oe. (3) The quoted uncertainties (±0.2, ±0.5 Oe) are fit errors; the onset criterion is subjective, as the paper says ("cannot be reliably identified visually"). (4) The correction factor 1/(1−N) is ≈ 2 for N ≈ 0.5.

**Literature.** The method follows Ref. [32] (C-003), which determined Hc1 on single crystals in a field parallel to the plates, where it states "there is a small demagnetizing factor (n < 0.077)". The paper applies the method to polycrystals with N ≈ 0.5, where the onset of flux penetration is also influenced by pinning, grain-boundary weak links and the distribution of local demagnetization factors. C-003 also uses Hc1 = Φ0(ln λ/ξ + 0.5)/(4πλ²), with the +0.5 term that Eq. 7 of the paper omits.

**Alternatives.** The measured onset field is smeared by pinning and geometry, and may be higher or lower than the true Hc1/(1−N); check by comparing with the thermodynamic Hc (E-06).

**Standard practice.** Hc1 on polycrystals is normally given with a stated criterion and an uncertainty that includes the demagnetization correction (P-3, P-25).

**Strongest reading.** Flux penetration in the V and Nb alloys starts at ≈ 25–30 Oe in the measured geometry; the intrinsic Hc1 is of order 50–60 Oe with an uncertainty of at least 10 %, given the inconsistencies above and the use of a method outside its demonstrated regime.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, f labels and caption; p. 4; C-003
- **Would settle it:** Hc1 from a second method (for example a rectangular-bar sample with small N) or a stated uncertainty including N.
- **Summary:** Hc1 comes from an onset method used outside its demonstrated regime, with internal value mismatches.

### B-06: Magnetization not measured for the Ta alloy

**Check.** The paper states this explicitly, and gives the reason. The MEA likewise has no magnetization (the text says only resistivity and heat capacity were measured, p. 8). The abstract and conclusion nonetheless cite magnetization for "all compounds" (G-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Disclosed gap: no magnetization on the Ta alloy (nor on the MEA).

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (G-01), B-05 (E-04, E-06)
- Registry changes made in this phase: none
