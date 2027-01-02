# Review of "Interface and Strain Control of Emergent Weyl Semimetallic Phase in SrNbO3/LaFeO3 Heterostructures"

| | |
|---|---|
| Paper | arXiv:2604.03596v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport on SrNbO3/LaFeO3 bilayers grown on SrTiO3 and a first-principles study, and concludes that interface distortion and strain produce a Weyl semimetal state with a chiral anomaly. The measurements show a large, nearly linear magnetoresistance, a weakly nonlinear Hall resistivity and, for field parallel to current, a window of falling resistance at some temperatures. The topological interpretation is not established. The single most important reason is that the paper does not show that the current flows in the SrNbO3: substrate conduction is not tested, and the resistivity and in-plane-field magnetoresistance are hard to reconcile with a 9 nm conductor. Independently, the negative magnetoresistance is not separated from extrinsic causes, and the computed Weyl point belongs to a model bulk cell, lies about 0.2 eV above the Fermi level and has no computed topological charge.

**In plain language.** The authors see unusual electrical behaviour in a very thin layered material and attribute it to an exotic kind of electron state. The same behaviour could come from the crystal underneath the layers or from how current spreads in a magnetic field, and neither was checked. The computer calculation does not yet show that the exotic state exists in the real sample.

## 2. What the paper establishes

- The SrNbO3 film is oriented along c and the stack is aligned in plane with the substrate (A-02; A-01 in part).
- The bilayer-on-substrate sample has a very low, roughly T² resistivity and a large near-linear magnetoresistance that causes a low-temperature upturn (B-03 in part, B-04; D-01 in part).
- A zero-field feature is visible in the plotted Hall derivative (C-04).
- For field along the current, the resistance falls over an intermediate field range at 6-10 K in two devices (D-02 in part). The three-orientation comparison is a useful piece of work.
- The calculation includes spin-orbit coupling and magnetic order and finds a small anomalous Hall conductivity (E-01 and E-06 in part).

## 3. Main problems

### 3.1 Critical

#### I-1: Conduction in the SrNbO3 layer is not shown (A-04)

The growth (650 °C, SrNbO3 at 2×10⁻⁶ mbar on SrTiO3) is in the pressure range where Herranz et al. found high-mobility conduction from oxygen vacancies inside SrTiO3 substrates [C-001]. No substrate control is reported. Ok et al. did run one for their own SrNbO3 films and found it insulating [C-003], which shows the problem can be absent but not that it is absent here. Estimates (assuming n ~ 10²¹ cm⁻³, µ ~ 10⁴ cm²/Vs from the paper): mean free path about 2 µm, and cyclotron radius about 0.4 µm at 5 T, against a 9 nm film. An 865 % in-plane-field magnetoresistance (Fig. 4b) needs orbits that such a film cannot hold. This is an inference from semiclassical estimates, not a measurement. It would be falsified by an insulating same-process substrate, or by transport that scales with SrNbO3 thickness.

#### I-2: The anomalous Hall contribution is not identified (C-06)

The evidence is a narrow dip in dρxy/dH. The model offered to explain it gives features several times wider than the data (I-6), the width of the data feature does not change between 2 and 50 K, no processing is described, no non-magnetic control is shown, and the calculated anomalous Hall conductivity is very small.

#### I-3: The negative magnetoresistance does not establish a chiral anomaly (D-04, F-01)

Current jetting and field misalignment can produce negative longitudinal magnetoresistance in high-mobility conductors with large transverse magnetoresistance [C-006], and it appears even where chirality is ill defined [C-007]. No angle dependence or probe-position test is shown. The effect is weak in SL5 and much stronger in SL22, which has nominally the same SrNbO3. The claimed emergence of Weyl states and chiral transport therefore rests on neither leg.

#### I-4: No Weyl phase is shown for the strained bilayer (E-03, E-04)

The Berry analysis is made on a bulk SrNbO3 cell repeating the interfacial distortion, not on the interface. The slab cell uses LaFeO3 constants 5.56 × 5.67 Å instead of the 5.52 Å square that SrTiO3 imposes. The touching lies about 0.2 eV above the Fermi level. Opposite curvature in the two bands also occurs for a gapped crossing; a chirality (Berry flux through a closed surface [C-005]) is not computed.

#### I-5: Strain and distortion control is asserted, not tested (F-02)

Strain is never varied, the calculation is not at the substrate strain, and the only comparison sample (bare SrNbO3) is in a supplement that is not available.

### 3.2 Major

#### I-6: The Hall model does not match the Hall data in width (C-05)

The "with anomalous Hall" model gives the same dip–peak–dip sign pattern, but its dip is about 1.8 T wide against about 0.25 T in the data (Figs. 3c,d). No parameters or model axis values are given.

#### I-7: Quoted carrier densities and mobilities come from a fit that misses the data (C-02)

At 5 T and 2 K the fitted σxx is about 0.4 of the measured value and σxy about a third. An anomalous Hall term cannot repair σxx.

#### I-8: The longitudinal magnetoresistance and the topology signatures are narrower than stated (D-02, D-06)

At 6-10 K the magnetoresistance first rises, then falls, then rises (Fig. 4c); it does not "initially decrease". Large linear magnetoresistance and nonlinear Hall response also occur in SrNbO3/SrTiO3 without LaFeO3, where the magnetoresistance was attributed to mobility and the Hall curve to two carrier types [C-004]; none of the signatures is specific to topology.

#### I-9: The bare-SrNbO3 control cannot be checked (D-05)

It is cited to a supplementary figure that was not available.

#### I-10: W1 and W2 cannot be an opposite-chirality pair (E-05)

The plotted curvature is odd in k and no time-reversal breaking is included. Time-reversal partners have the same chirality, so at least two more nodes would be needed [C-005].

#### I-11: The calculation is not connected to the transport (F-03)

No transport quantity is computed beyond a negligible anomalous Hall conductivity, and the node is far from the Fermi level.

## 4. Minor and cosmetic points

- The agreement with earlier SrNbO3 values is not there: the cited study used KTaO3 substrates, its mobility implies a residual resistivity some tens of times higher, its T² coefficient is far from the printed one, and it suggests a very low value on SrTiO3 possibly came from the substrate [C-002] (B-02).
- The printed two-band ρxy expression swaps mobilities between carriers and mixes units; Eqs. (2)–(4) are standard and the correct form is in block C-03.
- A = 5.54×10⁻⁶ µΩ cm K⁻² is about 175 times too small for Fig. 2a, which needs about 9.7×10⁻⁴ (B-01).
- The 2 K and 10 K legends of Fig. 2c appear swapped relative to Figs. 2d-f (C-01).
- MR at 2 K reads about 1120 %, not 1200 %; in-plane field reaches about 865 % (B-03, D-01).
- The left segment of the Fig. 1b axis puts STO (001) near 25.6° instead of 22.75°; no LaFeO3 peak is resolved in the bilayer (A-01).
- c-axis values are printed in nm instead of Å (A-03).
- Reference [58] used KTaO3, not LSAT (G-01).
- The AHC is given in spin-Hall units and the prefactor lacks e/ħ (E-06).
- Guiding-centre behaviour is consistent but not diagnosed (B-05); the MR model has no parameters (D-03); the computed rotation holds for an unstrained cell (E-01); coordinates for the Nb shift are not supplied (E-02).
- Supplement figure numbers are cited inconsistently (S3/S4 for SL22; S7 for both the bare-SrNbO3 data and the Berry components); "Fig. 4(f)" should be Fig. 3(f); Fig. 5 panel letters in the text do not match the figure; W1 is at ky 0.16 in the text and about 0.14 in Fig. 5h.
- Duplicate references: 45/88, 56/93, 62/87, 65/92, 12/74.

## 6. References

Reference [58] does not support the two uses made of it (C-002). References [51] and [81] support their general statements for SrNbO3/SrTiO3 without LaFeO3 (C-003, C-004). Reference [6] supports the introductory theory and is inconsistent with the W1/W2 pairing (C-005). Uncited work on substrate conduction (C-001) and on extrinsic negative magnetoresistance (C-006, C-007) bears directly on the main evidence. Other references were not opened.

## 7. Methods

Sound: orientation and in-plane alignment by XRD; three field orientations; SOC and magnetic order in the calculation. Gaps: no in-plane lattice constants; no substrate control or geometry description; no angle or probe tests; processing undescribed and a fit that misses; one device per thickness with no uncertainties; calculation cell not at the experimental strain; supplement and data not deposited.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Transport on SrTiO3 and LaFeO3/SrTiO3 taken through the same growth sequence, or the bilayer re-measured after removing the films (I-1).
2. Angle-resolved longitudinal magnetoresistance on a Hall bar with spine and edge voltage probes (I-3).
3. Identical Hall derivative processing on bare SrNbO3 and a non-magnetic underlayer (I-2).
4. Interface calculation with in-plane constants fixed to SrTiO3, all nodes and their Chern numbers, and their energy relative to E_F (I-4).
5. Transport at two or more strain states (I-5).

Further: replicate devices, quantum oscillations, multi-band or mobility-spectrum analysis, deposited supplement and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-02: longitudinal MR falls then rises | established in part |
| C-06: anomalous Hall from LFO proximity | not established |
| D-04: chiral anomaly | not established |
| D-06: signatures consistent with topology | established in part |
| E-03: Weyl phase from strain and interface | not established |
| E-04: Berry curvature confirms a node | not established |
| F-01: emergence of Weyl-like states | not established |
| F-02: critical role of strain and distortion | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (00l) reflections | 1 | Partially Supported | Minor | High |
| A-02 | fourfold φ scans | 1 | Supported | — | Medium |
| A-03 | c-axis parameters | 1 | Contradicted | Minor | High |
| A-04 | conduction confined to SNO | 2 | Unsupported | Critical | Medium |
| B-01 | ρ0 and A | 1 | Contradicted | Minor | High |
| B-02 | consistency with earlier SNO | 1 | Contradicted | Minor | High |
| B-03 | size and shape of MR | 2 | Partially Supported | Minor | High |
| B-04 | upturn from the field term | 2 | Supported | — | Medium |
| B-05 | guiding-centre regime | 2 | Partially Supported | Minor | Medium |
| C-01 | nonlinear Hall resistivity | 1 | Partially Supported | Minor | High |
| C-02 | carrier densities and mobilities | 2 | Unsupported | Major | High |
| C-03 | the two-band formula used | 1 | Contradicted | Minor | High |
| C-04 | zero-field dip in derivative | 2 | Supported | — | Medium |
| C-05 | simulation reproduces the structure | 2 | Partially Supported | Major | High |
| C-06 | anomalous Hall from LFO proximity | 2 | Unsupported | Critical | Medium |
| D-01 | perpendicular-field MR | 2 | Partially Supported | Minor | High |
| D-02 | shape of longitudinal MR | 2 | Partially Supported | Major | High |
| D-03 | phenomenological MR model | 1 | Partially Supported | Minor | High |
| D-04 | chiral anomaly | 3 | Unsupported | Critical | High |
| D-05 | bare SNO control | 2 | Cannot Evaluate | Major | High |
| D-06 | signatures consistent with topology | 3 | Partially Supported | Major | Medium |
| E-01 | computed octahedral rotation | 2 | Partially Supported | Minor | Medium |
| E-02 | Nb displacement and screw axis | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | Weyl semimetallic phase from strain and interface | 3 | Unsupported | Critical | Medium |
| E-04 | Berry curvature confirms a node | 2 | Unsupported | Critical | High |
| E-05 | W1 and W2 as a pair | 2 | Contradicted | Major | High |
| E-06 | computed anomalous Hall conductivity | 2 | Partially Supported | Minor | Medium |
| F-01 | emergence of Weyl-like states and chiral transport | 3 | Unsupported | Critical | Medium |
| F-02 | role of strain and interfacial distortion | 3 | Unsupported | Critical | High |
| F-03 | DFT supports the transport findings | 2 | Unsupported | Major | High |
| G-01 | SNO on LSAT and KTO | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Herranz et al. 2007 | full_text (arXiv) | confirmed |
| C-002 | Oka et al. 2015 | full_text (arXiv) | corrected |
| C-003 | Ok et al. 2021 | full_text (arXiv) | corrected |
| C-004 | Zhang et al. 2021 | full_text (accepted manuscript) | corrected |
| C-005 | Armitage et al. 2018 | full_text (arXiv) | confirmed |
| C-006 | dos Reis et al. 2016 | full_text (arXiv) | confirmed |
| C-007 | Arnold et al. 2016 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1-S9, CIFs) was not available: no arXiv ancillary files; no published version was searched for beyond the arXiv page.
- The paper's references other than those in Appendix B were not opened, including [55], [57], [59], [70]-[75], [82]-[85], so the review does not judge how the paper uses them. Every outside source the review relies on was opened.
- Sources were read as preprints or an accepted manuscript.
- No raw data or code; numbers read from figures carry the reading uncertainties given in 00_extraction.md.
- Substrate-conduction and cyclotron-radius arguments are estimates using the paper's own n and µ, which this review finds poorly determined; the conclusion holds for n from about 10¹⁸ to 10²² cm⁻³.
