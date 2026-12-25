# Review of "Field-induced magnetic quantum phase transitions in a bilayer triangular lattice antiferromagnet K2Co2(HPO3)2(C2O4)(H2O)2"

| | |
|---|---|
| Paper | arXiv:2611.13532v1 |
| Notices on the paper | none found (arXiv listing and Crossref record; publisher page not opened) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports powder 31P NMR on a cobalt bilayer triangular magnet to 26 T and claims a gapless low-field ordered phase (possibly a spin supersolid), a second ordered phase from 6 to 18 T, 1/3 and 2/3 magnetization plateaus, and quantum phase transitions near 4 and 18 T. The measurements show a strongly field-dependent frustrated magnet with a 1/T1 peak at 0.5-2 T, a lineshape change at 8 T, a low-temperature suppression of 1/T1 at intermediate and high fields, and a high-field regime with a gap that grows with field. The phase assignments go well beyond this. The most important reason is that the paper's own shift curve does not show what is read from it: its derivative peaks at 10 T, where a 1/3 plateau would need a minimum, and the shift is only about three quarters of its 26 T value at the claimed 18 T saturation transition.

**In plain language.** The authors measured how atomic nuclei in a magnetic powder respond to magnets and cold. The measurements show the material's magnetism changes a lot with field. Several of the named phases and turning points are not clearly visible in the plotted data. Single crystals and direct magnetization measurements are needed.

## 2. What the paper establishes

- Spectra and relaxation to 0.06 K and 26 T (A-03).
- A susceptibility-like maximum near 15 K with line broadening (B-01), a 1/T1 kink near 10 K (B-04) and a 1/T1 anomaly signalling order at 0.5-2 T (B-05).
- A crossover scale Tx above the ordering estimates (C-05).
- 1/T1 at 3 K largest near 11.5 T (C-10).
- Two 31P lines at 26 T that are a site effect, not order (D-01).
- A gap of 7-9 K (from limited fit windows) up to 18 T rising to about 28 K at 26 T (D-02). The high-field slope, about 2.45 K/T (g about 3.6), is what a Zeeman gap of a polarized Co2+ magnet would give; this is a reviewer calculation from the inset.
- No sign of a dimer-singlet ground state (E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Magnetization plateaus are not shown (E-04, E-05, E-02, E-03)
Fig. 8 has its largest slope at about 10 T. A plateau is a slope minimum; the related bilayer selenite study defines plateaus by dips and transitions by peaks [C-001]. The reduced slope near 15.5 T is about half that on either side, not flat, and about one error bar deep in a smoothed curve. The quoted fractions (0.38 and 0.68 read from the points) keep the Van Vleck term and assume saturation at 26 T. Resolution: bulk high-field magnetization at low temperature, preferably on single crystals, with the linear term subtracted.

#### I-2: No demonstrated transition to full polarization at 18 T (D-03)
At 18 T the shift is 0.76 ± 0.04 of its 26 T value and reaches 0.91 at 20 T. The gap stays finite, about 9 K, with no softening at 18 T, and no TN data exist above 15.5 T. Subtracting a linear background estimated from 22-26 T leaves the shortfall (about 0.78). The paper says in V.B that the transition fields are not determined, yet the abstract and summary assert this one. A change in the slope of the gap with field is visible; a transition is not. Resolution: magnetization and a thermodynamic probe from 15 to 24 T.

#### I-3: No demonstrated quantum phase transition near 4 T (B-09)
TN rises from about 1.85 K at 0.5 T to 2.3 K at 2 T. The next relevant datum is the absence of a peak at 4 T. Nothing tracks TN towards zero; the dashed line in Fig. 9 has no points on it. Resolution: spectra and 1/T1 at 2.5-6 T.

### 3.2 Major

#### I-4: Intermediate-field order and its boundary are over-read (C-01, C-02, C-03, C-06, C-07)
At 1.6 K, spectra at 6, 10, 11.5 and 18 T are single lines. At 8 T the shape changes below about 1.7 K; at 15.5 T no three peaks are visible. The 1/T1 curves fall smoothly through the marked TN, the two TN estimates differ by about 1 K at three fields, and Figs. 5 and 9 give different 1/T1 values at 10 and 11.5 T. Narrower statement: static internal fields appear at 8 T at low temperature, with suppressed low-energy fluctuations over about 8-15.5 T. Resolution: modelled or single-crystal spectra and a thermodynamic boundary.

#### I-5: Low-field claims are stated over a wider range than measured (B-06, B-07)
There is a 1/T1 peak at 0.5-2 T only. Near-linear 1/T1 is shown at 1 and 2 T over short ranges; 4 T has no ordered phase by the paper's account.

#### I-6: Supersolid reading is not diagnostic (B-08)
Non-activated 1/T1 in a powder fits any ordered magnet with gapless modes, and impurity relaxation. The cited comparison identifies supersolids from resolved spectral patterns on a single crystal, and no linear-T law was found in it [C-002]; the cited theory paper does not mention supersolids [C-004].

#### I-7: The gap over 5-18 T (D-05)
There are no 5 T data. At 6 and 8 T the rate below 1 K implies an activation scale near 1 K, not the 7-8 K quoted.

#### I-8: Platform for quantum phase transitions (F-03)
Field-dependent frustrated magnetism is shown; the named transitions are not (I-2, I-3).

## 4. Minor and cosmetic points

- A dome-shaped TN is not shown up to the last data at 15.5 T, as the paper partly concedes (C-04); nothing separates the "possible" AFM3 region from AFM2 (F-02).
- Ref. 42 names the wrong authors: that volume and page is Momoi, Sakamoto and Kubo.
- Structure rests on an unpublished reference (A-01); interlayer decoupling is assumed (A-02).
- Data at 1.6 K against a stated 1.8 K limit (A-04); beta never shown (A-05); 2:1 line ratio not quantified (A-06).
- "Ising-like dimerized" couplings are not supported by ref. 31 (A-07).
- Curie-Weiss fit window and missing constant term (B-02); theta/TN is 23-29, not 20 (B-10).
- Ref. 38 does not contain the entropy-release statement (B-03); refs. 15 and 42 do not say 2/3 plateaus are rare (E-06); ref. 39 is not about Rb2Co2(SeO3)3 (F-04).
- Gap at 11.5 T lacks an uncertainty (C-08); the in-plane-field explanation is untested (C-09).
- Shift still rising about 10 % from 20 to 26 T (D-04); averaging and Van Vleck term unstated (E-01).
- The largest splitting TN is at 15.5 T, not 11.5 T (F-01).
- "powered sample" should read "powdered sample".

## 5. Concerns raised at intake

None (standard review; the run was automated).

## 6. References

Do not support their use: refs. 38, 41, 42, 15, 31, and ref. 39 for Rb2Co2(SeO3)3. In part: 39 (gapless Y phase), 30, 40. Not read: 32 (metadata only), 37 (unpublished), 43 (record not confirmed).

## 7. Methods

Sound: wide temperature and field range, 27Al field calibration, a 30 K check that the high-field double line is a site effect. Gaps: no phase-purity data, no beta or fit windows, no criterion for TN, undescribed averaging and interpolation, no Van Vleck subtraction, no data statement.

## 8. What would settle the open questions

1. Bulk magnetization to at least 26 T below 1.6 K on the same powder, then single crystals. (Smallest set for I-1, I-2.)
2. Spectra and 1/T1 at 2.5-6 T down to 0.1 K. (Smallest set for I-3.)
3. Specific heat or magnetocaloric data for the boundaries, 0-24 T.
4. Modelled powder spectra or single-crystal NMR.
5. beta(T), recovery curves, fit windows, TN criteria and data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: 1/T1 peak 0.5-4 T | established in part |
| B-07: gapless ordered phase | established in part |
| B-08: spin supersolid suggested | established in part |
| B-09: transition near 4 T | not established |
| C-02: splittings 6-18 T | established in part |
| D-03: transition to polarized state at 18 T | contradicted |
| D-05: gap 5-18 T | established in part |
| E-02: slope changes at 10, 15.5, 18 T | established in part |
| E-03: 1/3 and 2/3 values | established in part |
| E-04: 1/3 plateau | contradicted |
| E-05: 2/3 plateau | not established |
| F-03: platform for field-induced transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Interlayer coupling | 2 | Unsupported | Minor | Medium |
| A-03 | Measurement range | 1 | Supported | none | High |
| A-04 | High-field system temperature limit | 1 | Contradicted | Minor | High |
| A-05 | Relaxation exponent and sample quality | 1 | Unsupported | Minor | High |
| A-06 | Two lines and three P sites | 1 | Partially Supported | Minor | Medium |
| A-07 | Ising-like dimer couplings | 2 | Unsupported | Minor | Medium |
| B-01 | Kn maximum and line broadening | 1 | Supported | none | Medium |
| B-02 | Curie-Weiss temperature | 2 | Partially Supported | Minor | Medium |
| B-03 | Short-range-ordered regime | 2 | Partially Supported | Minor | Medium |
| B-04 | Kink in 1/T1 near 10 K | 1 | Supported | none | Medium |
| B-05 | 1/T1 peak and ordering | 2 | Supported | none | Medium |
| B-06 | Peak from 0.5 to 4 T | 2 | Partially Supported | Major | High |
| B-07 | Gapless relaxation in the ordered phase | 2 | Partially Supported | Major | High |
| B-08 | Spin supersolid | 3 | Partially Supported | Major | Medium |
| B-09 | Critical field near 4 T | 3 | Unsupported | Critical | High |
| B-10 | Frustration factor | 1 | Partially Supported | Minor | High |
| C-01 | Line splitting at 8 T | 2 | Partially Supported | Major | Medium |
| C-02 | Splittings from 6 to 18 T | 2 | Partially Supported | Major | High |
| C-03 | Ordering temperatures from splitting | 2 | Unsupported | Major | High |
| C-04 | Dome-shaped TN | 2 | Unsupported | Minor | High |
| C-05 | Tx as crossover | 1 | Supported | none | Medium |
| C-06 | Sharp drop at TN | 2 | Unsupported | Major | Medium |
| C-07 | Agreement of the two TN estimates | 2 | Partially Supported | Major | Medium |
| C-08 | Activated gap at 11.5 T | 2 | Partially Supported | Minor | Medium |
| C-09 | Origin of the gap | 2 | Unsupported | Minor | Medium |
| C-10 | Field dependence of 1/T1 at 3 K | 1 | Supported | none | High |
| D-01 | Two lines at 26 T are two sites | 1 | Supported | none | High |
| D-02 | Gap versus field | 2 | Supported | none | Medium |
| D-03 | Transition to full polarization at 18 T | 3 | Contradicted | Critical | High |
| D-04 | Saturation above 20 T | 2 | Partially Supported | Minor | Medium |
| D-05 | Spin gap from 5 to 18 T | 2 | Partially Supported | Major | High |
| E-01 | Shift as magnetization | 2 | Partially Supported | Minor | Medium |
| E-02 | Slope changes at 10, 15.5, 18 T | 2 | Partially Supported | Major | Medium |
| E-03 | Fraction values at 10 and 15.5 T | 2 | Partially Supported | Major | Medium |
| E-04 | One-third plateau | 3 | Contradicted | Critical | High |
| E-05 | Two-thirds plateau | 3 | Unsupported | Critical | Medium |
| E-06 | Rarity of 2/3 plateau and bilayer origin | 2 | Unsupported | Minor | Medium |
| E-07 | No spin-gapped dimer phase | 2 | Supported | none | Medium |
| F-01 | Phase diagram consistency | 2 | Contradicted | Minor | High |
| F-02 | Intermediate AFM3 phase | 2 | Partially Supported | Minor | Medium |
| F-03 | Platform claim | 2 | Partially Supported | Major | Medium |
| F-04 | Citation of selenite plateaus | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu, Wang et al., Cascade of Spin Liquids in a Bilayer Triangular-lattice Antiferromagnet Rb2Co2(SeO3)3, arXiv:2604.03737 (2026) | full_text | corrected |
| C-002 | Xu et al., NMR study of spin supersolid phases in the triangular-lattice antiferromagnet Na2BaCo(PO4)2, Phys. Rev. B 112, 125163 (2025) | full_text | confirmed |
| C-003 | Cui et al., Proximate deconfined quantum critical point in SrCu2(BO3)2, Science 380, 1179 (2023) | full_text | confirmed |
| C-004 | Sakai and Nakano, Critical magnetization behavior of the triangular- and kagome-lattice quantum antiferromagnets, Phys. Rev. B 83, 100405 (2011) | full_text | confirmed |
| C-005 | Momoi, Sakamoto and Kubo, Magnetization plateau in a two-dimensional multiple-spin exchange model, Phys. Rev. B 59, 9491 (1999) | full_text | confirmed |
| C-006 | Li et al., Gapless quantum spin liquid ground state in the two-dimensional spin-1/2 triangular antiferromagnet YbMgGaO4, Sci. Rep. 5, 16419 (2015) | full_text | confirmed |
| C-007 | Xu, Chen, Wang, Xie, Broholm and Cava, Frustrated Magnetism in a Potential Quantum Material Based on Spin-1/2 Co2+ Dimers, Chem. Mater. 36, 4157 (2024) | abstract | confirmed |
| C-008 | Winter, Magnetic couplings in edge-sharing high-spin d7 compounds, J. Phys. Mater. 5, 045003 (2022) | abstract | confirmed |
| C-009 | Liu and Kee, Non-Kitaev versus Kitaev honeycomb cobaltates, Phys. Rev. B 107, 054420 (2023) | metadata | unverified |
| C-010 | Cui et al., Mermin-Wagner physics, (H,T) phase diagram, and candidate quantum spin-liquid phase in Ba8CoNb6O24, Phys. Rev. Materials 2, 044403 (2018) | full_text | confirmed |
| C-011 | Fu et al., Phys. Rev. B 112, 024402 (2025) (as given in the paper, ref. 43) | none | unverified |
| C-012 | Lu, Yin and Wang, Synthesis and crystal structure of K2Co2(HPO3)2(C2O4)(H2O)2, to be published (2026) | none | unverified |
| C-013 | Fu et al., Berezinskii-Kosterlitz-Thouless region and magnetization plateaus in easy-axis triangular weak-dimer antiferromagnet K2Co2(SeO3)3, arXiv:2501.09619 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The published Chin. Phys. B version was not reviewed.
- No raw data; values are read from plots, with the reading errors noted.
- Ref. 37 is unpublished; refs. 43 and 32 were not read, so statements resting on them are unverified. Several sources were searched for specific statements and not read end to end.
- Ad hoc checklist item P-24 is unverified judgement.
- Phase 7 record: see 07_verification.md.
