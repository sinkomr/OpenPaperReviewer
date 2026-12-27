# Scrutiny, group D: Hole transfer and electron localization

### D-01: Flat conduction bands inferred

**Claim (verbatim).** "By correlating spectral features at the Re and Se edges, we infer the existence of flat conduction bands" (Abstract; p.11)

**Internal evidence.** The inference is from the absence of a resolved electron spectral shift. The paper reports no band width, effective mass or other measure of flatness from the data, and electron features do change in amplitude (C-05, B-02).

**Literature.** Shih and Berkelbach compute "relatively flat bands", with m_e = 1.26 m0 [C-004]. Tulyagankhodjaev et al. describe quasi-flat bands [C-005]. ARPES shows the valence edge itself is nearly flat at 300 K [C-001].

**Alternatives.** No shift can also result from electrons having little excess energy, from cooling faster than the time resolution, or from a core-level shape insensitive to electron energy.

**Standard practice.** A second probe of the conduction band (P-12). Checklist: P-7, P-11, P-12, P-13.

**Strongest reading.** The data are consistent with conduction bands that are narrow, as calculations already indicate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-004; C-001
- **Would settle it:** Time-resolved ARPES, or pump-photon-energy dependence of the electron features.
- **Summary:** Narrow bands are expected from calculation and literature; the transient data do not independently establish conduction-band flatness.

### D-02: VBs much more dispersive

**Claim (verbatim).** "suggesting that the VBs are much more dispersive, with more delocalized electronic states than the CBs." (p.11)

**Internal evidence.** No bandwidth is extracted. Fig. 1c does not show a clearly wider valence than conduction manifold.

**Literature.** Li et al. (listed as ref. 40) measure a valence-edge bandwidth of 120 ± 30 meV at 70 K and 10 ± 20 meV at 300 K along Γ-Y [C-001]. PBE effective masses are m_h = 0.61 m0 and m_e = 1.26 m0 [C-004], which favours lighter holes in the rigid lattice only.

**Alternatives.** Different excess energies and dense band manifolds can give hole cooling without wide bands.

**Standard practice.** Compare with measured dispersion (P-14). Checklist: P-7, P-11, P-14.

**Strongest reading.** Rigid-lattice DFT gives holes a lighter effective mass than electrons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.11; C-001; C-004
- **Would settle it:** Temperature- and time-resolved ARPES of both band edges.
- **Summary:** Seeing holes but not electrons shift does not measure relative bandwidth, and measured valence bandwidth at 300 K is about 10 ± 20 meV.

### D-03: Re to Se hole transfer

**Claim (verbatim).** "identify hot hole transfer from Re to Se atoms." (Abstract; p.9; p.11)

**Internal evidence.** Fig. 3d (±0.2e-4): 56.5 eV falls 2.1e-4 to 1.0e-4; 57.5 eV rises 0.3e-4 to 1.0e-4; the sum falls from about 2.4e-4 to 2.0e-4. The rise at 57.5 eV is offset by the larger fall of its spin-orbit partner. The "spectral crossing" near 57-58 eV is where a bleach near 58.1 eV disappears. The paper's best argument (p.9) is from band character: holes cooling to the Γ maximum reach states with more Se weight (Figs. 1c, 3e). This makes some shift toward Se plausible, but it is a property of the calculated bands, with no Re/Se fraction against energy, and it is not what the abstract says was identified by correlating the spectra.

**Literature.** No cited work shows intracluster Re-to-Se transfer.

**Alternatives.** Hole cooling within strongly hybridized Re 5d / Se 4p states moves weight between XUV energies on both edges with no site-resolved net transfer; the BSE curves (S5a) show weight moving to higher energy and shrinking as E_h falls. Recombination and screening shifts are also not excluded.

**Standard practice.** Quantify site populations from the calculation and compare them with calibrated signals at both edges (P-12). Checklist: P-7, P-11, P-12, P-23.

**Strongest reading.** Hole-related features at both edges evolve on a time scale near 1 ps.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 2a, p.9
- **Would settle it:** Computed Re and Se hole fractions against E_h, with fitted site populations showing Re loss and Se gain.
- **Summary:** The summed Se hole signal does not rise, and no Re loss is matched to a Se gain.

### D-04: Transfer slows diffusion

**Claim (verbatim).** "this suggests that the hole transfer from Re to Se atoms slows down overall hole diffusion at Se sites" (p.9)

**Internal evidence.** Time constants 0.8 ± 0.2 and 0.9 ± 0.2 ps agree within error. Nothing measures diffusion.

**Literature.** None.

**Alternatives.** Both traces can reflect one cooling process.

**Standard practice.** A transport measurement or calculation. Checklist: P-7.

**Strongest reading.** Similar time scales at both edges.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9
- **Would settle it:** Spatially resolved transport data or a rate calculation.
- **Summary:** No spatial transport quantity is measured; similar time constants do not imply slowed diffusion.

### D-05: Holes Re-rich at band top

**Claim (verbatim).** "we observe that the hole states have strong Re orbital contributions, particularly near the top of the valence bands." (p.9)

**Internal evidence.** p.9: holes migrate "towards the Γ point at the top of the VB, which has increasing contributions from Se atoms (Fig. 1c)". Fig. 1c is pale to reddish at the Γ valence maximum; Fig. 3e shows strong Se weight there, Fig. 2e weak Re weight.

**Literature.** None.

**Alternatives.** The first sentence may mean Re-rich states deeper in the band.

**Standard practice.** Tabulate Re and Se fractions against energy (P-15). Checklist: P-15, P-17.

**Strongest reading.** Valence states are mixed Re-Se, with Se weight rising at Γ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9; Fig. 1c, Fig. 3e
- **Would settle it:** Projected weights against energy and k.
- **Summary:** The next paragraph says the top of the valence band at Γ has increasing Se contribution, and the figures agree with that.

### D-06: Charge transfer between metallic sites

**Claim (verbatim).** "The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites which drives phonon coupling in the nonequilibrium state." (Abstract)

**Internal evidence.** p.10 describes "holes transporting through metallic sites from Re to Se atoms"; Se is not a metal. No competing channel is quantified, so "dominated by" has no basis.

**Literature.** None.

**Alternatives.** Carrier cooling, recombination (Auger lifetime about 20 ps at the densities of [C-011], density-dependent) and heating could contribute or dominate.

**Standard practice.** A rate or weight analysis of the channels (P-12). Checklist: P-7, P-13.

**Strongest reading.** Carrier-related XUV signals and an oscillation coexist.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: abstract, p.10-11
- **Would settle it:** Quantitative channel decomposition and a test linking oscillation amplitude to transferred charge (e.g. fluence or pump energy).
- **Summary:** Neither dominance of charge transfer nor a causal link to phonons is tested, and the stated sites include non-metal Se.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
