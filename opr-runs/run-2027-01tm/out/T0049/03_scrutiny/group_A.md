# Group A: Sample, surface and band structure

### A-01: Eu termination and 2×1 rows

**Check.** Rows with 4.5 ± 0.1 Å along and 7.8 ± 0.1 Å between (p. 14) match a and 2a cos 30° of the bulk lattice, and Fig. 1c resembles the DFT image of Eu rows (Fig. 1d). The geometry supports a 2×1 surface modulation. That the rows are Eu, not another termination, rests on this resemblance alone; no chemical or step-height test separates the two. A Fourier transform of the rendered Fig. 3a on its 10 nm bar gives the row period as about 0.87 nm, about 12% above 0.78 nm, which may be scale calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14–15, Fig. 1c,d, Fig. 3a
- **Would settle it:** DFT images of both terminations compared with bias-dependent topography, and a stated scanner calibration.
- **Summary:** The 2×1 row geometry is shown; the Eu identity of the termination rests on visual agreement with one simulation.

### A-02: Identification of the defects as Eu interstitials

**Claim (verbatim).** "Here we use scanning tunneling microscopy to visualize scattering phase textures around Eu interstitials in EuCd2 As2 ." (abstract)

**Internal evidence.** P. 4 says the defect is "a single impurity, identified by the accumulation of charge (bright contrast)"; SI §2 (p. 37) states that there is an Eu interstitial without a further test. Fig. 1b shows one bright region about 3 to 5 nm across, with an atomic model overlaid. Figs. 2 and ED9 show that DFT with an assumed Eu interstitial gives a metallic, anisotropic local charge. No measured property is compared quantitatively with that calculation or with any other defect.

**Literature.** No reference is given for the defect assignment.

**Alternatives.** Vacancies, Sn from the Sn flux (p. 15), other substitutions, sub-surface dopants or adsorbates can all give a bright, charged region. Nothing shown excludes any of them. Bright contrast in constant-current topography shows extra integrated density of states or height, not chemical identity.

**Standard practice.** A defect assignment is normally made by comparing simulated and measured images and spectra for several candidate defects, or by controlled deposition or composition variation (P-7).

**Strongest reading.** There are localized defects on the row surface that accumulate charge and around which the conductance is strongly modified. An Eu interstitial is a plausible candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 1b, Figs. 2, ED9
- **Would settle it:** simulated STM images and dI/dV for competing defects (interstitial, vacancy, Sn substitution) against measured bias-dependent data on isolated defects.
- **Summary:** Charge-accumulating defects are shown; that they are Eu interstitials is assumed, not demonstrated.

### A-03: DFT effect of one interstitial

**Check.** Fig. 2c,d does show bands crossing the Fermi level with Eu 5d weight. Read from Fig. 2 (±0.05 eV), the lowest conduction band at Γ moves from about +0.40 to −0.72 eV, a shift of about 1.1 eV; 1.5 eV results only if the second conduction band (+0.82 eV) is paired with the lowest band of Fig. 2c, and no band correspondence is given. The calculation is a periodic 2×2×1 cell, so it describes a dense array of interstitials rather than "a single" one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,c, p. 16
- **Would settle it:** orbital-projected band matching, and convergence of the result with supercell size.
- **Summary:** The metallization is shown for a periodic supercell; the 1.5 eV figure does not follow plainly from Fig. 2.

### A-04: Low density of states for empty states

**Check.** Fig. S1 shows conductance of about 0.005 to 0.015 µS at positive bias against up to 0.05 µS at −40 mV (0 T), consistent with a valence-band edge near the Fermi level as in Fig. 2a. The window is only ±45 mV, and the caption does not say the curve was taken far from impurities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured asymmetry agrees qualitatively with the calculated band edge within the narrow bias window.

### A-05: Band structure has no topological features

**Claim (verbatim).** "the semiconducting band structure of EuCd2 As2 shows no evidence of such topological features (see Supplementary Information Section III and Fig. 2)" (p. 6)

**Internal evidence.** SI §3 analyses a non-magnetic monolayer with an interstitial and reports "no non-trivial topological indices, only accidental crossings" (p. 43), after noting two symmetry-enforced fourfold crossings at Z and D. It adds that in-plane Eu spin alignment gives very similar bands and no non-accidental crossings. The calculation is a periodic monolayer; Methods say bulk calculations with spin-orbit coupling give a weakly metallic state (p. 17).

**Literature.** Ref. 40 reports topological phases in bulk EuCd2As2 depending on magnetic order and pressure [C-006]. A gap does not remove dislocations tied to pseudospin winding: gapped graphene is predicted to keep them [C-003].

**Alternatives.** Not applicable.

**Standard practice.** To exclude a band-structure origin of dislocations, the winding of the wavefunction overlap between the scattering states has to be evaluated for the assumed scattering channels (P-14).

**Strongest reading.** The monolayer calculation finds no non-trivial topological indices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, 17, 43; C-003; C-006
- **Would settle it:** T-matrix calculation of the LDOS with the DFT wavefunctions (multi-orbital, no spin-orbit term in the impurity), and a check for windings at Q1D.
- **Summary:** Absence of topological indices does not rule out dislocations from orbital or sublattice phase structure.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
