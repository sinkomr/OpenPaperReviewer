# Group A: Device, thermometry and structure

### A-01: Heating profile and sign of the gradient

**Check.** Fig. 2c–e show a heated central Ti line with dT/dx of opposite sign on its two sides; the peak rise is about 30 K at 13 mA (Fig. 2d, ± 2 K). This is the expected Joule-heating pattern and the figure shows what the text says. The uncertainty of the thermography is not stated (P-3, P-5), which does not change what the profile shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c–e show a heated Ti line with opposite-sign gradients on its two sides.

### A-02: Gradient linear in I_DC²

**Check.** Fig. 2f shows ⟨dT/dx⟩ linear in I_DC² for both junctions, with opposite signs: 0.19 K/µm at 10 mA (text, p. 7) and 0.33 ± 0.02 K/µm at 13 mA (read), a ratio of 1.7 against (13/10)² = 1.69. Fig. 4b inset gives the same behaviour for Cr/Ni.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2f is linear in I_DC², and the ratio of 13 mA to 10 mA values matches (13/10)².

### A-03: Surface thermography as the layer gradient

**Claim (verbatim).** "Because the metallic layers are thin and thermally coupled to the substrate, the measured surface profile reflects the in-plane temperature distribution in the device." (p. 3)

**Internal evidence.** Asserted; Methods (p. 8) give an ink-coated surface, 1.5 µm pixels, a 1D diffusion fit (Eq. 3) and a measured Si conductivity (138 ± 11 W/mK). The ink thickness, its calibration uncertainty and the uncertainty of ⟨dT/dx⟩ are not given. Fig. 4b shows visible misfit of the fit in the wings at 20 mA. Every later quantity (Fig. 4c abscissa, the 0.19 K/µm in the −0.4 nV estimate) uses this gradient.

**Literature.** None cited; the thermography and TDTR references (63, 64) concern other things.

**Alternatives.** The ink layer may blur the lateral profile (lowering the gradient), and the gradient in the Ni (on top of the Ti) may differ from that of the Ti. The paper gives nothing that excludes this.

**Standard practice.** A stated calibration and uncertainty of the temperature scale and the gradient (P-3, P-5). Not given, but the gradient enters the conclusions only through ratios and an order-of-magnitude estimate, so a 20 to 30% error does not change them.

**Strongest reading.** The IR image gives the in-plane profile of the coated surface to a resolution of a few µm; the junction-averaged gradient it gives is probably within a few tens of percent of the layer value, with no uncertainty stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 8, Fig. 4b
- **Would settle it:** a stated calibration and an uncertainty on ⟨dT/dx⟩, for example a comparison with a finite-element model of the device.
- **Summary:** plausible mapping from the coated surface to the layer gradient, but no uncertainty given.

### A-04: Ti is fcc (111)

**Check.** The evidence is in Supplementary Note 4, which was not supplied (arXiv has no ancillary files). Choi et al. [C-004] report fcc Ti by XRD in sputtered Ti films, so the structure is not implausible, but this device's structure was not seen. The structure matters because the calculations cited (ref. 30, hcp Ti) were done for hcp (Table I of ref. 30 [C-001]); which structure the paper's own Supplementary Note 1 uses is not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9, Supplementary Note 4 not supplied; C-004
- **Would settle it:** Supplementary Note 4 (the XRD and TEM data) and a statement of the structure used in the calculations.
- **Summary:** the structural evidence is in the supplement that was not supplied.

### A-05: Intrinsic spin Nernst effect of Ti is negligible

**Claim (verbatim).** "its intrinsic spin Nernst effect is predicted to be negligible" (p. 3)

**Internal evidence.** Text p. 6 gives α_SNE^T(Ti) = 0.0165 (ħ/e) A K⁻¹ m⁻¹, against α_ONE^T(Ti) = −0.730 (p. 7): a ratio of 0.023. The calculation is in Supplementary Note 1, not supplied.

**Literature.** Ref. 30 [C-001] gives a spin Hall conductivity of Ti within ±0.1 × 10³ (ħ/e)(Ω cm)⁻¹ over the whole plotted range, against an orbital Hall conductivity of about 4.5 × 10³ at the Fermi level (Fig. 2a,b of ref. 30, read ± 0.5 × 10³), and states that the ONE is about ten times the SNE for the metals it considers. Choi et al. [C-004] give 3800 and −40 (ħ/e)(Ω cm)⁻¹ for the orbital and spin Hall conductivities of fcc Ti. Both agree with the paper's statement.

**Alternatives.** Extrinsic spin Nernst contributions are not covered by an intrinsic calculation; the paper says so (p. 7).

**Standard practice.** An independent calculation is normal; it is in the missing supplement. The two outside sources agree with it.

**Strongest reading.** Intrinsic spin Nernst conductivity of Ti is predicted small compared with the orbital one, by about a factor of 40 in the paper's numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 7; C-001; C-004
- **Summary:** consistent with refs. 30 and 35; the paper's own calculation is in the missing supplement.

### A-06: ONE predicted significant in Ti

**Claim (verbatim).** "the orbital Nernst effect arising from the energy derivative of the orbital Hall conductivity is predicted to be significant in Ti despite its weak spin-orbit coupling" (p. 2)

**Internal evidence.** Cited to ref. 30; the number α_ONE^T(Ti) = −0.730 (ħ/e) A K⁻¹ m⁻¹ appears on p. 7.

**Literature.** Ref. 30 [C-001] reports a large orbital Hall conductivity for d metals and obtains the ONE from the Mott formula; its text states that early d elements have negative ONE. The Ti curve of σ_OH(E) rises from about 4.5 × 10³ at E_F to about 6.5 × 10³ (ħ/e)(Ω cm)⁻¹ about 1 eV above it (Fig. 2b, ± 0.5 × 10³), so a Mott-derived ONE of the stated sign and order exists. Ref. 30 does not discuss Ti in text.

**Alternatives.** None applies to a prediction.

**Standard practice.** A cited calculation applied for the same material and quantity.

**Strongest reading.** Ref. 30 supports that the orbital Hall conductivity of Ti is large and varies with energy near E_F, which gives a non-zero ONE of negative sign through the Mott formula.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 7; C-001
- **Summary:** ref. 30 supports it; the structure (hcp there, fcc here) differs.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-05
- Registry changes made in this phase: none
