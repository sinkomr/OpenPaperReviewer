# Review of "Dirac semimetal strontium iridate thin films with strong spin-orbit interaction for magnetic heterostructures"

| | |
|---|---|
| Paper | arXiv:2511.02998, v1 |
| Notices on the paper | none found on the arXiv listing or the journal DOI record (publisher page not read) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The journal version (J. Phys. Chem. Solids, under a different title) was not reviewed and may differ.

## 1. Summary

The paper reports sputtered SrIrO3 films on five substrates (XRD, AFM, XPS, resistance against temperature) and magnetoresistance and Hall data on a SrIrO3 film, a La0.7Sr0.3MnO3 film and a bilayer. The films grow with one out-of-plane orientation, their resistance curves differ between substrates, and the three magnetotransport samples differ. The main conclusions go further than the data. The strain state and cell volume assume the in-plane parameter equals the substrate's. Magnetotransport was not compared between substrates. Oxygen content was not measured or varied. No measurement isolates a spin–orbit effect. The printed resistance model with its tabulated parameters does not reproduce the measured curves, and two figures give sheet resistances 5–16 times apart. The most basic reason is that the quantities the conclusions name (strain, oxygen content, spin–orbit-driven transport) were largely not measured.

**In plain language.** The authors grew very thin films of a metal oxide on different crystal bases and measured how they conduct electricity. The films do behave differently on different bases. The paper does not show why, because the suggested causes were assumed and not measured. Some numbers and figures also disagree with each other and need correcting.

## 2. What the paper establishes

- Films on SrTiO3, LSAT and NdGaO3 show four (00k) reflections (A-02), with out-of-plane spacings that are expanded from bulk (part of A-05).
- The LSAT film is much smoother than those on SrTiO3 and NdGaO3 (A-08).
- Sr 3d doublets are visible for two films (B-07), and Ir 4f splitting is about 3 eV in four (B-02, B-08).
- Films on different substrates have different resistance curves, with a low-temperature upturn in several (E-03, C-02, C-07).
- At 10 K the SrIrO3 film has a linear electron-like Hall signal and small negative high-field MR (D-03); the bilayer differs from a single manganite film (D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Strain state and unit-cell volume are assumed (A-05, A-06)

Only symmetric scans are shown. V is computed as a²c with a the substrate parameter, so V follows the substrate almost by construction (the table values reproduce exactly this way). On LaAlO3, with 4.5% mismatch, c = 0.397 nm is nearly bulk; a coherent film would be near 0.405–0.411 nm (ν = 0.2–0.3), which points to relaxation (Table 1; [C-002], [C-001]). The volume trend is not established (A-06); the strain conclusion must be narrowed to out-of-plane expansion on some substrates (A-05). Reciprocal-space maps and thicknesses would settle it.

#### I-2: Spin–orbit effect, strain tuning and oxygen control are not demonstrated (E-02, E-04, E-05, E-06)

The Ir 4f core splitting is atomic and says nothing about transport; MR (−0.18% at 7 T) and linear Hall are not analysed for any spin–orbit quantity (E-02). MR and Hall exist for one film of each kind, with no comparison between substrates (E-04), so tunability of spin–orbit-driven transport is not shown (E-05). Oxygen content was neither varied nor measured, so joint control by strain and oxygen is not shown (E-06). Needed: a spin–orbit-sensitive observable measured against measured strain and oxygen content.

### 3.2 Major

#### I-3: Resistance model, parameters and interpretation (C-01, C-02, C-03, C-06)

Table 3 put into Eq. (1) does not give the curves. For SrTiO3 it predicts 82 Ω at 5 K and 35 Ω at 300 K against 60 and 74 Ω measured. Reading the last term as c ln(T/T3), the form the text on p.9 and p.14 implies, repairs four films but not LSAT (250 Ω predicted at 5 K, 208 measured). In that form the logarithm falls on cooling and opposes the upturn, contrary to the stated joint origin. TK = 135 K comes from a nearly flat curve. The Kondo origin of the upturn is a fit assumption (recomputation in the methods file, Topic 3). The equation actually used, uncertainties and field-dependent data would resolve this.

#### I-4: Sheet resistances disagree between figures (C-09)

Fig. 4a gives about 275 Ω (NdGaO3) and 60 Ω (SrTiO3); Fig. 6 gives about 1300 and 1000 Ω. The two sets are probably different samples (Montgomery geometry against patterned Hall bars), but the paper does not state the thickness of the Fig. 4 films, and its 10–50 nm range does not cover the gap at equal resistivity. If the values are right, films on one substrate differ more (up to 16 times) than films on different substrates in Fig. 4a (about 5 times). Until this is explained the reader cannot say which values Table 3 and the comparisons rest on.

#### I-5: The bilayer interpretation (D-07, D-08)

The bilayer and the single manganite film differ in manganite thickness (25 against 40 nm) as well as in the iridate cap, so the differences are not attributable to interface spin–orbit coupling. The stated consistency with resistive shunting is not shown: a two-layer estimate from the paper's own single films gives about 63 Ω and a positive Hall voltage (+9 µV at 7 T), while about 22 Ω and −10 µV are measured. The estimate assumes layer resistivities do not change in the bilayer, so it leaves open the defect-chemistry change the paper also invokes, for which no data are given. The Hall sign survives a doubling of the manganite resistivity. An earlier report on this kind of stack also found less resistance than parallel layers give and invoked an interface channel [C-003].

#### I-6: Reading of XPS differences (B-03, B-09)

A 0.11 eV difference in splitting, from one film with a 0.1 eV energy uncertainty, is read as better oxygen stoichiometry. That film also has the largest Sr/Ir ratio, highest roughness and largest TK. No vacancy content or quality measure is set against the splitting.

![Fig. 3 panels b and c are the same spectrum](figures/fig3_panels_b_c.png)

*Panels (b) and (c) are identical; (c) is captioned as Sr 3d. From Fig. 3 of Ovsyannikov et al., arXiv:2511.02998v1; cropped and downscaled. (This is B-06, a Minor point.)*

#### I-7: Transport attribution and title (C-04, E-01, E-03)

Transport differs between substrates, but thickness is unstated, orientation and roughness change with substrate, and there is one film each, so strain and defect chemistry are not isolated. "Dirac semimetal" is taken from the literature [C-005, C-004]; no measurement here probes it.

#### I-8: Proposed engineering route (E-07)

No magnetotransport quantity is shown against substrate, strain or oxygen.

## 4. Minor and cosmetic points

- A-01: in-plane epitaxy on SrTiO3 and LSAT asserted; the opened reference covers NdGaO3.
- A-03: c is not a monotonic function of the substrate parameter.
- A-04: text gives c = 0.402–0.404 nm; Table 1 gives 0.397–0.403 nm.
- A-07: the parabola in Fig. 2S misses the bulk point and rests on assumed volumes.
- A-09: skewness 11 with kurtosis 4.98 is impossible (kurtosis ≥ skewness² + 1 = 122).
- A-10: the Fig. 2b profile spans about 1.7 nm, not 0.7 nm.
- A-11: AFM images for PMN-PT and LaAlO3 are cited but missing.
- B-01: the SrTiO3 splitting is 3.03 eV in Table 2, not 2.99 eV.
- B-02: a splitting near 3 eV does not identify Ir4+.
- B-04: the two-site Ir assignment rests on one untested peak model.
- B-05: Sr/Ir shows no correlation with mismatch.
- B-06: Fig. 3c repeats Fig. 3b.
- B-08: four films, not "all".
- C-05: qT² and pT⁵ are negligible below 20 K, as the conclusion says, but reach 5–15 Ω at 300 K; say which range is meant.
- C-07: causes of the upturn not tested.
- C-08: the T^5/2 law is cited to a paper on SrIrO3 optics.
- C-10: the CaMnO3 calculation is ref. [31], not [24, 25].
- D-01: MR never changes sign; only its slope does.
- D-02: the "1.5 times" reduction cannot be read from Fig. 7a.
- D-04: current not stated; neff values are effective numbers.
- D-05: µe/µh ≈ 0.3 is given without values or a statement of which materials it compares.
- D-06: Eq. (2) denominator sign.
- D-09: Hall data do not show magnetoresistance.
- Reference list: [22] DOI points to a different article; [7] title differs from its DOI record; [34] repeats [15]; [41] repeats [38]. Table 1 volume unit should read 10⁻³ nm³.

## 6. References

Ref. [28] supports a Kondo-plus-logarithm model but not Eq. (1) as printed [C-001]. Ref. [20] supports epitaxy on NdGaO3 only [C-003]. Ref. [46] does not give the manganite T^5/2 law [C-005]. Ref. [47] supports µe > µh; the quoted ratio does not say which materials it compares [C-004]. Ref. [43] supports the manganite upturn, not a bilayer shift [C-008]. Ref. [48] is described consistently with its abstract [C-009]. Refs. [24] and [25] could not be judged for the splitting statements: [24]'s main text gives no value and [25] was read as abstract only [C-002, C-007].

## 7. Methods

XPS settings and the measurement geometry are described clearly, and MR sweeps in both directions overlap. Gaps: no in-plane lattice data; no thickness for the structural and Fig. 4 films; nine-parameter fits without uncertainties; Hall current missing; no thickness-matched bilayer control; one film per condition; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1–3):

1. Reciprocal-space maps and thickness for all films.
2. Magnetotransport on several strain states, with a low-field analysis giving a spin–orbit quantity.
3. Measured oxygen content, or an annealing series.
4. Fit equation, code and uncertainties; one film list reconciling Figs. 4 and 6.
5. Bilayer controls with equal manganite thickness.
6. Corrected Fig. 3c, AFM statistics and missing images.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: Dirac semimetal films with strong spin–orbit interaction | established in part |
| E-02: SOI impact revealed by XPS, MR, Hall | not established |
| E-03: strain influences electron transport | established in part |
| E-04: strain influences magnetic transport | not established |
| E-05: tunability of SOI-driven transport | not established |
| E-06: strain and oxygen jointly control transport | not established |
| C-02: Kondo scattering observed | established in part |
| A-05: biaxial strain from mismatch | established in part |
| A-06: volume falls with mismatch | not established |
| D-07: interface SOC modulates MR and Hall | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cube-on-cube epitaxy on STO and LSAT | 1 | Unsupported | Minor | Medium |
| A-02 | (00k) reflections on three substrates | 1 | Supported | none | High |
| A-03 | c depends on substrate parameter | 1 | Partially Supported | Minor | High |
| A-04 | cf = 0.402–0.404 nm on compressive substrates | 1 | Contradicted | Minor | High |
| A-05 | biaxial strain established by XRD | 1 | Partially Supported | Major | High |
| A-06 | unit-cell volume falls with mismatch | 2 | Unsupported | Critical | High |
| A-07 | parabolic V(m) | 1 | Unsupported | Minor | High |
| A-08 | lowest RMS on LSAT | 1 | Supported | none | Medium |
| A-09 | skewness 11 with kurtosis 4.98 | 1 | Contradicted | Minor | High |
| A-10 | 0.7 nm peak-to-peak | 1 | Contradicted | Minor | High |
| A-11 | RMS ≈ 6 nm on PMN-PT and LaAlO3 | 1 | Cannot Evaluate | Minor | High |
| B-01 | εSO range | 1 | Contradicted | Minor | High |
| B-02 | εSO ≈ 3 eV as evidence for Ir4+ | 1 | Partially Supported | Minor | Medium |
| B-03 | larger εSO read as better stoichiometry | 2 | Unsupported | Major | High |
| B-04 | two Ir environments from A/B fit | 2 | Unsupported | Minor | Medium |
| B-05 | Sr/Ir correlates with strain | 2 | Unsupported | Minor | High |
| B-06 | Fig. 3c as Sr 3d | 1 | Contradicted | Minor | High |
| B-07 | Sr 3d doublet, 1.8 eV | 1 | Supported | none | High |
| B-08 | εSO ≈ 3 eV for all films | 1 | Partially Supported | Minor | High |
| B-09 | variations correlate with vacancy content and quality | 2 | Unsupported | Major | High |
| C-01 | Eq. (1) fits the data | 1 | Contradicted | Major | High |
| C-02 | Kondo scattering observed | 2 | Partially Supported | Major | Medium |
| C-03 | TK = 135 K on PMN-PT | 2 | Unsupported | Major | Medium |
| C-04 | strain and defect chemistry control transport | 2 | Unsupported | Major | High |
| C-05 | qT² and pT⁵ negligible | 1 | Partially Supported | Minor | High |
| C-06 | upturn from Kondo plus e–e disorder | 2 | Contradicted | Major | Medium |
| C-07 | upturn below 20 K in all three structures | 1 | Partially Supported | Minor | High |
| C-08 | T^5/2 law cited to [46] | 1 | Unsupported | Minor | High |
| C-09 | sheet resistance of the five films | 1 | Unsupported | Major | High |
| C-10 | CaMnO3 ab initio support cited to [24, 25] | 1 | Unsupported | Minor | Medium |
| D-01 | MR sign changes twice | 1 | Contradicted | Minor | High |
| D-02 | SrIrO3 coating reduces "MR difference" 1.5× | 2 | Unsupported | Minor | Medium |
| D-03 | SrIrO3 n-type with negative MR | 1 | Supported | none | Medium |
| D-04 | effective carrier densities | 1 | Partially Supported | Minor | Medium |
| D-05 | µe/µh ≈ 0.3 | 1 | Unsupported | Minor | High |
| D-06 | two-carrier Hall formula | 1 | Contradicted | Minor | High |
| D-07 | interface with strong SOC modulates MR and Hall | 2 | Partially Supported | Major | High |
| D-08 | consistent with resistive shunting | 2 | Unsupported | Major | Medium |
| D-09 | Hall response shows negative MR | 1 | Unsupported | Minor | High |
| E-01 | title: Dirac semimetal films with strong SOC | 2 | Partially Supported | Major | Medium |
| E-02 | SOI impact revealed by XPS, MR, Hall | 2 | Unsupported | Critical | High |
| E-03 | strain influences electron transport | 2 | Partially Supported | Major | High |
| E-04 | strain influences magnetic transport | 2 | Unsupported | Critical | High |
| E-05 | tunability of SOI-driven transport by strain | 2 | Unsupported | Critical | High |
| E-06 | strain and oxygen stoichiometry jointly control transport | 2 | Unsupported | Critical | High |
| E-07 | route for engineering interfaces | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Rimal et al., Strain-dependent insulating state and Kondo effect in epitaxial SrIrO3 films, Phys. Rev. Materials 8, L071201 (2024) | full_text | confirmed |
| C-002 | R. Choudhary et al., Semi-metallic SrIrO3 films using solid-source metal-organic molecular beam epitaxy, APL Materials 10, 091118 (2022) | full_text | confirmed |
| C-003 | G. A. Ovsyannikov et al., Spin mixing conductance and spin magnetoresistance of the iridate/manganite interface, Phys. Rev. B 107, 144419 (2023) | full_text | confirmed |
| C-004 | N. Manca et al., Balanced electron-hole transport in spin-orbit semimetal SrIrO3 heterostructures, Phys. Rev. B 97, 081105(R) (2018) | full_text | confirmed |
| C-005 | K. Sen et al., Strange semimetal dynamics in SrIrO3, Nature Communications 11, 4270 (2020) | full_text | confirmed |
| C-006 | X. Wang and X.-G. Zhang, Low-temperature resistivity in a nearly half-metallic ferromagnet, Phys. Rev. Lett. 82, 4276 (1999) | full_text | confirmed |
| C-007 | S. Suresh et al., Tunable charge transport properties in non-stoichiometric SrIrO3 thin films, J. Phys.: Condens. Matter 36, 425601 (2024) | abstract | confirmed |
| C-008 | W. Niu et al., Evidence of weak localization in quantum interference effects observed in epitaxial La0.7Sr0.3MnO3 ultrathin films, Scientific Reports 6, 26081 (2016) | full_text | confirmed |
| C-009 | R. Sobhanan Helen, W. Prellier, P. Padhan, Evidence of weak antilocalization in quantum interference effects of (001) oriented La0.7Sr0.3MnO3-SrRuO3 superlattices, J. Appl. Phys. 128, 033906 (2020) | abstract | confirmed |
| C-010 | W. Surta et al., Interface doping and the effect of strain and oxygen stoichiometry on the transport and electronic structure properties of SrIrO3 heterostructures, arXiv:2406.01845 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- The journal version and the publisher page were not read.
- Missing from the supplement: growth-mode description on LaAlO3 and PMN-PT, their AFM images, Sr 3d for the SrTiO3 film. No raw data.
- Read as preprints: [20], [28], [37], [46], [47] and the benchmark arXiv:2406.01845. The Critical findings rest mainly on the paper itself.
- Abstract only: [25], [48]. Not opened: [21], [22], [27], [29]–[31] and background references. Supplementary material of [24] not opened.
- The statement that Ir 4f splitting hardly depends on valence is from recollection (B-02).
- Values read from plots carry reading uncertainties of a few percent.
- "Citation verification: all" includes two sources read as abstract only ([25], [48]); no finding rests on more than their abstracts state.
