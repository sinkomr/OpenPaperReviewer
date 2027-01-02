# Review of "Soft point-contact Andreev reflection spectroscopy in a palm-type cubic anvil-pressure cell"

| | |
|---|---|
| Paper | arXiv:2607.10668v1 |
| Notices on the paper | none found (arXiv abstract page, read 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports soft point-contact spectroscopy inside a palm-type cubic-anvil cell, tested on Nb and applied to CsCr3Sb5 (5 GPa) and La2PrNi2O7 (11.5 and 13.5 GPa). The central demonstration holds: spectra that change with temperature and disappear near or below the resistive transition were recorded in the cell up to 13.5 GPa. What goes beyond that is weaker than written. The Nb gap is about 15% below the tunnelling value in the paper's own cited source, while the text calls the agreement excellent. No magnetic-field data appear although the abstract announces them. Junction yield, reproducibility and operation at 15 GPa are not documented. The pairing-symmetry reading rests on zero-bias peaks whose ordinary contact origins are not tested, and the main theory cited for d-wave in CsCr3Sb5 finds s± leading. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors built a way to probe superconductors' energy gaps while squeezing them very hard, and it does produce signals. The evidence that it is reliable, and the conclusions about what kind of superconductivity these materials have, are thinner than the wording suggests.

## 2. What the paper establishes

- Point-contact spectra can be taken on samples in a cubic-anvil cell at 2, 5 and 13.5 GPa, with resistance measured on the same materials (A-03, A-06, C-03, E-01, E-02). Anchoring the wires to a substrate is a sensible mechanical solution (A-03).
- Nb gives a two-peak spectrum inside the cell that fades and vanishes near its transition (B-01, B-10); the dips beside it have an established explanation (B-08).
- CsCr3Sb5 at 5 GPa shows a clear zero-bias peak that vanishes on warming (C-03, C-05), which a d-wave model can describe (C-06).
- La2PrNi2O7 shows no feature at 11.5 GPa and a weak zero-bias peak at 13.5 GPa (D-02, E-01); the paper says this is probably filamentary superconductivity (D-11).
- Background statements on the materials and cell are largely sound (A-08, C-01, C-02, D-01, D-04, D-10).
- Raw spectra are shown beside background-removed ones.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Multiple junctions, success rate, 15 GPa and robustness are not documented (A-01, A-02, E-04)

No spectrum is shown above 13.5 GPa, only a junction labelled J1 appears for the nickelate, and no attempt or success count is given. What would resolve it: a run table of pressures, junctions made and surviving, and spectra from two junctions in one run.

#### I-2: The wire splitting does not create independent circuits (A-04)

In Fig. 1b the eight terminals are pairs on four anvil leads, so two branches of a lead are one node through the cell. Fig. 1c shows two junctions sharing the two end contacts, which needs only four conductors: more than one junction per loading is possible, but the splitting adds no channel. This rests on reading a schematic; a wiring table and two junctions measured in one run would settle it.

#### I-3: The Nb benchmark is weaker than stated (B-03, B-04, B-05, B-06, B-07)

The fitted Δ(0) = 1.3 meV has no uncertainty. Ref. [25] gives 2Δ = 3.05 ± 0.05 meV by tunnelling [C-001], Δ = 1.53 meV, about 15% higher, and ref. [24] measures Tc, not the gap [C-015]. The ratio is 3.3 with the onset Tc of 9.1 K and 3.8 with the zero-resistance Tc of 8.0 K. The s-wave fits follow the central peaks but not dips that reach about 0.09 of the background at 2 GPa; such dips bias fitted gaps [C-012], [C-011]. Reproducibility rests on one ambient and one pressurized junction. The benchmark still shows the right gap scale. Repeated, dip-free junctions with a stated spread would resolve it.

#### I-4: No magnetic-field data, and no pressure series of the peaks (E-08, E-05)

The abstract says evolution with "magnetic field and applied pressure is investigated" and the introduction says gaps were followed against field and pressure. No figure or result concerns a field; CsCr3Sb5 is at one pressure and the nickelate shows a peak at one pressure.

#### I-5: Zero-bias peaks are not shown to indicate unconventional pairing (C-04, C-08, D-05, E-03, E-06)

Contacts outside the ballistic limit can enhance zero-bias conductance through heating and critical current [C-012], [C-011], [C-013], a mechanism the paper itself invokes for the Nb dips. An estimate assuming a thermal contact, T_eff² = T² + V²/(4L), gives 6.6 K at the 2 mV half width of the 1.6 K CsCr3Sb5 peak, close to its Tc near 6.4 K. This does not show the peak is thermal; it shows the alternative has the right scale. No junction-resistance, field or second-junction test is given. The data remain compatible with unconventional pairing. The step to prevalence among pressure-induced superconductors (E-06) has no support: the cited works report superconductivity near magnetic order, not zero-bias peaks.

#### I-6: The d-wave reading and its claimed agreement with the literature (C-09, C-10, C-07)

Only a d-wave model is shown, with no junction orientation; for a c-axis contact, ideal geometry gives no d-wave bound state [C-005]. Ref. [27] finds s± leading and d-wave competing [C-002]; the agreement therefore holds only for unconventional pairing. Ref. [29] reports no pairing symmetry [C-008], and neither do the abstracts of [28] and [30] (full texts not read) [C-010], [C-009]. The gap of 2.3 meV and ratio 8.2 depend on that model, with Γ exceeding Δ at 5 K; with the zero-resistance Tc (about 4.5 K) the ratio would be about 12.

#### I-7: The nickelate gap values (D-08)

The fitted Δ comes from a 6.5% feature after an unspecified background subtraction, lies below its own BCS line at 40-60 K, and gives 2Δ/kBTc = 2.1, which the paper does not discuss.

#### I-8: The method's ability to give gaps and symmetry (E-07)

Gap accuracy is tested only on Nb (I-3), and no test shows that symmetry can be inferred.

## 4. Minor and cosmetic points

- A-05: the conductance axes imply junctions of about 1-2 Ω (Fig. 3b: 1.4-1.8 Ω), not "several to tens of ohms", so 0.1 Ω is up to 6-10% and rescales the voltage axis. The paper names lead resistance as a limitation (p. 7); measured junction and series resistances are needed.
- D-06: Fig. 4 stops at 70 K, with a faint hump still present; persistence to 80 K is not shown (resistive onset about 68 K).
- B-02: Fig. 2b peaks are at about ±1.0 mV, not ±1.3 meV.
- B-09: the "slight reduction" of the Nb gap at 2 GPa compares two junctions; no ambient Δ value is given.
- C-11: ref. [27]'s leading s± solution is omitted.
- D-03: solidification of the medium is offered without evidence, and the medium is not named.
- D-07: the 30 K fit visibly misses; no parameters.
- D-09: two cited gaps are about 9-10 meV, not 6 meV.
- Fig. 4b unit "mΩ⁻¹" appears wrong.
- Reference [7] is garbled and duplicates [33]; "to probe directly its superconducting properties directly" repeats a word.
- "Source data are provided with this paper", but none accompany the preprint.

## 6. References

Ref. [25] contradicts the stated gap agreement. Ref. [27] supports d-wave only as a competing state (C-10, C-11). Ref. [18] supports superconductivity near these pressures, not the solidification explanation. Ref. [19] supports the phase-diagram statements. Ref. [5] (read as a preprint) supports the gap values quoted, but not the zero-bias peak as strong evidence: it attributes its own such peak to a low barrier [C-006]. Ref. [33] supports a zero-bias peak as d-wave evidence for in-plane contacts, with a larger gap. A relevant work not cited is Sheet et al. (2004) [C-012].

## 7. Methods

Mechanical anchoring and showing raw spectra are sound. Gaps: cell wiring and series resistance; no transport-regime tests; unreported fit parameters and backgrounds; no replication; medium and pressure calibration unstated; no deposited data.

## 8. What would settle the open questions

1. Several junctions per material with stated resistances, including repeats (I-1, I-3, I-5).
2. Field dependence and peak shape against junction resistance (I-4, I-5).
3. Oriented junctions with s, s± and d fits compared (I-6).
4. The background procedure and alternative backgrounds for La2PrNi2O7 (I-7).
5. A wiring table and measured series resistance (I-2, A-05).

No Critical finding needs resolving; items 1 and 2 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: multiple junctions to 15 GPa | established in part |
| B-04: Nb high reproducibility | established in part |
| B-06: Nb Δ(0) ≈ 1.3 meV, ratio 3.3 | established in part |
| E-01: pronounced zero-bias peaks | established |
| E-02: temperature evolution | established |
| E-03: evidence consistent with unconventional superconductivity | established in part |
| E-04: robust platform | established in part |
| C-08: CsCr3Sb5 consistent with unconventional pairing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | multiple junctions to 15 GPa | 2 | Partially Supported | Major | High |
| A-02 | success rate | 2 | Unsupported | Major | High |
| A-03 | substrate anchoring | 1 | Supported | none | Medium |
| A-04 | wire splitting | 1 | Contradicted | Major | Medium |
| A-05 | series resistance | 1 | Contradicted | Minor | Medium |
| A-06 | lock-in dI/dV | 1 | Supported | none | High |
| A-07 | first in CAC | 2 | Supported | none | Low |
| A-08 | CAC pressure range | 1 | Supported | none | Medium |
| B-01 | Nb Tc | 1 | Supported | none | High |
| B-02 | Nb peak position | 1 | Contradicted | Minor | High |
| B-03 | shape unchanged | 1 | Partially Supported | Major | High |
| B-04 | Nb reproducibility | 1 | Partially Supported | Major | High |
| B-05 | Nb fits | 1 | Partially Supported | Major | High |
| B-06 | Nb gap and ratio | 1 | Partially Supported | Major | High |
| B-07 | Nb agreement | 1 | Contradicted | Major | Medium |
| B-08 | dip origin | 1 | Supported | none | High |
| B-09 | gap reduction | 1 | Unsupported | Minor | High |
| B-10 | vanishes at 10 K | 1 | Supported | none | High |
| C-01 | AP order | 1 | Supported | none | High |
| C-02 | SC dome | 1 | Supported | none | Medium |
| C-03 | ZBCP at 5 GPa | 2 | Supported | none | High |
| C-04 | ZBCP as hallmark | 2 | Partially Supported | Major | Medium |
| C-05 | ZBCP vs T | 1 | Supported | none | High |
| C-06 | d-wave fit | 1 | Supported | none | Medium |
| C-07 | gap 2.3 meV | 2 | Unsupported | Major | Medium |
| C-08 | consistent with unconventional | 2 | Partially Supported | Major | Medium |
| C-09 | d-wave character | 3 | Unsupported | Major | Medium |
| C-10 | agreement with [27-30] | 2 | Partially Supported | Major | Medium |
| C-11 | theory citation | 1 | Partially Supported | Minor | High |
| D-01 | 11.5 GPa downturn | 1 | Supported | none | High |
| D-02 | no signature | 1 | Supported | none | High |
| D-03 | reason for null | 1 | Unsupported | Minor | Medium |
| D-04 | 13.5 GPa drop | 2 | Supported | none | Medium |
| D-05 | ZBCP as strong evidence | 2 | Partially Supported | Major | Medium |
| D-06 | hump to 80 K | 2 | Unsupported | Minor | Medium |
| D-07 | fit quality | 1 | Partially Supported | Minor | Medium |
| D-08 | gap 6 meV | 2 | Unsupported | Major | Medium |
| D-09 | matches small gap | 1 | Partially Supported | Minor | Medium |
| D-10 | DAC gaps | 1 | Supported | none | Medium |
| D-11 | filamentary | 1 | Supported | none | Medium |
| E-01 | ZBCPs observed | 2 | Supported | none | Medium |
| E-02 | temperature evolution | 1 | Supported | none | High |
| E-03 | unconventional evidence | 2 | Partially Supported | Major | Medium |
| E-04 | robust platform | 2 | Partially Supported | Major | Medium |
| E-05 | consistent with phase diagrams | 2 | Partially Supported | Major | High |
| E-06 | prevalence | 3 | Unsupported | Major | Medium |
| E-07 | reliable gaps and symmetry | 2 | Partially Supported | Major | Medium |
| E-08 | field and pressure evolution | 1 | Contradicted | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Townsend and J. Sutton, Investigation by Electron Tunneling of the Superconducting Energy Gaps in Nb, Ta, Sn, and Pb, Phys. Rev. 128, 591 (1962) | abstract | confirmed |
| C-002 | S. Wu, C. Xu, X. Wang, H. Q. Lin, C. Cao, G. H. Cao, Flat-band enhanced antiferromagnetic fluctuations and superconductivity in pressurized CsCr3Sb5, Nat. Commun. 16, 1375 (2025) | full_text | confirmed |
| C-003 | N. Wang et al., Bulk high-temperature superconductivity in pressurized tetragonal La2PrNi2O7, Nature 634, 579 (2024) | full_text | confirmed |
| C-004 | Y. Liu et al., Superconductivity under pressure in a chromium-based kagome metal, Nature 632, 1032 (2024) | full_text | confirmed |
| C-005 | Z.-Y. Cao et al., Direct Observation of d-Wave Superconducting Gap Symmetry in Pressurized La3Ni2O7-δ Single Crystals, arXiv:2509.12606 (2025) | full_text | confirmed |
| C-006 | J. Guo et al., Revealing superconducting gap in La3Ni2O7-δ by Andreev reflection spectroscopy under high pressure, Nat. Commun. 16, 10838 (2025) | full_text | confirmed |
| C-007 | S. Fan et al., Superconducting gap structure and bosonic mode in La2PrNi2O7 thin films at ambient pressure, arXiv:2506.01788 (2025) | full_text | confirmed |
| C-008 | L. Liu et al., Unraveling intertwined orders in the strongly correlated kagome metal CsCr3Sb5, National Science Review 13, nwag044 (2026) | full_text | confirmed |
| C-009 | W. Wang, S. L. Yu, J. X. Li, Theoretical investigation of electronic structure and magnetism in the kagome material CsCr3Sb5, Phys. Rev. B 112, 165137 (2025) | abstract | confirmed |
| C-010 | X. Lai, J. Zhong, J. Zhuang, Y. Du, Electronic Properties in Kagome Superconductors AV3Sb5 (A = K, Rb, Cs) and CsCr3Sb5, Small Methods 9, 2402163 (2025) | abstract | confirmed |
| C-011 | D. Daghero and R. S. Gonnelli, Probing multiband superconductivity by point-contact spectroscopy, Supercond. Sci. Technol. 23, 043001 (2010) | full_text | confirmed |
| C-012 | G. Sheet, S. Mukhopadhyay, P. Raychaudhuri, Role of critical current on the point-contact Andreev reflection spectra between a normal metal and a superconductor, Phys. Rev. B 69, 134507 (2004) | full_text | confirmed |
| C-013 | Yu. G. Naidyuk and I. K. Yanson, Point-contact spectroscopy of heavy-fermion systems, J. Phys.: Condens. Matter 10, 8905 (1998) | abstract | confirmed |
| C-014 | J.-G. Cheng et al., Integrated-fin gasket for palm cubic-anvil high pressure apparatus, Rev. Sci. Instrum. 85, 093907 (2014) | abstract | confirmed |
| C-015 | V. V. Struzhkin et al., Superconducting Tc and Electron-Phonon Coupling in Nb to 132 GPa, Phys. Rev. Lett. 79, 4262 (1997) | abstract | confirmed |
| C-016 | C. Liu et al., Andreev reflection in superconducting state of pressurized La3Ni2O7, Sci. China Phys. Mech. Astron. 68, 247412 (2025) | abstract | confirmed |
| C-017 | Z. Y. Liu et al., Pressure-Induced Superconductivity up to 9 K in the Quasi-One-Dimensional KMn6Bi5, Phys. Rev. Lett. 128, 187001 (2022) | full_text | confirmed |
| C-018 | J. G. Cheng et al., Pressure Induced Superconductivity on the border of Magnetic Order in MnP, Phys. Rev. Lett. 114, 117001 (2015) | full_text | confirmed |
| C-019 | W. Wu et al., Superconductivity in the vicinity of antiferromagnetic order in CrAs, Nat. Commun. 5, 5508 (2014) | full_text | confirmed |
| C-020 | P. T. Yang et al., Emergence of Superconductivity on the Border of Antiferromagnetic Order in RbMn6Bi5 under High Pressure, Chin. Phys. Lett. 39, 067401 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- The full texts of refs. [25], [6], [28], [30], [24], [14] and [3] were not reached; those were read as abstracts after a search for open copies. Background references such as [2], [8]-[13], [21]-[23] and [26] mostly had only their records checked, or were not checked.
- Refs. [5], [15], [16], [17], [18], [19], [20], [27], [29], [1] and the Sheet paper were read as preprints.
- Books, web pages and background references were not checked for content.
- No raw data are available; values from figures carry reading uncertainties.
- Novelty (A-07) was checked only by a limited index search.
