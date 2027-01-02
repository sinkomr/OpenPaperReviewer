# Group B: Bulk bands and spin splitting

### B-01: Bulk bands near Γ from soft x-ray

**Check.** Figs. 2a and S4 show closed features near Γ repeating in ky with period about 1.34 Å⁻¹, consistent with the bulk zone; the resemblance to DFT is visual and the data are broad.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Soft x-ray data plausibly identify bulk bands near Γ.

### B-02: 40 eV and soft x-ray reach equivalent kz

**Claim (verbatim).** "the resulting electronic band dispersion closely matches the results from soft-X-ray ARPES as can be seen in Figure 2b, which indicates that these measurements correspond to equivalent final state momenta near Γ" (Results, p. 8)

**Internal evidence.** The VUV and soft x-ray cuts look alike (Fig. 2b), though both are broad and merge the two cones. No inner potential is given. My estimate, free-electron final state kz = 0.5123·√(hν − 4.5 − 0.2 + V0) Å⁻¹ with 2π/a = 1.34 Å⁻¹ read from Fig. S4, gives for V0 = 5–20 eV: kz(20 eV) = 2.31–3.04, kz(40 eV) = 3.25–3.81 Å⁻¹. The two differ by 0.77–0.94 Å⁻¹, or 0.40–0.57 Å⁻¹ after removing a reciprocal vector. They cannot both be at a Γ plane. Fig. S9b shows the KW+W band moving with kz between 2.7 and 3.1 Å⁻¹.

**Literature.** None cited for the assignment.

**Alternatives.** Large kz broadening at VUV energies could make both spectra look alike; non-free-electron final states could alter the estimate.

**Standard practice.** A photon-energy scan with V0 fitted, and the kz of each spin measurement stated (P-16).

**Strongest reading.** The 40 eV bands resemble the bulk bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, S9b, p. 8, p. 10
- **Would settle it:** The kz scan with V0 and the photon energies marked.
- **Summary:** Similar dispersion is shown; equal kz is not, and a free-electron estimate argues against it for 20 versus 40 eV.

### B-03: SOC splittings 81 ± 8 and 20 ± 4 meV

**Claim (verbatim).** "the splitting of KW+W and MB are calculated as 81 ± 8 meV and 20 ± 4 meV, respectively" (Results, p. 10; Fig. 2c)

**Internal evidence.** Fig. 2c peak labels give 357 − 276 = 81 meV and 123 − 103 = 20 meV. The spin-resolved shift of the broad maxima is visible by eye for the lower pair. DFT values 83 and 23 meV are quoted at kx = 0.2 Å⁻¹, the EDC is at 0.23 Å⁻¹. Fig. S6 gives 71 ± 4 and 77 ± 9 meV at |ky| = 0.1 Å⁻¹.

**Literature.** DFT of the paper.

**Alternatives.** Fit-model dependence of overlapping broad peaks; the quoted errors are fit errors only.

**Standard practice.** Resolution (80 meV in the fit) is comparable to the splitting; robustness to line shape and background would help (P-3, P-15).

**Strongest reading.** A spin-dependent splitting of order 80 meV between the two cones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Fitted splitting is visible and agrees with DFT; errors are fit errors only.

### B-04: Up-down-down-up spin sequence

**Check.** Fig. 2c polarization changes sign in the order plus, minus, minus, plus, as the DFT arrows in Fig. 2b indicate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured sign sequence matches DFT.

### B-05: Spin flip at ±k shows SOC origin, not final-state effects

**Claim (verbatim).** "These measurements show a flip in the spin direction for EDCs at opposite k points, consistently showing that the measured spin polarization is due to SOC, rather than final state effects or residual magnetism." (Results, p. 10)

**Internal evidence.** Py reverses between EDC i and ii (Fig. S6), with unequal sizes: about +0.14 against −0.09 for the upper band. Px, which symmetry forbids on the kx = 0 plane at any kz, equals Py in EDC ii near −0.1 eV (both ≈ −0.09, read ±0.015); near −0.35 eV it is ≈ 0 against Py ≈ +0.04. In EDC i it is at most 0.04. Sz is nearly null in both.

**Literature.** Light polarization alone can rotate photoelectron spin in a spin-orbit system [C-005]; ARPES spin studies of PtGa varied polarization for this reason [C-001, C-004].

**Alternatives.** A reversal with k excludes a k-independent instrumental asymmetry and a uniform magnetization. Photoemission matrix-element polarization also changes with k and is not excluded.

**Standard practice.** Vary light polarization, photon energy and geometry (P-7, P-13).

**Strongest reading.** The y polarization is odd in ky, as a spin-orbit texture requires; not a constant offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6; C-005
- **Would settle it:** Repeat with two light polarizations and show the forbidden component vanishing.
- **Summary:** The flip excludes constant offsets but not final-state effects, and a forbidden component is as large as the allowed one.

### B-06: Forbidden Px explained by misalignment

**Claim (verbatim).** "This could be due to a systematic error such that EDC i is not strictly on the Γ-Y line, leading to deviations in the x direction." (SI 6, p. 34)

**Internal evidence.** At |ky| = 0.1 Å⁻¹, Px/Py near 1 (EDC ii, −0.1 eV) means an apparent angle near 45°. A lateral offset of the cut could turn the momentum that far: 1° of emission angle is about 0.05 Å⁻¹ at 40 eV. But an offset gives both EDCs the same kx, so the radial Px would keep its sign, whereas Px reverses between them (Fig. S6; SI 6 says so). An azimuthal rotation of the cut does reverse Px, but gives an angle equal to the rotation, so about 45° would be needed. No offset or alignment accuracy is given.

**Literature.** Point group 23 forces the non-radial terms to vanish on twofold axes [C-002].

**Alternatives.** Matrix-element spin polarization [C-005] and instrumental effects are not excluded. Off-plane kz does not help: Sx vanishes on the whole kx = 0 plane.

**Standard practice.** Quantify the misalignment from the Fermi-surface map (P-6, P-14).

**Strongest reading.** In EDC i, which the sentence names, Px is small (≤0.04) and a small rotation plus noise could account for much of it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6, p. 34; C-002
- **Would settle it:** State the azimuth and tilt offsets; remeasure Px on Γ-Y at 20 and 40 eV.
- **Summary:** Neither a lateral offset nor a small rotation reproduces a Px that reverses with ky and equals Py in one EDC.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
