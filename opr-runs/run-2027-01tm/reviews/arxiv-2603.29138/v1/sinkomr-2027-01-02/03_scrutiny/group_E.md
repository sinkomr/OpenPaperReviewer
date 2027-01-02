# Group E: Planar Hall effect and planar MR

### E-01: Ideal PLMR and PHE

**Claim (verbatim).** "ideal planar longitudinal magnetoresistance (PLMR), and planar Hall effect (PHE)" (Abstract; Fig. 3b; Fig. 4)

**Internal evidence.** Clean two-fold oscillations: a fit to the digitised 2-25 K traces of Fig. 4a leaves rms residuals of 3-4% of the amplitude (0.10-0.12 µΩ cm). But at 2 K Fig. 3b shows PLMR ~ +cos 2θ with PHE ~ +sin 2θ, and at 300 K PLMR ~ -cos 2θ with PHE still +sin 2θ. An in-plane resistivity anisotropy (rho_par - rho_perp) fixes both together, so with fixed wiring the PHE must change sign when the PLMR does.

**Literature.** The AMR and PHE relation is a single anisotropy: rho_xx = rho_perp - D cos^2 phi, rho_yx = -D sin phi cos phi [C-002].

**Alternatives.** Contact misalignment mixing longitudinal, Hall and planar signals; a Hall-sign convention changed between panels.

**Standard practice.** Both field polarities, contact-offset symmetrisation, and one wiring and sign convention (P-17). (P-17)

**Strongest reading.** Two-fold angular oscillations of rho_xx and rho_yx at both temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-002
- **Would settle it:** Raw rho_xx(θ), rho_yx(θ) at both signs of B with wiring stated.
- **Summary:** Oscillations are shown, but the relative sign of PHE and PLMR differs between 2 K and 300 K, which one planar anisotropy cannot give.

### E-02: Modified formulas (3) and (4)

**Claim (verbatim).** "The key distinction between the four formulas lies in that the amplitude in (3) and (4) is exactly twice as large as that in (1) and (2), due to the equal amplitude of the positive MR induced by the Weyl points" (Results, p. 8; SI S4)

**Internal evidence.** One anisotropy tensor gives an oscillation amplitude of (rho_perp - rho_par)/2. If the positive transverse MR equals the negative longitudinal MR in size, this is the zero-field drop Δρ, twice the amplitude in (1)-(2). So the factor 2 follows in that case. "Exactly" does not: at 2 K and 9 T Fig. 3c,d give +1.0% and -0.7% (factor about 2.4). That the positive part comes from Weyl points is not shown. In SI S4, θ to π/2-θ leaves sin 2θ unchanged, yet S5 carries -sin 2θ and S9 +sin 2θ; a reversed Hall-lead convention would do this, but none is stated. SI S4 itself says (3)-(4) need the two MRs to be approximately comparable.

**Literature.** The standard result is one anisotropy for both signals [C-002].

**Alternatives.** Orbital or anisotropic MR for the positive part.

**Standard practice.** One resistivity tensor with both anisotropic terms and a stated sign convention. (P-17)

**Strongest reading.** For comparable positive and negative MR the amplitude is about twice that of (1)-(2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S4; paper: Fig. 3c-d; C-002
- **Would settle it:** A derivation from one tensor with the wiring convention stated.
- **Summary:** The factor of about 2 follows if the two MRs are comparable, not exactly; their Weyl origin is not shown and a sign is unexplained.

### E-03: PLMR shifts phase above 50 K

**Claim (verbatim).** "For 300 K，the ∆𝜌3456 (𝜃) shift forward exactly by a phase of π/2, fully evolving into the AMR regime" (Results, p. 8; Figs. 3b, 4a)

**Internal evidence.** Fig. 4a: PLMR maximum at θ about 0-5 deg (2-25 K), 44 deg (100 K), 56 deg (200 K), 90 deg (300 K): a π/2 shift in the sin 2(θ+Φ) phase at 300 K, as stated. The intermediate curves keep nearly full amplitude (0.086, 0.083 µΩ cm), whereas two cos 2θ terms of opposite sign would pass through zero amplitude; the continuous rotation needs a sin 2θ term in rho_xx.

**Literature.** None needed.

**Alternatives.** Transverse-voltage pickup or domain effects at intermediate T.

**Standard practice.** Both field signs. (P-17)

**Strongest reading.** The 300 K PLMR is reversed relative to low T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows the π/2 shift at 300 K.

### E-04: Phase difference identifies the chiral anomaly

**Claim (verbatim).** "the phase shift between the PHE and PLMR establishes a standard criterion in identifying the magnetotransport unique to the chiral anomaly in nodal semimetals" (Results, p. 9; Fig. 4b)

**Internal evidence.** The paper's own AMR formulae (S1, S2) and anomaly formulae (S3, S4) have identical angular form, so the phase relation cannot distinguish them; S6 and S7 differ only because S10, carrying the S4 sign convention, is compared. Fitting Fig. 4a with PHE phase fixed at 0 (as stated) gives ΔΦ about 40-48 deg at 2-25 K, about 30 deg at 50 K, about 1 deg at 100 K, 170 deg at 200 K and 135 deg at 300 K, against 45, 45, 45, 55, 75 and 90 deg plotted in Fig. 4b.

**Literature.** Burkov states that the anomaly result has the form of the standard AMR-PHE relation, well known in ferromagnets, differing in the sign and size of Δρ [C-002].

**Alternatives.** AMR gives the same phase relation. The sign of the anisotropy can differ between AMR and the anomaly, but it flips both signals together, and negative AMR also occurs in ferromagnets.

**Standard practice.** A diagnostic must differ between the hypotheses. (P-17)

**Strongest reading.** No criterion is established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S2, Eqs. S1-S4; paper: Fig. 4a-b; C-002
- **Would settle it:** None; the tensor relation is generic.
- **Summary:** AMR and the anomaly share one angular form, and Fig. 4b does not match the phases in Fig. 4a.

### E-05: PHE and PLMR support nontrivial Weyl points

**Claim (verbatim).** "these observations in both PHE and PLMR again strongly support the evidence for the topological non-triviality of the flattened Weyl points" (Results, p. 8)

**Internal evidence.** Rests on E-04 and on E-01.

**Literature.** The angular form is the same for AMR in ferromagnets [C-002].

**Alternatives.** AMR, anisotropic orbital MR.

**Standard practice.** Quantitative comparison with a non-topological control. (P-16, P-17)

**Strongest reading.** Planar signals exist.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** A control or a quantitative anomaly model.
- **Summary:** The angular dependence is generic to any anisotropic resistivity.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
