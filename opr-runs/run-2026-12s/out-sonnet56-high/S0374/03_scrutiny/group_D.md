# Phase 3: Group D: Room-temperature polarized Raman

### D-01: Cell size and mode count

**Claim (verbatim).** "The primitive unit cell of Ta2NiSe7 consists of thirty atoms occupying the 4i Wyckoff positions. ... is represented as Г𝑜𝑝𝑡𝑖𝑐𝑎𝑙 = 20𝐴𝑔 + 9𝐴𝑢 + 10𝐵𝑔 + 20𝐵𝑢" (Sec. 2.4, p. 6)

**Internal evidence.** The C2/m cell of 852 Å³ holds 4 formula units (40 atoms), so the primitive cell holds 20. Ten 4i sites each give 2Ag + Au + Bg + 2Bu, a total of 20Ag + 10Au + 10Bg + 20Bu = 60; removing the acoustic Au + 2Bu gives 20Ag + 9Au + 10Bg + 18Bu = 57 = 3×20 − 3. The printed sum is 59, and 30 atoms would give 87. Table S1's 20 Ag and 10 Bg match the 20-atom cell.

**Literature.** Not needed: follows from the space group.

**Alternatives.** None.

**Standard practice.** Internal consistency (P-17).

**Strongest reading.** Raman-active content 20Ag + 10Bg is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Table S1
- **Would settle it:** Correct to 20 atoms and 20Ag + 9Au + 10Bg + 18Bu.
- **Summary:** The primitive cell has 20 atoms and the optical Bu count is 18; the printed numbers do not add up.

### D-02: Number of modes seen in each geometry

**Claim (verbatim).** "The room temperature Raman spectra (Figure 4b) show a total of nineteen Raman modes when the polarised optical vector (𝐸⃗𝑖) of the incident laser coincides with the b-axis (HO configuration, along intrachain direction), whereas fifteen Raman modes are detected" (Sec. 2.4, p. 7)

**Internal evidence.** Fig. 4a labels N1–N19 and Fig. 4b has 15 fitted peaks. But p. 7 says N13 is undetectable in HO while Fig. 4a labels it, and Table S1 marks only N8, N10, N15 and N18 as HO-only and adds M1 and M2 for VO, which implies 17 in VO.

**Literature.** Not needed.

**Alternatives.** Weak peaks fitted in one place and not another.

**Standard practice.** Consistent listing (P-16).

**Strongest reading.** More peaks are fitted for E ∥ b than for E ∥ c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Table S1
- **Would settle it:** One table with a presence flag per mode and geometry.
- **Summary:** The figure shows the stated numbers of fitted peaks, but the text and Table S1 disagree about which modes appear in which geometry.

### D-03: Agreement of modes and symmetries with calculation

**Claim (verbatim).** "All the experimentally observed characteristic Raman modes and their symmetry analysis show good agreement with the phonon calculation" (Sec. 2.4, p. 7)

**Internal evidence.** Mismatches in Table S1: N7 (Ag observed, Bg at 86.32), N9 (Ag, Bg at 119.18), N17 (Bg, Ag at 224.71). The note under the table admits two. Frequencies differ by up to 7 and 12 cm⁻¹ (N1: 23.2 vs 30; N2: 48.1 vs 36). Fig. 4 shows the Bg modes N2 and N11 at θ = 0° and 90°, where the paper's own equation (2) gives zero intensity.

**Literature.** Selection rules follow from the Raman tensors [C-019].

**Alternatives.** Polarization leakage or crystal tilt; accidental overlap with Ag modes.

**Standard practice.** P-25.

**Strongest reading.** The nine modes in Fig. S2 follow the Ag or Bg angular forms and most frequencies lie near calculated ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. S2
- **Would settle it:** State the assignment criterion and the leakage level in the parallel geometry.
- **Summary:** Most frequencies and symmetries match, with three symmetry mismatches and unexplained forbidden Bg intensity.

### D-04: In-plane Raman anisotropy

**Claim (verbatim).** "Raman spectroscopy reveals pronounced in-plane anisotropy" (Abstract; Sec. 2.4, Figs 4, S2)

**Internal evidence.** Fig. 4 shows large intensity differences between E ∥ b and E ∥ c, and Fig. S2 shows angle-dependent intensities with two- and four-fold patterns.

**Literature.** Zhao et al. report strong in-plane anisotropy of the Raman intensity and its dependence on wavelength [C-009].

**Alternatives.** None: the intensity anisotropy is what Raman tensors of a low-symmetry crystal give.

**Standard practice.** Angle series on the same crystal is shown.

**Strongest reading.** Raman intensities are strongly anisotropic in the bc plane. This is anisotropy of intensities, not of phonon frequencies or coupling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. S2; C-009
- **Summary:** The polarized spectra and angle dependences clearly differ between the two in-plane directions.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
