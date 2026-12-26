# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2Pb0.8Sr2CaCu2O8+δ"

| | |
|---|---|
| Paper | arXiv:2611.04815, version v1 (preprint, 3 November 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified for a controlled comparison: only the seven core checklist cards were used; the technique and claim checklist cards were removed) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Josephson scanning tunneling spectroscopy on a Pb-doped Bi2212 crystal at 1.6 K with a superconducting Pb tip. It shows that the zero-bias conductance grows as the square of the junction conductance, which fits phase-diffusive Josephson tunneling (B-03), and that at fixed set-point it is large above the oxygen sites and small above the Cu sites and along the diagonals of the Cu lattice (C-01). A tight-binding and Wannier calculation of the critical current, built on an earlier proposal [38], gives the same zeros and maxima (D-07), and the paper concludes that the pattern is complementary evidence for a sign-changing order parameter (D-08). The scaling and the observed modulation hold up well in the data shown, and the symmetry argument behind the calculation is sound. What is not established is the strength of the interpretation. The agreement between map and calculation is made in words, with incomplete inputs and with features the model does not reproduce (the floor at Cu sites and the unequal O sites). The paper does not say that [38] had already predicted this pattern from symmetry and found it independent of tip and Wannier details. It shows no control that would rule out a tip or geometry origin, and no repeat with another tip or area. The most important reason is the last: the one control in the literature that would turn "consistent with" into "shows how" exists in two related works [32, 46] but not in this paper.

**In plain language.** The authors scan a superconducting lead tip over a copper-oxide superconductor and measure a small current that flows without a voltage, carried by pairs of electrons. The current is strongest over oxygen atoms and almost vanishes over copper atoms, which is what theory expects if the pairing changes sign between the two directions in the crystal. The measurement is clear and the theory matches the locations of the strong and weak spots. But the match is made by eye, the same pattern had been predicted before, and the paper does not show that a conventional superconductor looks different with the same tip. So the result is supportive, not decisive.

## 2. What the paper establishes

- **The junction is a phase-diffusive Josephson junction at these set-points (B-01 to B-06; headline B-03).** The zero-bias peak rises monotonically with set-point current (B-01). Digitizing Fig. 1(d), I find g0 ∝ (1/R_J)^2.06 over a factor 225 in 1/R_J², close to the Ivanchenko-Zil'berman form that the opened reference [31] gives (B-02, B-04, B-05). With the tip gap of 1.4 meV at 1.6 K, my estimate of E_J/k_BT is 0.01 to 0.16 across the set-points, which supports the hedged wording of the paper (B-03). The y axis unit is wrong (µS for nS; see section 4).
- **The intra-unit-cell modulation is present in the map shown (C-01, C-02, C-04, C-07; headline C-01).** Sampling the map at the overlay sites, I read a mean g0 of about 8.0 nS at the O sites on horizontal bonds, 4.3 nS at the O sites on vertical bonds, 3.1 nS at plaquette centres and 2.5 nS at Cu sites (my readings, approximate). All twelve horizontal-bond O sites exceed the largest Cu value. Profiles along the Cu-O-Cu path and the diagonals show the same contrast, with the diagonals weaker (C-02, C-04, C-07). The "predominantly" in the paper is justified.
- **The calculation follows the cited theory and the symmetry argument is sound (D-01 to D-06).** The interference between opposite-sign pairing amplitudes, the form of Eq. (1), the zeros at Cu sites and on the diagonals for a symmetric junction, and the parameters (19 meV gap, 1.4 meV tip gap, 1.6 K, 5 Å tip height) are consistent with [38] and with the experiment, including the 19 + 1.4 = 20.4 meV that matches the observed peaks (A-05, D-06).
- **Methods and sample are standard (A-01 to A-06).** Cleaving in vacuum, Pb tips with a gap edge at 1.4 mV, and a Pb-doped crystal chosen to suppress the supermodulation are conventional and supported by [40] and [42] (A-02, A-03, A-04). The sample is a superconducting region, with the caveat that the Tc and doping are not given (A-06).
- **The literature statements are accurate (E-01 to E-08, E-11, E-12).** The d-wave background, the phase-sensitive and twisted-junction experiments, the penetration depth, ARPES and STM statements, and the JSTM precedents match their sources, many at abstract level only (see section 6). The wording is hedged where the evidence calls for it ("relatively unexplored", "consistent with"; E-10, E-11), and the note added on the independent study [46] is accurate (E-12). The parts of A-02, E-03 and E-06 that rest on [39], [18], [25] and [27] are unverified (records only), and B-03 to B-06 cite [43], which could not be reached, alongside [31], on which the review's check rests.

## 3. Main problems

### 3.1 Critical

None. No claim is Contradicted, and the one Unsupported claim (C-05) is Minor.

### 3.2 Major

**D-07: "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern" (Partially Supported, Major, confidence Medium; headline).**

- *What is wrong.* The comparison between Fig. 4 and Figs. 2 and 3 is made in words only. What matches is what symmetry fixes: zero at Cu sites and on the diagonals, maxima near O. The agreement does not depend on the ingredients that the abstract names: [38], which I read in full, computed this pattern with a single-layer model and states that it does not depend on the particulars of the s-wave tip or on the Wannier function [C-001]. Three differences are not discussed: |Ic| is plotted where g0 ∝ Ic² is measured (B-05); the calculation is fourfold symmetric while the measured ratio of the two O sites is about 1.9; and the calculation is zero at Cu where the data keep a floor of about 2.5 nS (C-01, C-05). The inputs are incomplete (doping, the parameter set from [44], chemical potential, mesh), so Fig. 4 cannot be reproduced (D-02).
- *Evidence.* Paper: Figs. 2 and 4, pp. 4-5. Outside: [38] (full text; C-001) and [32] (full text; C-004), which shows an s-wave contrast calculation.
- *What would resolve it.* An overlay of the calculated |Ic|² on the measured profiles with the parameters and doping stated, together with the same calculation for a same-sign state and for a single layer.

**D-08: "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates" (Partially Supported, Major, confidence Medium; headline).**

- *What is wrong.* The pattern is consistent with d-wave symmetry, and "complementary evidence" is a modest wording that the data support. "Reveal how" asks for more: JSTM measures |Ic|, so the sign change is inferred from the nodal pattern, not observed, and any state that changes sign under a 90 degree rotation gives the same zeros. The paper shows no s-wave control with the same tip, no repeat with a second tip or area, no I-V curve and no site statistics. Its own related work treats the control as necessary ([32] runs it on NbSe2), and [46] finds the modulation absent on s-wave Pb/Si(111) and relatively uniform maps on bulk Fe(Te,Se), but this paper does not use either. A small s-wave admixture or an asymmetric tip would produce the Cu floor and the unequal O sites, and none of these is tested (C-05).
- *Evidence.* Paper: Figs. 2-4; absence of a control, of tip and area counts and of an I-V curve. Outside: [38] (C-001), [46] (C-003) and [32] (C-004), all read in full.
- *What would resolve it.* The same Pb tip on an s-wave surface (the Pb films used to make the tips would do) giving a uniform map, and a quantitative |Ic|² comparison.

**A related attribution point (affects D-07, D-08, E-09 and E-10, with no separate verdict).** The paper states the interference mechanism with a citation to [38] (D-01, Supported), but it does not say that [38] predicted the O maximum and the Cu and diagonal zeros before this experiment, nor that [38] states that only |Ic| is measurable. E-09 is Partially Supported (Minor) for this reason and for citing [36], an s-wave study, among the works on unconventional superconductors. E-10 ("relatively unexplored") is Supported with hedged wording for the experiment, since [46] reports the same pattern contemporaneously.

## 4. Minor and cosmetic points

- **C-05 (Unsupported, Minor).** The finite conductance along the diagonals and at Cu sites "may be attributed to a residual quasiparticle tunneling background", and no test of this is shown. A clean BCS tip gives at most about 0.9 nS at 85 nA by my estimate, against 1 to 4.7 nS observed, so tip subgap states, an asymmetric tip or an s-wave component would have to be excluded. The set-point dependence at a Cu site would tell these apart.
- **C-03 and C-08 (Partially Supported, Minor).** "Systematic" and "reproducible across multiple lattice periods" rest on one field of about three periods, one tip and one area. Along path B the contrast is 1.9 times lower, and 4 of 12 vertical-bond O sites fall within the Cu range.
- **C-06 (Partially Supported, Minor).** Of the four O spectra in Fig. 3(a), two (O-2, O-3) show a pronounced peak and two show weak bumps. The selection rule is not stated.
- **The unit on the y axis of Fig. 1(d) is wrong (B-02).** It is labelled µS with values up to about 38; it must be nS. At 85 nA the fit line gives 12.5 nS, equal to the colour-bar maximum of Fig. 2(b), and in µS the value would be about 7.6 times the junction conductance at 0.2 MΩ.
- **Lateral scale (C-07, methods topic 4).** The Cu-Cu spacing is 3.83 Å in the Fig. 4 caption, about 3.6 Å on the Fig. 2(c) axis and about 3.3 Å by the 2 Å scale bar of Fig. 2(a,b) (my readings, about 0.2 Å). It is also not stated whether Fig. 3(c-e) and Fig. 2(c) are one dataset or two.
- **Sample characterization (A-01, A-02, A-06).** Tc, doping, measured composition, and the numbers of crystals, tips and areas are not given. [42] reports a measured Pb content of 0.58 for a nominal 0.8 and overdoped Tc of 81 to 84 K, and Pb on Sr sites, so the formula in the title is probably nominal.
- **Map construction (methods topic 2).** The feedback state during the map, the modulation, the pixel size, any smoothing and the registry rule for Cu versus O are not stated; the topography maxima sit at the Cu overlay positions, so if the feedback stayed off during the map the tip-sample distance effect would raise g0 above Cu, the opposite of what is observed. The gap therefore understates the contrast, if anything.
- **Position of the spectral series (B-01).** The position at which Fig. 1(c,d) was recorded is not given, so the scaling is shown at one site only, and not at a Cu or diagonal site (B-06).
- **No data or code statement and no supplementary material (methods topic 8).**

## 5. Concerns raised at intake

None (standard review).

## 6. References

- **Full text read (in whole, or in the relevant passages for [34]) and supporting their use:** [31] (Naaman et al., B-04, B-05), [38] (Choubey and Hirschfeld, D-01, D-03, D-05), [32] (same group, FeSe; E-07), [42] (A-02, A-06), [34] (A-03, E-08), [44] (D-02; Table 1 values not read), [45] (D-02; a single-plane framework) and [46] (C-01, D-08, E-12). [38] and [46] bear most on the interpretation, and [38] also predicted the pattern.
- **Full text read, with a limit on the use:** [36] is an s-wave study cited for unconventional pairing (E-09). The long version of [33], which the paper does not cite, says that the Pb-tip experiment relies on coupling to the s-wave component (C-05, D-08).
- **Read at abstract level only:** [6], [14] to [17], [19], [20] to [24], [26], [28], [29], [30], [35], [37], [40], [41]. They support the statements they are cited for as far as an abstract allows (E-01 to E-06, E-08, E-09).
- **Not read beyond a record:** [18], [25], [27] and [39] (bibliographic record only). **Not reached:** [43] (Ivanchenko and Zil'berman, 1969); B-03 to B-06 rest on [31] for this point. Statements that rest on these sources stay marked as unverified.
- [32] and [46] are unrefereed preprints; the first is by the same group as the paper.

## 7. Methods

1. **Zero-bias peak and junction regime (B-01 to B-06).** The 1/R_J² scaling is clean over a factor of 15 in conductance and fits the phase-diffusive picture, but there is no I-V curve, temperature or field dependence, and the scaling was done at one position.
2. **Map construction (C-01 to C-08).** Mode, modulation, pixel size, smoothing and the registry rule are not stated. [45] and [46] show why they matter.
3. **Controls (C-05, D-07, D-08).** No s-wave control, no second tip, no test of the residual conductance. The generic-artefact question is answered in [32] and [46], not here.
4. **Calibration and units.** The µS label and the lateral scale are inconsistent between figures. No conclusion depends on either.
5. **Processing and selection.** Raw g0 is used, with spectra offset for clarity. Paths and sites in Fig. 3 are selected, and the sampling of the whole map shows a wider spread than the selected paths.
6. **Statistics and replication.** No uncertainties and no counts of crystals, tips or maps; the site-to-site spread in the single map is about 30 percent among the horizontal-bond O sites.
7. **The calculation (D-02 to D-07).** Follows [38]; incomplete parameters; |Ic| plotted where Ic² is measured; the O sites treated alike.
8. **Availability.** No statement on data or code, and no supplementary material.

Sound practice, as the paper shows it: the junction is characterized across a factor of 15 in conductance before maps are taken; the raw zero-bias conductance is mapped with no background subtracted; axes and scale bars are given on all figures; the model parameters stated (gaps, temperature, tip height) are consistent between experiment and calculation; and the note added discloses an independent study.

## 8. What would settle the open questions

1. **A control on an s-wave surface with the same tip** (for example the Pb film), giving a uniform map, and the same maps with a second tip and a second area. This is the smallest set that would turn D-08 from consistent-with to demonstrated.
2. **A quantitative comparison for D-07:** the calculated |Ic|² overlaid on the measured profiles, with the doping and the tight-binding and Wannier parameters stated, and a same-sign and a single-layer calculation for contrast.
3. **Site statistics:** mean g0 and spread by site type (Cu, the two O types, plaquette centres, diagonals) over more than one field, with the registry rule (C-01, C-03, C-06, C-08).
4. **A check on the floor (C-05):** g0 against set-point current at a Cu site and a diagonal site, and an I-V curve and a temperature dependence at a strong site (B-03, B-06).
5. **Disclosures:** Tc, doping and measured composition; the map mode, modulation, pixel size and smoothing; the lateral calibration; the corrected unit in Fig. 1(d); a data and code statement.
6. **An account of [38] and [46]:** that the pattern was predicted in [38] and observed independently in [46] (E-09, E-10).

No finding is Critical, so there is no minimal set for the Critical level. Items 1 and 2 are the smallest set that would resolve the two Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: the g0 scaling is consistent with phase-diffusive Josephson tunneling | established (within the hedged wording; no I-V or temperature check) |
| C-01: g0 is large at O sites, small at Cu sites and on the diagonals | established for the field shown; generality across tips and areas not shown (C-03, C-08) |
| D-07: the calculation reproduces the observed spatial pattern | established in part (symmetry-fixed features only) |
| D-08: the results reveal how the sign-changing order parameter manifests itself | established in part ("complementary evidence" holds; "reveal how" is not shown) |
| E-01: d-wave pairing in cuprates is well established | established (abstract-level support) |
| E-10: JSTM for microscopic d-wave signatures in cuprates "remains relatively unexplored" | established (hedged wording; [38] predicted the pattern and [46] observed it at about the same time) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal handling and measurement conditions | 1 | Supported | — | Medium |
| A-02 | Pb substitution suppresses the supermodulation | 1 | Supported | — | Medium |
| A-03 | Superconducting Pb tips | 1 | Supported | — | Medium |
| A-04 | Tip gap of 1.4 meV | 1 | Supported | — | High |
| A-05 | Coherence peaks near plus and minus 20 meV | 1 | Supported | — | High |
| A-06 | Superconducting region, not pseudogap | 1 | Supported | — | Medium |
| B-01 | Zero-bias enhancement grows with junction conductance | 1 | Supported | — | High |
| B-02 | Linear dependence of g0 on 1/R_J squared | 2 | Supported | — | Medium |
| B-03 | Quadratic dependence consistent with phase-diffusive Josephson tunneling | 2 | Supported | — | Medium |
| B-04 | Phase fluctuations in STM junctions | 1 | Supported | — | High |
| B-05 | Ivanchenko-Zil'berman scaling of g0 | 1 | Supported | — | High |
| B-06 | Cooper-pair tunneling origin of the zero-bias enhancement | 2 | Supported | — | Medium |
| C-01 | Intra-unit-cell modulation: O sites enhanced, Cu sites and diagonals suppressed | 2 | Supported | — | Medium |
| C-02 | Profiles along A and B | 2 | Supported | — | Medium |
| C-03 | Systematic dependence over multiple unit cells | 2 | Partially Supported | Minor | Medium |
| C-04 | Diagonal profiles are weaker | 2 | Supported | — | Medium |
| C-05 | Diagonal floor attributed to quasiparticle background | 2 | Unsupported | Minor | Medium |
| C-06 | Site-resolved spectra at O and Cu sites | 2 | Partially Supported | Minor | Medium |
| C-07 | Line scan along A: maxima coincide with O sites | 2 | Supported | — | Medium |
| C-08 | Reproducible across multiple lattice periods (path B) | 2 | Partially Supported | Minor | Medium |
| D-01 | Interference of opposite-sign pairing amplitudes [38] | 1 | Supported | — | High |
| D-02 | Bilayer tight-binding model and Wannier tunneling amplitudes | 2 | Supported | — | Medium |
| D-03 | Critical current from the coherent pair-transfer amplitude | 1 | Supported | — | High |
| D-04 | Calculated LDOS and critical current | 2 | Supported | — | High |
| D-05 | Symmetry argument for the diagonal and Cu-site cancellation | 2 | Supported | — | High |
| D-06 | Calculation parameters | 1 | Supported | — | High |
| D-07 | Calculation reproduces the observed spatial pattern | 2 | Partially Supported | Major | Medium |
| D-08 | The results reveal how the sign-changing order parameter manifests itself | 2 | Partially Supported | Major | Medium |
| E-01 | d-wave pairing in cuprates is well established | 1 | Supported | — | Medium |
| E-02 | Phase-sensitive corner-junction and tricrystal experiments | 1 | Supported | — | Medium |
| E-03 | Twisted Bi2212 junctions give contrasting results near 45 degrees | 1 | Supported | — | Medium |
| E-04 | Penetration depth shows nodal quasiparticles | 1 | Supported | — | Medium |
| E-05 | ARPES shows an anisotropic gap | 1 | Supported | — | Medium |
| E-06 | STM and STS show a V-shaped density of states and QPI | 1 | Supported | — | Medium |
| E-07 | JSTM on monolayer FeSe [32] | 1 | Supported | — | High |
| E-08 | Pb tips and Bi2212 nanoflake tips on cuprates [33-35] | 1 | Supported | — | Medium |
| E-09 | Theory of JSTM [30, 36-38] | 1 | Partially Supported | Minor | Medium |
| E-10 | Relatively unexplored | 1 | Supported | — | Medium |
| E-11 | Conclusion: evidence consistent with d-wave pairing | 2 | Supported | — | Medium |
| E-12 | Note added on an independent study [46] | 1 | Supported | — | High |

Totals: 40 claims; 33 Supported, 6 Partially Supported, 1 Unsupported.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Choubey and P. J. Hirschfeld, Theory of Josephson scanning microscopy with s-wave tip on unconventional superconducting surface: application to... (doi:10.1103/PhysRevB.110.184519) | full_text | confirmed |
| C-002 | O. Naaman, W. Teizer and R. C. Dynes, Fluctuation Dominated Josephson Tunneling with a Scanning Tunneling Microscope, Phys. Rev. Lett. 87, 097004 (... (doi:10.1103/PhysRevLett.87.097004) | full_text | confirmed |
| C-003 | T. Wei, Y. Liu, W. Ren, Z. Liang, Z. Wang and J. Wang, Direct real-space imaging of sign-reversal superconducting state by scanning Josephson tunne... (arXiv:2610.38421) | full_text | confirmed |
| C-004 | R. Li, Y. Huo, J. Mei, M.-Q. Ren, M. Wang, Q. Wei, F. Yao, M. Zheng, Q. Qu, C. Ding, H. Yuan, Z. Chen, W.-Q. Chen, K. Jiang, Q.-K. Xue and Y.-J. Su... (arXiv:2610.34382) | full_text | confirmed |
| C-005 | C. Kendziora, S. B. Qadri and E. Skelton, Pb substitution in the Bi2Sr2CaCu2O8+δ high-Tc superconductor: Cation overdoping, Phys. Rev. B 56, 14717... (doi:10.1103/PhysRevB.56.14717) | abstract | confirmed |
| C-006 | P. Choubey, A. Kreisel, T. Berlijn, B. M. Andersen and P. J. Hirschfeld, Universality of scanning tunneling microscopy in cuprate superconductors,... (doi:10.1103/PhysRevB.96.174523) | full_text | confirmed |
| C-007 | H. Kimura, R. P. Barber Jr., S. Ono, Y. Ando and R. C. Dynes, Josephson scanning tunneling microscopy - a local and direct probe of the superconduc... (arXiv:0909.3112) | full_text | confirmed |
| C-008 | I. K. Drozdov, I. Pletikosić, C.-K. Kim, K. Fujita, G. D. Gu, J. C. S. Davis, P. D. Johnson, I. Božović and T. Valla, Phase diagram of Bi2Sr2CaCu2O... (doi:10.1038/s41467-018-07686-w) | full_text | confirmed |
| C-009 | H. Kimura, R. P. Barber Jr., S. Ono, Y. Ando and R. C. Dynes, Scanning Josephson Tunneling Microscopy of Single-Crystal Bi2Sr2CaCu2O8+δ with a Conv... (doi:10.1103/PhysRevLett.101.037002) | abstract | confirmed |
| C-010 | M. H. Hamidian, S. D. Edkins, S. H. Joo, A. Kostin, H. Eisaki, S. Uchida, M. J. Lawler, E.-A. Kim, A. P. Mackenzie, K. Fujita, J. Lee and J. C. S.... (doi:10.1038/nature17411) | full_text | confirmed |
| C-011 | S. H. Joo, J.-J. Kim, J. H. Yoo, M. S. Park, K. S. Lee, G. Gu and J. Lee, Cooper Pair Density of Bi2Sr2CaCu2O8+x in Atomic scale at 4.2 K, Nano Let... (doi:10.1021/acs.nanolett.8b04415) | abstract | confirmed |
| C-012 | M. Graham and D. K. Morr, Imaging the spatial form of a superconducting order parameter via Josephson scanning tunneling spectroscopy, Phys. Rev. B... (doi:10.1103/PhysRevB.96.184501) | full_text | confirmed |
| C-013 | M. Graham and D. K. Morr, Josephson Scanning Tunneling Spectroscopy in dx2-y2-Wave Superconductors: A Probe for the Nature of the Pseudogap in the... (doi:10.1103/PhysRevLett.123.017001) | abstract | confirmed |
| C-014 | J. Šmakov, I. Martin and A. V. Balatsky, Josephson scanning tunneling microscopy, Phys. Rev. B 64, 212506 (2001) (doi:10.1103/PhysRevB.64.212506) | abstract | confirmed |
| C-015 | I. Chong, Z. Hiroi, M. Izumi, J. Shimoyama, Y. Nakayama, K. Kishio, T. Terashima, Y. Bando and M. Takano, High Critical-Current Density in the Heav... (doi:10.1126/science.276.5313.770) | abstract | confirmed |
| C-016 | J. Liu, L. Zhao, Q. Gao, et al., Evolution of incommensurate superstructure and electronic structure with Pb substitution in (Bi2−xPbx)Sr2CaCu2O8+δ... (doi:10.1088/1674-1056/28/7/077403) | full_text | confirmed |
| C-017 | C. C. Tsuei and J. R. Kirtley, Pairing symmetry in cuprate superconductors, Rev. Mod. Phys. 72, 969 (2000) (doi:10.1103/RevModPhys.72.969) | abstract | confirmed |
| C-018 | D. A. Wollman, D. J. Van Harlingen, W. C. Lee, D. M. Ginsberg and A. J. Leggett, Experimental determination of the superconducting pairing state in... (doi:10.1103/PhysRevLett.71.2134) | abstract | confirmed |
| C-019 | C. C. Tsuei, J. R. Kirtley, C. C. Chi, L. S. Yu-Jahnes, A. Gupta, T. Shaw, J. Z. Sun and M. B. Ketchen, Pairing Symmetry and Flux Quantization in a... (doi:10.1103/PhysRevLett.73.593) | abstract | confirmed |
| C-020 | Y. Zhu, M. Liao, Q. Zhang, H.-Y. Xie, F. Meng, Y. Liu, Z. Bai, S. Ji, J. Zhang, K. Jiang, R. Zhong, J. Schneeloch, G. Gu, L. Gu, X. Ma, D. Zhang an... (doi:10.1103/PhysRevX.11.031011) | abstract | confirmed |
| C-021 | J. Lee, W. Lee, G.-Y. Kim, Y.-B. Choi, J. Park, S. Jang, G. Gu, S.-Y. Choi, G. Y. Cho, G.-H. Lee and H.-J. Lee, Twisted van der Waals Josephson Jun... (doi:10.1021/acs.nanolett.1c03906) | abstract | confirmed |
| C-022 | S. F. Zhao, X. Cui, P. A. Volkov, H. Yoo, S. Lee, J. A. Gardener, A. J. Akey, R. Engelke, Y. Ronen, R. Zhong, et al., Time-reversal symmetry breaki... (doi:10.1126/science.abl8371) | abstract | confirmed |
| C-023 | M. Martini, Y. Lee, T. Confalone, S. Shokri, C. N. Saggau, D. Wolf, G. Gu, K. Watanabe, T. Taniguchi, D. Montemurro, et al., Twisted cuprate van de... (doi:10.1016/j.mattod.2023.06.007) | metadata | unverified |
| C-024 | W. N. Hardy, D. A. Bonn, D. C. Morgan, R. Liang and K. Zhang, Precision measurements of the temperature dependence of λ in YBa2Cu3O6.95: Strong evi... (doi:10.1103/PhysRevLett.70.3999) | abstract | confirmed |
| C-025 | Z.-X. Shen, D. S. Dessau, B. O. Wells, D. M. King, W. E. Spicer, A. J. Arko, D. Marshall, L. W. Lombardo, A. Kapitulnik, P. Dickinson, S. Doniach,... (doi:10.1103/PhysRevLett.70.1553) | abstract | confirmed |
| C-026 | H. Ding, M. R. Norman, J. C. Campuzano, M. Randeria, A. F. Bellman, T. Yokoya, T. Takahashi, T. Mochiku and K. Kadowaki, Angle-resolved photoemissi... (doi:10.1103/PhysRevB.54.R9678) | abstract | confirmed |
| C-027 | A. Damascelli, Z. Hussain and Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) (doi:10.1103/RevModPhys.75.473) | abstract | confirmed |
| C-028 | E. W. Hudson, S. H. Pan, A. K. Gupta, K.-W. Ng and J. C. Davis, Atomic-Scale Quasi-Particle Scattering Resonances in Bi2Sr2CaCu2O8+δ, Science 285,... (doi:10.1126/science.285.5424.88) | abstract | confirmed |
| C-029 | J. E. Hoffman, K. McElroy, D.-H. Lee, K. M. Lang, H. Eisaki, S. Uchida and J. C. Davis, Imaging Quasiparticle Interference in Bi2Sr2CaCu2O8+δ, Scie... (doi:10.1126/science.1072640) | abstract | confirmed |
| C-030 | Ø. Fischer, M. Kugler, I. Maggio-Aprile, C. Berthod and C. Renner, Scanning tunneling spectroscopy of high-temperature superconductors, Rev. Mod. P... (doi:10.1103/RevModPhys.79.353) | abstract | confirmed |
| C-031 | S. H. Pan, E. W. Hudson, K. M. Lang, H. Eisaki, S. Uchida and J. C. Davis, Imaging the effects of individual zinc impurity atoms on superconductivi... (doi:10.1038/35001534) | metadata | unverified |
| C-032 | K. McElroy, R. W. Simmonds, J. E. Hoffman, D.-H. Lee, J. Orenstein, H. Eisaki, S. Uchida and J. C. Davis, Relating atomic-scale electronic phenomen... (doi:10.1038/nature01496) | metadata | unverified |
| C-033 | S. H. Pan, E. W. Hudson and J. C. Davis, Vacuum tunneling of superconducting quasiparticles from atomically sharp scanning tunneling microscope tip... (doi:10.1063/1.122654) | abstract | confirmed |
| C-034 | Y. M. Ivanchenko and L. A. Zil'berman, Sov. Phys. JETP 28, 1272 (1969) (no identifier) | none | unverified |
| C-035 | P. Fournier, A. Kapitulnik and A. F. Marshall, Growth and annealing of (Bi1-xPbx)2Sr2CaCu2O8+δ single crystals, Physica C 257, 291 (1996) (doi:10.1016/0921-4534(95)00671-0) | metadata | unverified |

## Appendix C: Limits of this review

- The paper has no supplementary material and no data; nothing could be checked against raw data. The figure readings in this review (digitized Fig. 1(d), the sampled map values, the lattice scale) come from the rendered figures and are approximate.
- [43] (Ivanchenko and Zil'berman, 1969) has no identifier and could not be reached; B-03 to B-06 rest on [31] for this point.
- [18], [25], [27] and [39] were confirmed as bibliographic records only, so the statements attached to them stay unverified (E-03, E-06, A-02). The records of [7] to [13] (a book and older theory papers cited in E-01) were not checked.
- Most of the background references in Group E were read at abstract level only, so the review confirms what they are cited for as far as an abstract allows, not the detail of their arguments.
- The values of Table 1 of [44] were not read, so the doping of the tight-binding parameters used in Fig. 4 could not be identified. The supplementary material of [38] was not opened. The supplementary section S11 of [46] was read, and the main text of each.
- The review ran in one agent and one context. No sub-agent was available, so Phase 7 was not done in a fresh context (see 07_verification.md).
- This review runs the method with the seven core checklist cards only; the technique and claim cards were removed on purpose for a controlled comparison, so checks that a technique card might have added are covered by the ad hoc items in Phase 1 only.
