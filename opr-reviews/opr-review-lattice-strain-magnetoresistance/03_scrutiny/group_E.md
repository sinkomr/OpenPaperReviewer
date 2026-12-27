# Group E: Microscopic mechanism and quantitative estimate

Re-read: p.4–5 text, Eqs. (10)–(11), the arXiv TeX source of these paragraphs, and the cited preprints [35] and [37] (full text, see `04_references/`).

### E-01: Decohering quantum geometry is the underlying mechanism

**Claim (verbatim).** "Microscopically, we identify decohering quantum geometry as the underlying mechanism, whereby impurity scattering induces quantum decoherence of strain-generated Rashba spin–orbit coupling in the presence of an exchange field." (Abstract; p.4–5)

**Internal evidence.** The mechanism is argued in three steps: (1) a decoherence correction σxx^off from an off-diagonal Berry connection due to Rashba SOC plus exchange (E-02, in S7, not supplied); (2) only mz ≠ 0 changes it (E-03); (3) an order-of-magnitude estimate agrees with numerical calculations (E-05 to E-07, Fig. S8 not supplied). Step (3) is the only quantitative link to the data, and the ratios it uses do not follow from the paper's own values: 0.0567/640 ≈ 8.9×10⁻⁵, not 1.0×10⁻³ (E-06). Using the paper's own ρε and ρD, Eq. (11) gives σxx^off ≈ 0.007 e²/h (Fe85Mn15) and ≈ 0.015 e²/h (Fe50Co50), an order of magnitude below the values said to agree with Fig. S8. No experiment tests a prediction specific to the mechanism: the cited theory gives σxx^off ∝ ni, i.e. a correction that grows with disorder while the Drude part falls [C-007]; ρε against residual resistivity or temperature is not reported. The source of Rashba SOC is not identified (E-02).

**Literature.** The mechanism rests on the authors' own unrefereed 2026 preprints. [35] [C-007] develops decoherence-induced MR in a two-dimensional Rashba model with the exchange field along z; [37] [C-008] develops the decoherence framework for the anomalous Hall effect. Neither treats strain, a 3D film, or an in-plane exchange field. Rashba SOC is associated with broken inversion symmetry [C-010, abstract only].

**Alternatives.** Any uniaxial mz² term from conventional anisotropic scattering in a tetragonally distorted or interface-modified band structure (Boltzmann AMR) would give the same data [C-001, C-002]. The paper does not show why a conventional strain-dependent AMR term is insufficient.

**Standard practice.** P-10, P-11, P-49, P-50: a new microscopic mechanism needs a distinctive prediction tested against data, not only consistency of symmetry and order of magnitude.

**Strongest reading.** The decoherence model can produce an mz-dependent longitudinal correction of either sign, compatible with the observed symmetry. Nothing in the paper shows that it, and not a conventional mechanism, produces the observed effect.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.5, Eq. (11) and stated ρε, ρD; Supplemental Note S7 and Fig. S8 not supplied; C-007
- **Would settle it:** a test of the mechanism's distinctive scaling (ρε against residual resistivity or disorder at fixed strain), with the calculation of S7–S8 made available.

### E-02: Off-diagonal Berry connection from strain-induced Rashba SOC and exchange

**Claim (verbatim).** "The latter is enabled by the off-diagonal Berry connection generated through the interplay between strain-induced Rashba spin-orbit coupling and the spin-exchange field (Supplemental Note S7 [29])." (p.5)

**Internal evidence.** The derivation is only in S7, not supplied. The main text does not say how strain produces Rashba SOC. Uniform tetragonal strain of a bcc metal keeps the inversion centre; Rashba-type SOC needs inversion asymmetry, which would come from the interfaces or a strain gradient. If it comes from the interfaces, the effect is interfacial, not strain-induced, which bears on C-05.

**Literature.** [C-010] (abstract) frames Rashba physics around "inversion asymmetric structures". [C-007] assumes a 2D Rashba term without deriving its origin.

**Strongest reading.** Cannot be judged without S7.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p.5, Supplemental Note S7 not supplied; C-010
- **Would settle it:** S7, including the source of inversion-symmetry breaking and how the Rashba strength scales with ε.

### E-03: In-plane exchange leaves σxx^off unchanged up to a momentum shift

**Check.** In a linear Rashba model, vR(kx σy − ky σx) + Mx σx = vR[kx σy − (ky − Mx/vR) σx], so an in-plane exchange field is removed from the spin part by shifting ky; the eigenvectors, and hence the interband Berry connection, are the same functions of the shifted momentum. The statement holds within that model (to leading order, since the kinetic term is not shifted). An out-of-plane Mz σz cannot be removed this way. This is model-internal; whether the model describes the films is E-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: σxx^dia ∝ 1/ni and σxx^off ∝ ni in the dilute regime

**Check.** [35] [C-007] states that the decoherence conductivity "scales linearly with impurity density" while the Drude conductivity is "inversely proportional to impurity density". The citation is accurate for the cited model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: ρD ≈ 640 and 400 μΩ·cm, σxx^dia ≈ 40.3 and 64.5 e²/h

**Claim (verbatim).** "Quantitatively, we estimate ρD ≃ 640 µΩ · cm for Fe85Mn15 and 400 µΩ · cm for Fe50Co50, corresponding to σxx^dia ≃ 40.3 e²/h and 64.5 e²/h, respectively." (p.5)

**Internal evidence.** The conversion is consistent only with a thickness of 10 nm, which is not stated: G = t/ρ = 10⁻⁶ cm / 6.4×10⁻⁴ Ω·cm = 1.56×10⁻³ S = 40.3 e²/h; 10⁻⁶/4.0×10⁻⁴ = 2.5×10⁻³ S = 64.5 e²/h (e²/h = 3.874×10⁻⁵ S). How ρD was "estimated" is not said, and the measured resistivity of no film is reported anywhere (background subtracted in all plots, P-25). 640 μΩ·cm is high for a metallic Fe-based alloy film; the abstract of [21] [C-011], on the same group's FeCo films on MgO(001), mentions a "conductivity region with σxx ∼ 10⁴ Ω⁻¹ cm⁻¹", i.e. of order 100 μΩ·cm. That is an order-of-magnitude indication only and not a basis for a stronger verdict.

**Strongest reading.** If ρD is as stated and t = 10 nm, the conversion is correct; the values themselves are not shown to be measured.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; no resistivity reported; C-011
- **Would settle it:** the measured zero-field resistivity of each film and the thickness used in the conversion.

### E-06: Ratios ρε/ρD ≈ +1.0×10⁻³ and −3.0×10⁻³

**Claim (verbatim).** "Using the experimental ratios ρε /ρD ≃ +1.0 × 10−3 for Fe85Mn15 and −3.0 × 10−3 for Fe50Co50" (p.5)

**Internal evidence.** From the paper's own numbers: Fe85Mn15, ρε = 0.0567 μΩ·cm (p.2, 10 nm) and ρD = 640 μΩ·cm give 8.9×10⁻⁵; even the largest ρε (0.112, 3 nm) gives 1.75×10⁻⁴. Fe50Co50, the largest |ρε| ≈ 0.047 μΩ·cm (6 nm, Fig. 3b) and ρD = 400 μΩ·cm give 1.2×10⁻⁴ (0.031/400 = 7.8×10⁻⁵ at 10 nm). The stated ratios are 11× and about 25–40× larger. A ratio of 1.0×10⁻³ with ρε = 0.0567 would need ρD ≈ 57 μΩ·cm; 3.0×10⁻³ with |ρε| ≈ 0.045 would need ρD ≈ 15 μΩ·cm. The paper does not say which values were used.

**Alternatives.** A factor-of-ten slip in ρD (64 instead of 640 μΩ·cm) would make the Fe85Mn15 ratio about 8.9×10⁻⁴, close to the stated value, but would change σxx^dia to about 403 e²/h and σxx^off proportionally; it does not rescue the Fe50Co50 ratio. Either way the estimate as printed is not consistent.

**Strongest reading.** None: the ratios do not follow from the stated ρε and ρD.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p.2 (ρε = 0.0567 μΩ·cm), Fig. 3(b), p.5 (ρD values and ratios)
- **Would settle it:** the ρε and ρD values (with thickness) actually used, recomputed consistently.

### E-07: σxx^off ≈ +0.1 and −0.4 e²/h, consistent with Fig. S8; quantitative agreement supports the mechanism

**Claim (verbatim).** "we obtain σxx^off ≃ +0.1 e²/h and −0.4 e²/h, respectively, consistent with the numerical calculations in Supplementary Fig. S8 [29]. This quantitative agreement supports impurity-induced decoherence of strain-generated Rashba spin–orbit coupling as the microscopic origin of LMR." (p.5)

**Internal evidence.** Eq. (11) with the stated ratios: Δσ = 2(ρε/ρD)σxx^dia = 2 × 1.0×10⁻³ × 40.3 = 0.081 ≈ 0.1 e²/h and 2 × 3.0×10⁻³ × 64.5 = 0.39 ≈ 0.4 e²/h; the arithmetic from the ratios is right. With the ratios recomputed from the paper's own values (E-06): 0.007 and 0.015 e²/h. Fig. S8 is not supplied, so the "consistent" part cannot be checked; but agreement with values derived from inconsistent ratios cannot support the mechanism. In addition, the model has free parameters (Rashba strength, decoherence times) whose values are in S7–S8, so agreement in order of magnitude is a weak test.

**Strongest reading.** The decoherence correction needed is of order 10⁻² e²/h or 10⁻¹ e²/h depending on which numbers are right; whether the model gives either is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: p.5, Eq. (11); Supplementary Fig. S8 not supplied
- **Would settle it:** Fig. S8 with its parameters, compared with σxx^off recomputed from consistent ρε and measured ρD.

### E-08: The mechanism accounts for the opposite signs

**Claim (verbatim).** "The sign of ρε is determined by the corresponding change in σxx^off, allowing the same microscopic mechanism to produce either positive or negative LMR. This accounts for the opposite signs observed in Fe85Mn15 (ρε > 0) and Fe50Co50 (ρε < 0)." (p.5)

**Internal evidence.** A mechanism that allows either sign accommodates both observations; it accounts for them only if it predicts which sign each alloy has. No material-specific parameters or calculation are given in the main text (S7–S8 missing).

**Strongest reading.** The mechanism is compatible with both signs.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Would settle it:** a calculation with parameters for each alloy predicting the sign.

### E-09: Opposite LMR signs reflect opposite strain states

**Claim (verbatim).** "The opposite LMR signs in Fe85Mn15 and Fe50Co50 further reflect their opposite strain states and the corresponding responses of the out-of-plane exchange field." (p.1–2)

**Internal evidence.** Fig. 3 plots ε as positive for both alloys, on the same axis convention; the text calls the Fe85Mn15 strain compressive (p.3) and gives no sign for Fe50Co50. Both alloys are smaller-lattice bcc metals on MgO(001), grown "using the same methodology". Nothing in the paper shows opposite strain states; the body text does not repeat the claim, and p.5 attributes the sign to σxx^off instead (E-08).

**Strongest reading.** The two alloys show opposite ρε; their strain states are plotted with the same sign.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(b); p.3
- **Would settle it:** the signed out-of-plane and in-plane strain of the Fe50Co50 films.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 5 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-03)
- Registry changes made in this phase: none
