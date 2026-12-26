# Scrutiny, group A: Samples, set-up and termination

### A-01: Bulk impurities excluded by HAXPES

**Claim (verbatim).** "characterized by bulk-sensitive hard x-ray photoemission spectroscopy [45] excluding possibility of impurities in the bulk." (Sec. II, p. 2)

**Internal evidence.** No HAXPES data, composition analysis, XRD or transport Tc/T_CDW for the measured crystal is shown.

**Literature.** [45] (abstract only, C-009) reports V 2p and Sb 4d core levels; the abstract states no impurity limit.

**Alternatives.** Dilute impurities and vacancies below the photoemission detection level (of order 1 at.%, reviewer recollection) would not be seen.

**Standard practice.** Sample characterization normally gives Tc, T_CDW and composition (P-6).

**Strongest reading.** No gross bulk contamination was seen by HAXPES in crystals of this kind.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-009
- **Would settle it:** Resistivity or magnetisation showing Tc and T_CDW, and composition, for the measured batch.
- **Summary:** Photoemission can exclude major secondary phases, not impurities in general; no spectrum is shown.

### A-02: Resolution of the measurement

**Check.** Stated setting, consistent with the Fermi-edge widths in Figs. 2-4 as far as the rendering allows. Spot size is given only as submicron and no pixel step or dwell time is given (Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** Ordinary instrument setting, consistent with the spectra.

### A-03: Out-of-plane momentum at 27 eV

**Claim (verbatim).** "With the photon energy of 27 eV, the momentum perpendicular to the surface is about 3.0 Å−1 (4.43 × 2π/c). Accordingly. the observed band dispersion roughly follows the calculation along A-H-L." (Sec. III, p. 2)

**Internal evidence.** Recomputed with kz = 0.512 Å^-1 sqrt(Ek + V0), Ek = 27 - 4.3 = 22.7 eV (assumed work function), c = 9.31 Å: V0 = 7, 10, 12 eV give kz = 4.14, 4.34, 4.47 in units of 2π/c. The quoted 4.43 corresponds to V0 near 11.7 eV, which is not stated. Fig. 1(e) overlays both calculations; no residuals are given.

**Literature.** Nakayama et al. [13] use V0 = 10 eV (C-004).

**Alternatives.** kz broadening at this photon energy mixes Γ and A planes; [13] sees both α-band branches at one photon energy.

**Standard practice.** A photon-energy scan fixes V0 (P-5).

**Strongest reading.** The measurement is probably nearer the A plane than the Γ plane, with kz uncertainty of a few tenths of 2π/c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e); C-004
- **Would settle it:** A photon-energy dependence, or a stated V0 with its source.
- **Summary:** The kz value needs an unstated inner potential near 12 eV, and the overlay does not discriminate A-H-L from Γ-K-M.

### A-04: Assignment of Cs and Sb terminations

**Claim (verbatim).** "the bright (dark) region with the excess spectral weight corresponds to the Cs (Sb) termination." (Sec. III, p. 3, Fig. 2(a))

**Internal evidence.** A sharp domain boundary is visible, and at K/H the spectrum at B is strongly reduced (Figs. 3, 7(c)). At Γ/A, 120 K, the -0.5 eV difference between A and B in Fig. 2(a) is small. No Cs 4d or Sb 4d core level is shown. Digitising the colour maps of Fig. 6(a) and 6(b), the V-band positions agree to within 20 meV (reading uncertainty about 30 meV).

**Literature.** Kato et al. [17] assign terminations from Sb 4d and Cs 4d core levels and find the Cs-terminated bands 30-90 meV deeper than the Sb-terminated ones (C-001). That shift is not evident in Fig. 6(a,b). [17] does report a valence difference (the α band splits into bands bottomed near 0.5 and 0.8 eV on Cs only), but does not propose a -0.5 eV shoulder as a termination marker.

**Alternatives.** Position B could be a region of intermediate Cs coverage, or a tilted or rougher facet; position A could be mixed within the beam history. Nothing shown excludes partial coverage.

**Standard practice.** Core-level spectra at each position (P-7).

**Strongest reading.** The cleave has two spectroscopically distinct regions, and the labels are plausibly right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), 3, 6(a,b); C-001
- **Would settle it:** Sb 4d and Cs 4d core-level maps of the same field of view.
- **Summary:** Two distinct surface regions are clear; which is Cs is inferred from one weak valence feature, with no core-level check.

### A-05: Cubic unit cell in the DFT

**Check.** The paper draws a hexagonal Brillouin zone and speaks of it throughout, so the word "cubic" is wrong. The plotted bands follow Γ-K-M and A-H-L, so the calculation itself appears to use the hexagonal cell. Spin-orbit coupling treatment is not stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1(a,b)
- **Would settle it:** State the space group and lattice constants used.
- **Summary:** CsV3Sb5 is hexagonal, as the paper's own Brillouin zone shows; "cubic" is a wording error.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
