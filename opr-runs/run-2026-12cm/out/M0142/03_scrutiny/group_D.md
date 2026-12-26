# Phase 3: Group D, Origin of the linear magnetoresistance

### D-01: Inhomogeneity excluded

**Claim (verbatim).** "Therefore, we exclude mesoscopic inhomogeneities of charge carrier density and mobility in a significant amount." (Sec. III, p. 7)

**Internal evidence.** The argument is that an inhomogeneous film would give averages that depend "sensitively on the averaging directions". No calculation or measurement supports that premise, and only averaged data are compared.

**Literature.** Parish and Littlewood [C-006] obtain linear MR in a random network that is statistically isotropic; statistically uniform disorder does not by itself predict a direction dependence.

**Alternatives.** Uniformly distributed mesoscopic disorder (surface steps, domains from the orthorhombic distortion).

**Standard practice.** A measurement whose outcome differs between the two explanations (P-18).

**Strongest reading.** No gross difference between two pieces is seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 4; C-006
- **Would settle it:** Spatial mapping of composition or local resistivity, or MR against a controlled disorder series with a Parish–Littlewood scaling test.
- **Summary:** Similar averaged MR in two contact geometries does not discriminate disorder-driven linear MR from intrinsic.

### D-02: Impeded-orbital-motion field scale

**Claim (verbatim).** "this model leads to linear and unsaturated magnetoresistance for fields higher than B* = W/μ" (Sec. III, p. 8)

**Internal evidence.** 14.2 and 2.75 T follow from W = π/2 and the two mobilities.

**Literature.** Hinlopen et al. [C-003], Eq. (11): B* = W m*/eτ0. The same text says soft boundaries or a second channel give quadratic behaviour at low field, and that a penetrable boundary leads to saturation at a higher field.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** As written, for the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The cited model gives B-linearity established at B* = W m*/eτ.

### D-03: Sharp corners impede orbits

**Claim (verbatim).** "Sharp corners of the Fermi surface in k-space can lead to enhanced scattering, impeding the motion of charge carriers in the crystal." (Sec. III, p. 8)

**Internal evidence.** Asserted. No CaVO3 scattering-rate anisotropy is measured or calculated.

**Literature.** Hinlopen et al. [C-003] treat turning points (unchanged scattering) as a mechanism distinct from impeded orbital motion, but their Appendix C adds that turning points or corners carry a high density of states and "could manifest in locally enhanced scattering rates or masses". The group’s earlier preprint [C-004] says sharp edges appear as increased elastic scattering, that this form saturates above μB ≈ 0.6, and that impeded orbital motion is "a possible picture". Ref. [22] could not be opened. Inoue et al. [C-002] show cube-like closed sheets.

**Alternatives.** Sharp-corner (turning-point) linear MR; open orbits on the jungle-gym sheet.

**Standard practice.** Independent evidence for the hot regions (P-9).

**Strongest reading.** Sharp corners can in principle carry enhanced scattering; whether those of CaVO3 do is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-003; C-004
- **Would settle it:** A momentum-resolved scattering rate (ARPES linewidth or a k-dependent τ fit) showing impedance at the corners.
- **Summary:** Enhanced scattering at sharp corners is a recognised possibility, but nothing shows that CaVO3 has such hot regions, which the paper's mechanism requires.

### D-04: Cyclotron radius exceeds thickness

**Check.** Recomputed with kF = (3π²n)^(1/3): rc(7 T) = 577 and 159 nm, lf = 446 and 636 nm. The spherical-pocket assumption matters for the second carrier: its kF = 1.7 nm⁻¹ would give a dHvA frequency near 0.9 kT, while the frequencies reported for CaVO3 crystals are about 5–10 kT [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** rc at 7 T is 577 and 159 nm, above 38 nm.

### D-05: Second carrier high-field crossover

**Check.** 1/μ2 = 1.75 T, which rounds to the stated value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 1/0.571 = 1.75 T.

### D-06: Second carrier dominates the linear MR

**Claim (verbatim).** "Therefore, we consider the second charge carrier as dominant for the linear MR at 5 K." (Sec. III, p. 9; restated p. 11 (conclusion))

**Internal evidence.** σi = ni e μi. σ1 ∝ 7.8×10^21 × 1104 = 8.61×10^24; σ2 ∝ 1.64×10^20 × 5710 = 9.36×10^23; σ2/σ = 0.098. The paper says carrier 1 is in the low-field limit where impeded motion is masked, so keep channel 1 as ordinary Drude. Switching channel 2 off raises R/R0 to 1/(1 − 0.098) = 1.11. A relaxation-time Boltzmann channel on a four-fold sheet, with any k-dependent τ and either Hall sign, has σxx and σxy within the circle (σxx − σ20/2)² + σxy² ≤ (σ20/2)², σ20 its zero-field value; the largest R/R0 at 7 T under that limit is 1.17. The plain two-band formula with the printed values gives 6 %. Measured: 65 % (Fig. 2c). Reaching 65 % would need a channel-2 share of about 30 %, three times the fitted one. The data are also linear from about 0.5 T, far below B* = 2.75 T.

**Literature.** Hinlopen et al. [C-003] find B-linearity that survives shorting by a conventional channel only when that channel is itself in the high-field limit (σxx ∝ B^-2); channel 1 here has μB ≤ 0.77. The earlier preprint [C-004] gives an even smaller share for channel 2 (about 5 %); its support for channel 2 is a similar temperature dependence of the linear coefficient and n2, which is a correlation.

**Alternatives.** The MR arises mainly in the majority channel (anisotropic k-dependent scattering, open orbits, inhomogeneity); or the two-band parameters are not physical channels.

**Standard practice.** The model should be evaluated against the data it explains (P-14).

**Strongest reading.** Channel 2 can account for at most about 17 points of the 65 % if channel 1 is ordinary; most of the MR must involve the carriers the fit calls channel 1.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4 values, p. 9, p. 11, Figs. 1c, 2c; C-003; C-004
- **Would settle it:** A Boltzmann calculation of ρxx(B) and ρxy(B) with both channels that reproduces the measured MR size and onset.
- **Summary:** The second channel carries 9.8 % of the zero-field conductance, so with an ordinary first channel it can raise R by 17 % at most (11 % if switched off); measured is 65 %.

### D-07: Temperature trend supports the model

**Claim (verbatim).** "A decrease of the high-field MR at 55 K is in accordance with this model, as the mobility decreases with increasing temperature." (Sec. III, p. 8)

**Internal evidence.** MR at 7 T falls from 65 % to 15 %.

**Literature.** [C-003] states that the model’s high-field slope does not depend on τ; a fall with temperature then comes from the onset field, which the paper does not compute.

**Alternatives.** Kohler-type scaling of any orbital MR.

**Standard practice.** Quantitative comparison.

**Strongest reading.** Compatible with, not diagnostic of, the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 2
- **Would settle it:** A predicted MR(B, T) compared with the data.
- **Summary:** The decrease is shown and is compatible, but any orbital MR falls when mobility falls, so it does not favour this model.

### D-08: Both carriers low-field at 55 K

**Claim (verbatim).** "However, at 55 K both charge carriers are in their low-field limits" (Sec. III, p. 9)

**Internal evidence.** 0.266 × 7 = 1.86; 0.0443 × 7 = 0.31.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** Only the first channel is in the low-field limit at all fields.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, p. 9
- **Would settle it:** Correct the statement.
- **Summary:** μ2 = 2660 cm²/Vs gives μ2B = 1.86 at 7 T, above 1 from 3.8 T.

### D-09: Intrinsic mechanisms are the main cause

**Claim (verbatim).** "intrinsic mechanisms are considered to be the main contributions to the high-field linear magnetoresistance, in particular impeded orbital motion and to a much lesser extent open orbits in k-space." (Sec. IV, p. 11; Sec. III, p. 9)

**Internal evidence.** The chain is: inhomogeneity excluded (D-01); sharp corners impede orbits (D-03); carrier 2 is in the high-field limit and dominates (D-06). The first and third fail, and the second is shown only as a possibility. The relative weighting of impeded motion and open orbits rests on the size of the anisotropy compared by eye with "typical metals".

**Literature.** Bulk crystals also show non-saturating positive MR, near-linear at high field [C-001], so an intrinsic contribution is plausible. That does not show which mechanism dominates in the films, where the MR is ten times larger.

**Alternatives.** Inhomogeneity; k-dependent scattering; surface scattering; open orbits as the main term.

**Standard practice.** Independent test per mechanism (P-6).

**Strongest reading.** Linear non-saturating MR occurs; its mechanism is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 7–9, 11; C-003
- **Would settle it:** A transport calculation on the CaVO3 Fermi surface that reproduces size, onset and angle dependence, plus a discriminating test for inhomogeneity.
- **Summary:** Neither the exclusion of inhomogeneity nor the impeded-motion assignment holds up, and no calculation reproduces the MR.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
