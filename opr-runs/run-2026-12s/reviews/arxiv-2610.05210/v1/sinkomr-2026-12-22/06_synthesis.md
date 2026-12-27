# Review of "Solid-state reaction synthesis of superconducting refractory-metal germanides for Ge/SiGe quantum devices"

| | |
|---|---|
| Paper | arXiv:2610.05210v1 |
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

The paper deposits V, Ta and Nb at 365–390 °C on Ge wafers and on Ge/SiGe heterostructures and compares reaction depth and superconductivity. The main results stand: on Ge, step-wise deposition at 390 °C gives reacted, superconducting layers (about 0.14, 2.1 and 2.8 K), and on SiGe only the first 5–12 nm intermix, with a thick metal film left over. All nine headline claims are Supported. One substantial point needs the conclusions narrowed: the Ge versus SiGe comparison is matched for Ta, nearly for Nb, but not for V, and it does not isolate the alloy from the starting surface, which was cleaned differently. A sample description also needs correction: the paper's own V/SiGe STEM-EDX image puts the Ge quantum well about 18 nm below the metal interface, not under the stated 55 nm barrier.

**In plain language.** The authors tried to make superconducting layers by letting metals react with germanium at low temperature. It worked on plain germanium. On the chip structure meant for quantum devices, the metals hardly reacted. The evidence for that is good, but one sample appears to be a different chip design from the one described, and the reason for the weak reaction is not yet pinned down.

## 2. What the paper establishes

- Reacted layers through the whole deposit on Ge for all three metals (B-01, B-06, B-13).
- Superconducting transitions of those layers and the Nb–Ge and Ta–Ge critical fields (B-04, B-08, B-09, B-15, B-16). Values read back from the colour maps agree with Table I.
- Shallow intermixing on SiGe with a thick residual metal film (C-01, C-03, C-05, C-09), which plausibly dominates the response (C-14, C-11).
- Low-temperature formation of superconducting layers on Ge, with limited reaction on SiGe as the obstacle to reaching the well (E-04, E-05).
- Done well: a Ge reference processed alongside the heterostructures, paired microscopy and transport on the same conditions, compositions flagged as needing verification, and the Ta line-overlap problem stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Ge versus SiGe comparison is not matched (C-02, D-01)

For V, the SiGe sample is a 40 nm continuous film at 365 °C. Its Ge twin has nearly the same Tc (4.0 against 4.15 K) and was not imaged, and the paper says it may be unreacted. The imaged, reacted V/Ge sample used 30 nm step-wise at 390 °C. So "In all three material systems, the result differs qualitatively from the corresponding Ge sample" and "the same processes penetrate only a few nanometers" are not shown for V. For all metals, Ge was cleaned in hot water and SiGe in HF with isopropanol, with no in-situ desorption, so a surface oxide on SiGe is an untested alternative to alloy kinetics (D-01); V, Nb and Ta are prone to oxidation in this reaction [C-005]. In the paper's favour, no distinct oxygen peak is visible at the metal–SiGe interfaces (Figs. 1d, 2d, 3d), and Fig. 1b shows oxygen at the original Ge surface of a sample that reacted fully, so a thick blocking oxide is unlikely; a thin one is not excluded. The narrower statement holds: with these recipes, Ta (matched) and Nb (nearly matched) react far less on the SiGe wafers. Resolve with step-wise V on SiGe and interface-matched controls.

## 4. Minor and cosmetic points

- A-01 (Contradicted): In Fig. 1d, Si drops to about 2 at.% in a band from about 74 to 89 nm, about 16 nm wide like the quantum well. The metal interface is near 56 nm, so about 18 nm of barrier remain above the well, or about 25 nm including the reacted zone, not 55 nm. In Fig. 2d the well is about 69 nm below the interface. The V film reads 38 nm for 40 nm nominal in the same panel, which argues against a depth-scale error. Ref. [38] used a 22 nm barrier [C-002], so a different wafer is one possible explanation. The reaction-depth conclusions are measured from the interface and stand; the sample description and the barrier-thickness remark (D-09) need correcting.
- A-05: Integrating the EDX profiles gives about 14 nm of Ta-equivalent for 30 nm nominal and at most about 29 nm of Nb for 40 nm in the reacted Ge samples; thickness, composition or depth scale needs a check.
- B-07: The Ta:Ge ratio of 2:3 may well be low in Ta, as the paper itself warns.
- A-02: Barrier Si reads about 17 at.% in one sample and 8–10 at.% in two.
- A-04: The EDX uncertainties have no stated basis.
- B-03: V3Ge is excluded, but other V–Ge phases are not without diffraction.
- C-04: Oxygen (10–15 at.% in the V film) is not considered as a cause of Tc suppression.
- C-08: Closeness of 1.04 K to β-Ta does not identify the phase.
- C-11: Oxygen could account for much of the residual Nb suppression (about 5 at.% x 0.93 K per at.% from bulk data [C-008]); this is a rough estimate, and C-11 itself stands.
- C-07: "0.31 T at 800 mK" is below the plotted range; 0.26 T at 0.85 K is shown.
- B-18: The continuous-V critical fields have no data shown.
- B-12: Ref. [50] supports interrupted deposition on hot Ge (three cycles with cooling pauses, in the arXiv version), not the 2 nm increment-and-anneal recipe [C-001].
- B-17: Growth mode and temperature were changed together for continuous V.
- B-19: Reaction on Ge is shown only at 390 °C, not across 365–390 °C.
- C-13: "Stalls" implies a time dependence that was not measured.
- D-02: "Metals diffuse too slowly through the barrier" is not measured and sits awkwardly with the paper's own Ge-mover reading.
- D-03: The V3Si temperature in ref. [66] is for V on SiO2 [C-006].
- D-07: The PtGe formation temperature could not be checked.
- D-09: The 2.5x barrier ratio applies to the nominal wafer only.
- D-10: No thickness series supports the statement about adding metal.
- E-03: Ref. [50] already reports Ta germanide superconductivity after 400 °C growth on Ge [C-001].
- E-06: Ref. [71] has no DOI or URL.
- Also: the Table I caption and Sec. II C describe continuous-film annealing differently; no resistivities or RN definition are given; a 5.5 T in-plane magnet is described but no in-plane data are shown; the Fig. 1 axis reads "RN" for R/RN.

## 6. References

[38], [40] and [41] support their uses [C-002, C-003, C-004]. [50] supports the composition, Tc and water-clean statements and interrupted deposition, but not the 2 nm increment-and-anneal recipe [C-001]. [67] (abstract only) supports the high formation temperatures of V, Nb and Ta germanides, but not checkably the PtGe value [C-005]. [66] (abstract) supports the numbers, with V3Si formed on SiO2 [C-006]. [68], [58] support their statements at abstract level [C-007, C-009]. The NbGe2 Tc is not in the abstract of [60] [C-010]; an independent abstract gives 2.0–2.1 K [C-017]. The β-Ta and α-Ta values [C-012, C-013], ref. [62] [C-014], the phase diagrams [54] [C-015] and refs [55, 56] [C-016] are unverified.

## 7. Methods

The Ge reference design and the combination of STEM-EDX with transport are sound and show clearly where metal remains. The gaps are matching between substrates, wafer identification, absolute composition and thickness, oxygen, unstated normal-state definition, single specimens without uncertainties, and a data deposit without an identifier.

## 8. What would settle the open questions

1. Wafer identity for every heterostructure sample, with a wide-field image of the V/SiGe lamella (A-01).
2. Step-wise 390 °C V on SiGe, and the same surface clean on Ge and SiGe, with interface oxygen profiles (I-1).
3. RBS areal density and composition on one film per metal.
4. SIMS or XPS oxygen depth profiles of the residual metal films; diffraction for phases.
5. A metal-thickness and anneal-time series on SiGe.
6. The 0.8 K data row, continuous-V field data and the Zenodo DOI.

No Critical findings, so there is no set needed to resolve one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: reaction through the films on Ge | established |
| B-04: V–Ge Tc about 0.14 K | established |
| B-08: Ta–Ge Tc 2.1 K | established |
| B-15: Nb–Ge Tc 2.8 K | established |
| B-16: Nb–Ge Bc about 0.8 T at 2.1 K | established |
| C-01: intermixing confined to 5–12 nm | established |
| C-14: residual film dominates (as a suggestion) | established |
| E-04: low-temperature formation of superconducting layers | established |
| E-05: limited reaction is the principal obstacle | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | barrier thickness | 1 | Contradicted | Minor | High |
| A-02 | barrier composition | 1 | Partially Supported | Minor | Low |
| A-03 | step-wise recipe | 1 | Supported | none | Medium |
| A-04 | EDX uncertainty | 1 | Unsupported | Minor | Medium |
| A-05 | nominal film thickness | 1 | Partially Supported | Minor | Medium |
| B-01 | reaction through the film on Ge | 2 | Supported | none | High |
| B-02 | V:Ge composition | 1 | Supported | none | Medium |
| B-03 | not equilibrium V phases | 2 | Partially Supported | Minor | Medium |
| B-04 | V/Ge transition | 2 | Supported | none | High |
| B-05 | Kirkendall voids | 2 | Supported | none | Medium |
| B-06 | Ta reacted on Ge | 1 | Supported | none | High |
| B-07 | Ta:Ge ratio | 1 | Partially Supported | Minor | Medium |
| B-08 | Ta–Ge Tc | 2 | Supported | none | High |
| B-09 | Ta–Ge critical field | 1 | Supported | none | High |
| B-10 | consistency with TaGe2 | 1 | Supported | none | Medium |
| B-11 | summary of Strohbeen composition | 1 | Supported | none | High |
| B-12 | step-wise approach attributed to Strohbeen | 1 | Partially Supported | Minor | Medium |
| B-13 | Nb:Ge composition | 1 | Supported | none | Medium |
| B-14 | non-equilibrium Nb layer | 1 | Supported | none | Medium |
| B-15 | Nb–Ge Tc | 2 | Supported | none | Medium |
| B-16 | Nb–Ge critical field | 1 | Supported | none | High |
| B-17 | continuous V growth | 1 | Partially Supported | Minor | Medium |
| B-18 | V continuous critical fields | 1 | Cannot Evaluate | Minor | High |
| B-19 | processing window on Ge | 1 | Partially Supported | Minor | High |
| C-01 | confined intermixing | 2 | Supported | none | High |
| C-02 | all three systems differ | 2 | Partially Supported | Major | High |
| C-03 | V interfacial reaction | 1 | Supported | none | Medium |
| C-04 | V film Tc origin | 2 | Partially Supported | Minor | Medium |
| C-05 | Ta zone far above well | 1 | Supported | none | High |
| C-06 | Ta/SiGe transition | 1 | Supported | none | High |
| C-07 | Ta/SiGe critical field | 1 | Cannot Evaluate | Minor | High |
| C-08 | Ta attribution | 2 | Partially Supported | Minor | Medium |
| C-09 | Nb two-region profile | 1 | Supported | none | Medium |
| C-10 | Nb/SiGe Tc and Bc | 1 | Supported | none | High |
| C-11 | Nb residual film dominance | 2 | Supported | none | Medium |
| C-12 | quantum well depth in Ta sample | 1 | Supported | none | Medium |
| C-13 | reaction stalls at interface | 1 | Partially Supported | Minor | High |
| C-14 | residual film dominates response | 2 | Supported | none | Medium |
| D-01 | isolating the main limitation | 2 | Partially Supported | Major | Medium |
| D-02 | slow diffusion through the barrier | 2 | Unsupported | Minor | Medium |
| D-03 | silicide formation temperatures | 1 | Partially Supported | Minor | Medium |
| D-04 | germanides need high temperature | 1 | Supported | none | Medium |
| D-05 | strain and diffusion | 1 | Supported | none | Medium |
| D-06 | vacancy injection | 2 | Supported | none | Low |
| D-07 | PtGe formation temperature | 1 | Cannot Evaluate | Minor | Low |
| D-08 | PtSiGe process | 1 | Supported | none | High |
| D-09 | barrier thickness compounds | 1 | Partially Supported | Minor | Medium |
| D-10 | more metal adds unreacted film | 1 | Unsupported | Minor | Medium |
| D-11 | PtIrSiGe route | 1 | Supported | none | High |
| E-01 | PtSiGe scales | 1 | Supported | none | High |
| E-02 | PtIrSiGe and IrGe values | 1 | Supported | none | High |
| E-03 | novelty of the question | 2 | Partially Supported | Minor | Medium |
| E-04 | established low-temperature formation | 2 | Supported | none | High |
| E-05 | principal obstacle | 2 | Supported | none | Medium |
| E-06 | data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. J. Strohbeen et al., 2024 | full_text | confirmed |
| C-002 | A. Tosato et al., 2023 | full_text | confirmed |
| C-003 | P. Viswanathan et al., 2026 | full_text | confirmed |
| C-004 | H. Li et al., 2026 | full_text | confirmed |
| C-005 | S. Gaudet et al., 2006 | abstract | confirmed |
| C-006 | H. Kräutle, 1974 | abstract | confirmed |
| C-007 | P. Kringhøj, 1996 | abstract | confirmed |
| C-008 | W. DeSorbo, 1963 | abstract | confirmed |
| C-009 | Z. Li et al., 2024 | abstract | confirmed |
| C-010 | E. Emmanouilidou et al., 2020 | abstract | confirmed |
| C-011 | B. Langa et al., 2024 | abstract | confirmed |
| C-012 | M. H. Read and C. Altman, 1965 | metadata | unverified |
| C-013 | B. W. Roberts, 1976 | metadata | unverified |
| C-014 | V. M. Kuz'menko, 1975 | none | unverified |
| C-015 | T. B. Massalski et al. (eds.), 1990 | none | unverified |
| C-016 | F. M. d’Heurle and P. Gas, 1986; Nicolet and Lau, 1983 | metadata | unverified |
| C-017 | D. Zhang et al., 2021 | abstract | confirmed |

## Appendix C: Limits of this review

- The Zenodo deposit was not accessed (no identifier printed; zenodo.org blocked in this session), so no raw data were checked.
- Several sources were read only as abstracts or records (see Appendix B); [62], [54]–[56] were not opened. Background references were not checked.
- Layer depths, profile integrals and map crossings were read from the embedded figure images and carry about ±3 nm, ±10% and ±0.015 T or ±0.02 K.
- The areal-density estimate (A-05) uses textbook elemental atomic densities and one literature germanide density.
- No supplementary material exists for this version.
