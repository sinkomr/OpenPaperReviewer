# Group E: comparison and interpretation

### E-01: agreement of simulation and data

**Claim (verbatim).** "Notably, the simulated curves are in good agreement with our experimental data [Figs. 4(f), 4(g), 5(d), and 5(f)]." (p. 5)

**Internal evidence.** Peak energies agree to within about 0.1 on the plotted axis. Weights agree less well: in Figs. 4(f) and 5(f) the data have a shoulder or peak where the model has a much weaker kink, and the backgrounds of 4(f,g) differ by about 0.1-0.15. The chemical potentials used do not match the measured ones: measured μ-E_C is 38 and 60 meV (5QL) and 29 and 80 meV (7QL); the overlays use 50, 80, 20 and 46. The offsets (+12, +20, -9, -34 meV) differ in sign, so no common offset explains them. The paper does not say these values were fitted. This review's rebuild at the measured values gives, for 7QL at 80 meV, only a kink where Fig. 3(f) has a distinct inner maximum; at 29 meV it agrees.

**Literature.** Not applicable.

**Alternatives.** An uncertainty in E_C of tens of meV (C-04) could absorb part of the mismatch (the two 7QL simulation values differ by 26 meV, close to the shift of the sharp features), but the paper does not say the values were adjusted, and then the measured values do not test the model.

**Standard practice.** Fix measured inputs, state fitted ones (P-25, P-26).

**Strongest reading.** With μ, Ld and vertical scale chosen per panel, the model matches peak energies and the sign of the weight change within each film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: pp. 3, 5; Figs. 4(f,g), 5(d,f)
- **Would settle it:** the simulations run at the measured μ-E_C with one Ld, overlaid on all four spectra.
- **Summary:** Peak energies match, but with chemical potentials that differ from those measured by up to 34 meV.

### E-02: bulk and surface origin

**Claim (verbatim).** "we conclude that these spectral features arise from contributions of bulk and surface states in Bi2Te3" (abstract)

**Internal evidence.** The model produces two features from surface-weighted and bulk states with different induced pairing, and its peak energies match (E-01, D-03). No measurement is momentum resolved or otherwise separates surface from bulk.

**Literature.** Two proximity gaps assigned to bulk and surface states have been proposed or observed before [C-001, C-002], and ARPES resolves them [C-003, C-004], so the picture is physically reasonable.

**Alternatives.** NbSe2's own two-gap or anisotropic structure passed into the film gives a peak with inner kink, as in Fig. 1(c). The paper's test excluding it is not valid (E-03). Spatial variation of interface coupling is not addressed.

**Standard practice.** An independent discriminator: thickness series at fixed μ, field or temperature evolution of the two features, quasiparticle interference (P-8, P-13).

**Strongest reading.** A bulk/surface two-channel model is one consistent explanation of the observed peak energies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06, E-01
- **Basis:** paper: pp. 5-6, Figs. 1(c), 4-6; C-001; C-002
- **Would settle it:** a measurement that separates surface from bulk pairing, or a corrected model comparison that excludes inherited anisotropy.
- **Summary:** Consistent with the data but not discriminated from alternatives.

### E-03: only a single isotropic gap is inherited

**Claim (verbatim).** "we conclude that although the NbSe2 substrate possesses an anisotropic gap, the Bi2Te3 thin film inherits only a single isotropic gap" (p. 6)

**Internal evidence.** The only evidence is the Fig. 6 simulation, and it does not test the alternative.
(1) Amplitude. With Δ0 = 1.03 and Δ1 = 0.256, the stated formulas give Δ0(TB) = 0.945 and Δ1(TB) = 0.341 meV. The paper uses 1.47 and 0.53: the same ratio, 1.55-1.56 times larger. The single-gap simulations of Figs. 4-5 match data with a unit amplitude near 1 meV, so Fig. 6 compares a much larger gap. This review reproduces Fig. 6 (peaks near 1.2 and 0.6) only with 1.47 and 0.53; with 0.945 and 0.341 the outer peak is near 0.80 at the paper's Ld, and near 0.66-0.72 (inner 0.28-0.32) with Ld = 20 (5QL) or 26 (7QL), against 0.60-0.65 (inner 0.27-0.35) measured. For 7QL at μ-E_C = 29 meV this gives 0.66 and 0.28 against 0.65 and 0.27 in the data.
(2) Symmetry. f(kx,ky) = (1/3) Σ cos(π k·e_i) over three directions 120° apart expands as 1 - π²k²/4 + O(k⁴), isotropic through fourth order; six-fold dependence first enters at sixth order. On the model's Fermi pockets around Γ the angular variation of f is below 0.02 under either reading of the units of k, so the added term acts mainly as an extra radial gap, not as cos6θ.
So the Fig. 6 result does not exclude an inherited anisotropic gap.

**Literature.** ARPES on Bi2Se3/NbSe2 found a nearly isotropic surface-state gap [C-003], which makes the conclusion plausible; that is another material and does not rest on this paper's data.

**Alternatives.** Inherited anisotropy or NbSe2's two-gap structure, with Ld free.

**Standard practice.** Implement the angular form stated, with amplitudes from the fit, and refit free parameters for both hypotheses (P-27, P-25).

**Strongest reading.** The single-gap model can reproduce the peak energies; whether an anisotropic one can do as well has not been tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: p. 6, Eq. (15), Fig. 6, Figs. 4-5
- **Would settle it:** Fig. 6 redone with 0.945 and 0.341 meV (or a true cos6θ term), Ld refitted, against all four spectra.
- **Summary:** The excluding simulation used gaps 1.55 times too large and barely any angular anisotropy.

### E-04: adding the anisotropy makes gaps too large

**Claim (verbatim).** "incorporating both the 𝛥0 and 𝛥1 components into the simulation makes the gap size and the separation between peaks 1 and 2 too large" (p. 6)

**Internal evidence.** True of the curves in Fig. 6, but those follow from 1.47 and 0.53 (see E-03). With the values the stated formulas give, the rebuilt model at the paper's Ld has outer and inner features near 0.78-0.84 and 0.32-0.44: still somewhat large, not by the amount shown. Ld has no stated basis (D-02); Ld = 20 (5QL) or 26 (7QL) brings them to 0.66-0.72 and 0.28-0.32.

**Literature.** Not applicable.

**Alternatives.** A smaller Ld.

**Standard practice.** P-17, P-25, P-26.

**Strongest reading.** With the paper's decay lengths, adding the term raises the outer peak above the data by about 0.15.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 6
- **Would settle it:** as for E-03.
- **Summary:** The large excess comes mostly from amplitudes inconsistent with the stated formulas.

### E-05: single Fermi pocket argument

**Claim (verbatim).** "Bi2Te3 has only a single Fermi pocket around the Γ point and therefore naturally inherits a single gap from NbSe2." (p. 6)

**Internal evidence.** The paper's own model has, for μ above E_C, the surface state and one or more bulk subbands crossing E_F (Figs. 4a, 5a), and its interpretation needs both. A hexagonally warped pocket can also carry an anisotropic gap. The sentence is offered as a possible interpretation.

**Literature.** ARPES shows a hexagram surface pocket enclosing a bulk electron pocket in doped Bi2Te3 [C-005]; warping is established [C-006].

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** The pockets are all centred on Γ, away from NbSe2's K pockets.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4(a), 5(a); C-005
- **Would settle it:** a calculation of momentum-selective coupling to NbSe2.
- **Summary:** There are at least two Fermi sheets when bulk and surface states coexist.

### E-06: intrinsic double gap

**Claim (verbatim).** "spatially resolved spectroscopic measurements reveal an intrinsic double-gap feature in our proximitized Bi2Te3/NbSe2 heterostructures" (p. 6)

**Internal evidence.** Two features are observed (B-01). Calling them two gaps intrinsic to the film, as opposed to one anisotropic gap, depends on E-03.

**Literature.** NbSe2 line shapes of this kind are read either way, as the introduction says.

**Alternatives.** Inherited anisotropy.

**Standard practice.** P-8, P-14.

**Strongest reading.** A two-feature line shape is observed in the films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Figs. 1-3, p. 6
- **Would settle it:** as for E-03.
- **Summary:** Two features are observed; two intrinsic gaps are not established.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
