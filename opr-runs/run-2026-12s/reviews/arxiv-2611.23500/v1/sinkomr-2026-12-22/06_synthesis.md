# Review of "Synthesis-route-dependent state selection in the frustrated spinel ZnV2O4"

| | |
|---|---|
| Paper | arXiv:2611.23500v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that ZnV2O4 made by microwave-assisted solid-state synthesis (MASS) stays cubic to 4 K and shows an 11 K susceptibility cusp, broad gapless magnetic scattering and partial freezing, and concludes that the synthesis pathway selects the ground state. The measurements on the one sample studied in depth largely hold: unsplit Bragg peaks at 4 K, a magnetic column to 30 meV seen on two spectrometers, and a flat relaxation rate below 40 K. The wider statements go further than the evidence. The main problem is that low-temperature structure and neutron data come from a single pooled batch with no furnace sample measured alongside, and the three optimised batches, checked by susceptibility and laboratory XRD only, reproduce the cusp and the absence of a transition anomaly but show neither the 40 K maximum nor the same magnitude (Fig. S2). No finding is rated Critical.

**In plain language.** The authors made a magnetic material with a fast microwave method and found it behaves differently from the usual furnace-made version. For their main sample this is well shown. It is less clear that the behaviour repeats from batch to batch, or that the method itself, rather than small differences in composition or impurities, is the cause.

## 2. What the paper establishes

- The measured MASS sample keeps an average cubic structure to 4 K (B-01), with peaks near the instrumental resolution (B-05).
- The susceptibility has a frequency-dependent cusp near 11 K of spin-glass size (C-02), with no furnace-type anomaly at 38-57 K (C-06).
- Neutron scattering shows a broad magnetic column to at least 30 meV at 1.4 Å-1 (D-01), consistent with near-neighbour correlations (D-03, D-07), with χ2 and Γ2 flat below 40 K (D-06).
- Disorder can enhance entanglement, as the introduction says (F-05; Ref. [18]).
- The dynamics persist at 1.5 K alongside partial freezing (E-01), and differ from the published furnace-powder results (E-03, E-04).
- Method strengths shown in the paper: X-ray and neutron joint refinement, a non-magnetic phonon reference, a third spectrometer as a cross-check, and deposited raw data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Reproducibility of the low-temperature structural and magnetic state is not shown (F-01; see also A-02, Minor)

All structural, AC and neutron data come from one combined sample (Methods p. 20). The samples offered as independent (Figs. S1, S2) were made by a different, optimised recipe and have no low-temperature diffraction; they do reproduce the 11 K cusp and the absence of a transition anomaly. Methods p. 20 reports, without showing data, that the serial batches of the main recipe agreed by laboratory XRD and susceptibility. Repeat low-temperature XRD on further batches would settle it.

#### I-2: The 40 K feature and the insensitivity to VO2 removal are contradicted or unshown (C-01, A-04, A-05, A-06)

The main sample holds 9.3 wt % VO2. In Fig. S2 the VO2-free samples have no maximum near 40 K and read about 1.5 times higher at 100 K than Fig. 2a, although the SI caption says the 40 K feature is present. The argument that the impurity is non-magnetic rests on Ref. [60], which concerns VO2(B) by its title and was not opened. The 11 K cusp does survive removal. An overlay of both sample sets measured identically, and AC and INS data on a phase-pure batch, would resolve it.

#### I-3: The dynamics near 40 K in AC susceptibility are recorded but not shown to be intrinsic (C-03)

A frequency-dependent χ'' signal is present, including at 105 and 330 Hz with the same 1 mT drive (Table S4). The largest signals, at 660 and 990 Hz, used 0.4 and 0.05 mT, and no empty-holder or phase-pure run is shown, so the reading that it goes beyond spin-glass behaviour stays open. A single-amplitude repeat with those controls would settle it.

#### I-4: Absence of long-range magnetic order is not demonstrated (D-02)

A broad inelastic column shows short-range dynamics but cannot exclude weak order, which would appear in the elastic channel. The paper shows elastic intensity rising at 1.4 Å-1 below 20 K without its Q dependence (the elastic line in Fig. 3 is saturated). An elastic difference cut with a moment limit would settle it.

#### I-5: Cation off-stoichiometry is not excluded (B-04)

The Zn/V mixing refinement did not converge, no model with excess Zn on the V site is tabulated, and the VO2 fraction leaves about 12.5 % of the starting Zn unaccounted for. Composition analysis would settle it.

#### I-6: Route is not isolated as the cause, and generality rests on one compound (F-02, F-03)

No furnace sample was measured by diffraction, magnetometry or neutrons here, and composition, impurity content and particle size all differ or are unmeasured. The data support that the preparation route affects the state of ZnV2O4; they do not show what property does it, or extend to materials in general.

## 4. Minor and cosmetic points

- D-10: 0.16 ps should be 0.13 ps for Γ2 = 5 meV, and ħ/kB(1.5 K) is 5.1 ps, not 3.3 ps.
- D-11: MERLIN Γ2 exceeds PANTHER's by up to a factor of 2 (Fig. S13), not slightly.
- D-05: LET fits fixed Γ2 to PANTHER values, so the analyses are not independent.
- D-12: 120 µeV resolution does not apply over 0.4-30 meV.
- D-04: "no gap" holds down to about 0.5 meV.
- D-08, D-09: Γ1 and χ1 are not given; the 63 % figure uses a susceptibility ratio as a scattering fraction.
- C-04: the Arrhenius fit of T1 gives τ0 near 1e-61 s; use a glass-appropriate law.
- C-05: θ and µeff errors omit the absolute-scale uncertainty.
- B-02: only the 10 K refinement is shown. B-03: the tables do show some fit-metric gains.
- B-06, E-06, E-07, E-02: hypotheses on strain, alternative freezing mechanism, orbital degeneracy and quantum origin are not tested.
- A-08: optimised particles average 1.91 µm against 1.21 µm, not comparable.
- E-05: temperature independence below 18 K was not found in the NaCaNi2F7 source.
- A-02: reproducibility is shown for the optimised recipe by laboratory XRD and susceptibility only.
- F-04: Ref. [26] is a third report of magnetic Bragg peaks. F-05: Ref. [18] supports the statement on enhanced entanglement (F-05, Supported); Refs. [20, 21] do not evidently add to it, a point of citation form.
- Methods topic 2: the text names 400 and 511 reflections where Fig. 1c shows 511 and 440; the caption says 4-300 K for curves of 4-60 K.

## 6. References

The furnace INS comparison [26] and the Husimi ansatz [67] support their use. [22], [39] and [72] support it in part. [18] supports its use (abstract). [48] and [60] could not be opened. [20] and [21] do not evidently support enhanced entanglement from their abstracts. Of 82 references, the records of all with identifiers match apart from the year of [28] and [39].

## 7. Methods

Diffraction and neutron work use complementary probes and deposited data. The gaps are sampling and controls (one batch, no furnace comparison), an unconverged disorder test, susceptibility absolute values and high-frequency AC data without controls, and no elastic magnetic analysis.

## 8. What would settle the open questions

1. Overlay of χ (DC and AC, one amplitude) for the original and a phase-pure batch with controlled field.
2. 4-60 K diffraction on two further MASS batches and a furnace control from the same reagents.
3. ICP composition of each, and a converged refinement with Zn on the V site.
4. Elastic neutron Q cuts at 1.5 K minus 40 K.
5. A table of Γ1, χ1 and integrated weights, and a systematic error on Γ2.

No finding is Critical. Items 1-3 address most of the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Cubic average structure to 4 K | established |
| C-01: Two characteristic temperatures | established in part |
| D-01: Broad magnetic column to 30 meV | established |
| D-02: No long-range magnetic order | established in part |
| D-06: Temperature-independent fluctuations below 40 K | established |
| E-01: Persistent dynamics with partial freezing | established |
| F-01: Pathway reproducibly selects ground state | established in part |
| F-02: Pathway alone selects ground states | established in part |
| F-03: Pathway as a variable for correlated materials | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reaction time cut by three orders of magnitude | 1 | Supported | none | Medium |
| A-02 | Reproducibility across independent samples | 2 | Partially Supported | Minor | High |
| A-03 | VO2 impurity fraction | 1 | Supported | none | Medium |
| A-04 | VO2 cannot cause the low-temperature behaviour | 2 | Partially Supported | Major | Medium |
| A-05 | Optimisation leaves susceptibility unchanged | 2 | Contradicted | Major | High |
| A-06 | No VO2 contribution visible in χm | 2 | Unsupported | Major | Medium |
| A-07 | Larger faceted crystallites than furnace sample | 1 | Supported | none | Medium |
| A-08 | Optimised sample has comparable particle sizes | 1 | Contradicted | Minor | High |
| B-01 | Cubic average structure to 4 K | 2 | Supported | none | High |
| B-02 | Cubic model fits at all temperatures | 1 | Unsupported | Minor | High |
| B-03 | Disorder models fail to improve fit | 1 | Contradicted | Minor | High |
| B-04 | No substantial site mixing or vacancies | 2 | Partially Supported | Major | Medium |
| B-05 | Near resolution-limited peaks | 1 | Supported | none | Medium |
| B-06 | Strain may stabilise the cubic phase | 2 | Unsupported | Minor | High |
| B-07 | Suppression not unique to MASS | 1 | Supported | none | Low |
| C-01 | Two characteristic temperatures | 2 | Partially Supported | Major | High |
| C-02 | Cusp shifts with frequency | 1 | Supported | none | High |
| C-03 | Dynamics at T2 beyond a spin glass | 2 | Partially Supported | Major | Medium |
| C-04 | Arrhenius form for both temperatures | 2 | Partially Supported | Minor | High |
| C-05 | Weiss constant and moment | 2 | Unsupported | Minor | Medium |
| C-06 | Response differs from furnace samples | 1 | Supported | none | Medium |
| D-01 | Broad magnetic column to 30 meV | 1 | Supported | none | High |
| D-02 | No long-range magnetic order | 2 | Partially Supported | Major | Medium |
| D-03 | Correlation length scale | 1 | Supported | none | High |
| D-04 | No excitation gap | 2 | Partially Supported | Minor | High |
| D-05 | Independent analyses agree | 2 | Contradicted | Minor | High |
| D-06 | Temperature-independent fluctuations below 40 K | 2 | Supported | none | Medium |
| D-07 | Short temperature-independent correlation length | 2 | Supported | none | Medium |
| D-08 | Low-energy weight moves to elastic channel | 2 | Partially Supported | Minor | Medium |
| D-09 | 63 % of scattering in fast component | 1 | Unsupported | Minor | High |
| D-10 | Fluctuation and thermal lifetimes | 1 | Contradicted | Minor | High |
| D-11 | MERLIN agrees with PANTHER | 2 | Contradicted | Minor | High |
| D-12 | Combined range at 120 µeV resolution | 1 | Contradicted | Minor | High |
| E-01 | Persistent dynamics with partial freezing | 2 | Supported | none | Medium |
| E-02 | Quantum spin-liquid fluctuations | 3 | Unsupported | Minor | Medium |
| E-03 | Contrast with furnace-sample INS | 2 | Supported | none | High |
| E-04 | No one-dimensional line shape | 2 | Supported | none | High |
| E-05 | Similarity to NaCaNi2F7 | 1 | Partially Supported | Minor | Medium |
| E-06 | Freezing without site disorder | 2 | Unsupported | Minor | Medium |
| E-07 | Orbital degeneracy preserved | 2 | Partially Supported | Minor | High |
| F-01 | Pathway reproducibly selects ground state | 2 | Partially Supported | Major | High |
| F-02 | Pathway alone selects ground states | 3 | Partially Supported | Major | Medium |
| F-03 | Pathway as a variable for correlated materials | 2 | Partially Supported | Major | Medium |
| F-04 | Magnetic Bragg peaks in only two samples | 1 | Contradicted | Minor | High |
| F-05 | Disorder can enhance entanglement | 1 | Supported | none | Medium |
| F-06 | No consensus on ground state | 1 | Supported | none | Medium |
| F-07 | Alternative routes not comprehensively characterised | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., Orbital and spin chains in ZnV2O4, Phys. Rev. Lett. 93, 156407 (2004) | full_text | confirmed |
| C-002 | Syzranov and Ramirez, Eminuscent phase in frustrated magnets: a challenge to quantum spin liquids, Nat. Commun. 13, 2993 (2022) | full_text | confirmed |
| C-003 | Plumb et al., Continuum of quantum fluctuations in a three-dimensional S = 1 Heisenberg magnet, Nat. Phys. 15, 54 (2019) | full_text | confirmed |
| C-004 | Pohle and Jaubert, Curie-law crossover in spin liquids, Phys. Rev. B 108, 024411 (2023) | full_text | confirmed |
| C-005 | Pohle and Shannon, Spin liquids in spin-1 pyrochlore magnets: nematic Coulomb phase, intrinsic spin glass, and its realization in NaCaNi2F7, arXiv (2025) | full_text | confirmed |
| C-006 | Oka et al., Phase transition and V4+-V4+ pairing in VO2(B), J. Solid State Chem. 105, 271 (1993) | metadata | unverified |
| C-007 | Ebbinghaus et al., Crystal structure and magnetic properties of ZnV2O4, J. Alloys Compd. 370, 75 (2004) | metadata | unverified |
| C-008 | Reehuis et al., Crystallographic and magnetic structure of ZnV2O4, Eur. Phys. J. B 35, 311 (2003) | metadata | unverified |
| C-009 | Ueda et al., Magnetic and structural transitions in LixZn1-xV2O4 with the spinel structure, J. Phys. Soc. Jpn. 66, 778 (1997) | abstract | confirmed |
| C-010 | Liu and Bhatt, Evolution of quantum entanglement with disorder in fractional quantum Hall liquids, Phys. Rev. B 96, 115111 (2017) | abstract | confirmed |
| C-011 | Chen et al., Anomalous suppression of large-scale density fluctuations in classical and quantum spin liquids, PNAS 122, e2416111122 (2025) | abstract | confirmed |
| C-012 | Shrivastava and Nagarajan, Modulating the optical and magnetic properties of geometrically frustrated ZnV2O4, Dalton Trans. 49, 15810 (2020) | abstract | corrected |
| C-013 | Prabhu et al., Grain size effect on the phase transformation temperature of nanostructured CuFe2O4, J. Appl. Phys. 109, 013532 (2011) | metadata | unverified |
| C-014 | Topping and Blundell, A.C. susceptibility as a probe of low-frequency magnetic dynamics, J. Phys.: Condens. Matter 31, 013001 (2019) | full_text | confirmed |
| C-015 | Singh et al., Synthesis, structure, morphology and stoichiometry characterization of cluster and nano magnetite, Mater. Chem. Phys. 178, 182 (2016) | metadata | unverified |
| C-016 | McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | abstract | unverified |
| C-017 | Savary and Balents, Disorder-induced quantum spin liquid in spin ice pyrochlores, Phys. Rev. Lett. 118, 087203 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. [25], [48], [60], [61] and [62] were not opened; publisher or repository hosts refused or could not be reached, or (for [61, 62]) only the record was checked. Statements resting on them stay unverified, including the VO2(B) question behind A-04 and A-06 and the 17-day furnace duration in A-01.
- The Zenodo data and raw neutron data were not opened; no refinement or fit was repeated.
- Values read from plots carry the reading uncertainties given in the extraction.
- Retraction and correction notices were checked only through the record lookup.
- The review was not checked by a person.
