# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2Pb0.8Sr2CaCu2O8+δ"

| | |
|---|---|
| Paper | arXiv:2611.04815, version v1 (3 November 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-15) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test (see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Two of the 18 outside sources (C-010 and C-018, records only) remain unverified; the statements that rest on them are marked in the text. The review was done by one agent without sub-agents, and Phase 7 was not done in a fresh context.

## 1. Summary

The paper reports that a superconducting Pb tip over cleaved Pb-doped Bi2212 at 1.6 K gives a zero-bias conductance peak that grows roughly as the square of the junction conductance and is modulated within the unit cell: strong near the sites assigned to oxygen on the Cu-O bonds, weak at Cu sites and along the diagonals. A Wannier-based calculation of the kind published in 2024 (reference [38]) gives a critical-current map with the same symmetry features, and the authors read the pattern as a local signature of the sign-changing d-wave order parameter. The measured pattern holds up on the evidence shown (one map, line scans and a scaling plot), it was predicted in [38], and an independent preprint [46] reports the same pattern in Bi2212. What the paper does not show is a quantitative comparison between calculation and data (the calculation gives |I_c|, the measurement is g0, which the paper itself takes as proportional to I_c^2 and which carries an unsubtracted background of about 2 nS), a test of the Josephson-peak background at Cu sites and on the diagonals, or replication beyond one scan area. None of the headline claims fails; the weaknesses are limits on how far the data generalize and on how quantitatively the theory comparison is made.

**In plain language.** Researchers touched a superconducting lead tip to a copper-oxide superconductor and measured a tiny electrical signal that comes from pairs of electrons tunneling across the gap. That signal is strong over the oxygen atoms and almost absent over the copper atoms and along the diagonals of the lattice. Theory says exactly this should happen if the electron pairs have the sign-changing "d-wave" form long known for these materials, and the paper's calculation shows the same layout. The result is a neat atomic-scale confirmation rather than a new discovery, and it rests on one scanned area.

## 2. What the paper establishes

- **The zero-bias peak is Cooper-pair tunneling in the phase-diffusive regime** (B-01 to B-06): the peak grows with junction conductance, roughly as its square (B-02), a fully gapped tip at 1.6 K cannot give a zero-bias quasiparticle peak, and the Josephson energy estimated for these resistances is below k_B T (B-06, 07_verification.md). The scaling model is correctly cited to [31] (B-05).
- **The set-up details are standard and consistent** (A-01 to A-05, B-07, B-08): crystal, temperature, tip gap of about 1.4 meV, a gap near 20 meV and a lattice visible in the topographs.
- **A pronounced intra-unit-cell modulation exists in the map shown** (C-01, C-02, C-03, C-08, C-09, C-10): maxima near the O sites on the bonds, minima at Cu sites, contrast of about 2.5 to 5, carried by the narrow zero-bias peak.
- **The diagonals show no O-like maxima** (C-04, C-05): the signal stays at or below about 4.7 nS against 5.6 to 10 nS on the bond paths.
- **The calculation gives the symmetry-required features** (D-01 to D-06): Cu-site and diagonal zeros follow from mirror symmetry with a sign-changing gap in an ideal junction (D-04), and the LDOS and the critical current have opposite patterns (D-02), as in [38].
- **Context claims hold**: the phase-sensitive background (E-01), the FeSe precedent (E-02), the hedged novelty statement (E-03), and the concurrent study (E-08).
- **The interpretation is worded at the strength of the evidence** (E-04, E-05): the pattern is "complementary evidence" and "consistent with" d-wave pairing, and the paper does not claim an independent determination of the pairing symmetry.

Methods done well: the regime of phase diffusion is stated and cited; the LDOS is calculated alongside as a contrast observable that has the opposite pattern; the paper does not overstate beyond "consistent with" for the Josephson identification.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails.

### 3.2 Major

None. The one claim first written as Major (D-05, the comparison of calculation and data) was re-judged in the Phase 7 defence pass and is Supported as worded (qualitative); its limits are listed in Section 4.

## 4. Minor and cosmetic points

- **D-05 (Supported; limits of the comparison).** Fig. 4(b) plots |I_c| for a two-cell area and Fig. 2(b) shows g0 from one map; they are compared by eye. The paper takes g0 proportional to I_c^2 (B-05) but does not square the calculation, the calculation has exact zeros where the data have a floor of about 2 nS, and the O-site maxima differ between paths A and B by up to about a factor of 1.8 in the data. No overlay, line cut, single-layer, s-wave or tip-height variant is shown. The qualitative layout (O-centred maxima, Cu and diagonal zeros) is the published result of [38] (C-001) and follows from mirror symmetry (D-04), which is what the claim says.
- **A-06 (Minor, Partially Supported).** g0(r) is the raw zero-bias conductance, taken as "the local Josephson response"; the inset of Fig. 1(c) shows a background beside the peak, and the companion study [46] subtracts the conductance at +-140 microvolt. The site contrast survives because it is several times larger than the background of about 2 nS, but the Josephson part at Cu sites and on the diagonals is not isolated.
- **C-06 (Minor, Unsupported).** The residual diagonal signal is attributed to a "quasiparticle tunneling background" without a test; with a fully gapped tip the calculation of [38] gives no zero-bias quasiparticle conductance, so residual pair tunneling from a small symmetry breaking is an equally plausible cause. A 1/R_J scan at a diagonal point would decide it.
- **C-07 (Minor, Partially Supported).** Only one of the four O spectra in Fig. 3(a) shows a clear peak; the others show weak bumps; the sites are "selected" without a rule; the spectra are in arbitrary units.
- **E-06 (Cosmetic, Partially Supported).** [36] treats an s-wave superconductor and does not belong in the clause about d-wave cuprates.
- **Cosmetic points without a claim.** The y-axis of Fig. 1(d) is labelled in microsiemens but the values (up to 38) are nanosiemens, as the inset of Fig. 1(c) shows; the author list of reference [8] is garbled ("J. Loh, E."); the colour bar of Fig. 2(b) starts at 0.02 nS while the profiles do not go below about 1.8 nS.
- **Not-stated information.** Doping and Tc, the number of tips, crystals, cleaves and regions, the Cu and O registry rule (the companion study states that the imaged Bi atoms lie above Cu), the feedback protocol of the maps, the position of the white cross of Fig. 1(b), error bars, and a data and code availability statement.
- **A presentation point.** The introduction does not say that the O-centred pattern and the diagonal zeros were predicted in [38] (C-001) before this measurement; the measurement is a test of that prediction.

## 5. Concerns raised at intake

None: this was a standard review, so there were no user concerns.

## 6. References

Opened and compared with their use in the paper (Phase 4): [38] (full text, supports; the prediction itself is not mentioned in the paper), [31] (full text, supports), [44] (full text, supports: Table 1 lists bilayer tight-binding parameters), [45] (abstract and key sections, supports), [42] (full text, supports: the supermodulation nearly disappears at x = 0.8, weakened but visible in one measurement), [46] (full text, supports, and corroborates the main pattern), [32] (abstract, supports), [33] (abstract, supports). Abstract-level checks: [30], [36], [37], [14], [15], [6], [35]; [36] treats an s-wave superconductor (E-06). Not opened beyond the bibliographic record: [34] (C-010), and the other background references; [43] (1969) could not be opened, its content is in [31]. All 40 references with an identifier returned matching records; none has a correction or retraction notice.

## 7. Methods

Topic summaries from 05_methods.md. Josephson identification: sound for "consistent with", one position, no lineshape. Registry and map construction: a gap, since the central claim is site-resolved and the assignment is not described. Definition of g0 and its background: a gap with limited effect on the pattern. Replication and statistics: one scan area, no error bars. Calculation: sound for symmetry features, a gap for quantitative reproduction and for the bilayer. Controls: internal nulls and the LDOS contrast are sound; setpoint dependence and other gap symmetries are untested. Consistency: numbers agree except the unit label of Fig. 1(d). Availability: no data or code statement.

## 8. What would settle the open questions

1. Peak-minus-background maps and the 1/R_J scaling at a Cu site and a diagonal point, with a fitted exponent and uncertainty (A-06, C-06, B-02). This is the smallest set that would settle the Minor findings; there is no Critical or Major finding.
2. The calculated I_c^2 plus background on the experimental line cuts, with s-wave, single-layer and two-tip-height variants (D-05; optional strengthening of a Supported claim).
3. A statement and figure of the Cu and O registry rule, the feedback protocol, and the raw unsmoothed map (C-01).
4. A second region and a second tip, with histograms of g0 by site type (C-01, C-07, C-09).
5. A lineshape fit or a power or temperature dependence of the zero-bias peak (B-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: zero-bias enhancement with approximately quadratic dependence, consistent with phase-diffusive Josephson tunneling | established |
| C-01: pronounced intra-unit-cell modulation, enhanced near O sites, suppressed near Cu sites | established |
| C-04: much weaker response along the diagonal directions | established |
| D-05: the calculation reproduces the observed pattern through interference of opposite-sign pairing contributions | established |
| E-03: JSTM tests of d-wave signatures in cuprates are relatively unexplored | established |
| E-04: the results reveal how the sign-changing d-wave order parameter manifests itself and provide complementary evidence | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single crystals of Pb-doped Bi2212 were cleaved in situ under ultrahigh vacuum at room… | 1 | Supported | none | Medium |
| A-02 | Superconducting Pb tips were prepared by controlled indentation of PtIr tips into Pb films… | 1 | Supported | none | Medium |
| A-03 | a conventional s-wave superconducting Pb tip with a gap of 1.4 meV forms a… | 1 | Supported | none | Medium |
| A-04 | Pb substitution strongly suppresses the incommensurate structural supermodulation of pristine Bi2212, providing a suitable… | 1 | Supported | none | Medium |
| A-05 | The atomic lattice is clearly resolved against a slowly varying topographic background, providing a… | 1 | Supported | none | High |
| A-06 | the junction was stabilized at the specified set point before disabling the feedback, and… | 2 | Partially Supported | Minor | Medium |
| B-01 | As the junction conductance, 1/R J , increases, a pronounced zero-bias enhancement emerges and… | 1 | Supported | none | High |
| B-02 | the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of… | 2 | Supported | none | Medium |
| B-03 | We observe a zero-bias conductance enhancement whose approximately quadratic dependence on junction conductance is… | 2 | Supported | none | Medium |
| B-04 | provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement. | 1 | Supported | none | Medium |
| B-05 | Within the Ivanchenko–Zil’berman model, the Josephson contribution to the zero-bias conductance, g0 , in… | 1 | Supported | none | High |
| B-06 | In STM junctions, the Josephson coupling energy can be smaller than the thermal energy;… | 1 | Supported | none | High |
| B-07 | The wide-bias spectra in Fig. 3(e) exhibit pronounced superconducting coherence peaks at approximately ±20… | 1 | Supported | none | High |
| B-08 | The well-defined coherence peaks indicate that the measurements probe a superconducting region rather than… | 1 | Supported | none | Medium |
| C-01 | Remarkably, the zero-bias conductance exhibits a pronounced intra-unit-cell modulation, with enhanced intensity near the… | 2 | Supported | none | Medium |
| C-02 | The conductance maxima are predominantly located near the O sites, whereas the response is… | 1 | Supported | none | Medium |
| C-03 | This spatial correspondence is observed over multiple unit cells, demonstrating a systematic dependence of… | 2 | Supported | none | Medium |
| C-04 | In contrast to the pronounced modulation along the Cu–O bond directions, the corresponding conductance… | 2 | Supported | none | Medium |
| C-05 | The conductance along these diagonal directions remains finite | 1 | Supported | none | High |
| C-06 | which may be attributed to a residual quasiparticle tunneling background. | 2 | Unsupported | Minor | Medium |
| C-07 | As highlighted in the insets, a pronounced zero-bias conductance peak is observed at the… | 1 | Partially Supported | Minor | Medium |
| C-08 | The conductance maxima coincide with the O sites, consistent with the spatial distribution of… | 1 | Supported | none | Medium |
| C-09 | Although the detailed peak amplitudes vary between the two paths, the recurring site-dependent contrast… | 2 | Supported | none | Medium |
| C-10 | In particular, the oxygen-centered enhancement and copper-site suppression are associated with the spatial evolution… | 2 | Supported | none | Medium |
| D-01 | The sample is described by a bilayer tight-binding Hamiltonian with parameters reported for Bi2212… | 1 | Supported | none | High |
| D-02 | The LDOS is largest above Cu sites, where the Josephson response is strongly suppressed,… | 1 | Supported | none | High |
| D-03 | These different spatial patterns reflect the distinct correlations probed by the two observables: the… | 1 | Supported | none | Medium |
| D-04 | The pair-transfer amplitude therefore satisfies J(y, x) = −J(x, y), enforcing cancellation along x… | 1 | Supported | none | High |
| D-05 | Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce… | 2 | Supported | none | Medium |
| D-06 | The calculated pattern reproduces the principal spatial features of the measurements, providing a microscopic… | 2 | Supported | none | Medium |
| E-01 | Corner-junction measurements revealed a π phase shift between orthogonal crystallographic directions, while tricrystal experiments… | 1 | Supported | none | Medium |
| E-02 | Recently, JSTM has been applied to monolayer FeSe/SrTiO3 , revealing its nodeless d-wave pairing… | 1 | Supported | none | Medium |
| E-03 | Despite these advances, the application of JSTM to directly investigate the microscopic signatures of… | 1 | Supported | none | Medium |
| E-04 | Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale… | 2 | Supported | none | Medium |
| E-05 | Our results provide microscopic evidence consistent with the sign-changing d-wave pairing state of cuprates… | 2 | Supported | none | Medium |
| E-06 | Theoretically, Šmakov et al. first proposed JSTM as a probe of the spatial structure… | 1 | Partially Supported | Cosmetic | Medium |
| E-07 | Experimentally, superconducting Pb tips and Bi2 Sr2 CaCu2 O8+δ (Bi2212) nanoflake tips have been… | 1 | Supported | none | Medium |
| E-08 | we became aware of an independent study reporting similar observations of intra-unit-cell Josephson tunneling… | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Choubey and P. J. Hirschfeld, Theory of Josephson scanning microscopy with s-wave tip on unconventional superconducting surface: application to Bi2Sr2CaCu2O8+delta, Phys. Rev. B 110, 184519 (2024) (doi:10.1103/PhysRevB.110.184519) | full_text | confirmed |
| C-002 | O. Naaman, W. Teizer and R. C. Dynes, Fluctuation dominated Josephson tunneling with a scanning tunneling microscope, Phys. Rev. Lett. 87, 097004 (2001) (doi:10.1103/PhysRevLett.87.097004) | full_text | confirmed |
| C-003 | I. K. Drozdov et al., Phase diagram of Bi2Sr2CaCu2O8+delta revisited, Nature Communications 9, 5210 (2018) (doi:10.1038/s41467-018-07686-w) | full_text | confirmed |
| C-004 | P. Choubey, A. Kreisel, T. Berlijn, B. M. Andersen and P. J. Hirschfeld, Universality of scanning tunneling microscopy in cuprate superconductors, Phys. Rev. B 96, 174523 (2017) (doi:10.1103/PhysRevB.96.174523) | abstract | confirmed |
| C-005 | J. Liu et al., Evolution of incommensurate superstructure and electronic structure with Pb substitution in (Bi2-xPbx)Sr2CaCu2O8+delta superconductors, Chin. Phys. B 28, 077403 (2019) (doi:10.1088/1674-1056/28/7/077403) | full_text | confirmed |
| C-006 | T. Wei, Y. Liu, W. Ren, Z. Liang, Z. Wang and J. Wang, Direct real-space imaging of sign-reversal superconducting state by scanning Josephson tunneling, arXiv:2610.38421 (2026) (arXiv:2610.38421) | full_text | confirmed |
| C-007 | R. Li et al., Nodeless d-wave pairing in monolayer FeSe revealed by intra-unit-cell Josephson interferometry, arXiv:2610.34382 (2026) (arXiv:2610.34382) | abstract | confirmed |
| C-008 | H. Kimura, R. P. Barber Jr., S. Ono, Y. Ando and R. C. Dynes, Scanning Josephson tunneling microscopy of single-crystal Bi2Sr2CaCu2O8+delta with a conventional superconducting tip, Phys. Rev. Lett. 101, 037002 (2008) (doi:10.1103/PhysRevLett.101.037002) | abstract | confirmed |
| C-009 | S. H. Joo et al., Cooper pair density of Bi2Sr2CaCu2O8+x in atomic scale at 4.2 K, Nano Lett. 19, 1112 (2019) (doi:10.1021/acs.nanolett.8b04415) | abstract | confirmed |
| C-010 | M. H. Hamidian et al., Detection of a Cooper-pair density wave in Bi2Sr2CaCu2O8+x, Nature 532, 343 (2016) (doi:10.1038/nature17411) | metadata | unverified |
| C-011 | J. Smakov, I. Martin and A. V. Balatsky, Josephson scanning tunneling microscopy, Phys. Rev. B 64, 212506 (2001) (doi:10.1103/PhysRevB.64.212506) | abstract | confirmed |
| C-012 | M. Graham and D. K. Morr, Imaging the spatial form of a superconducting order parameter via Josephson scanning tunneling spectroscopy, Phys. Rev. B 96, 184501 (2017) (doi:10.1103/PhysRevB.96.184501) | abstract | confirmed |
| C-013 | M. Graham and D. K. Morr, Josephson scanning tunneling spectroscopy in dx2-y2-wave superconductors: a probe for the nature of the pseudogap in the cuprate superconductors, Phys. Rev. Lett. 123, 017001 (2019) (doi:10.1103/PhysRevLett.123.017001) | abstract | confirmed |
| C-014 | D. A. Wollman, D. J. Van Harlingen, W. C. Lee, D. M. Ginsberg and A. J. Leggett, Experimental determination of the superconducting pairing state in YBCO from the phase coherence of YBCO-Pb dc SQUIDs, Phys. Rev. Lett. 71, 2134 (1993) (doi:10.1103/PhysRevLett.71.2134) | abstract | confirmed |
| C-015 | C. C. Tsuei et al., Pairing symmetry and flux quantization in a tricrystal superconducting ring of YBa2Cu3O7-delta, Phys. Rev. Lett. 73, 593 (1994) (doi:10.1103/PhysRevLett.73.593) | abstract | confirmed |
| C-016 | C. C. Tsuei and J. R. Kirtley, Pairing symmetry in cuprate superconductors, Rev. Mod. Phys. 72, 969 (2000) (doi:10.1103/RevModPhys.72.969) | abstract | confirmed |
| C-017 | M. T. Randeria, B. E. Feldman, I. K. Drozdov and A. Yazdani, Scanning Josephson spectroscopy on the atomic scale, Phys. Rev. B 93, 161115 (2016) (doi:10.1103/PhysRevB.93.161115) | abstract | confirmed |
| C-018 | D. Cho, K. M. Bastiaans, D. Chatzopoulos, G. D. Gu and M. P. Allan, A strongly inhomogeneous superfluid in an iron-based superconductor, Nature 571, 541 (2019) (doi:10.1038/s41586-019-1408-8) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material was supplied and the paper refers to none; no raw data or code are available, so every number read from a figure (peak heights, residuals, exponents) is an estimate from the plot, accurate to about 1 nS.
- Sources not opened beyond the bibliographic record: [34] Hamidian et al. (C-010) and the Cho et al. suggestion (C-018). The statement in E-07 that [34] used a flake tip rests on the description in [38]. Sources read at abstract level only: C-004 (partly full), C-007, C-008, C-009, C-011 to C-017. The journal version of [38] was not opened (the arXiv v1 preprint was read in full) and the supplement of [38], which holds its analytic proof, was not seen. Reference [43] and most background references were not opened.
- The cited Josephson-peak model was checked against the full text of [31]; the E_J estimate in 07_verification.md uses the formulas of [31] and the Ambegaokar-Baratoff expression for unequal gaps and is an upper bound for a d-wave sample.
- The review judged the figures by viewing them; it cannot see the unpublished maps. The registry of the Cu and O sites could not be checked independently of the paper and of [46].
- The review was run by one agent, in one session, with web access and without sub-agents; Phase 7 was not done in a fresh context. No person checked it.
