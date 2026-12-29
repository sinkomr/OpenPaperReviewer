# Group A: samples, cavities, coupling

### A-01: film relaxation and strain

**Claim (verbatim).** "X-ray diffraction indicates a nearly relaxed film with a residual strain of ∼ 0.9%, consistent with strain relaxation through the surface cracks observed by atomic force microscopy (AFM)." (Results, p. 3)

**Internal evidence.** XRD and AFM are cited to supplementary figures that are not supplied. The sign of the 0.9 % strain and how it was obtained are not stated (P-2).

**Literature.** None cited or needed.

**Alternatives.** Not applicable.

**Standard practice.** A reciprocal-space map or in-plane lattice parameter with sign and uncertainty (P-2, P-8).

**Strongest reading.** Only the statement itself.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; paper: p. 30
- **Would settle it:** The XRD data with in-plane and out-of-plane lattice parameters.
- **Summary:** XRD and AFM evidence is in unsupplied supplementary figures.

### A-02: strain excluded as the origin

**Claim (verbatim).** "This residual strain alone is unlikely to account for room-temperature ferroelectricity [30, 31, 42]." (p. 3)

**Internal evidence.** No strain value with sign and no strain map near the metal or cracks is shown. The paper does, however, have a matched control for film-wide strain: bare regions of the same strained film show no butterfly loop (p. 5; Fig. 1C) and no written contrast at ±80 V (Fig. 2A(i)). Strain shared by the whole film is therefore not sufficient by itself to give the response seen in the gaps. Local strain from the cracks or the 150 nm Al structures is not covered by that control.

**Literature.** The cited work [31] is titled for room-temperature ferroelectricity in strained SrTiO3; its text and abstract could not be opened in this run [C-004, unverified], so its strain value is not used here. The abstract of [32] states that biaxial strain stabilizes longer-range polar correlation in SrTiO3 films that already contain nanopolar regions [C-003].

**Alternatives.** Residual or locally modified strain (from cracks or from the 150 nm Al structures) acting on pre-existing nanopolar regions. Bare-film controls share the film-wide strain but not the local strain near metal.

**Standard practice.** Strain sign, magnitude and lateral variation inside and outside the gaps (P-4).

**Strongest reading.** Film-wide strain alone does not explain why gaps differ from bare film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; paper: Fig. 1C; paper: Fig. 2A(i); C-003
- **Would settle it:** In-plane lattice parameter with sign, and nano-beam strain mapping inside and outside the gaps.
- **Summary:** The bare-film control shows film-wide strain is not sufficient; local strain near metal is untested.

### A-03: coupling strength

**Claim (verbatim).** "Fits to a microscopic model [ [41]] reveal ultrastrong coupling at room temperature, with a normalized coupling strength 𝜂 = ΩR / 𝑓LC ≃ 0.6" (p. 5; Fig. 1B; Methods p. 24)

**Internal evidence.** Methods (p. 24) give f = 0.024, ε_static = 300, ε∞ = 5.2, ν_TO = 2.5 THz, γ = 2 THz. With ν_p² = f·ν_TO²·(ε_s−ε∞)/ε∞ the two-oscillator model gives ν_LP = 0.88, 1.35, 1.44 THz at f_LC = 1.4, 2.3, 2.5 THz and η = 0.58 at resonance, consistent with the quoted 0.6. The measured point at 2.3 THz (≈1.2 THz) lies about 0.1 THz below this. Only one dip is clearly resolved (A-04), the upper polariton is outside the band, and no uncertainty on η is given.

**Literature.** None cited or needed.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty on η and more than one resolved branch or detuning (P-2).

**Strongest reading.** η of about 0.6 is consistent with the model and the one clear resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1B; paper: p. 24
- **Would settle it:** Broadband spectra resolving both branches for several f_LC.
- **Summary:** The fit reproduces one clear lower-polariton point; no uncertainty, no upper polariton.

### A-04: lower polariton resolved at both frequencies

**Claim (verbatim).** "transmission measurements on cavities with 𝑓LC = 1.4 and 2.3 THz resolve the lower-polariton (LP) branch, in good agreement with both numerical simulations and the microscopic model" (p. 5; Fig. 1B)

**Internal evidence.** Fig. 1B: the 2.3 THz spectrum has a deep dip near 1.2 THz. The 1.4 THz trace near 0.9 THz differs from the bare-film trace by no more than about 0.03 and has no distinct dip. The methods call the 1.4 THz signal weaker (p. 25) and attribute it to fewer resonators.

**Literature.** None cited or needed.

**Alternatives.** Not applicable.

**Standard practice.** Nothing further needed.

**Strongest reading.** The LP branch is resolved for f_LC = 2.3 THz only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1B
- **Would settle it:** The 1.4 THz spectrum ratioed to the bare film, or a larger array.
- **Summary:** The 2.3 THz dip is clear; the 1.4 THz trace shows no separate dip.

### A-05: mode volumes

**Claim (verbatim).** "vacuum electric-field fluctuations confined to subwavelength volumes of approximately 2–150 μm3" (p. 3; Table 1 (p. 24), with E_vac values)

**Internal evidence.** Table 1 gives 2×10⁻¹⁸ to 1.5×10⁻¹⁶ m³, that is 2 to 150 µm³, as stated. The simulation is not otherwise checkable.

**Literature.** None cited or needed.

**Alternatives.** Not applicable.

**Standard practice.** Nothing further needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; Table 1 (p. 24), with E_vac values
- **Summary:** The quoted range matches Table 1.

### A-06: vacuum fields in Table 1

**Claim (verbatim).** "Summary of simulated cavity parameters and resonant properties." (Table 1, p. 24)

**Internal evidence.** For a vacuum field E = sqrt(h f/(2 ε0 V)) the ratio of this estimate to the tabulated E_vac varies from 2.7 to 14 between rows. Two rows share V = 5.8×10⁻¹⁷ m³ and give 358 V/m at 1.4 THz but 94 V/m at 2.8 THz, although the estimate rises as sqrt(f) (factor 1.4 up, not 3.8 down). The row definition of V or E may differ, but none is stated. Table 1 also gives 2.8 THz for the 6 µm resonant cavity, which p. 7 and the Fig. 3 caption call 2.5 THz.

**Literature.** None cited or needed.

**Alternatives.** Not applicable.

**Standard practice.** A stated definition of mode volume and of E_vac (P-8).

**Strongest reading.** The frequencies, volumes and Q values may stand; the field column is not reproducible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, p. 24; paper: p. 7; paper: Fig. 3 caption
- **Would settle it:** Definitions of V and E_vac and the corrected table.
- **Summary:** Tabulated E_vac values are not consistent with the tabulated frequencies and volumes.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: A-06 added (Table 1 field values)
