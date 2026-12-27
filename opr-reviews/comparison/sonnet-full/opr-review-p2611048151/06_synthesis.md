# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ"

| | |
|---|---|
| Paper | arXiv:2611.04815, version v1 (3 November 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-14: no correction, retraction or ancillary files) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: ten outside sources were opened (full text or abstract), seven were confirmed only as bibliographic records and remain unverified (Appendix B).

## 1. Summary

The paper uses a superconducting Pb tip on Pb-doped Bi2212 at 1.6 K and reports (i) a zero-bias conductance peak that grows roughly as 1/R_J² with the setpoint junction resistance, read as phase-diffusive Josephson tunnelling, and (ii) a map, about 1.4 nm square, in which this zero-bias conductance is large at sites assigned as oxygen and small at copper sites and along the lattice diagonals, which a Wannier-based bilayer calculation with a d-wave gap reproduces. The observations are clearly shown and the symmetry argument that a sign-changing gap forces a node on the diagonals and above Cu is sound. What is not established is the step from a pattern consistent with that picture to evidence for it: the mapped quantity is the total zero-bias conductance, including a quasiparticle floor of the same order as the weaker modulation; the Josephson origin rests on one scaling plot with no temperature or field test; the whole pattern rests on one small window, one setpoint and an unstated registration of the surface image to the CuO2 plane; and no sign-preserving pairing state or conventional reference is computed or measured for comparison. Nothing is contradicted, and no claim is Critical. The single most important gap is the missing comparison state, which leaves the d-wave reading as consistent but not tested.

**In plain language.** The authors touch a superconducting lead tip to a copper-oxide superconductor and watch a small current peak that appears at zero voltage. They map where on the atomic lattice the peak is large, and find it big near oxygen atoms and small near copper atoms. A calculation that includes the sign change of the superconducting gap gives the same layout. This agrees with what is known, and an independent group reports the same layout, but the paper does not show that other kinds of superconducting state could not give the same picture.

## 2. What the paper establishes

- The zero-bias feature is clearly there, grows with junction conductance (B-01) and follows approximately 1/R_J² along a line through the origin to about 20 percent, with a systematic curvature (B-03); its interpretation as pair tunnelling is reasonable and hedged as 'consistent with' (B-02), and the underlying relations are correctly taken from Naaman et al. (B-05, B-06, B-07).
- In one region of about three to four unit cells, the zero-bias conductance repeats with the lattice period, with maxima of about 6 to 10 nS at the positions assigned as O and about 2 nS at Cu, and is flat at about 1 to 4.5 nS along the diagonals (C-01, C-03, C-06). An independent group reports the same arrangement for Bi2212 (C-003).
- The theory part is sound where it is symmetry: with a mirror-symmetric tip and a d-wave gap, J(y,x) = -J(x,y), so J vanishes on the diagonals and is finite over O sites (D-04, D-05); the Fig. 4 maps have the stated features and the same features were published for pristine Bi2212 by Choubey and Hirschfeld (D-03, D-06; C-002). No parameter was adjusted to the data.
- The setup and the spectra are consistent in their numbers: R_J runs from 0.20 to 3.00 MΩ, the sample coherence peaks near ±20 meV match 19 + 1.4 meV (A-05), and the line through the origin of Fig. 1(d) gives 12.5 nS at the 85 nA setpoint, equal to the 12.51 nS maximum of Fig. 2(b).

## 3. Main problems

### 3.1 Critical

None. No headline claim is Unsupported or Contradicted.

### 3.2 Major

**M-1. The mapped quantity is not isolated as the Josephson signal (A-04, B-04).** g0(r) is the total zero-bias dI/dV (p. 2). In the inset of Fig. 1(c) the peak sits on a floor that is about 40 percent of its height, and the diagonal and Cu-site values in Fig. 2(c,d) are equal at about 2 to 3 nS, which the paper itself assigns to 'a residual quasiparticle tunneling background' (p. 4). The Fig. 1(d) points, read from the image, give an exponent of about 1.8 and not 2, with systematic residuals, as a floor plus a quadratic term would. The phase-diffusive regime is not tested: no environmental impedance, no temperature, field or full I-V data, and no estimate of E_J/k_B T from the paper (my own estimate in 07_verification.md puts it far below 1 for assumed impedances, so the regime is plausible). Resolves it: the temperature or field dependence of the peak at one position, with a free-exponent fit and a peak-above-floor map. Naaman et al. (C-001) did the equivalent checks on Pb/Pb junctions.

**M-2. The CuO2 registry and the setpoint are not tested (C-08, C-01, C-02).** The O and Cu positions are 'assigned' on a BiO-surface image with no rule stated. An independent group states the same overlay (Bi directly above Cu, C-003), so it is plausible; but every site-resolved claim depends on it. Separately, with feedback closed at 30 mV the tip height follows the integrated density of states, and g0 scales as 1/R_N² on the paper's own model, so a modest site-to-site change in tip height could contribute to a contrast of 3 to 4; the calculation is at a fixed height. No second setpoint, normalised map or second tip is shown. Resolves it: maps at two setpoints with a normalisation, the registry rule with a structural reference.

**M-3. One small window (C-02).** The pattern is shown in a window of about 1.4 nm (three to four cells), with equivalent O sites differing by up to a factor of 1.8 (about 5.6 to 9.9 nS along path A) and path B lower than path A. The text calls it 'systematic' and 'reproducible'; path B is the same map and tip. Number of tips, crystals and areas is not given. The concurrent study by another group (C-003) supports reproducibility between laboratories. Resolves it: larger maps with a lattice-periodicity analysis and a second tip and area.

**M-4. The interpretation is consistent with, but not tested against, an alternative (D-07, E-01).** The d-wave pattern follows from symmetry and matches the map's principal features. The paper does not compute the same map for a gap without a sign change (or measure a conventional-superconductor sample, as the companion study C-004 does with NbSe2); the measured quantity is a magnitude, so the sign is inferred through the nodes it forces. The prediction itself was published by Choubey and Hirschfeld for pristine Bi2212 (C-002), which the paper cites for Eq. (1) but does not describe as a prior prediction. The abstract's 'reveal how' is stronger than a consistency check supports. Resolves it: the sign-preserving calculation with the same code, and Ic² compared with g0.

## 4. Minor and cosmetic points

- C-04 (Minor): the attribution of the finite diagonal conductance to a quasiparticle background is untested; a residual Josephson term from a non-ideal tip would look the same.
- C-05 (Minor): only O-2 of the four 'selected' O sites in Fig. 3(a) shows a clear peak; the others show small bumps; the selection rule is not given and the vertical unit is arbitrary.
- C-07 (Minor): path B is repeatability inside one map, not independent reproduction.
- E-06 (Minor): [36] treats an s-wave sample, not unconventional pairing in a cuprate, as the sentence implies.
- B-08 (Cosmetic): the y axis of Fig. 1(d) reads µS but the values are in nS (checked against the inset and Fig. 2).
- No statement on data or code availability; no uncertainties; the reference list gives few titles; [32] and [46] are 2026 preprints.
- The Pb-doped sample is not characterised (no Tc or doping), and the tight-binding parameter set of [44] is not given.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Nine references were read in full or in part and checked against the statements they support: [31] Naaman et al. supports the formulae and the regime (C-001); [38] Choubey and Hirschfeld supports Eq. (1) and also contains the prediction of the pattern (C-002); [46] Wei et al. supports the observation and the registry for Bi2212 (preprint, one supplementary figure, C-003); [32] Li et al. is accurately described (preprint, abstract only, C-004); [44] Drozdov et al. supports the existence of bilayer tight-binding parameters, which vary with doping (C-005); [45] supports the Wannier basis (abstract only, C-006); [36] concerns an s-wave sample, so it supports the sentence in E-06 only in part (abstract only, C-007); [34] Hamidian et al. (abstract, C-008) and [30] Šmakov et al. (abstract, C-009) support their statements. Seven sources ([42], [14], [15], [6], [33], [35], [37]) were confirmed as records whose titles fit the statements but were not opened; the statements that rest on them (A-03, E-03, E-05, E-06) stay marked unverified and none of them carries a negative verdict. [43] (Ivanchenko and Zil'berman, 1969) was not located or opened.

## 7. Methods

Eight topics (05_methods.md). Sound: the use of a Pb tip at 1.6 K in a cleaved crystal, the zero-bias feature with its approximate 1/R_J² dependence, and the symmetry-based calculation with inherited ingredients and no tuned parameter. Gaps: no test of the Josephson origin beyond one scaling; the total zero-bias conductance is mapped with no floor separation; no setpoint test; no registry rule; one window and no stated tip, crystal or area count; no uncertainties, no lock-in time constant or noise floor for the maps, no environment impedance; the calculation lacks a sign-preserving comparison and the data and code are not available. All 53 checklist items are answered in the close-out table; most answers are "departs" (not addressed) because the paper is a short letter.

## 8. What would settle the open questions

Smallest set for the Major findings, most decisive first:

1. Temperature (or field) dependence of the zero-bias peak at an O site and at a diagonal point, showing the peak vanishes above the Pb tip Tc and the floor does not (M-1, C-04).
2. The same Wannier-based calculation for an s-wave or extended-s sample gap, and for Ic², overlaid on line profiles from Fig. 2 (M-4).
3. Maps at two setpoint biases and currents, normalised by the local setpoint conductance, with the topographic corrugation (M-2).
4. The registry rule with a structural reference (M-2), and larger maps with a second tip and area (M-3).
5. A free-exponent fit of Fig. 1(d), with and without a linear term, with uncertainties (M-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: the feature is Josephson tunnelling ('consistent with') | established |
| B-03: approximately linear in 1/R_J² | established |
| B-04: consistent with phase-diffusive Josephson tunnelling and a pair-tunnelling origin | established in part |
| C-01: modulation with maxima near O and suppression near Cu | established |
| C-03: much weaker response along the diagonals | established |
| D-06: calculation reproduces the principal features | established |
| D-07: the pattern arises through interference of opposite-sign contributions | established in part |
| E-01: results reveal how the sign-changing d-wave order parameter manifests itself | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample cleaving and measurement conditions | 1 | Supported | none | Medium |
| A-02 | Pb tips and their superconducting character | 1 | Supported | none | Medium |
| A-03 | Pb substitution suppresses the supermodulation | 1 | Supported | none | Medium |
| A-04 | g0(r) taken as the local Josephson response | 2 | Partially Supported | Major | Medium |
| A-05 | Coherence peaks near ±20 meV | 1 | Supported | none | High |
| A-06 | Coherence peaks show a superconducting region, not pseudogap | 1 | Supported | none | Medium |
| B-01 | Zero-bias enhancement grows with junction conductance | 1 | Supported | none | High |
| B-02 | The feature is Josephson tunnelling | 2 | Supported | none | Medium |
| B-03 | Approximately linear in 1/R_J² | 2 | Supported | none | Medium |
| B-04 | Consistent with phase-diffusive tunnelling and with pair-tunnelling origin | 2 | Partially Supported | Major | Medium |
| B-05 | g0 proportional to Ic² in the phase-diffusive regime | 1 | Supported | none | High |
| B-06 | Expected scaling g0 ∝ Ic² ∝ 1/R_J² | 1 | Supported | none | Medium |
| B-07 | Josephson coupling energy can be below k_B T | 1 | Supported | none | High |
| B-08 | Fig. 1(d) unit of g0 | 1 | Partially Supported | Cosmetic | High |
| C-01 | Modulation: maxima near O sites, suppression near Cu sites | 2 | Supported | none | Medium |
| C-02 | Observed over multiple unit cells, systematic | 2 | Partially Supported | Major | Medium |
| C-03 | Much weaker response along the diagonals | 2 | Supported | none | Medium |
| C-04 | Finite diagonal conductance attributed to a quasiparticle background | 1 | Partially Supported | Minor | Medium |
| C-05 | Zero-bias peak at selected O sites, suppressed at Cu sites | 2 | Partially Supported | Minor | Medium |
| C-06 | Line scan along A: maxima coincide with O sites | 2 | Supported | none | Medium |
| C-07 | Path B: reproducible across lattice periods | 2 | Partially Supported | Minor | Medium |
| C-08 | Assignment of Cu and O positions | 2 | Partially Supported | Major | Medium |
| D-01 | Bilayer tight-binding model with parameters from [44] | 1 | Supported | none | Medium |
| D-02 | Weak-tunnelling Ic from coherent pair-transfer amplitude | 1 | Supported | none | High |
| D-03 | Calculated LDOS largest over Cu, Ic maximal near O | 2 | Supported | none | Medium |
| D-04 | Symmetry forces cancellation on the diagonals | 1 | Supported | none | High |
| D-05 | Unequal weights lift the cancellation near O | 1 | Supported | none | Medium |
| D-06 | Calculated pattern reproduces the principal features | 2 | Supported | none | Medium |
| D-07 | Calculation reproduces the pattern through interference of opposite-sign contributions | 2 | Partially Supported | Major | Medium |
| E-01 | Sign-changing d-wave order parameter manifests in atomic-scale Josephson tunnelling | 2 | Partially Supported | Major | Medium |
| E-02 | JSTM on cuprates relatively unexplored | 1 | Supported | none | Medium |
| E-03 | Phase-sensitive evidence for a sign-changing order parameter | 1 | Supported | none | Medium |
| E-04 | JSTM on monolayer FeSe revealed nodeless d-wave pairing | 1 | Supported | none | Medium |
| E-05 | Earlier JSTM on cuprates with Pb and Bi2212 tips | 1 | Supported | none | Medium |
| E-06 | Theory references for JSTM | 1 | Partially Supported | Minor | Medium |
| E-07 | d-wave pairing firmly established | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Naaman, Teizer, Dynes, PRL 87, 097004 (2001), arXiv:cond-mat/0103229 | full_text | confirmed |
| C-002 | Choubey, Hirschfeld, PRB 110, 184519 (2024), arXiv:2406.09878 | full_text | confirmed |
| C-003 | Wei et al., arXiv:2610.38421 (2026) | full_text | confirmed |
| C-004 | Li et al., arXiv:2610.34382 (2026) | abstract | confirmed |
| C-005 | Drozdov et al., Nat. Commun. 9, 5210 (2018) | full_text | confirmed |
| C-006 | Choubey et al., PRB 96, 174523 (2017), arXiv:1706.10007 | abstract | confirmed |
| C-007 | Graham, Morr, PRB 96, 184501 (2017), arXiv:1701.00822 | abstract | confirmed |
| C-008 | Hamidian et al., Nature 532, 343 (2016), arXiv:1511.08124 | abstract | confirmed |
| C-009 | Šmakov, Martin, Balatsky, PRB 64, 212506 (2001), arXiv:cond-mat/0009310 | abstract | confirmed |
| C-010 | Liu et al., Chin. Phys. B 28, 077403 (2019) | metadata | unverified |
| C-011 | Wollman et al., PRL 71, 2134 (1993) | metadata | unverified |
| C-012 | Tsuei et al., PRL 73, 593 (1994) | metadata | unverified |
| C-013 | Tsuei, Kirtley, Rev. Mod. Phys. 72, 969 (2000) | metadata | unverified |
| C-014 | Kimura et al., PRL 101, 037002 (2008) | metadata | unverified |
| C-015 | Joo et al., Nano Lett. 19, 1112 (2019) | metadata | unverified |
| C-016 | Graham, Morr, PRL 123, 017001 (2019) | metadata | unverified |
| C-017 | Kimura et al., PRB 80, 144506 (2009), arXiv:0909.3112 | abstract | confirmed |

## Appendix C: Limits of this review

- The paper has no supplementary material; none was missing.
- Seven references were checked at the record level only (C-010 to C-016); [43] and background references [1]-[5], [7]-[13], [16]-[29], [39]-[41] were not opened.
- [32] and [46] are 2026 preprints; [46] was read in part; [32], [45], [36], [34], [30] at abstract level.
- Values read from figures (Fig. 1(d) points, Fig. 2(c) peak heights, Fig. 3(a) heights) are my readings of the plotted images, not the authors' data; no data were available.
- I did not re-run the calculation of Fig. 4. My estimate of E_J/k_B T rests on assumed environmental impedances.
- The review was run by one agent, with no human check and no fresh-context verification.
