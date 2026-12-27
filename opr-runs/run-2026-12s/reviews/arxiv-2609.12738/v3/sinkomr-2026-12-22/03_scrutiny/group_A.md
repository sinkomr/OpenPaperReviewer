# Group A: Samples, magnetization and anisotropy

### A-01: Trigonal structure preserved

**Check.** Fig. 6(d) shows only (00l) peaks and Fig. 6(e)-(g) profile fits with the P-31c cell describe the main reflections. No R factors, lattice parameters or refinement uncertainties are given, and a profile fit does not by itself exclude a lower-symmetry distortion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(d)-(g)
- **Summary:** Single-crystal (00l) reflections and powder fits are consistent with the parent structure.

### A-02: Stoichiometry

**Check.** Recomputed x = Se/(Se+Te): 4.5/52.78 = 0.085 (MSTS8) and 16.73/56.58 = 0.296 (MSTS30). Si reads 20.8 at% in MSTS8 against 18.2 ideal; no EDS uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a)-(c)
- **Summary:** The EDS values give x of 0.085 and 0.30, close to the labels.

### A-03: Easy plane retained

**Check.** At 7 T M_ab is 1.60-1.78 µB/Mn and M_c is 0.65-1.45 µB/Mn, with M_ab saturating at far lower field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a),(b)
- **Summary:** M along ab far exceeds M along c at all compositions.

### A-04: In-plane saturation improves with Se

**Check.** MST keeps rising from about 1.33 to 1.60 µB/Mn up to 7 T, MSTS30 is flat near 1.75-1.78 µB/Mn. One crystal per composition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a)
- **Summary:** The in-plane curves flatten with increasing x.

### A-05: Se substitution reduces magnetic anisotropy

**Claim (verbatim).** "Se substitution progressively reduces the magnetic anisotropy, enhances the in-plane magnetic response" (Conclusion, p. 5; Abstract)

**Internal evidence.** For an easy-plane magnet the anisotropy is measured by the field needed to saturate M along the hard axis c. Fig. 1(b) shows the opposite of a reduction: M_c(7 T) falls from 1.45 (MST) to 1.15 (MSTS8) to 0.65 µB/Mn (MSTS30) while M_ab(7 T) rises from 1.60 to 1.78. Calculation, assuming uniaxial Stoner-Wohlfarth rotation (the model of [C-001] Eq. 1), M_c ≈ M_ab·H/H_K: H_K ≈ 7 T×1.60/1.45 ≈ 8 T, 7×1.68/1.15 ≈ 10 T, 7×1.78/0.65 ≈ 19 T (reading uncertainty about 10%; the model is rough for MST and MSTS8, which have a low-field step, but the ordering also follows from the high-field values alone). The text itself says high-field M_c decreases and speaks of "strengthening of easy-plane magnetic behavior" (p. 3).

**Literature.** [C-001] reports an effective anisotropy constant falling with x, from an empirical fit to M(B) along both directions, with M_s taken as M at 7 T even where M is unsaturated. The same work says the high anisotropy against c persists after substitution. A density-functional calculation finds a slightly smaller easy-plane anisotropy energy (-0.71 to -0.60 meV/Mn from x = 0 to 0.3) [C-007]. [C-002], also cited, reports higher saturated M with Se, not weaker anisotropy. This outside support for a small reduction does not remove the more than twofold fall of M_c in Fig. 1(b).

**Alternatives.** Loss of a c-axis orbital moment with Se, as [C-001] proposes, would lower M_c; it would not show that M is easier to tilt out of the plane. Faster in-plane saturation can come from weaker in-plane pinning or fewer domains, which is not the easy-plane anisotropy.

**Standard practice.** Torque magnetometry or M(H∥c) to saturation (P-6).

**Strongest reading.** In-plane saturation is reached more easily with Se. A smaller in-plane (basal) anisotropy may exist but is not measured; the easy-plane anisotropy that the data probe does not decrease.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-001
- **Would settle it:** Torque or high-field M(H∥c) to saturation for the three compositions, giving K with uncertainty.
- **Summary:** The paper's own hard-axis magnetization falls with x, which means a larger field is needed to pull M out of the plane.

### A-06: Topological Hall signal of MST removed by Se

**Check.** Fig. 1(d) shows the peak near 0.5 T only for MST; MSTS8 and MSTS30 are near-linear (MSTS30 slightly curved). Whether the MST peak is topological is taken from [C-009]; [C-006] reports the same peak as an anomalous Hall feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-009; C-006
- **Summary:** The sharp peak seen in MST is absent in the substituted devices.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05
- Registry changes made in this phase: none
