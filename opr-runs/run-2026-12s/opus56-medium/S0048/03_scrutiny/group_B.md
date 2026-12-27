# Group B: Raman spectra of CrPS4

### B-01: nineteen modes seen

**Check.** Table S1 lists 19 modes, 11 of A and 8 of B symmetry. The count of 36 modes for a 12-atom cell is right. Reference [43] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table S1 lists 19 modes, consistent with the mode count for the cell.

### B-02: no symmetry change

**Check.** The stack in Fig. S4 shows no obvious extra line, and published diffraction shows smooth lattice parameters with no reported change of symmetry [C-001]. One caveat on A3 is given under B-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No extra line is evident and published diffraction reports no change of symmetry.

### B-03: deviation from anharmonic behaviour below 130 K

**Claim (verbatim).** "The fit matches well up to 130 K, while a significant deviation from the anharmonic behaviour is observed below ~130 K, along with a sudden change at TN (40 K)." (Sec. 3B, p. 5, Figs 2, S5)

**Internal evidence.** Every deviation is measured against a drawn curve said to be Eq. 1. For several modes it is not. Eq. 1 with ω set to the mode frequency fixes the ratio r = [ω(0)-ω(120 K)]/[ω(0)-ω(300 K)]. For B1 (85.9 cm-1) r = 0.33, for B3 0.29, for B2 0.32. The drawn curves give 0.01, 0.04 and 0.07. They stay flat to about 100 K, which Eq. 1 allows only if ω is about 670 to 1400 cm-1. The A2, A3, A9 and B6 curves agree with Eq. 1. No fit parameter or range is given. Some anomalies do not need a curve. B1 falls from 85.98 to 85.59 cm-1 and B3 from 156.67 to 156.03 cm-1 between 100 and 4 K, and anharmonicity can only raise them. A3 rises by about 4 cm-1 above its curve. Residuals of the nine modes in Fig. S5 above 120 K move together (mean pair correlation 0.6), which points to shared axis offsets of 0.05 to 0.1 cm-1. Relative to their curves, all nine step up together by 0.05 to 0.09 cm-1 from 120 to 100 K. No calibration line is described.

**Literature.** The cited model has the form of Eq. 1 at low order; its abstract also reports a need for four-phonon terms at high temperature [C-010].

**Alternatives.** Thermal expansion of a crystal with an anomalous b axis shifts modes without any spin term. A spectral offset between runs explains part of the smallest anomalies. The paper excludes neither.

**Standard practice.** A calibration line in each spectrum, fit parameters, and curves that follow the stated equation (P-2, P-3). The claim needs all three.

**Strongest reading.** B1, B3 and A3 (and A6 and A11 in Fig. S6) behave anomalously well above TN, starting between about 90 and 120 K. For the modes with deviations of 0.2 cm-1 or less nothing firm can be said.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1, p. 5; paper: Fig. 2(a,b), p. 7; paper: Fig. S5, p. 21
- **Would settle it:** Refit with Eq. 1 at the true mode frequencies, stating range and parameters, on a calibrated wavenumber axis.
- **Summary:** Several modes are anomalous below about 100 K, but the baselines drawn for B1, B2 and B3 are not Eq. 1, so onset and size are uncertain.

### B-04: only CrS6 modes respond at T*

**Claim (verbatim).** "only phonon modes involving CrS6 octahedral vibration showed strong changes at T*, which directly indicates strong spin-lattice coupling" (Sec. 5, p. 14)

**Internal evidence.** The paper's own figures disagree. The caption of Fig. S5 says its nine modes show "anomalies at T*~120 K", and A4, B5 and A10 are among them. Table S1 assigns A4 and B5 to in-plane P-S motion and A10 to PS4 tetrahedra breathing. In Fig. S5 all three leave their curves below about 100 K, by about -0.15 cm-1 near 60 K. The deviation of B4, offered as a CrS6 mode, is the same size (about -0.18 cm-1, Fig. S6), so neither group is "strong" while the other is not. The A4 and B5 curves are flatter than Eq. 1 allows; the correct form would lie higher at low temperature and enlarge their deviation. In Table 1 the coupling of A4 (0.11) is above that of B1 (0.105) and B4 (0.06), and A10 (0.07) is above B4. Conversely A5, B6 and A7, assigned to Cr-S motion, depart by 0.2 cm-1 or less and return to their curves at low temperature. The main text contrasts four CrS6 modes with A8 and A9 only.

**Literature.** The abstract of [28] reports that a nominally non-magnetic P-S rocking mode is anomalous with temperature and coupled to Cr-S-Cr exchange [C-009]. That also argues against a clean division.

**Alternatives.** A shared spectral offset (see B-03) would give all modes a similar small deviation whatever their atomic character.

**Standard practice.** A test over all 19 modes with a stated threshold (P-5) is needed, because the claim is about "only".

**Strongest reading.** The largest anomalies above TN are in modes with Cr-S character (A3, B3, B1, A6); A8 and A9 change mainly at TN. Exclusivity fails.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5, p. 21; paper: Table S1, pp. 19-20; paper: Table 1, p. 9; C-009
- **Would settle it:** A table of deviation at 60 K with uncertainty for all 19 modes beside the computed Cr-S and P-S weight of each.
- **Summary:** Fig. S5 and Table 1 show P-S modes A4, B5 and A10 deviating as much as the CrS6 mode B4, while Cr-S modes A5, B6 and A7 barely deviate.

### B-05: local lattice distortion at T*

**Claim (verbatim).** "concomitant with local lattice distortion" (Abstract, p. 1; Sec. 3B, p. 5; Sec. 5, p. 14)

**Internal evidence.** No bond length, angle or refined structure is given at any temperature. The distortion is inferred from which modes deviate (B-04, contradicted) and from X-ray absorption (C-05, not established).

**Literature.** [29] finds a minimum of the average b axis at 140 K [C-001]. That is a lattice anomaly near T*, on powder, for the average cell. The source does not report an octahedral distortion.

**Alternatives.** Smooth anisotropic thermal expansion would shift the modes and give the minimum in b without a distortion setting in at T*. The paper argues that b tracks the Cr-Cr distance and so the octahedra (p. 14). Ordinary expansion also changes that distance, so this does not show a distortion that sets in at T*.

**Standard practice.** Single-crystal refinement, EXAFS or pair distribution data through 120 K. The claim needs one of them.

**Strongest reading.** The average lattice behaves anomalously near T*. A local distortion of the CrS6 octahedra is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 5, p. 14; C-001
- **Would settle it:** Cr-S distances and S-Cr-S angles from 40 to 200 K by single-crystal diffraction or Cr K-edge EXAFS.
- **Summary:** Published diffraction shows an average b-axis anomaly near T*, but no measurement here or cited shows a local CrS6 distortion.

### B-06: linewidth anomalies at T*

**Claim (verbatim).** "The linewidth of Raman modes related to CrS6 octahedral vibrations also showed deviations from anharmonic behaviour (Figure 3) at T*." (Sec. 3B, p. 6, Fig. 3)

**Internal evidence.** B1 and B3 lie above their curves by up to 0.2 cm-1 below about 100 K and B4 lies below. The widths reach 0.56 (B1), 0.66 (B4), 0.75 (B3) and 0.8 cm-1 (A3), all under the stated resolution of about 1 cm-1 (p. 3). Instrument broadening was not mentioned. Eq. 2 as printed fixes FWHM(300 K)/FWHM(0) at 9.9 for B1 and 5.4 for B3, but the drawn curves give 2.6 for both, so a constant term was used and not stated. For A3 the width is the same in runs of points at 25 to 35, 40 to 45 and 50 to 60 K, with an error bar on only some, which looks like a parameter held fixed; the text does not say.

**Literature.** [29] also finds the line near 184.5 cm-1 broadening strongly above TN and vanishing around 150 K [C-001], so a strong width change in this mode is independently seen.

**Alternatives.** Resolution-limited widths, fixed parameters and overlap of A3 with a neighbour would all bend these curves.

**Standard practice.** Deconvolve the instrument function and state fixed parameters (P-3).

**Strongest reading.** B1, B3 and B4 widths leave their curves by 0.1 to 0.3 cm-1 below about 100 K, and A3 narrows strongly on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, p. 8; paper: Sec. 2, p. 3; paper: Eq. 2, p. 5
- **Would settle it:** Voigt fits with a measured instrument function and a list of fixed parameters.
- **Summary:** Deviations are visible, but the low-temperature widths are below the stated resolution and the drawn curves are not Eq. 2 as printed.

### B-07: spin-phonon coupling constants

**Claim (verbatim).** "We calculated the spin-phonon coupling constant and listed it in Table 1 for each Raman mode" (Sec. 3B, p. 6, Table 1, Fig. S6)

**Internal evidence.** Eq. 3 uses φ = 1-(T/TN)^γ, which is zero at TN = 38 to 40 K. The fitted curves in Fig. S6 reach zero at 100 K for B1, B3, A3, B4, A6 and A11 and near 50 K for A8 and A9. A quantity called TN was therefore set to 100 or 50 K without comment, so constants in one table come from different ordering temperatures. Half of the plotted values do not follow from the figure either. |λ| = |Δω(T→0)|/S² with S² = 2.25, so the value at 4 K sets a minimum. The minimum is 0.14 for B1 (listed 0.105), 1.8 for A3 (1.375), 0.08 for B4 (0.06) and 0.97 for A11 (0.75), each about a quarter above the list. B3 and A8 are about 10% above it; A6 and A9 are compatible. No units, uncertainties or γ are given, and 12 of 19 modes are listed. The legend "anharmonic fit-exp. data" has the opposite sign to what is plotted.

**Literature.** The mean-field form describes order below the ordering temperature; the abstract of [50] applies it near the ordering temperature of Cr2O3 [C-011].

**Alternatives.** The deviations inherit the baseline problem of B-03, so B1, B2 and B3 constants would change on refitting.

**Standard practice.** Above TN the deviation should be compared with a measured or computed spin correlation function (P-4). That is needed here because the paper is about T > TN.

**Strongest reading.** A3 has the largest deviation, of order 4 cm-1. The tabulated constants cannot be reproduced.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 3, p. 6; paper: Table 1, p. 9; paper: Fig. S6, p. 21
- **Would settle it:** γ, the ordering temperature used, units and uncertainty for each mode, and a plot of Δω against the correlations measured in [59].
- **Summary:** Fig. S6 fits the order parameter with ordering temperatures of 100 or 50 K instead of TN, and four of the eight plotted constants are below the minimum their amplitudes allow.

### B-08: A3 breathing mode couples most strongly

**Claim (verbatim).** "The largest value of spin-phonon coupling is also observed for the CrS6 octahedral breathing vibration (A3) Raman mode" (Sec. 5, p. 15; Table 1; conclusion)

**Internal evidence.** A3 moves from 177.7 to 186.7 cm-1 on cooling and sits about 4 cm-1 above its curve at 4 K. The next largest deviation is about 2 cm-1 (A11). The ranking therefore survives any refit. Table S1 calls A3 "In-plane Cr-S breathing" and gives "Cr-S octahedra breathing" to A5, B6 and A6, of which A5 and B6 hardly deviate.

**Literature.** [29] independently finds its line at 184.5 cm-1 to be the most affected, and structural change alone does not reproduce it [C-001]. It also reports that this line vanishes around 150 K. The broad 177 cm-1 feature followed here to 300 K, with a width near 9 cm-1, may not be the same mode.

**Alternatives.** Following two different features as one mode would enlarge the shift.

**Standard practice.** Polarised spectra through 100 to 200 K to show continuity.

**Strongest reading.** The line near 185 cm-1 is the most strongly affected by magnetic order. That octahedral breathing in general couples most is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, p. 9; paper: Table S1, pp. 19-20; C-001
- **Would settle it:** Polarised spectra of the 170 to 190 cm-1 region every 10 K from 80 to 200 K.
- **Summary:** A3 clearly shifts most and [29] agrees, but other octahedral breathing modes barely respond and continuity of A3 above 150 K is unproven.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
