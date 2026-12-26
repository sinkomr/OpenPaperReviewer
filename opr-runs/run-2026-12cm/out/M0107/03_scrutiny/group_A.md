# Phase 3: Group A, Identification and isolation

### A-01: Single GQDs isolated on hBN

**Claim (verbatim).** "it is possible to isolate single graphene quantum dots … at the surface of hexagonal Boron Nitride" (Abstract; p. 4)

**Internal evidence.** g2(0) = 0.2 (300 K) and 0.3 (12 K) lie below 0.5 (Figs. 1, 3). The 25-fold more concentrated deposit gives g2(0) ≈ 0.9 (Fig. S10), as expected for clusters. No background correction is claimed.

**Literature.** No outside source needed.

**Alternatives.** Another single emitter (hBN defect, impurity) would also antibunch. The room-temperature spectra of Fig. 1(b) match the solution spectrum (ZPL near 666 nm, sideband near 727 nm), and the THF-only control shows no stable emitter of this kind (SI p. 18).

**Standard practice.** One or two g2 traces are shown (P-8); enough for an existence claim, not for the statistics (see D-01). In Fig. 1(b) the baseline at tens of ns is about 1.9, so the normalisation matters; normalising to long delays only lowers g2(0).

**Strongest reading.** Some diffraction-limited spots are single C114 GQDs on hBN.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b) inset; paper: Fig. 3 inset; paper: Fig. S10
- **Summary:** Antibunching with g2(0) of 0.2 and 0.3 on example spots, with a concentration control.

### A-02: High quantum yield and dipole moment

**Claim (verbatim).** "quantum emitters with high fluorescence quantum yield and dipole moment" (Abstract)

**Internal evidence.** Fig. S1c gives QY ~97 % in THF. No dipole moment value or measurement appears; Fig. S8 shows polarisation dependence only.

**Literature.** Ref 16 reports QY up to 94 % for this family (for C96) [C-002].

**Alternatives.** None needed for a property of the molecule in solution.

**Standard practice.** A value with its source would be expected (P-2).

**Strongest reading.** The molecule has high quantum yield in solution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1c; C-002
- **Would settle it:** Quote the calculated or measured transition dipole with its source.
- **Summary:** Solution quantum yield is shown; no dipole moment is measured or quoted.

### A-03: An individual molecule shown

**Check.** g2(0)=0.2 together with a matching spectrum on the green-circled spot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Summary:** g2(0)=0.2 together with a matching spectrum on the green-circled spot.

### A-04: Quantum yield preserved on hBN

**Claim (verbatim).** "These measurements indicate that the high fluorescence quantum yield observed in solution is preserved for a single GQD on the hBN surface." (pp. 4-5)

**Internal evidence.** The evidence is a mean ZPL of 665 nm and a mean lifetime of 2.47 ns (n = 49). QY = τ/τ_rad. Equal τ implies equal QY only if τ_rad is unchanged.

**Literature.** Ref 23, from overlapping authors, estimates a radiative lifetime that changes with refractive index and uses it to argue QY [C-001]; the present paper makes no such estimate for hBN.

**Alternatives.** τ_rad on hBN/SiO2/Si differs from that in THF (dielectric environment, interference near the substrate), so a similar τ is compatible with a radiative rate and a non-radiative rate that both changed. Flake thickness is not given, so the size of the change cannot be estimated.

**Standard practice.** A QY claim would normally use saturated count rate with known collection efficiency, or lifetime against a calculated local density of states (P-2, P-5).

**Strongest reading.** Lifetimes on hBN show no sign of strong added quenching, and single dots are bright; the quantum yield itself is not measured.

*Severity note.* Worded as "indicate" (pp. 4-5); the lifetimes of Fig. 6(c) show no shortening, and the conclusion (p. 9) claims isolation and investigation, not a preserved yield. A caveat suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: Fig. 6(c); paper: Fig. S1(d)
- **Would settle it:** Saturation count rates with calibrated collection efficiency, or τ_rad calculated for the measured flake thicknesses.
- **Summary:** An unshortened lifetime argues against strong quenching but does not fix the quantum yield.

### A-05: 655 nm selection filter

**Claim (verbatim).** "To ensure the fidelity of our C114 tBu10 assignments, we established a strict spectral filter, selecting only emitters with ZPL positions above 655 nm." (SI p. 18)

**Internal evidence.** Fig. 6(a) has one count in the 650-652 nm bin; Fig. 6(b) has two counts in 652-654 nm. These bins lie wholly below 655 nm (eight more 12 K counts are in 654-656 nm). The histogram totals equal the stated 75 and 132.

**Literature.** None.

**Alternatives.** A different filter may apply to the histograms than to other analyses; the paper does not say.

**Standard practice.** Filters should be stated and applied uniformly (P-4).

**Strongest reading.** A filter near 655 nm may have been applied to some data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(a); paper: Fig. 6(b)
- **Would settle it:** State the filter actually applied to each histogram and replot.
- **Summary:** Both histograms contain emitters below 655 nm.

### A-06: Controls separate GQDs from background

**Claim (verbatim).** "All the ZPL-like lines are located below 654 nm and the shape is still very different from those of GQDs at low T." (SI p. 18)

**Internal evidence.** In Fig. S7(c) one control spectrum has a line near 652 ± 3 nm and a second band near 715-725 nm, about 0.17-0.19 eV lower. That is below 654 nm, but the shape resembles a ZPL with a vibronic replica. The most populated 12 K GQD bin is 656-658 nm (23 of 132), a few nm away. No number of control spots, area scanned or density comparison is given.

**Literature.** GQD low-energy and C=C modes in other hosts are shown in ref 23 [C-001].

**Alternatives.** Impurity or hBN-defect emitters with ZPL slightly above 654 nm would pass the filter.

**Standard practice.** Controls should be quantified: spots per area with and without GQDs at the same settings, and the wavelength distribution of control emitters (P-3, P-4).

**Strongest reading.** Background emitters are sparser and mostly bluer than the GQD population.

*Severity note.* The maps (Fig. S7a against Fig. 3a) suggest the background is much sparser, but the control map carries no temperature, count or ZPL distribution, so the 12 K population still needs this evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S7(c); paper: Fig. 6(b); C-001
- **Would settle it:** Control-flake ZPL histogram at 12 K with the same area, power and selection as the GQD flakes.
- **Summary:** A control line near 652 nm with a replica near 720 nm sits next to the 12 K population peak; no control counts are given.

### A-07: Low-energy sidebands as fingerprint

**Claim (verbatim).** "The sidebands at low energy (near the ZPL) are fingerprints that allow to distinguish GQD from other emitters on the surface." (p. 6)

**Internal evidence.** The paper lists ∼14.5 and ∼29 meV replicas and 159, 169 meV sidebands. It shows no comparison with other emitters' low-energy structure.

**Literature.** Ref 23 shows C114 modes near 14.5 and 26 meV matching between polystyrene and a nanoparticle host at 12 K [C-001]. Wigger et al. fit room-temperature hBN colour-centre spectra with low-energy components at 14 and 30 meV, and report LO sidebands near 165 and 195 meV [C-003]; these are fit components of broad lines, not resolved replicas, and the LO energies differ from 159 and 169 meV.

**Alternatives.** An hBN emitter with coupling to low-energy modes. The sharp resolved lines of Fig. 3(b) and the unlike shapes of the control spectra (Fig. S7c) make this less likely.

**Standard practice.** An identification test should quantify what separates the two classes: mode energies with uncertainties, linewidths, weights, lifetime (P-11).

**Strongest reading.** The resolved low-energy lines are those expected of C114 and are not seen in the plotted control spectra; that they exclude all other emitters is not shown.

*Severity note.* Fig. 3(b) with ref 23 (p. 6) and the control shapes (SI p. 18, Fig. S7c) answer the main objection. Isolation and diversity rest on antibunching and spectra, not on this sentence alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; paper: Fig. 3(b); paper: Fig. S7(c); C-001; C-003
- **Would settle it:** Quantitative comparison of low-energy mode energies and weights for GQD spots and control-flake emitters.
- **Summary:** The lines match C114 modes; their power to exclude other emitters is not quantified.

### A-08: No single GQDs on perovskite

**Check.** Ref 22 reports clusters and no antibunching on MAPbBr3 (for a C96 GQD).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Ref 22 reports clusters and no antibunching on MAPbBr3 (for a C96 GQD).

### A-09: Instability on SiO2

**Check.** Fig. S3 shows blinking and loss of signal on SiO2; only two traces are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Fig. S3 shows blinking and loss of signal on SiO2; only two traces are shown.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-06, A-07
- Registry changes made in this phase: none
