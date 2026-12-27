# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards used.** All seven core cards: `references/checklists/core/availability.md` (C-AVAILABILITY), `core/uncertainty.md` (C-UNCERTAINTY), `core/controls.md` (C-CONTROLS), `core/processing.md` (C-PROCESSING), `core/evidence.md` (C-EVIDENCE), `core/consistency.md` (C-CONSISTENCY) and `core/statistics.md` (C-STATISTICS).

**Technique and claim cards:** no technique cards installed (ablation). The techniques the paper uses, none of which has a card:
- reactive ion-beam-assisted DC magnetron sputtering of thin films;
- profilometry for thickness;
- X-ray diffraction (θ–2θ);
- cross-sectional SEM and column-width measurement;
- four-probe dc transport in a PPMS and a dilution refrigerator, from 300 K to 0.1 K;
- magnetotransport, and Hc2(T) extraction and model fitting (parabolic, WHH, free exponent);
- the coherence length from Ginzburg–Landau;
- linearized hopping-law analysis (Mott, Efros–Shklovskii, Arrhenius) and extraction of T0;
- structure-zone classification of film microstructure.

**User concerns:** none (standard review).

**Dropped core item:** C-CONTROLS §2 (randomization or blinding of allocation and analysis). This plainly does not apply to a single-group materials-growth and transport study. Nothing in the claims depends on blinded assessment.

### Core items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY §1 | All figures; no availability statement |
| P-2 | Is analysis code available, or the analysis described well enough to redo? | C-AVAILABILITY §2 | VRH fits (Figs. 5–7), Hc2 fits (Fig. 4), smoothing (Fig. 6) |
| P-3 | Does each reported quantity carry an uncertainty, with how it was obtained? | C-UNCERTAINTY §1 | n, Hc2(0), ξ, T0, column widths, R² |
| P-4 | Are uncertainties propagated into derived quantities, including model assumptions? | C-UNCERTAINTY §2 | ξ from Hc2(0); Hc2(0) from extrapolation |
| P-5 | Is calibration of each instrument described? | C-UNCERTAINTY §3 | Thermometry, field, XRD alignment, profilometer, SEM scale |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS §1 | IBAS vs non-IBAS; disorder vs composition |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS §3 | Mott VRH vs weak-localization or granular-metal corrections; disorder vs stoichiometry; columnar decoupling vs Anderson insensitivity; WHH vs Pauli limiting |
| P-8 | Is each processing step described well enough to repeat (smoothing, normalization, fitting)? | C-PROCESSING §1 | Fig. 6 smoothing; fit windows; Hc2 criterion |
| P-9 | Is unprocessed data shown alongside processed for headline results? | C-PROCESSING §2 | Figs. 5–8 show only linearized or fitted quantities |
| P-10 | Do the features survive reasonable changes to processing choices? | C-PROCESSING §3 | VRH window (5–50 vs 15–50 K); Hc2 criterion; choice of model |
| P-11 | For tier-3 claims, is evidence strong enough to exclude ordinary explanations? | C-EVIDENCE §1 | No tier-3 claims registered; checked anyway for headline interpretations |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE §2 | Disorder (R□ only); VRH (one linearization); Hc2(0) (one sample) |
| P-13 | Does each conclusion correspond to a specific result, no stronger than that result? | C-EVIDENCE §3 | Abstract and Conclusion against Sec. III |
| P-14 | Does any value lie beyond an established limit, and does the paper account for it? | C-EVIDENCE §4 | T0 ≪ T against the Mott condition; Hc2 against the Pauli limit; resistivities against epitaxial ZrN |
| P-15 | Does each quantity have the same value everywhere it appears? | C-CONSISTENCY §1 | Power density, deposition temperature, fit window, R□ range, T0 range |
| P-16 | Can derived numbers be recomputed from given values? | C-CONSISTENCY §2 | ξ from Hc2(0); T0 from Fig. 5 slope; column-width ratio |
| P-17 | Does each figure show what the text says, with labels that allow checking? | C-CONSISTENCY §3 | Fig. 1 (3 sccm onset), Fig. 4a vs 4b, Fig. 4b BCS curve, Fig. 5 range, Fig. 6 labels, Fig. 7 SC marking |
| P-18 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY §4 | Fig. 1 (4 and 6 sccm curves), Figs. 7 vs 8 film sets |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS §1 | Figs. 1–8; Fig. 7 states n per power group |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only on thresholds or fit metrics? | C-STATISTICS §2 | Model choice by R²; "no systematic dependence" in Fig. 8 |
| P-21 | Are analysis choices (exclusions, representative examples, fit windows) disclosed? | C-STATISTICS §3 | Which films enter Figs. 7–8; the choice of Fig. 4 and Fig. 5 samples |
| P-22 | Is the scatter consistent with the measurement? Are calculated curves marked? | C-STATISTICS §4 | Fig. 3d, Fig. 7 scatter, smoothed curves in Fig. 6 |

### Ad hoc items (techniques with no card that matter to the headline)

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | Is the Mott criterion R_hop/ξ = (3/8)(T0/T)^(1/4) > 1 checked for the fitted T0 over the fit window? | ad hoc | Huang et al., J. Appl. Phys. 107, 063715 (2010) [C-001] | Figs. 5–7; claims on VRH |
| P-24 | Are other forms that give a weak low-T resistance rise in disordered or granular metals (σ = a + b ln T, or a power law) compared, by a method that can tell the exponents apart? | ad hoc | Beloborodov et al., Rev. Mod. Phys. 79, 469 (2007) [C-002]. The exponent-discrimination part is unverified judgement (no source opened for the reduced-activation-energy method) | Fig. 5 |
| P-25 | When orbital-only WHH fails, are the Pauli limit (µ0HP ≈ 1.84 T/K × Tc) and the extended WHH with Maki parameter tested? | ad hoc | Wang et al., Physica C 606, 1354223 (2023) [C-003]; Werthamer et al., Phys. Rev. 147, 295 (1966) [C-004] | Fig. 4; claims on Hc2 |
| P-26 | Is the Hc2 criterion stated, applied consistently, and are conclusions robust to it? | ad hoc | Wang et al. (2023) [C-003], which states a 50 % ρn criterion | Fig. 4 |
| P-27 | Is film composition (N/Zr, O) measured when changes in transport are attributed to disorder rather than stoichiometry or phase? | ad hoc | Liang and Dai, Scanning 2023, 3604077 (2023) [C-010], who measure composition by XPS against N2 fraction | Disorder interpretation |

## Part B: Reference triage

The record check was run with `scripts/verify_citations.py` on DOIs found through Crossref for 34 references; ref. 5 was added by its known DOI, and duplicates 20 and 22 were checked through 19 and 1. Result: all 34 records match (first author, year and title agree). The script found one notice: a corrigendum to ref. 23 (doi:10.1016/j.tsf.2024.140574, 2024). No retractions or expressions of concern were found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [4] Draher et al., Sci. Rep. 13, 6315 (2023) | One of two supports for "IBAS increases Tc of TiN/NbN at room temperature" and "IBAS enhances texture"; basis of method choice | Intro p. 1; Sec. III p. 2; p. 3 | matches (doi:10.1038/s41598-023-31549-0) | none found | medium |
| [8] Potjan et al., Appl. Phys. Lett. 123, 172602 (2023) | Sole support for the comparison ξ ≈ 7 nm "in agreement with the 7 nm reported for reactively sputtered ZrN" (a headline number) | p. 4 | matches (doi:10.1063/5.0176060) | none found | high |
| [18] Polakovic et al., APL Mater. 6, 076107 (2018) | Second support for IBAS Tc and texture claims; method basis | Intro p. 1; p. 2; p. 3 | matches (doi:10.1063/1.5031904) | none found | medium |
| [19] Liang and Dai, Scanning 2023, 3604077 (2023) | One of four supports for "elevated nitrogen partial pressure produces nitrogen-rich ZrNx films with enhanced disorder and reduced crystalline coherence" | pp. 2–3 | matches (doi:10.1155/2023/3604077) | none found | medium |
| [20] (same as [19]) | Duplicate entry of [19] | pp. 2–3 | matches as [19] | none found | medium (with [19]) |
| [21] Patsalas and Logothetidis, J. Appl. Phys. 90, 4725 (2001) | One of four supports for the same statement (TiN, not ZrN) | pp. 2–3 | matches (doi:10.1063/1.1403677) | none found | medium |
| [22] (same as [1]) Pilloud et al., Surf. Coat. Technol. 174–175, 338 (2003) | One of four supports for the same statement | pp. 2–3 | matches (doi:10.1016/s0257-8972(03)00613-3) | none found | low |
| [23] Anders, Thin Solid Films 518, 4087 (2010) | Basis of the structure-zone classification | p. 3 ("Anders, 2009") | matches (doi:10.1016/j.tsf.2009.10.145). The text gives the year as 2009, the record as 2010 | corrigendum (2024), doi:10.1016/j.tsf.2024.140574 | medium |
| [24] Bardeen, Cooper, Schrieffer, Phys. Rev. 108, 1175 (1957) | Cited for Eq. 1 as "BCS/Gorter–Casimir interpolation" | p. 3 | matches | none found | low |
| [25] Gorter and Casimir, Physica 1, 306 (1934) | Same, Eq. 1 | p. 3 | matches | none found | low |
| [26] Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | Theoretical basis of Eq. 2 (WHH), which is used to reject WHH | pp. 3–4 | matches (doi:10.1103/physrev.147.295) | none found | high |
| [27] Helfand and Werthamer, Phys. Rev. 147, 288 (1966) | Theoretical basis of Eq. 2 | pp. 3–4 | matches (doi:10.1103/physrev.147.288) | none found | high |
| [28] May et al., AIP Adv. 14, 125327 (2024) | One of two supports for "lower deposition temperatures lead to more insulating behavior" | p. 5 | matches (doi:10.1063/5.0242982) | none found | medium |
| [29] Chen et al., Sci. Bull. 68, 674 (2023) | Second support for the same | p. 5 | matches (doi:10.1016/j.scib.2023.03.018) | none found | medium |

**Background, low priority (record checked, all match, no notices):** [1] (doi:10.1016/s0257-8972(03)00613-3), [2] (doi:10.1039/d0ma00233j), [3] (doi:10.1021/cr950232u), [5] (doi:10.1038/nature02851), [6] (doi:10.1016/j.asr.2007.06.041), [7] (doi:10.1002/adpr.202100178), [9] (doi:10.1063/5.0299019), [10] (doi:10.1021/acsaom.4c00453), [11] (doi:10.33910/2687-153x-2024-5-4-177-186), [12] (doi:10.1039/d3cp03949h), [13] (doi:10.1016/j.tsf.2016.05.027), [14] (doi:10.1103/physrevb.66.235106), [15] (doi:10.1016/0040-6090(82)90186-9), [16] (doi:10.1016/0040-6090(84)90003-8), [17] (doi:10.1016/0040-6090(80)90207-2), [30]–[36] (all matched). Every one of these records matches as cited.

**Incomplete or placeholder citations.**
- Refs 19 and 20 are the same work (Liang and Dai 2023), and refs 1 and 22 are the same work (Pilloud et al. 2003). So the group "19–22" has two distinct ZrN sources, not four.
- Refs 30–36 appear in the reference list but are not cited anywhere in the text. They include work directly on transport in ZrNx: [32] Kou et al. (2026) on conduction mechanisms in ZrNx; [33] Haberkorn et al. (2022) on electronic inhomogeneity in room-temperature-sputtered ZrNx; [34] Guo et al. (2015) on hopping conduction in zirconium oxynitride films; [36] Lisunov et al. (2011) on VRH and the metal–insulator transition.
- The in-text "Anders, 2009" refers to ref. 23, which is dated 2010.

**Relevant work the paper does not cite (or lists without using).**
- For the validity of the Mott VRH description: Huang et al., J. Appl. Phys. 107, 063715 (2010) [C-001] states the Mott criterion R_hop/ξ > 1 and applies it to sputtered films. A reader would expect the criterion to be checked against the fitted T0.
- For weak low-temperature resistance rises in granular or disordered metals, and for superconductivity's insensitivity to non-magnetic disorder: Beloborodov et al., Rev. Mod. Phys. 79, 469 (2007) [C-002]. The paper's own argument rests on columnar (granular) microstructure.
- For Pauli limiting of Hc2 in disordered nitride films: Wang et al., Physica C 606, 1354223 (2023) [C-003]. A reader would expect it when the orbital-only WHH model departs from the data.
- On ZrN reference values (lattice parameter, resistivity): Mei et al., J. Vac. Sci. Technol. A 31, 061516 (2013), which is ref. [30], listed but not cited [C-013].
