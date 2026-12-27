# Group E: Experimental Berry curvature dipole

### E-01: Relation between field and dipole

**Claim (verbatim).** "which yields equation (4)" (Results pp. 9-10; Suppl. Note 3)

**Internal evidence.** From Eq. (1) with C = e³τ/(2ħ²) (ωτ ≪ 1): chi_yxz = -C ε_yxz Dxx = +C Dxx; chi_yzx = -C ε_yzx Dzz = -C Dzz = +2C Dxx. So j_y = (chi_yxz + chi_yzx) E_x E_z = 3C Dxx E_x E_z, and E_y/(E_x E_z) = 3e³τDxx/(2ħ²σ_yy). The paper has j_y = 2C Dxx E_x E_z.

**Literature.** Sodemann and Fu give chi_abc = -ε_adc e³τ/(2(1+iωτ)) D_bd (ħ = 1), which is not symmetric in b and c by itself [C-001].

**Alternatives.** If chi_yxz is meant as the symmetrised coefficient, it equals 3CDxx/2 and not CDxx as Suppl. Note 3 writes.

**Standard practice.** Symmetrise the tensor before identifying components.

**Strongest reading.** The cross-axial voltage is proportional to Dxx, with prefactor 3/2 times that printed. The left-handed entry of Table 1 (p. 19) equals the value the corrected prefactor gives with the p. 10 inputs, so the error in the printed equation does not carry into that number, and the order of magnitude of Dxx stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Suppl. Note 1, Suppl. Note 3; C-001
- **Would settle it:** Corrected Eq. (4) and Note 3.
- **Summary:** Eq. (4) keeps only the E_x E_z ordering of chi_yxz; the yzx term carries Dzz = -2 Dxx and raises the prefactor by 3/2.

### E-02: Scattering times

**Claim (verbatim).** "Standard one-band model was used to fit the linear Hall to extract the mobility of the devices, which further provided the scattering time" (Results p. 10; Suppl. Fig. 2)

**Internal evidence.** τ = μm*/e with μ = 3444.73 cm²/Vs and m* = 0.15 m0 gives 294 fs (RH). 308 fs needs a second mobility near 3610 that is not shown. Slope of Suppl. Fig. 2: 135 Ω/5 T ≈ 27 Ω/T, a sheet density n_s = 1/(e × slope) = 2.3×10¹⁷ m⁻², so R_sheet = 1/(n_s e μ) ≈ 79 Ω. For t = 50 nm this is ρ = 4×10⁻⁶ Ω·m, about 60 to 140 times below the 2.5 to 5.5×10⁻⁴ Ω·m plotted at 10 K; matching them needs t of 3 to 7 µm against 'several tens of nanometers'.

**Literature.** Not applicable.

**Alternatives.** The Hall trace may come from another, very different flake, or from a geometry where the plotted resistance is not R_xy; the paper does not say.

**Standard practice.** Hall data, density and thickness for each measured device.

**Strongest reading.** A Hall mobility of about 3400 cm²/Vs was measured on one p-type Te sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. 2, Suppl. Fig. 3, p. 5
- **Would settle it:** Hall trace, density, thickness and resistivity for Device 1 and Device 2.
- **Summary:** One Hall trace supports 294 fs; nothing shown gives 308 fs, and its slope is hard to reconcile with the quoted resistivity and thickness.

### E-03: Extracted dipole values

**Claim (verbatim).** "we obtained Dxx = -0.0676 and Dxx = 0.0616 from the RH- and LH-Te, respectively" (Results p. 10; Table 1)

**Internal evidence.** Eq. (4)/Note 3 give Dxx = 2ħ²χ/(e³τ): LH (5.27×10⁻³, 308 fs) 0.093; RH (6.26×10⁻³, 294 fs) 0.115. The corrected relation 4ħ²χ/(3e³τ) gives 0.0617 (LH, matches) and 0.077 (RH; 0.073 with 308 fs). No uncertainties are given.

**Literature.** Prefactor from [C-001] (E-01).

**Alternatives.** The RH entry may use other inputs than those printed.

**Standard practice.** List inputs and recompute.

**Strongest reading.** If the signal were wholly intrinsic and chi_yxz correct, |Dxx| would be about 0.06 to 0.08. Table 1 (p. 19) with the p. 10 inputs reproduces the left-handed value under the corrected formula and differs by about 12% for the right-handed one; correcting it leaves the sign and order of magnitude, and the comparison with Fig. 3d, unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. (4), p. 10; C-001
- **Would settle it:** Corrected calculation with uncertainties.
- **Summary:** Neither value follows from Eq. (4); the LH value follows from the corrected formula, while the RH inputs give 0.077, not 0.068.

### E-04: Comparison with the calculation

**Claim (verbatim).** "which are within the range expected from the theoretical calculation shown in Figure 3c." (Results p. 10; Conclusion p. 12)

**Internal evidence.** The text cites Fig. 3c; the dipole is in Fig. 3d. Read from 3d: |Dxx| ≲ 0.005 from the edge (-0.17 eV) to -0.33 eV; about 0.03 at -0.37 eV; on the valence side, 0.06 to 0.08 only near -0.68 eV, where LH Dxx is negative while the extracted LH value is positive. For a p-type flake a hole Fermi level 0.5 eV into the band would need a density far above that of the Hall trace: for 50 nm thickness the sheet density gives about 5×10¹⁸ cm⁻³ and E_F roughly 0.05 to 0.07 eV below the edge (parabolic band, m* = 0.15 m0). Taking instead the plotted 10 K resistivity and the Hall mobility gives a much lower density (about 7×10¹⁶ cm⁻³) and a Fermi level still closer to the edge, so the conclusion does not depend on which of the inconsistent transport numbers is right.

**Literature.** Tsirkin et al., Fig. 3a: D∥⁰ stays below about 0.005 within 0.06 eV of the edge; Dxx = -D∥/2 [C-002].

**Alternatives.** A measured value 10 to 30 times the calculated one points to extrinsic contributions or to an error in extraction.

**Standard practice.** Mark the experimental Fermi level on Fig. 3d (P-18).

**Strongest reading.** The extracted values fall within the range the curves span over 2 eV of Fermi level, which is not the range relevant to the devices.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Table 1; C-002
- **Would settle it:** Measured carrier density for each device and the BCD computed there.
- **Summary:** Near the valence-band edge Fig. 3d gives |Dxx| near 0.005 or less; on the valence side 0.06 occurs only some 0.5 eV deeper, where the calculated LH sign is opposite.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
