# Group E: Raman, ARPES and first-principles results

### E-01: No symmetry-changing structural transition near T* (Raman)

**Claim (verbatim).** "Temperature-dependent Raman spectroscopy reveals no symmetry-changing structural transition near T*" (Abstract)

**Internal evidence.** Fig. 5c shows six modes at 300 K and Fig. 5d a contour map from ≈ 125 to 230 K in which all features continue without splitting, new lines or discontinuity at T*; the colour scale (0-1 normalised intensity, a width of several cm^-1 per colour band) would not show shifts of 1-2 cm^-1, and the Lorentzian fits and the anharmonic analysis are in the unsupplied Fig. S3. The paper's own text says the measurement "does not exclude weak or mode-selective spin-phonon interactions below the experimental sensitivity" and that the evidence is "no evidence for" rather than proof of absence. The temperature range is stated as 100-340 K in the text and 120-230 K in the caption (the map spans ≈ 125-230 K); both cover T*. A 633 nm, ~1 µm laser on a dark metallic crystal heats the spot (power not given), and Raman probes the surface layer.

**Alternatives.** A symmetry-preserving structural change; a surface that differs from the bulk. Raman cannot exclude either, and no low-temperature diffraction is reported.

**Strongest reading.** No new or split Raman modes and no discontinuity are seen between 125 and 230 K; a symmetry-lowering transition large enough to change the Raman spectrum is not present.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the contour map shows continuous modes through T*; sensitivity limits are stated by the authors

### E-02: No major reconstruction of the occupied electronic structure (ARPES)

**Claim (verbatim).** "angle resolved photoemission spectroscopy (ARPES) measurements show no major reconstruction of the electronic structure occupied across the crossover." (Abstract)

**Internal evidence.** Fig. 6f, g: the dispersive band at Γ has its top at ≈ −0.2 ± 0.05 eV at both 87 K and 250 K (hν = 445 eV, resolution ≈ 80 meV) and the flat feature at −1.8 to −0.8 eV is present at both; the main difference is thermal broadening. The two temperatures bracket T* (87 K < 150 K < 250 K) but give no mapping through it. The claim is limited to "occupied" states, and the paper states that small pockets, weak bands or conducting states with low spectral weight may be unresolved (p. 7). No band reaches E_F in either spectrum, which does not fit with the Hall density of ≈ 10^22 cm^-3 (C-08) and ρ ≈ 1 µΩ cm (D-03) of the same crystal family; the paper does not resolve this. Soft X-ray ARPES is surface-sensitive to a depth of nanometres (general knowledge, not checked in this run), and the cleaved surface of a non-van der Waals crystal may not represent the bulk. Spectra from other crystals/beamlines are not shown (E-07).

**Alternatives.** A surface reconstruction hides bulk changes; a bulk change confined to states near E_F, below the detection limit.

**Strongest reading.** Between 87 and 250 K the occupied valence-band spectrum along K-Γ-K changes only by thermal broadening, within the ≈ 80 meV resolution.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** spectra at 87 and 250 K differ only by broadening; the claim is limited to occupied states and two temperatures

### E-03: The AFM calculation matches the ARPES dispersion better than FM

**Internal evidence.** In Fig. 6f, g the blue AFM bands of pristine Cr2Se3 are overlaid on the images; the dominant feature at Γ (top near −0.2 eV) is similar in its shape to the overlaid band, while many calculated bands in the −1 to −2 eV range have no counterpart in the image (the paper says "several experimental features are not fully captured"). No FM overlay is shown, no quantitative measure of agreement, and the calculation is for pristine Cr2Se3 with no iodine. The statement is qualitative and tied to one band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6d-g, p. 7
- **Would settle it:** overlay of both calculations on the same spectrum, with an energy-distribution-curve comparison at Γ.
- **Summary:** the AFM overlay resembles the main band; no FM comparison is shown

### E-04: DFT magnetic states match the observed variation of resistivity

**Internal evidence.** The calculation (HSE06, no spin-orbit coupling, pristine Cr2Se3, rigid-band shift for iodine) gives a semiconducting cAFM state, a half-metallic FM state and a metallic "PM" state, the last obtained from the non-spin-polarised calculation, which is not a paramagnet with disordered local moments. The paper's own transport says the resistivity in the ordered state is ≈ 1.7 times its minimum value and flat below ≈ 20 K at ≈ 1 µΩ cm, "excluding a conventional metal-insulator transition or thermally activated insulating regime" (p. 7); a semiconducting ground state is, on the paper's own statement, not what is observed. After the rigid shift (Fermi level in Fig. 6a-c, direction and size not given) the doped system is a different one. ARPES finds E_F ≈ 0.2 eV above the valence-band top, which is neither of these.

**Literature.** For the same compensated ferrimagnetic configuration, [15] finds an intrinsic half-metal, not a semiconductor [C-008], so the calculation depends on the functional and is not a settled fact.

**Strongest reading.** The calculation shows how the band structure of pristine Cr2Se3 depends on the assumed magnetic order; it does not test the resistivity of the iodine crystal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7 (the statement on the absence of an insulating regime), Fig. 6a-c; C-008
- **Would settle it:** calculations on an iodine-substituted supercell with the doping level, and a resistivity estimate.
- **Summary:** non-magnetic ≠ paramagnetic, pristine not doped, and the observed state is not insulating

### E-05: A Dirac nodal line may be the origin of the negative MR

**Internal evidence.** The feature is in the FM band structure of pristine Cr2Se3 (Fig. 6b, e), whereas the measured state is antiferromagnetic, and the paper's own ARPES comparison favours the AFM calculation (E-03). No test relates the MR to topological bands (for instance a longitudinal-MR or planar Hall measurement). The statement is hedged ("may be the possible origin") and the paper itself describes a different origin (spin-dependent scattering) in the Discussion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8, Fig. 6b, e
- **Would settle it:** a calculation for the ordered AFM state and a measurement that distinguishes a topological from a scattering origin.
- **Summary:** the nodal line is calculated for a state the sample does not have

### E-06: Iodine induces lattice expansion and out-of-plane anisotropy

**Internal evidence.** The sentence attributes the c-axis easy axis to iodine. The paper itself describes the c axis as the easy axis of the iodine crystals (B-02) and gives no pristine crystal of its own. Lattice expansion is not shown (A-07: no refined cell; the TEM deviations are uneven). The preceding text takes from [15] a trend from in-plane (Cr2Se3) to out-of-plane (Cr2Te3) anisotropy with lattice constant, but the abstract of [15] reports in-plane anisotropy for Se in the calculation [C-008].

**Literature.** The abstract of [16] describes pristine stoichiometric Cr2Se3 single crystals with "strong c-axis easy uniaxial magnetic anisotropy" (out-of-plane magnetisation about 15 times the in-plane one) [C-003], and [33] repeats it, contrasting it with a Ti-doped crystal in which it is weak and in-plane [C-001]. The out-of-plane easy axis is therefore a property of the pristine host, so the paper's iodine crystals show it unchanged.

**Strongest reading.** The iodine-containing crystals have a c-axis easy axis, like pristine Cr2Se3; no change induced by iodine is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-001; paper: p. 4 (c axis is the easy axis), Fig. 2a, b
- **Would settle it:** the same magnetisation measurements on a pristine crystal grown the same way, and refined lattice parameters of both.
- **Summary:** pristine Cr2Se3 already has a strong c-axis easy axis, so iodine cannot be said to induce it

### E-07: Reproducibility of ARPES on two crystals at DESY and Elettra

**Check.** Only the DESY spectra are shown. The Elettra data and the second crystal's spectra are not in the main text or in the supplementary figures listed, and no supplement was supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7 (no data shown)
- **Would settle it:** the spectra from the second crystal and beamline.
- **Summary:** the reproducibility statement has no data in the paper or supplement supplied

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02 (E-03, E-07, F-01), E-06 (G-01)
- Registry changes made in this phase: none
