# Group B: Electronic structure (DFT)

### B-01: Enforced semimetal

**Claim (verbatim).** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected and cannot be gapped without breaking crystalline symmetries" (p. 5)

**Internal evidence.** Fig. 1b shows two bands crossing E_F with a degeneracy near R, Fig. 1d a surface-state map and the text a Z2 index (1; 011) from Wannier charge centres and an elementary-band-representation analysis. Functional, k-mesh, spin-orbit treatment and projection procedure are not in the main text (SI). The classification is of a non-magnetic, U = 0 calculation.

**Literature.** The method follows the topological-materials database approach of [29] (record verified; content not opened).

**Alternatives.** The same paper argues that correlations flatten and shift the bands and that the real state has local moments (p. 12), so the symmetry analysis of the uncorrelated, non-magnetic bands need not describe the measured system. No experiment (ARPES, quantum oscillations) tests the surface states.

**Standard practice.** A calculated classification is stated with its settings and flagged as a prediction when untested.

**Strongest reading.** A non-magnetic DFT calculation yields band crossings at E_F classed as symmetry-enforced; this has not been tested experimentally and applies to the uncorrelated bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1b-d
- **Would settle it:** calculation settings, and ARPES or quantum-oscillation evidence for the predicted bands.
- **Summary:** The classification is a calculation; "conclusively" overstates it for the correlated, magnetic system.

### B-02: Measured gamma is 3 times the DFT value

**Claim (verbatim).** "The electronic specific heat coefficient is estimated to be γ = 35.2 mJ mol−1 K−2. As will be shown later, the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material." (p. 4)

**Internal evidence.** 113/35.2 = 3.21, so "3 times" is correct. The paper's own McMillan analysis gives λ_e-p = 0.57 for x = 0 (Fig. 2i; recomputed 0.574 from Θ_D = 472 K, Tc = 5.3 K, μ* = 0.13). The electron-phonon renormalisation 1 + λ = 1.57 therefore accounts for a factor of about 1.6 of the 3.2, leaving a residual of about 2.0 (113 / (35.2 × 1.574) = 2.04) that is due to electronic interactions or an error in the calculated DOS.

**Literature.** Earlier work quoted in the paper also reports an enhancement of the order of 3-5 over band theory ([22]-[24], as the paper's text puts it).

**Alternatives.** Electron-phonon coupling (above); sulfur non-stoichiometry in real crystals (the paper mentions volatility of S, p. 3); sensitivity of the calculated DOS at E_F to the functional, given the narrow-band character.

**Standard practice.** Compare γ with the DFT value corrected by (1 + λ).

**Strongest reading.** The measured γ is 3.2 times the DFT value, and about 2 times after the electron-phonon enhancement obtained from the paper's own λ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 2h,i
- **Summary:** The ratio is right; about half of it is electron-phonon by the paper's own λ, so "strong correlations" is a smaller enhancement than stated.

### B-03: Gamma arises from the flat topological band

**Claim (verbatim).** "characterized by an enhanced Sommerfeld coefficient γ arising from the flat topological band and many-body correlations" (abstract)

**Internal evidence.** Evidence that exists: flat segments (about ±0.05 eV of E_F) and van Hove peaks at +0.01 and -0.03 eV in the calculated bands (Fig. 1b,c), and a measured γ above the DFT value (B-02). Evidence that is missing: any calculation or measurement that connects the topology of those bands to γ. The DFT γ of 35.2 mJ mol-1 K-2 already contains the DOS of the flat segments; the excess is assigned to "many-body correlations" without a calculation (no DMFT, no U-dependent γ) and without a measurement of band renormalisation (no ARPES, no quantum oscillations). The calculation does not show that the flat segments are the topologically nontrivial ones, and Rh 24m orbitals carry more than 60 % of the DOS at E_F (p. 4) without a topological role being assigned.

**Literature.** Flat-band heavy-fermion physics is reviewed in [16]; no cited work establishes that the topology (as opposed to the flatness) enhances γ in Rh17S15.

**Alternatives.** Electron-phonon enhancement (B-02: about 1.6 of the 3.2); spin-fluctuation (paramagnon) renormalisation, which the paper itself favours in G-01; sulfur deficiency and disorder; magnetic contributions to the heat capacity (D-02), which enter the measured γ of the Fe-doped crystals.

**Standard practice.** For a topological origin of mass enhancement, a calculation or an experiment that changes the topology or the band flatness and tracks γ, or a spectroscopic measurement of the renormalised band.

**Strongest reading.** The measured γ of pristine Rh17S15 exceeds the DFT value by 3.2 (about 2 after electron-phonon renormalisation), and the calculated bands have flat segments near E_F; the topological character of those bands is not shown to play any role in γ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4-5, Fig. 1b,c; B-02
- **Would settle it:** a spectroscopic measurement of the band renormalisation (ARPES or quantum oscillations) together with a calculation of γ with correlations included.
- **Summary:** An enhancement over DFT is established; its attribution to a topological band is not tested.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02 (B-03, G-04)
- Registry changes made in this phase: none
