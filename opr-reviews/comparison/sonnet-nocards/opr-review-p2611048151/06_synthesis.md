# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ"

| | |
|---|---|
| Paper | arXiv:2611.04815v1 (3 Nov 2026) |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-14) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique cards removed for an ablation test (see prompt.md) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: sources [43] and [35] could not be opened, and several background references were checked at the record level only (Appendix B).

## 1. Summary

The paper uses a superconducting Pb tip on Pb-doped Bi2212 at 1.6 K and reports a narrow zero-bias conductance peak that grows roughly as the square of the junction conductance (consistent with phase-diffusive Josephson tunneling), with a zero-bias conductance map over a few unit cells that is large above O sites and small above Cu sites and along diagonals, and a Wannier-based calculation with the same qualitative pattern. The scaling and the existence of a periodic modulation are supported, and the symmetry argument behind the calculation is sound. What is not established is the O-versus-Cu identity of the maxima (the registry of the topography with the CuO2 plane is not described and the scale bars disagree), the Josephson origin at every pixel (scaling was tested at one position), and any quantitative or model-discriminating agreement with the calculation, whose main features follow from symmetry and were already predicted in ref. [38]. The single most important reason is that the d-wave inference rests on an unexplained registry and a purely qualitative comparison.

**In plain language.** The authors scanned a superconducting tip over a cuprate and saw a small electrical signal, due to pairs of electrons tunneling, that is strong above oxygen atoms and weak above copper atoms. A simple symmetry argument says this is what a d-wave superconductor should give. The signal and its repeating pattern look real in the area shown, but the paper does not explain how the atoms were located, does not repeat the measurement elsewhere, and its calculation only matches in general shape.

## 2. What the paper establishes

- A zero-bias peak at one position that grows as about the 1.8 to 2 power of the junction conductance over a 15-fold range, which quasiparticle leakage would not give (A-04, A-06, A-07, A-08). The citation of [31] for the phase-diffusive form is accurate.
- A periodic modulation of the zero-bias conductance at the lattice period over 3-4 unit cells, with a contrast of about 3 to 5 between maxima and minima and much weaker, non-periodic signal along the diagonals (B-01 in its narrow form, B-03, B-05), taken as raw data without visible processing.
- The symmetry argument that J vanishes on the diagonals and above Cu sites for an ideal symmetric tip, and the calculated LDOS and critical-current patterns, are correct and match [38] (C-03, C-04).
- The hedged conclusion that the data are complementary evidence consistent with a sign-changing d-wave state (C-06), and the accuracy of the cited context (D-01 to D-06; [46] independently reports the same type of Bi2212 map).

## 3. Main problems

### 3.1 Critical

None. No claim was found whose failure would remove the headline outright, because the headline claims are worded as "consistent with" and "complementary".

### 3.2 Major

**Registry of the O and Cu assignment (B-01, with B-03, C-05).** The identity of the maxima as O sites and of the minima as Cu sites rests on an overlay whose construction is not described (Q-1). In Fig. 2(a) the topographic maxima do not obviously sit on the overlaid Cu sites, a half-lattice shift would swap the assignment, and by my measurement the Fig. 2 scale bar implies a Cu-Cu spacing of about 3.2 Å against 3.6 Å from the Fig. 2(c) axis and 3.83 Å in Fig. 4. Evidence: Fig. 2(a,b,c), Fig. 4 caption. Would resolve it: a stated registry rule and a calibrated scale bar. Ref. [46] (opened, C-003) states that visible Bi atoms lie above Cu, which supports the type of assignment but not this data set.

**Josephson origin of the spatial pattern (B-08, A-08).** The scaling test was done at one unspecified position; for the maps the Josephson origin at O sites, Cu sites and diagonals is assumed. g0 should scale as the square of the normal conductance and the pixel protocol (feedback re-engaged or constant height) is not stated, nor is a normal-conductance map shown (Q-5). Would resolve it: scaling at one O and one Cu site, the pixel protocol, and g0/G_N^2.

**The comparison with the calculation (C-02, C-05).** Fig. 4(b) shows |Ic| while the phase-diffusive g0 follows Ic^2; there is no overlay or metric; the experiment has a floor of about 2-3 nS where the calculation has zero; and the key features are fixed by symmetry independent of the bilayer and Wannier details, as [38] (opened, C-001) states. Fig. 4 repeats the prediction of [38] and the paper does not say so. No s-wave or extended-s contrast calculation is shown, so the test shows consistency, not discrimination. Would resolve it: calculated Ic^2 overlaid on the background-subtracted map and an s-wave contrast.

## 4. Minor and cosmetic points

- A-05 (Cosmetic): Fig. 1(d) is labelled in uS but its values (up to about 38) match the nS peak heights of Fig. 1(c) inset; a 38 uS value would exceed the total conductance of 5 uS.
- B-02, B-06 (Minor): periodicity is shown over 3-4 cells in one area, not reproducibility across areas, tips or samples.
- B-04 (Minor): the finite diagonal signal (about 2-3 nS) is attributed to a quasiparticle background that is not measured.
- B-07 (Minor): coherence peaks near 20 meV indicate a superconducting gap but do not alone exclude pseudogap spectra; Tc and doping are not given.
- C-01 (Minor, Cannot Evaluate): the model inputs (doping, hoppings, Wannier truncation, interlayer pairing) are not given, and [44]'s tabulation of parameters was not confirmed.
- No data or code availability statement; no uncertainty on any number; the number of tips, crystals and areas is not stated.
- The scaling exponent estimated from the plotted points is about 1.8 (not 2); with no uncertainty quoted this is consistent with "approximately quadratic".

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full text: [38] (supports; Fig. 4 reproduces its prediction), [31] (supports), [46] (supports; also reports the Bi2212 map independently). Opened at abstract: [42] (supports), [32] (supports), [30] (supports; "first" not checked), [45] (supports), [44] (the abstract does not show that the tight-binding parameters are tabulated: not confirmed). Record only: [33], [34], [16], [6], [14], [15] (matched, not read). Not reached: [43] (no identifier), [35] (not located).

## 7. Methods

The Josephson-origin test is sound as far as it goes (scaling, discriminating from quasiparticle leakage) but at one position and without environment parameters or a tip-quench control. The maps appear unprocessed, which is a strength, but the pixel protocol, registry, scale calibration, sampling (one map, one tip as far as stated) and uncertainties are not reported. The symmetry argument is sound; the comparison with the calculation is qualitative. Details in 05_methods.md.

## 8. What would settle the open questions

1. (Smallest set for the Major findings) The registry procedure with a calibrated scale bar, and the same map in a second area with a second tip.
2. g0 scaling and peak shape at one O and one Cu site, with the pixel protocol and a simultaneous normal-conductance map.
3. Calculated Ic^2, at the tip height set by the setpoint, overlaid on the background-subtracted map, with an s-wave contrast calculation.
4. A tip-quench or temperature-dependence control; the sample Tc and doping; a data statement; the model inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: g0 approximately linear in 1/R_J^2 | established |
| A-08: consistent with phase-diffusive Josephson tunneling | established (at the one position measured) |
| B-01: modulation with O maxima and Cu suppression | established in part |
| B-03: much weaker response on the diagonals | established |
| C-02: calculations reproduce the observed pattern | established in part |
| C-05: results reveal how the d-wave order parameter manifests | established in part |
| C-06: complementary evidence for unconventional pairing | established (as worded) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Compared with pristine Bi2212 [24, 25], Pb substitution strongly... | 1 | Supported | none | Medium |
| A-02 | The superconducting character of the tips was verified by... | 1 | Supported | none | Medium |
| A-03 | with the junction resistance R J defined as the... | 1 | Supported | none | High |
| A-04 | As the junction conductance, 1/R J , increases, a... | 1 | Supported | none | High |
| A-05 | Zero-bias conductance extracted from (c) and plotted against the... | 1 | Contradicted | Cosmetic | High |
| A-06 | the measured zero-bias conductance exhibits an approximately linear dependence... | 1 | Supported | none | Medium |
| A-07 | Within the Ivanchenko–Zil’berman model, the Josephson contribution to the... | 1 | Supported | none | Medium |
| A-08 | This behavior is consistent with phase-diffusive Josephson tunneling and... | 2 | Supported | none | Medium |
| B-01 | Remarkably, the zero-bias conductance exhibits a pronounced intra-unit-cell modulation,... | 2 | Partially Supported | Major | Medium |
| B-02 | This spatial correspondence is observed over multiple unit cells,... | 1 | Partially Supported | Minor | Medium |
| B-03 | the corresponding conductance profiles in Fig. 2(d) exhibit a... | 2 | Supported | none | Medium |
| B-04 | The conductance along these diagonal directions remains finite, which... | 1 | Unsupported | Minor | Medium |
| B-05 | a pronounced zero-bias conductance peak is observed at the... | 1 | Supported | none | Medium |
| B-06 | the recurring site-dependent contrast demonstrates that the intra-unit-cell modulation... | 1 | Partially Supported | Minor | Medium |
| B-07 | The well-defined coherence peaks indicate that the measurements probe... | 1 | Partially Supported | Minor | Medium |
| B-08 | the oxygen-centered enhancement and copper-site suppression are associated with... | 2 | Partially Supported | Major | Medium |
| C-01 | The sample is described by a bilayer tight-binding Hamiltonian... | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | Microscopic calculations incorporating the bilayer electronic structure and realistic... | 2 | Partially Supported | Major | Medium |
| C-03 | The pair-transfer amplitude therefore satisfies J(y, x) = −J(x,... | 1 | Supported | none | High |
| C-04 | The LDOS is largest above Cu sites, where the... | 1 | Supported | none | High |
| C-05 | Our results reveal how the sign-changing d-wave superconducting order... | 2 | Partially Supported | Major | Medium |
| C-06 | providing complementary evidence for unconventional pairing symmetry in cuprates | 1 | Supported | none | Medium |
| C-07 | the application of JSTM to directly investigate the microscopic... | 1 | Supported | none | Medium |
| D-01 | Corner-junction measurements revealed a π phase shift between orthogonal... | 1 | Supported | none | Low |
| D-02 | Josephson experiments on twisted cuprates junctions have reported contrasting... | 1 | Supported | none | Low |
| D-03 | Pb tips and Bi2 Sr2 CaCu2 O8+δ (Bi2212) nanoflake... | 1 | Supported | none | Low |
| D-04 | Recently, JSTM has been applied to monolayer FeSe/SrTiO3 ,... | 1 | Supported | none | Medium |
| D-05 | Šmakov et al. first proposed JSTM as a probe... | 1 | Supported | none | Medium |
| D-06 | we became aware of an independent study reporting similar... | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Choubey and P. J. Hirschfeld, Theory of Josephson scanning microscopy with s-wave tip on unconventional sup | full_text | confirmed |
| C-002 | O. Naaman, W. Teizer and R. C. Dynes, Fluctuation Dominated Josephson Tunneling with a Scanning Tunneling Micr | full_text | confirmed |
| C-003 | T. Wei, Y. Liu, W. Ren, Z. Liang, Z. Wang and J. Wang, Direct real-space imaging of sign-reversal superconduct | full_text | confirmed |
| C-004 | R. Li et al., Nodeless d-wave pairing in monolayer FeSe revealed by intra-unit-cell Josephson interferometry,  | abstract | confirmed |
| C-005 | J. Liu et al., Evolution of incommensurate superstructure and electronic structure with Pb substitution in (Bi | abstract | confirmed |
| C-006 | P. Choubey, A. Kreisel, T. Berlijn, B. M. Andersen and P. J. Hirschfeld, Universality of scanning tunneling mi | abstract | confirmed |
| C-007 | I. K. Drozdov et al., Phase diagram of Bi2Sr2CaCu2O8+δ revisited, Nat. Commun. 9, 5210 (2018) | abstract | unverified |
| C-008 | J. Šmakov, I. Martin and A. V. Balatsky, Josephson scanning tunneling microscopy, Phys. Rev. B 64, 212506 (200 | abstract | confirmed |
| C-009 | H. Kimura, R. P. Barber Jr., S. Ono, Y. Ando and R. C. Dynes, Scanning Josephson tunneling microscopy of singl | metadata | unverified |
| C-010 | M. H. Hamidian et al., Detection of a Cooper-pair density wave in Bi2Sr2CaCu2O8+x, Nature 532, 343 (2016) | metadata | unverified |
| C-011 | Y. Zhu et al., Presence of s-wave pairing in Josephson junctions made of twisted ultrathin Bi2Sr2CaCu2O8+x fla | metadata | unverified |
| C-012 | C. C. Tsuei and J. R. Kirtley, Pairing symmetry in cuprate superconductors, Rev. Mod. Phys. 72, 969 (2000) | metadata | unverified |
| C-013 | D. A. Wollman, D. J. Van Harlingen, W. C. Lee, D. M. Ginsberg and A. J. Leggett, Experimental determination of | metadata | unverified |
| C-014 | C. C. Tsuei et al., Pairing symmetry and flux quantization in a tricrystal superconducting ring of YBa2Cu3O7-δ | metadata | unverified |
| C-015 | Y. M. Ivanchenko and L. A. Zil'berman, The Josephson effect in small tunnel contacts, Sov. Phys. JETP 28, 1272 | none | unverified |
| C-016 | S. H. Joo et al., Nano Lett. 19, 1112 (2019), as cited in [35] | none | unverified |
| C-017 | M. T. Randeria, B. E. Feldman, I. K. Drozdov and A. Yazdani, Scanning Josephson spectroscopy on the atomic sca | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists or is referenced; the paper's raw data are not available, so values from Fig. 1(d) and Fig. 2(c,d) were read from the figures and carry reading error.
- The Supplemental Material of [38] was not available; [43] and [35] could not be reached.
- [44], [45], [42], [32], [30] were read at abstract level only; [33], [34], [16], [6], [14], [15] at the record level.
- The registry of the overlay and the scale-bar discrepancy rest on my reading of the rendered figures.
- The whole method was run in one agent; Phase 7 was not run by a fresh agent (see 07_verification.md).
- Technique cards were removed for the ablation; ad hoc items P-23 to P-26 stand in for them.
