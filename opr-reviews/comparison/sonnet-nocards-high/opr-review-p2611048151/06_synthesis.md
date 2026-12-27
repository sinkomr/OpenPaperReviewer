# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi$_{1.2}$Pb$_{0.8}$Sr$_2$CaCu$_2$O$_{8+δ}$"

| | |
|---|---|
| Paper | arXiv:2611.04815, version v1 (3 Nov 2026) |
| Notices on the paper | none found (arXiv landing page opened in this run) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test, core cards only |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: sources that were opened are listed in Appendix B; the original Ivanchenko–Zil'berman article [43] could not be found and several of the paper's background references were checked only at the record level.

## 1. Summary

The paper reports Josephson scanning tunneling spectroscopy on Pb-doped Bi2212 with a Pb tip at 1.6 K. A zero-bias peak that grows approximately as 1/R_J² is read as phase-diffusive Josephson tunneling; a single atomic-resolution map and two line scans show the zero-bias conductance peaking near sites assigned as oxygen and dropping at copper sites and along diagonals; and a bilayer d-wave calculation with Wannier tunneling amplitudes gives a qualitatively similar pattern, which the authors read as evidence for the sign-changing d-wave order parameter. The observations and the qualitative agreement with the calculation stand and are independently echoed by a concurrent study. What does not stand as written is the statement that the calculation "reproduces" the data and that the results "reveal how" the sign change manifests itself: the comparison is by eye, the measured quantity is blind to sign, no alternative state is calculated, and the calculation's inputs are not given. The most important reason is that the d-wave origin of the pattern is argued from symmetry, a point the cited prior theory already makes, rather than tested against a non-sign-changing alternative.

**In plain language.** The authors bring a superconducting tip very close to a cuprate surface and measure the tiny current of electron pairs that tunnels between them. The signal is strongest above the oxygen atoms and weakest above the copper atoms and along the diagonals of the square lattice, which is the pattern theory expects when the pairing changes sign between two directions, as it does in these materials. The measurement is convincing as an observation. It confirms the known pairing symmetry rather than discovering it, and the paper does not show what other pairing types would have produced.

## 2. What the paper establishes

- The zero-bias peak with a superconducting tip grows with junction conductance in a way consistent with Josephson tunneling in the phase-diffusive regime (B-01, B-02, B-04, B-05). This review's digitisation of Fig. 1d gives a power of about 1.8 in the conductance, and an estimate of the Josephson energy against kB T (about 0.16 or less) supports the regime (07_verification.md). The theory behind the scaling is correctly cited (B-03).
- g0 maps and line scans over one region of about 1.3 nm show maxima at positions assigned as O sites and minima at Cu positions, with a contrast of 2 to 4 (C-01, C-06, C-08, C-10), and a weak, peak-free response along the diagonals (C-03). An independent study with a different tip and baseline subtraction sees the same pattern (04_references/ref_46.md).
- The calculation, in the form of Eq. (1), follows the published theory [38]; its symmetry argument for diagonal nodal lines is sound (D-03, D-04, D-05, D-06). The statements about the Pb-doping, the tip gap, the Josephson-tunneling literature and the literature on the d-wave state are accurate (A-01, A-03, E-01 to E-08, E-11, E-12).

Done well: the paper's own figures allow the main checks (R_J from setpoints, line profiles, wide-bias spectra), the scaling test covers a factor of 15 in conductance with scatter near 3%, and the model and symmetry argument are laid out in a way a reader can follow.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright.

### 3.2 Major

**Calculation "reproduces" the observed pattern (D-07; Partially Supported, Major).** Fig. 4b and Fig. 2b share their main qualitative features, but there is no overlay, line cut or measure of agreement (Figs. 2b, 4b). The calculation gives Ic(r) while the paper states that g0 ∝ Ic² and plots g0; the experimental floor of about 2 nS (15 to 35% of the map maximum and path maxima) is absent from the calculation. No tight-binding parameters or doping are given (D-01, Cannot Evaluate) and the lower-layer weighting is not described, and no one-layer or other-symmetry calculation shows that the bilayer or the "realistic" matrix elements matter. The cited theory [38] states the pattern does not depend on such details, so the qualitative agreement is not in doubt. It would be resolved by line cuts of baseline-subtracted g0 against calculated Ic² for stated parameters, with one-layer and s-wave comparison calculations.

**The data "reveal how" the sign-changing order parameter manifests itself (D-08; Partially Supported, Major).** The measurement is of g0 ∝ Ic², which has no sign. The sign change is inferred from the symmetry of the pattern (maxima on bond centres, zeros on diagonals), which the cited theory predicted for d_{x²−y²} pairing [38]. No calculation or control measurement shows what an s-wave or extended-s state would give (P-29). The paper's own summary says "evidence consistent with", which is the supported reading. It would be resolved by an s-wave and extended-s calculation and a measurement on an s-wave surface with the same tip.

## 4. Minor and cosmetic points

- g0 is the raw zero-bias conductance. The inset of Fig. 1c shows a baseline of about 15 nS under a 38 nS peak, and the diagonal and Cu-site floor is about 2 nS. Whether the setpoint was re-established at each pixel is not stated (A-04, Minor). The concurrent study subtracts the ±140 µV conductance.
- The floor attributed to "residual quasiparticle tunneling background" is unsupported (C-04, Minor): thermally activated quasiparticle conductance for a 1.4 meV gap at 1.6 K is about 4×10⁻⁵, so another origin (sub-gap states or a residual Josephson term) must be considered.
- The registry of Cu and O positions is not described (A-05, Minor), and the Cu spacing read from Fig. 2c is about 7% below a = 0.383 nm.
- Reproducibility is shown within one field of view (C-02, C-07, Minor); the number of maps, tips and crystals is not stated. Along A the maxima differ by 1.8×, and the A and B paths differ by 1.5× on average, which is not discussed.
- Fig. 3a: two of four O spectra show a clear zero-bias peak and two a weak bump, so "pronounced" is generous (C-05, Minor).
- Fig. 1d is labelled in µS where the inset shows nS (B-04 note).
- Sample doping, Tc and measured composition are not given; the cited source for the Pb-doped crystals reports overdoped samples with Tc of 81 to 84 K and Pb content of 0.58 for the nominal x = 0.8.
- [36] concerns s-wave samples but is cited with [37] and [38] for d-wave cuprates (E-10, Cosmetic); "first proposed" for Šmakov et al. is a priority claim that was not established (E-09, Cosmetic).
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review; no concerns were given).

## 6. References

Opened and read: [38] (supports; basis of Eq. 1 and of the predicted pattern), [31] (supports the phase-diffusive framework), [42] (supports the Pb-substitution statement and supplies doping and Tc), [46] (supports the Note added; independent observation), [45] (supports; its simulations use a one-band reduction of a two-band Wannier Hamiltonian), [36] (supports in part: s-wave only). Abstract only: [44] (the abstract does not say whether it reports tight-binding parameters, so D-01 is Cannot Evaluate), [14], [16], [17], [19], [20], [29], [30], [32], [33], [35], [37]. Could not be reached: [43] (confirmed independently from [31]). Checked at record level only: [5]–[13], [15], [18], [21]–[28], [34]. All 44 references with a DOI or arXiv identifier have records that match; none carries a notice.

## 7. Methods

The scaling test is quantitatively sound over a factor of 15 in conductance, but is one position and lacks temperature, field and I–V controls (Topic 1). The definition of g0, the background and the junction state in maps are not specified (Topic 2). The registry, length calibration and replication are undocumented (Topic 3), the sample is uncharacterised in the paper (Topic 4), the calculation's inputs are missing (Topic 5), and the comparison with the model is qualitative with no control calculation (Topic 6). There are no uncertainties and no data statement (Topic 7). See 05_methods.md.

## 8. What would settle the open questions

1. A baseline-subtracted g0 map with the setpoint procedure stated (smallest set for the Major findings together with item 2; closes A-04, C-04).
2. Line cuts of measured g0 against calculated Ic² for stated parameters, with one-layer, s-wave and extended-s comparison calculations (closes D-07, D-08).
3. The same measurement on an s-wave surface with the same Pb tip (D-08).
4. The number of maps, regions, tips and crystals measured, with the registry rule and a length calibration (A-05, C-02, C-07).
5. Temperature or field dependence of the zero-bias peak and the floor, and the 1/R_J dependence at an O and a Cu site (B-02, C-04).
6. Tc, doping and the tight-binding parameters used (D-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: the zero-bias enhancement is Josephson Cooper-pair tunneling | established |
| B-04: g0 approximately linear in 1/R_J² | established |
| B-05: consistent with phase-diffusive Josephson tunneling | established |
| C-01: pronounced intra-unit-cell modulation, O sites enhanced, Cu sites suppressed | established |
| C-03: strong directional dependence, bond versus diagonal | established |
| D-07: calculations reproduce the observed pattern | established in part |
| D-08: results reveal how the sign-changing d-wave order parameter manifests itself | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pb suppresses supermodulation | 1 | Supported | none | High |
| A-02 | Pb tips verified on Pb films | 1 | Supported | none | Medium |
| A-03 | Pb tip gap about 1.4 meV | 1 | Supported | none | Medium |
| A-04 | g0 recorded as local Josephson response | 2 | Partially Supported | Minor | Medium |
| A-05 | assigned Cu and O positions | 2 | Partially Supported | Minor | Medium |
| B-01 | zero-bias enhancement grows with 1/R_J | 1 | Supported | none | High |
| B-02 | enhancement is Josephson tunneling | 2 | Supported | none | Medium |
| B-03 | Ivanchenko–Zil'berman scaling | 1 | Supported | none | High |
| B-04 | g0 linear in 1/R_J² | 2 | Supported | none | Medium |
| B-05 | consistent with phase diffusion | 2 | Supported | none | Medium |
| C-01 | pronounced O-centred modulation | 2 | Supported | none | Medium |
| C-02 | systematic over multiple cells | 2 | Partially Supported | Minor | Medium |
| C-03 | strong directional dependence | 2 | Supported | none | Medium |
| C-04 | finite diagonal floor is quasiparticle | 1 | Unsupported | Minor | Medium |
| C-05 | pronounced peaks at selected O sites | 2 | Partially Supported | Minor | Medium |
| C-06 | line-scan maxima at O sites | 2 | Supported | none | Medium |
| C-07 | reproducible across lattice periods | 2 | Partially Supported | Minor | Medium |
| C-08 | coherence peaks near ±20 meV | 1 | Supported | none | High |
| C-09 | superconducting, not pseudogap region | 1 | Supported | none | Medium |
| C-10 | modulation of the narrow Josephson peak | 2 | Supported | none | Medium |
| D-01 | bilayer tight-binding from [44] | 1 | Cannot Evaluate | Minor | Low |
| D-02 | Wannier functions from [45], both layers | 1 | Supported | none | Medium |
| D-03 | weak-tunneling expression for Ic | 1 | Supported | none | Medium |
| D-04 | LDOS at Cu, Ic maximal near O | 2 | Supported | none | Medium |
| D-05 | J(y,x) = −J(x,y), diagonal cancellation | 2 | Supported | none | High |
| D-06 | cancellation lifted near O | 2 | Supported | none | Medium |
| D-07 | calculations reproduce the pattern | 2 | Partially Supported | Major | Medium |
| D-08 | d-wave sign change revealed | 2 | Partially Supported | Major | Medium |
| E-01 | d-wave firmly established | 1 | Supported | none | Low |
| E-02 | corner-junction and tricrystal evidence | 1 | Supported | none | Medium |
| E-03 | twisted junctions near 45° | 1 | Supported | none | Medium |
| E-04 | penetration depth and nodes | 1 | Supported | none | Medium |
| E-05 | ARPES gap anisotropy | 1 | Supported | none | Low |
| E-06 | STM V-shaped DOS and QPI | 1 | Supported | none | Low |
| E-07 | JSTM on FeSe/SrTiO3 | 1 | Supported | none | Medium |
| E-08 | Pb and Bi2212 tips in cuprate JSTM | 1 | Supported | none | Medium |
| E-09 | Šmakov et al. first proposed JSTM | 1 | Partially Supported | Cosmetic | Low |
| E-10 | Graham, Morr, Choubey, Hirschfeld studies | 1 | Partially Supported | Cosmetic | Medium |
| E-11 | relatively unexplored | 2 | Supported | none | Medium |
| E-12 | independent study [46] | 1 | Supported | none | High |

Verdict counts: 29 Supported, 9 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choubey and Hirschfeld, PRB 110, 184519 (2024) [38], arXiv:2406.09878 | full text | confirmed |
| C-002 | Naaman, Teizer, Dynes, PRL 87, 097004 (2001) [31] | full text | confirmed |
| C-003 | Liu et al., Chin. Phys. B 28, 077403 (2019) [42], arXiv:1907.05683 | full text | confirmed |
| C-004 | Choubey et al., PRB 96, 174523 (2017) [45] | full text | confirmed |
| C-005 | Wei et al., arXiv:2610.38421 [46] | full text | confirmed |
| C-006 | Li et al., arXiv:2610.34382 [32] | abstract | confirmed |
| C-007 | Graham and Morr, PRB 96, 184501 (2017) [36] | abstract | confirmed |
| C-008 | Graham and Morr, PRL 123, 017001 (2019) [37] | abstract | confirmed |
| C-009 | Kimura et al., PRL 101, 037002 (2008) [33] | abstract | confirmed |
| C-010 | Joo et al., Nano Lett. 19, 1112 (2019) [35] | abstract | confirmed |
| C-011 | Šmakov, Martin, Balatsky, PRB 64, 212506 (2001) [30] | abstract | confirmed |
| C-012 | Zhu et al., PRX 11, 031011 (2021) [16] | abstract | confirmed |
| C-013 | Lee et al., Nano Lett. 21, 10469 (2021) [17] | abstract | confirmed |
| C-014 | Zhao et al., Science 382, 1422 (2023) [19] | abstract | confirmed |
| C-015 | Wollman et al., PRL 71, 2134 (1993) [14] | abstract | confirmed |
| C-016 | Hardy et al., PRL 70, 3999 (1993) [20] | abstract | confirmed |
| C-017 | Drozdov et al., Nat. Commun. 9, 5210 (2018) [44] | abstract | confirmed (abstract does not settle the use; see D-01) |
| C-018 | Pan, Hudson, Davis, APL 73, 2992 (1998) [29] | abstract | confirmed |
| C-019 | Ivanchenko and Zil'berman (1969) [43] | none | unverified |
| C-020 to C-038 | [15], [18], [21]–[28], [34], [5], [6], [8]–[13] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; none was needed.
- The published PRB version of [38] and the Chin. Phys. B version of [42] were not opened; the arXiv preprints of the same works were read. The supplemental material of [38] (analytic proof) was not available.
- [43] could not be found online and is unverified; its result is confirmed from [31].
- [44] was reached at abstract level only; [45] and [46] were read in the parts relevant to the claims, not in full.
- Background references [5]–[13], [15], [18], [21]–[28], [34] were checked at record level only, so E-01, E-05 and E-06 rest on established knowledge and carry low confidence.
- Figure values (peak heights, point positions in Fig. 1d, lattice spacing) were read from the rendered figures and carry a reading error of a few percent; the underlying data were not available.
- The review used one agent for all phases and no sub-agents; Phase 7 was therefore not done in a fresh context.
