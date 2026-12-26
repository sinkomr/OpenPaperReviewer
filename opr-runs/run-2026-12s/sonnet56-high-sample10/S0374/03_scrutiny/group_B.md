# Phase 3: Group B: Crystals, transition and electronic structure

### B-01: Average structure from powder XRD

**Check.** Fig. S1a shows a refinement (χ² = 1.44) consistent with the known structure. One internal mismatch: a·b·c·sin β from the quoted lengths gives 849.4 Å³, not 852.29 Å³, a 0.3% difference that rounding of the lengths does not quite cover. No uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1a
- **Summary:** The refinement supports the known C2/m structure.

### B-02: Elemental homogeneity

**Check.** The maps in Fig. S1c show no clustering at the micrometre scale. They do not give a composition or stoichiometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1c
- **Summary:** The maps show no visible segregation at the micrometre scale.

### B-03: CDW transition at 61 K

**Claim (verbatim).** "Heat-capacity and electrical transport measurements identify an incommensurate CDW transition at ~ 61 K." (Abstract; Sec. 2.2, Fig. 2a,b)

**Internal evidence.** Fig. 2a shows a peak in Cp at about 61 K and Fig. 2b a small resistance bump with a dip in dR/dT at 61–63 K. The two agree. Cp is given in µJ/K, so no entropy or jump per mole can be checked, and the sample mass is not given. The SI says transport was measured from 3.5 to 150 K, but Fig. 2b extends to about 315 K.

**Literature.** Consistent with 60 K [C-008], 59.5 K [C-001] and 62.5 K [C-006] in other crystals.

**Alternatives.** None credible for two coincident anomalies at a known transition.

**Standard practice.** Two independent probes (P-10). Cp and R cannot show that the modulation is incommensurate; that rests on diffraction [C-004, C-005].

**Strongest reading.** A phase transition at 61 ± 1 K, identified with the known incommensurate CDW.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** Two independent measurements show an anomaly at 61 ± 1 K; incommensurability comes from the diffraction literature.

### B-04: Metallic band structure

**Check.** Fig. 2c shows bands crossing E_F near Γ. Published ARPES and calculations find small hole and electron pockets [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** The calculation and published ARPES agree that the material is semimetallic.

### B-05: Orbital character near the Fermi level

**Claim (verbatim).** "the valence band is dominated by Se-4p states, while the conduction band mainly originates from Ta-5d orbitals with additional hybridized contributions from Se-4p states. In contrast, Ni-derived states contribute only weakly in the vicinity of the EF." (Sec. 2.2, p. 5)

**Internal evidence.** Fig. 2c overlays three colours on the same bands, so a small contribution can be hidden. No DOS or numerical weights are given.

**Literature.** Watson et al.'s calculation finds the occupied states primarily Se 4p with some Ni 3d, the conduction band Ta2-derived, and the outer hole band at Γ 'dominantly Ni character' [C-001]. Their functional (mBJ) differs from PBE.

**Alternatives.** Differences between exchange-correlation functionals.

**Standard practice.** Orbital weights should be quantified (projected DOS).

**Strongest reading.** Valence states are mainly Se-p and conduction states mainly Ta-d; Ni weight near E_F is not negligible on every band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 2c
- **Would settle it:** A projected DOS at E_F per species.
- **Summary:** Se-p and Ta-d character is consistent with earlier work, but a published calculation finds Ni character dominant on one low-energy hole band.

### B-06: Fermi-surface shape and dimensionality

**Claim (verbatim).** "The Fermi surface occupies a small fraction of the Brillouin zone and exhibits a pronounced anisotropic topology, which reflects the quasi-1D and metallic electronic character of Ta2NiSe7." (Sec. 2.2, Fig. 2d)

**Internal evidence.** Fig. 2d shows two thin sheets and a closed pocket at Γ that extends in all three directions. The colour bar for v_F has no units.

**Literature.** Watson et al. confirm small hole and electron pockets and describe them as 3D, calling the dimensionality a hybrid [C-001]. The Γ pocket is hole-like there, whereas the introduction (p. 3) speaks of 'electronic pockets near the Γ-point'.

**Alternatives.** The sheets alone are quasi-1D; the pocket is not.

**Standard practice.** State which sheet carries the anisotropy.

**Strongest reading.** A semimetal with small, anisotropic pockets of mixed dimensionality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-001
- **Would settle it:** Fermi-velocity or conductivity-tensor anisotropy computed from the bands.
- **Summary:** The pockets are small and anisotropic, but the calculated and measured Fermi surface includes a three-dimensional pocket, so quasi-1D is overstated.

### B-07: Chain network enhances e–ph coupling along b

**Claim (verbatim).** "Therefore, the dominance of the Ta-Se chain network in the electronic structure facilitates the enhancement of e-ph coupling along the Ta chains parallel to the b-axis, providing a plausible origin for the pronounced anisotropic e-ph coupling observed in this material system." (Sec. 2.2, p. 5)

**Internal evidence.** The paper's calculations are bands, Fermi surface and phonons. None couples electrons to phonons. The sentence offers a 'plausible origin', but the Conclusion states the channels and the stronger coupling along b without that hedge.

**Literature.** Coupling strength depends on matrix elements as well as on which states lie at E_F; no cited source supplies them for this material.

**Alternatives.** Ta states at E_F with weak coupling; coupling through Se or Ni displacements; coupling that is not strongest for chain-direction momentum.

**Standard practice.** P-29.

**Strongest reading.** States near E_F have Ta and Se character, which makes Ta–Se modes candidates for coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2
- **Would settle it:** DFPT electron–phonon linewidths resolved by q direction and mode.
- **Summary:** No electron–phonon matrix element or coupling strength is calculated, so orbital character alone does not show directional coupling.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
