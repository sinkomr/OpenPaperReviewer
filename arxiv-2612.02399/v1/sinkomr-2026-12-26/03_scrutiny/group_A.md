# Phase 3: Group A, Samples and measurement method

### A-01: Graphene transfer quality

**Claim (verbatim).** "The recorded Raman spectra confirm the high-quality graphene layer after transfer across the entire Si ring substrate." (SM, Raman Characterization, p. 1–2; Fig. S1)

**Internal evidence.** Fig. S1 shows sharp G and 2D peaks, I(2D)/I(G) about 2.1 and no visible D peak; the spectra are averaged over several positions. The spectra are taken before the aInO is evaporated, so they do not show the state of the graphene under the finished film.

**Literature.** No outside source needed.

**Alternatives.** Damage during e-gun evaporation would not show in these spectra.

**Standard practice.** A post-deposition spectrum or sheet-resistance check is optional for the claim as written, which is about the transfer.

**Strongest reading.** Monolayer graphene of low defect density was present after transfer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Raman data show good monolayer graphene after transfer, before aInO deposition.

### A-02: Stiffnessometer as thermodynamic probe

**Claim (verbatim).** "The Stiffnessometer is a thermodynamic probe decoupling the stiffness measurements from vortex physics [22] and geometrical magnetization factors [18]." (p. 1–2, Experimental Details)

**Internal evidence.** The paper does not re-demonstrate this; it relies on the cited method papers.

**Literature.** Mangel et al. state that the measurement is made in zero field, avoiding demagnetization factors and vortices [C-007]. Khanukov et al. find trapped vortices attributable to stray fields not from the coil, unchanged with coil current [C-008].

**Alternatives.** Stray field from a finite coil could enter; the cited work addresses this with shim fields and imaging.

**Standard practice.** Matches the cited method (P-9).

**Strongest reading.** The geometry avoids an applied field on the film and so the usual demagnetization and field-induced-vortex complications.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-007; C-008
- **Summary:** Cited method papers support the zero-field, demagnetization-free geometry.

### A-03: Vector potential and flux at the ring

**Claim (verbatim).** "During Stiffnessometer measurements of the superconducting rings, the applied magnetic flux Φec threading the ring is calculated directly via: Φec = 2πRpl aec Iec ." (SM p. 3, Eq. S10)

**Internal evidence.** The calibration gives Aec at the pickup radius Rpl = 8.5 mm. The ring has radii 0.5–2.5 mm. For a finite coil of length L, the same line-of-dipoles construction used for Eq. S8 gives at radius ρ (calculation by this review): 2πρ·A(ρ) = μ0 m_eff / [2·sqrt(ρ² + (L/2)²)]. Flux at ρ = 1.5 mm over flux at 8.5 mm: sqrt(8.5² + 15²)/sqrt(1.5² + 15²) = 17.24/15.07 = 1.14 for the 30 mm coil (³He), and 31.18/30.04 = 1.04 for the 60 mm coil (⁴He). Over ρ = 0.5–2.5 mm the factors are 1.13–1.15 and 1.035–1.038. Eq. A1 is normalized to Aec at Rpl with an ideal 1/r form.

**Literature.** The method paper treats the coil as effectively infinite over the ring [C-007], for its own coils.

**Alternatives.** The inversion does not include the finite coil: the source term of Eq. A1 is (A + Rpl/r) with A normalized to Aec(Rpl), which is the ideal 1/r form. The coil diameter is not stated; the estimate assumes it is small compared with the ring.

**Standard practice.** P-2: no geometry uncertainty is given.

**Strongest reading.** Aec at Rpl is calibrated; the flux at the ring is larger than 2πRpl·Aec(Rpl) by about 4% (⁴He) and 14% (³He). The effect is common to pristine and hybrid rings in the same setup, so comparisons within a pair are unaffected; absolute stiffness is biased high. The predicted ³He/⁴He moment ratio, about 1.10 at equal nominal flux, matches what the 80 nm hybrid shows at 1.8 K (A-04).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Eqs. S6–S10, Eq. A1
- **Would settle it:** Recompute Λ with the finite-coil vector potential at the ring radii in both setups.
- **Summary:** By the paper's own coil model the flux at the ring differs from the quoted value by 4–14%.

### A-04: GFC and ZGFC give similar stiffness

**Claim (verbatim).** "The GFC and ZGFC protocols yield similar results as demonstrated in the SM." (p. 2; SM p. 5–6, Figs. S8, S9)

**Internal evidence.** Fig. S9 shows agreement within about 0.3 nH⁻¹ for the 150 nm pair between 1.8 K and Tc, both protocols in the ⁴He setup with Φec ≤ 2 pWb. The SM says the comparison was done only on this pair. In the combined data every ³He point is ZGFC and every ⁴He curve GFC. For the 80 nm pair, moments read from the vector graphics of Fig. 1 at 1.8 K and 1.2–4.8 pWb give a ³He/⁴He ratio of about 1.16 (pristine) and 1.11 (hybrid), of which about 1.10 is expected from the two coils (A-03). The pristine ratio grows to about 1.3–1.4 at 1.9 K and more at 2.0 K, while the hybrid's stays near 1.1. In Fig. 2b the pristine stiffness steps from 1.41 at 1.7 K (³He) to 1.13 nH⁻¹ at 1.8 K (⁴He).

**Literature.** None.

**Alternatives.** The growth of the pristine mismatch with temperature, where its curve is steep, is what a small temperature error in the ³He insert would give; the SM reports weak thermal coupling there and unstable control near 2.0 K (p. 6). Such an error would not move the stiffness below 1 K, where the curve is flat. A protocol difference is not excluded.

**Standard practice.** Comparison on each ring at overlapping temperatures (P-7). The step at the join of the 80 nm pristine data is not mentioned in the paper.

**Strongest reading.** GFC and ZGFC agree for the 150 nm pair in ⁴He.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9; SM p. 5–6; Fig. 1b, 1d; Fig. 2b
- **Would settle it:** Run both protocols on the 80 nm pair, and overlap ³He and ⁴He temperatures on all six rings.
- **Summary:** Shown for one pair in one cryostat only; the two cryostat datasets for the 80 nm pristine ring do not join smoothly near 1.8 K.

### A-05: Residual coil signal isolated at high flux

**Claim (verbatim).** "Because this residual signal saturates rapidly with increasing flux, we isolate the genuine sample response by performing the ρ2Ds extraction at high applied fluxes but smaller than Φc ." (p. 2; SM p. 4–5, Figs. S5–S7)

**Internal evidence.** Figs. S5 and S6 show a bare-substrate residual that saturates with flux and fades above about 1.5 K, and S7 shows fit windows on one ring. The slope algorithm is said to find the 'maximal and optimal slope' but its criteria and tolerances are not given.

**Literature.** None.

**Alternatives.** A window chosen to maximize slope can bias ρ upward; a saturated background contributes no slope, which the data support at high flux. The origin of a superconducting signal on a NbTi coil that vanishes above 1.5 K is not identified.

**Standard practice.** P-5: criteria and a window-variation test are missing.

**Strongest reading.** Fitting above the coil's saturation flux removes a constant background.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 4–5
- **Would settle it:** State the window rule and show ρ against the window for each ring.
- **Summary:** Approach is sound in principle; the window-selection rule is not specified.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
