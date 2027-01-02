# Review of "Magnetic structure of EuZn2Sb2 single-crystal thin-film"

| | |
|---|---|
| Paper | arXiv:2601.16365v2 |
| Notices on the paper | none found on the arXiv listing; published version (doi:10.1103/yvm1-qmh9) not opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (Weber, Zhang and Łażewski at abstract level) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper calculates the band topology of EuZn2Sb2 for four magnetic states and measures resonant x-ray scattering on a thin film. The measurement clearly shows an AFM reflection at (0,0,1/2) and a broad, temperature-dependent component at (0,0,1) that indicates ferro-stacked correlations over a short distance along c. The further steps are weaker: that the ferro part sits in the top three layers, separate from the AFM layers, and that the top layers are a Weyl semimetal and the rest a topological crystalline insulator. The single most important reason is that a three-layer region has no bulk Weyl phase to be assigned from bulk calculations, and the depth structure itself rests on fits that are not shown.

**In plain language.** The material's tiny magnets were seen to line up in alternating layers, and there is also a sign that a few layers line up the same way. The paper does not show where those few layers are. Its suggestion that the top of the film is one kind of "topological" material is not established; that the rest is another kind rests on calculation and on a moment direction it did not measure.

## 2. What the paper establishes

- A doubling of the period along c appears below about 12.9 K (C-01), with T_N consistent with bulk reports (A-01).
- A temperature-dependent magnetic component peaked at (0,0,1) coexists with it (C-02); the polarisation and angle choice that suppresses charge scattering is sound (C-04).
- The ferro component is much shorter-ranged along c than the AFM order; this rules out a uniform canted moment through the film.
- Laue fringes support a crystalline film of roughly 90 layers (D-03).
- The calculated out-of-plane AFM state has a symmetry-allowed Dirac crossing at these settings (B-03); the 4f placement agrees with photoemission (B-01).
- A preference for in-plane AFM moments is reasonable, and bulk critical fields support it (E-04).
- With in-plane AFM order the calculated class is a topological crystalline insulator, as an independent calculation also finds [C-004] (B-02).

## 3. Main problems

### 3.1 Critical

#### I-1: A Weyl semimetal in the surface layers is not established (E-06)

The assignment combines bulk DFT with an inferred depth structure. Weyl nodes live in the three-dimensional Brillouin zone of a periodic crystal; a region of three layers (about 2.3 nm) has quantised sub-bands along c, and no slab calculation was made. The DFT is for unoxidised material while the FM layers are attributed to oxidation, the FM moment direction was not measured, and the Fermi level is not tied to the film (B-06). The paper words this as a proposal; a slab calculation and a surface-resolving electronic measurement would test it.

### 3.2 Major

#### I-2: Depth structure: separation, top location and layer counts (D-01, D-02, D-04)

The breadth of the l = 1 signal shows short range along c; a width estimate for three ferro layers (0.886/3 = 0.30 r.l.u. at half maximum) matches the quoted extent. It does not show that these layers are at the top, or that the AFM order stops below them. The layer-sum argument needs 84 + 3 against 88 to be resolved, no uncertainties or fit curves are given, and the model is in a placeholder reference. Fringe periods fitted by this review to the points plotted in Fig. 4a and 4b correspond to about 93 (AFM) and 91 (total) layers, so they do not show the AFM stack to be thinner; this is not a scattering-model fit. A joint depth-profile fit, or depth-sensitive XMCD or reflectometry, would settle it.

#### I-3: Conclusions about what was resolved and how the orders are related (E-07, E-05, E-01)

The disputed moment direction was not measured, so the debate is not reconciled by this work. The statement that AFM order induces the FM order appears only in the Conclusion, as a suggestion; the onset of the ferro signal is not resolved, and the EuCd2Sb2 precedent concluded the opposite, that the orders are uncoupled [C-006]. The text says "possibly" in places but also that surface oxidation explains the FM layers and that the lower layers are unoxidised; no oxygen or Eu valence measurement is reported. Eu3+ carries no moment in its ground state, so fully oxidised layers could not give the signal.

#### I-4: Topological crystalline insulator in the lower layers (E-08)

The AFM part of the film is thick enough for a bulk classification to be a guide, and the in-plane class is supported [C-004]. It applies only if the moments lie in the plane, which this work did not measure; along c the paper's own calculation gives a Dirac semimetal. The statement stands as a conditional, calculated expectation.

#### I-5: Weyl phase for FM order (B-04)

No node positions or chiralities are given. An independent calculation supports a Weyl pair for out-of-plane FM [C-005]; for in-plane FM nothing shown or read supports it.

#### I-6: Topological protection of TCI and Dirac phases (B-07)

The paper says carriers in these phases have no protection by topology, and calls the lower layers' carriers trivial. A TCI is a topological phase protected by crystal symmetry, and Dirac semimetals are protected by topology and symmetry [C-004; C-013].

## 4. Minor and cosmetic points

- The 0.2 eV position of the Dirac point is relative to the GGA Fermi level. The films are hole doped, and published work found GGA gives a spuriously metallic EuZn2Sb2 and that matching photoemission needs a lower Fermi level [C-005] (B-06).
- Fig. 2e, which alone does not show the in-plane class, differs from Fig. 2g by a few tenths of an eV although only the moment direction changes, and shows no gapped crossing near the energy of the Dirac point; the comparable gap in EuCd2Sb2 was about 0.01 eV [C-007] (B-02).
- Onset of the ferro signal at 13 K is not resolved in Fig. 3b (C-03).
- Degeneracy in the AFM states needs inversion as well as non-symmorphic time reversal (B-05).
- Li et al. did compute FM energies (A-04); most topology cases were already calculated in cited work (A-05).
- The Eu2O3 passivation is shown for EuO, not this compound (E-02).
- Fig. 3b traces are scaled without saying so.
- 88 layers is about 67 nm against a 50 nm target.
- Ref. [29] is a placeholder. Temperatures are 3.8 K in Methods and 3.5 K in figures.
- Not judged: the Weber half of the moment-direction history (A-02) and the Zhang et al. criticism (A-03).

## 5. Concerns raised at intake

None; standard review.

## 6. References

Li et al. and Sprague et al. support the uses checked, with the limits above. Heinrich et al. report the mechanism as a proposed, untested explanation. May et al. confirm the c-axis proposal. Honma et al. concern NdBi, a different compound and class. Averyanov et al. concern EuO. Weber et al. and Łażewski et al. were read only as abstracts, which do not settle their use.

## 7. Methods

The REXS geometry and temperature series are sound. Gaps: fits and uncertainties not shown; no energy, polarisation or in-plane scans; one film with no valence or carrier data; DFT without invariants, slab or functional check; data on request only.

## 8. What would settle the open questions

1. **(smallest set for I-1)** A slab calculation for the proposed depth structure, plus an electronic probe that resolves the surface.
2. A joint depth-profile fit to Fig. 3a and 4, shown with uncertainties (I-2).
3. REXS on a capped film and Eu valence by XAS (I-3).
4. Linear polarisation analysis of the l = 1/2 peak (I-3, I-4).
5. Node search with chiralities, symmetry indicators and a hybrid-functional check (I-5, B-02, B-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: in-plane AFM is a TCI | established, with the cited calculation |
| B-03: out-of-plane AFM is a Dirac semimetal | established |
| B-04: FM order is a Weyl semimetal | established in part |
| C-01: A-type AFM peak | established |
| C-02: broad signal is FM order | established |
| D-01: three FM layers | established in part |
| D-04: separated layers, FM on top | established in part |
| E-06: surface layers are a WSM | not established |
| E-08: lower layers are a TCI | established in part |
| E-07: debate reconciled | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | T_N about 13 K | 1 | Supported | | High |
| A-02 | Moment-direction disagreement | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Zhang predicted a metal | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Gaps in Li and Sprague | 1 | Partially Supported | Minor | High |
| A-05 | Topology undetermined | 2 | Partially Supported | Minor | High |
| B-01 | U = 2.5 eV | 1 | Supported | | High |
| B-02 | In-plane AFM TCI | 2 | Supported | | Medium |
| B-03 | Out-of-plane AFM Dirac | 2 | Supported | | Medium |
| B-04 | FM Weyl | 2 | Partially Supported | Major | Medium |
| B-05 | Degeneracy symmetry | 1 | Partially Supported | Minor | High |
| B-06 | Dirac point below E_F | 2 | Partially Supported | Minor | Medium |
| B-07 | No topological protection | 2 | Contradicted | Major | High |
| C-01 | AFM peak | 1 | Supported | | High |
| C-02 | FM signal | 2 | Supported | | Medium |
| C-03 | FM onset at 13 K | 2 | Partially Supported | Minor | High |
| C-04 | Polarisation choice | 1 | Supported | | High |
| D-01 | 3 FM layers | 2 | Partially Supported | Major | Medium |
| D-02 | 84 AFM layers | 2 | Unsupported | Major | Medium |
| D-03 | 88 layers total | 1 | Supported | | Medium |
| D-04 | Spatial separation, top | 2 | Partially Supported | Major | Medium |
| E-01 | Oxidation explains | 2 | Unsupported | Major | High |
| E-02 | Eu2O3 layer | 2 | Partially Supported | Minor | Medium |
| E-03 | EuCd2Sb2 mechanism | 2 | Supported | | High |
| E-04 | In-plane preference | 2 | Supported | | Medium |
| E-05 | AFM induces FM | 2 | Unsupported | Major | High |
| E-06 | Surface WSM | 3 | Unsupported | Critical | High |
| E-07 | Debate reconciled | 2 | Partially Supported | Major | High |
| E-08 | Lower layers TCI | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Weber et al. 2006 | abstract | confirmed |
| C-002 | May et al. 2012 | full text (arXiv) | confirmed |
| C-003 | Zhang et al. 2008 | abstract | confirmed |
| C-004 | Li et al. 2025 | full text (arXiv) | confirmed |
| C-005 | Sprague et al. 2024 | full text (arXiv) | corrected |
| C-006 | Heinrich et al. 2024 | full text (arXiv) | corrected |
| C-007 | Soh et al. 2018 | full text (arXiv) | confirmed |
| C-008 | Lee et al. 2025 | full text (arXiv) | confirmed |
| C-009 | Averyanov et al. 2015 | full text (arXiv) | confirmed |
| C-010 | Łażewski et al. 2021 | abstract | confirmed |
| C-011 | Wang et al. 2020 | full text (arXiv) | confirmed |
| C-012 | Honma et al. 2023 | full text (arXiv) | confirmed |
| C-013 | Armitage et al. 2018 | full text (arXiv) | confirmed |
| C-015 | Fink et al. 2013 | full text (arXiv) | confirmed |
| C-016 | Miller et al. 2022 | full text (OSTI) | confirmed |

## Appendix C: Limits of this review

- The published version and its supplement were not read (publisher refused access); Ref. [29] in v2 is a placeholder, so no fit model was seen.
- Weber et al., Zhang et al. and Łażewski et al. were read as abstracts only.
- Sources read as preprints may differ from the published versions.
- Figure values were read from rendered figures and fringe periods from the points in the PDF's vector graphics; no raw data are available, and no DFT or scattering-model fit was rerun.
- The comparison of moment-rotation gap sizes (B-02) is a judgement.
