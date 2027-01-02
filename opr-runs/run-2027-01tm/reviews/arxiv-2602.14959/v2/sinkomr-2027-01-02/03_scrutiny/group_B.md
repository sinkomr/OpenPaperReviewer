# Group B: Background, symmetry and transverse thermoelectric theory

### B-01: Original attribution of anomalous currents

**Check.** The preprint of [2] studies TaAs and does not mention TaIrTe4 [C-005]. A third-order attribution for TaIrTe4 (of the bulk response, as Wang et al. describe it [C-008]) appears in J. Ma et al. [C-006], which the paper lists as [50]. The same [2] is listed among thin-flake TaIrTe4 studies on p. 9. The statement holds with the citation corrected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-006; C-008
- **Would settle it:** Cite [50] in place of [2].
- **Summary:** Ref. [2] is a TaAs mid-infrared CPGE study; the third-order attribution for TaIrTe4 is in Ref. [50].

### B-02: Second-order tensor elements

**Check.** These are the standard non-zero elements for point group mm2 with c as the two-fold axis (xxz, yyz, zxx, zyy, zzz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Summary:** These are the C2v (mm2) polar third-rank elements with c as the two-fold axis.

### B-03: Normal incidence gives no BPVE

**Check.** Methods C states a 40x 0.4 NA reflective objective, whose rays are all inclined to the normal, and the signal of interest is at edges, where near fields have an E_c component and, per Shao et al.'s abstract, extra tensor elements are allowed [C-009]. A net linear shift current from E_c may still cancel; this was not analysed. The statement holds for a normally incident plane wave on the bulk crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods C, p. 12; C-009
- **Would settle it:** Circular and linear polarization dependence measured at the edge.
- **Summary:** True for a plane wave on a uniform sample; a 0.4 NA focus and crystal edges produce out-of-plane fields and may lift the selection rule.

### B-04: XRD confirms space group

**Check.** Fig. 1C labels (002), (004), (006), (008); the text says (ℓ00). One family of basal reflections gives the interlayer spacing only. It is consistent with, but does not confirm, Pmn21.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1C
- **Would settle it:** Single-crystal diffraction refinement, or wording 'consistent with'.
- **Summary:** A (00l) series fixes the c spacing and is consistent with Pmn21 but cannot determine the space group; the text index is also transposed.

### B-05: Seebeck and conductivity inputs

**Check.** Fig. 1b of Mutch et al. read at 300 K gives about -6 (a) and +27 (b) µV/K, ±1 [C-001]. The values are from bulk crystals in a preprint; the flakes here were not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The preprint's 300 K thermopower curves give about -6 and +27 µV/K.

### B-06: Eq. (4) ratio to maximize

**Check.** The printed denominator Sa sin²α + Sb cos²α vanishes at tan²α = 27/6, α = 64.8°. The current uses the rotated product: (σS)yy = σaSa sin²α + σbSb cos²α and (σS)yx = (σaSa − σbSb) sin α cos α, not σ'yx times S'yx over σ'yy times S'yy. The paper's simulations use the tensor equations (S5), so they are not affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (4), Table S2
- **Would settle it:** Replace Eq. (4) with the ratio of rotated (σS) elements.
- **Summary:** With the paper's Sa and Sb the printed expression diverges near 65 degrees, not 45; the rotated product of the two tensors was not taken.

### B-07: Electrode current minimized at 45 degrees

**Check.** σaSa = −2.946 and σbSb = +2.970 A/(m K), so (σS)yy = 0.012 against (σS)yx = −2.96 at 45°. This rests on the two products nearly cancelling for these inputs, not on Eq. (4) (B-06). With the resistivities of [8] the null moves to about 48° [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2, Fig. 1I
- **Summary:** Using the rotated product with the paper's inputs, (σS)yy is about zero at 45 degrees while the off-diagonal element is large.

### B-08: Transverse figure of merit

**Claim (verbatim).** "Based on the parameters of Ref. [8], TaIrTe4 has a zxy T ≈ 1.5 × 10−3 at room temperature" (Sec. B, pp. 4-5)

**Internal evidence.** No working is shown and no uncertainty given. Recomputed at α = 45°, T = 300 K: S_xy = (27 − (−6))/2 = 16.5 µV/K; ρxx = (1/4.91e5 + 1/1.1e5)/2 = 5.56e-6 Ω m; κyy = (14.4 + 3.8)/2 = 9.1 W/(m K); zT = (16.5e-6)² × 300 / (5.56e-6 × 9.1) = 1.6e-3. So the number follows from the mixed set of Table S2.

**Literature.** Mutch et al. report no thermal conductivity, and their 300 K resistivities are about 0.75 and 2.75 mΩ cm [C-001], about 3.7 and 3.0 times those implied by σa and σb from [27] [C-003]. With them and κ from [33] [C-004], zT ≈ 5e-4.

**Alternatives.** Sample-to-sample differences between the three works explain the spread; none of the inputs was measured on these flakes.

**Standard practice.** P-3, P-10: a derived figure of merit needs its inputs named and an uncertainty; here the spread is a factor of about 3.

**Strongest reading.** Combining literature values from three different samples gives zT of order 10^-3; the range across the cited inputs is about 0.5-1.6e-3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-003; C-004; paper: Table S2
- **Would settle it:** S, ρ and κ measured on the same crystal batch.
- **Summary:** The value needs conductivities and thermal conductivities from two other works; with Ref. [8]'s own resistivities it is about 5e-4.

### B-09: Comparable to LaPt2B

**Check.** Manako et al. report zyxT up to 1.5e-3 at room temperature [C-002]. Their formula is the optimum-angle one; applied to Table S2 inputs it gives 2.6e-3 for TaIrTe4, and with the resistivities of [8] about 8e-4, so 'comparable' survives the choice of formula within a factor of two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Ref. [26] reports 1.5e-3 at room temperature and calls it large among zero-field transverse conductors.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-08
- Registry changes made in this phase: none
