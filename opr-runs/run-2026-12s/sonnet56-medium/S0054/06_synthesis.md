# Review of "Direct observation of reversible ionic polarization at a buried solid-state battery interface"

| | |
|---|---|
| Paper | arXiv:2609.12626v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-21 to 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ToF-ERDA lithium depth profiles of a sputtered Cu/Fe2O3/LAGP/LiCoO2/Cu stack at 0, +1, 0 and -1 V, with one NDP measurement of total lithium before bias. It concludes that about 9.3% of the lithium is reversibly polarized at the buried LiCoO2/LAGP interface with total content conserved. The plotted data do show a change at +1 V: the profile drops near its maximum and extends deeper, then largely returns at 0 V; digitising Fig. 3 gives about 10% of the lithium moved. They do not show that this is an interfacial polarization: the changes span hundreds of nanometres, the extra lithium appears at depths where Fig. 2 places the lower collector and substrate, and -1 V gives no clear effect. The most serious quantitative problem is that the Fig. 3 profiles integrate to about 5e17 Li/cm2, some 23 times the NDP value of 2.21e16 cm^-2 used for absolute atom and charge numbers.

**In plain language.** The authors watched where lithium sits inside a very thin battery while applying a small voltage. One voltage moved some lithium, and it went back afterwards. The measurement does not yet show that this happens at the particular internal boundary the paper names, and two of the paper's own lithium measurements disagree by a large factor.

## 2. What the paper establishes

- A layered stack with the stated element order was made and profiled (A-01; layer order visible, B-05 in part).
- NDP is a lithium-specific method independent of chemical state (B-01), with limited depth resolution (B-02).
- After removing +1 V the lithium profile returns close to its starting shape (C-06). The repeated 0 V run is a useful internal control.
- In one sequence, +1 V moved roughly 10% of the plotted lithium to greater depth (narrower forms of C-01, C-04), with the integral unchanged to about 5% (C-02).

## 3. Main problems

### 3.1 Critical

No Critical finding: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The NDP inventory does not match the ERDA profiles (B-04, C-05)

Integrating any Fig. 3 curve gives 5.0-5.2e17 Li/cm2 (digitised, about ±10%), against 2.21 ± 0.08e16 cm^-2 from NDP (p. 4). Fig. 2 points the same way: the cobalt in the LiCoO2 layer is about 3e17 /cm2. The NDP value corresponds to only about 7 nm of dense LiCoO2 as total Li. If it is in fact the 6Li density (about 7.6% of natural Li), total Li would be about 2.9e17 /cm2, which would remove most of the gap but make the stated value and the derived atom and charge numbers about 13 times too small; the paper calls it total lithium. The values 2.06e15 /cm2 and 1.7e-5 C inherit it. The arithmetic is correct; the input is in question. Resolve by showing the NDP spectrum, stating what isotope inventory it refers to, and reconciling the two.

#### I-2: The change is not shown to be located at the interface (C-01, C-03, B-06, B-03)

In Fig. 2 lithium follows cobalt (cathode layer), not the interface. At +1 V the digitised loss lies at 1500-3000e15 and the gain at 3500-6000e15, largest at 4000-5000e15; on the Fig. 2 depth scale that is beyond the P and Fe maxima. Fig. 2 and Fig. 3 also disagree on where lithium sits, so the depth assignment is itself uncertain. No depth resolution is given; the abstract of Mathayan et al. [C-013] quotes an ideal 120e15 at/cm2 for conventional TOF-ERDA with light primary ions at grazing incidence, conditions different from the 45 MeV iodine used here. A conserved total over a window that includes the collector cannot show that none entered it. Also, a positive potential on the anode would by electrostatics push Li+ towards the cathode, opposite to the reported motion, so the wiring convention needs to be stated.

#### I-3: Size, uncertainty and polarity reversal (C-02, C-04, C-07)

No integrals, limits or uncertainties are reported. The two 0 V runs differ by 4-6% of the total, about half the effect. The +1 V change had already gone at the second 0 V step, and -1 V differs from the unbiased curves only within that scatter (its small shift is opposite in sign to +1 V but follows the drift already seen between the 0 V runs), so "±1 V" and "completely reversed" on polarity reversal are not shown.

#### I-4: Polarization interpretation and exclusion of alternatives (D-01, D-02, D-03)

One sample sequence, no electrical record, no beam-exposure control and no chemical probe. Ordinary transfer of lithium between layers, beam-assisted migration under bias and spot-to-spot variation are not tested. TOF-ERDA damage in batteries is a known concern [C-013]. Recovery argues against large permanent loss. Repeated cycles, controls and coulometry would decide.

#### I-5: Conservation is credited to two methods, but NDP was run once (D-05)

NDP was reported only before voltage was applied (p. 4); it cannot test conservation after bias. The ERDA integrals alone support redistribution within the probed window to about 5%.

#### I-6: Priority statement (E-01)

The paper's reference [9] [C-009] follows lithium distributions across buried solid-state interfaces during charge and discharge with operando NDP. The new element may be the material pair and method.

#### I-7: Space-charge insight (E-02)

No potential or space charge is measured or modelled. The paper's own charge density, about 330 uC/cm2 at 1 V, is several times a parallel-plate estimate for a 1 nm charged layer (9-90 uF/cm2, relative permittivity 10-100).

## 4. Minor and cosmetic points

- No structural evidence of amorphousness (A-02) or thickness measurement (A-03).
- Layer boundaries in Fig. 2 are not defined (B-05).
- The mobile-population mechanism and impedance implications are untested (D-04, E-03).
- Reference [1] lacks journal, volume and page.

## 6. References

[6] and [7] support their use; [8] and [11] support the NDP statement; [9] supports NDP but bears against the priority statement; [13] and [23] support in part; [15] and [16] could not be read. Records of the references with identifiers match, apart from a diacritic-related author mismatch flagged on [12].

## 7. Methods

NDP: single pre-bias value, inconsistent with ERDA. ERDA: qualitative multi-element profiles are useful; resolution, fluence, quantification and uncertainty are missing, and Figs. 2 and 3 disagree. Controls: a repeated 0 V run is present; repeats, unbiased exposure and alternating polarity are not. Biasing is barely described. No data statement.

## 8. What would settle the open questions

1. Reconcile NDP with integrated ERDA (smallest set for the main quantitative problem, with item 2).
2. Repeated in situ cycles alternating +1 and -1 V, with Co, P, Fe and Cu profiles from the same runs.
3. An unbiased fluence series on a fresh spot.
4. Current and charge record, wiring convention, durations.
5. NDP after each bias state.
6. Depth resolution at the interface; structural and chemical characterisation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: +1 V moves Li to the interface | established in part |
| C-02: total Li constant | established in part |
| C-04: 9.3% reversibly redistributed | established in part |
| C-07: polarity reversal reverses it | established in part |
| D-01: interfacial ionic polarization | established in part |
| D-03: not loss or interphase | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stack architecture | 1 | Supported | none | High |
| A-02 | Amorphous layers | 2 | Unsupported | Minor | Medium |
| A-03 | Total thickness | 1 | Unsupported | Minor | Medium |
| B-01 | NDP capability | 1 | Supported | none | Medium |
| B-02 | NDP depth resolution | 1 | Supported | none | Medium |
| B-03 | ERDA nm resolution | 2 | Partially Supported | Major | Medium |
| B-04 | NDP lithium inventory | 2 | Contradicted | Major | High |
| B-05 | Architecture resolved | 1 | Partially Supported | Minor | High |
| B-06 | Li located at interface | 2 | Contradicted | Major | Medium |
| C-01 | Response to +1 V | 3 | Partially Supported | Major | Medium |
| C-02 | Total Li conserved | 2 | Partially Supported | Major | Medium |
| C-03 | No loss to collector | 2 | Unsupported | Major | Medium |
| C-04 | 9.3 percent redistributed | 2 | Partially Supported | Major | Medium |
| C-05 | Atoms and charge | 2 | Contradicted | Major | High |
| C-06 | Recovery at 0 V | 2 | Supported | none | Medium |
| C-07 | Polarity reversal | 2 | Partially Supported | Major | Medium |
| D-01 | Interfacial ionic polarization | 3 | Partially Supported | Major | Medium |
| D-02 | Alternatives excluded | 2 | Partially Supported | Major | Medium |
| D-03 | Not an interphase | 2 | Partially Supported | Major | Medium |
| D-04 | Limited mobile population | 2 | Unsupported | Minor | Medium |
| D-05 | NDP plus ERDA conservation | 2 | Partially Supported | Major | Medium |
| E-01 | No prior evidence | 3 | Contradicted | Major | Medium |
| E-02 | Space-charge insight | 3 | Unsupported | Major | Medium |
| E-03 | Impedance and capacitance | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. P. Son and Y. S. Jung, Nature Energy 10, 1301 (2025) (record of the paper's [1]) | metadata | unverified |
| C-006 | M. W. Swift and Y. Qi, First-principles prediction of potentials and space-charge layers in all-solid-state batteries, Phys. Rev. Lett. 122, 167701 (2019) | full_text | confirmed |
| C-007 | Y. F. Zhukovskii et al., Evidence for interfacial-storage anomaly in nanocomposites for lithium batteries from first-principles simulations, Phys. Rev. Lett. 96, 058302 (2006) | abstract | confirmed |
| C-008 | D. X. Liu et al., In situ quantification and visualization of lithium transport with neutrons, Angew. Chem. Int. Ed. 53, 9498 (2014) | abstract | confirmed |
| C-009 | E. J. Fuller et al., Spatially resolved potential and Li-ion distributions reveal performance-limiting regions in solid-state batteries, ACS Energy Lett. 6, 3944 (2021) | full_text | confirmed |
| C-011 | I. Tomandl et al., Analysis of Li distribution in ultrathin all-solid-state Li-ion battery (ASSLiB) by neutron depth profiling (NDP), Radiat. Eff. Defects Solids 175, 394 (2020) | abstract | confirmed |
| C-013 | V. Mathayan et al., Assessing the potential of ion beam analytical techniques for depth profiling Li in thin film Li ion batteries, J. Appl. Phys. 130, 125306 (2021) | abstract | corrected |
| C-015 | J. Dobrovodský et al., High-performance medium-energy heavy ion ToF-ERDA from hydrogen to uranium, Nucl. Instrum. Methods B 575, 166118 (2026) | metadata | unverified |
| C-016 | P. Noga et al., A new ion-beam laboratory for materials research at the Slovak University of Technology, Nucl. Instrum. Methods B 409, 264 (2017) | metadata | unverified |
| C-020 | S. I. Jung et al., J. Mater. Chem. A (2025) (record of the paper's [20]) | metadata | unverified |
| C-023 | M. Schäfer and K.-M. Weitzel, Site energy distribution of ions in the potential energy landscape of amorphous solids, Mater. Today Phys. 5, 12 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- [13] was read as an abstract only (publisher and repository hosts were not reachable); [15], [16] not read.
- Numbers from Figs. 2 and 3 were read or digitised from the embedded images; no raw data are available.
- NDP spectrum, biasing details and layer thicknesses are not in the paper.
- References [1]-[5], [10], [12], [14], [17]-[22] were checked for record only.
