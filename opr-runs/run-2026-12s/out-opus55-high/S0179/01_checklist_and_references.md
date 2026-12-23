# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core-card items

All seven core cards apply (the paper reports measured and processed quantities). No card was dropped. C-CONTROLS item 2 (protection against expectation) is kept, but it bears only on how representative devices and curves were chosen.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Figs. 1–4; no availability statement |
| P-2 | Is the analysis (harmonic fits, KU extraction, Eq. 4 fit, DFT/Wannier set-up) described well enough to repeat, or is code available? | C-AVAILABILITY 2 | pp. 3, 7, 8–11; S1, S6 |
| P-3 | Does each reported quantity (c, Ms, KU, Jc, SR, χDL, ξDL, SHC, ts, tr) carry an uncertainty with its origin stated? | C-UNCERTAINTY 1 | Figs. 1f, 2f, 3d, 4b; p. 11 |
| P-4 | Are uncertainties of Ms, t and J carried into ξDL and ξDL/t, and fit uncertainties into ts, tr and the gradient sign? | C-UNCERTAINTY 2 | Eq. 2; Eqs. 4–5 |
| P-5 | Is the calibration described: XRD alignment and wavelength, film-thickness calibration, current-density normalization (MCG only or MCG + Al)? | C-UNCERTAINTY 3 | pp. 3–4, 7 |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. a film with symmetric interfaces, or a non-magnetic cap-only reference), and is it shown to be absent? | C-CONTROLS 1 | pp. 5–8 |
| P-7 | Is it stated how the devices and curves shown were chosen? | C-CONTROLS 2 | Figs. 2, 3 |
| P-8 | Is every ordinary alternative to the mechanism (interface torques from Al/MCG and MCG/GaAs, thermoelectric signals, current shunting in the Al cap, composition gradients, disorder) tested by a measurement, not only argued? | C-CONTROLS 3 | pp. 8, 10–11 |
| P-9 | Is each processing step between raw data and plotted values described (background and peak fitting in XRD, V2ω fits, KU extraction, Eq. 4 fit)? | C-PROCESSING 1 | Figs. 1c, 1f, 3; S1 |
| P-10 | Are unprocessed data shown for the headline results at every thickness (V1ω, V2ω only for 20 nm)? | C-PROCESSING 2 | Fig. 3a, b |
| P-11 | Do the features (sign of χDL, sign of ∂c/∂z) survive reasonable changes to fit ranges and fit parameters? | C-PROCESSING 3 | Fig. 3c; Eqs. 4–5 |
| P-12 | For the tier-3 mechanism claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | pp. 10–11 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Figs. 2, 3; structural model |
| P-14 | Does each concluding statement ("demonstrate", "establish", "key parameter") correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; pp. 3, 11, 12 |
| P-15 | Does any value exceed an established limit (e.g. ξDL above σSH·ρ, the most an intrinsic spin Hall mechanism can give)? | C-EVIDENCE 4 | Fig. 3d vs Fig. 4b |
| P-16 | Are samples and values the same in abstract, text, figures and conclusion (e.g. "strongly strained" 3-nm film; ξDL 0.303 vs 0.33)? | C-CONSISTENCY 1 | Abstract; pp. 4, 7 |
| P-17 | Can derived numbers be recomputed (ξDL from χDL, Ms, t; SR from Fig. 2c; Ms "8% lower")? | C-CONSISTENCY 2 | Eq. 2; Figs. 1f, 2, 3, 4b |
| P-18 | Does each figure show what the text says (40-nm "no switching", "suppression" of SOT at 40 nm, ξDL/t "similar trend")? | C-CONSISTENCY 3 | Figs. 2c, 3d; p. 8 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2c–e, 3c |
| P-20 | Is the number of independent films and devices per thickness stated? | C-STATISTICS 1 | all experimental figures |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Figs. 3d, 4b |
| P-22 | Are analysis choices disclosed (which device, which field for Fig. 2f SR, fit range for HDL vs J)? | C-STATISTICS 3 | Figs. 2f, 3c |
| P-23 | Is the scatter of the data consistent with the stated error bars? | C-STATISTICS 4 | Fig. 3c vs 3d |

### Techniques and ad hoc items

Techniques the paper uses: MBE growth; XRD θ-2θ and φ scans; VSM magnetometry; anomalous Hall and current-pulse switching; harmonic Hall SOT measurement; DFT (FPLO) with Wannier-based linear-response SHC; a phenomenological strain-profile fit. Ad hoc items were written for harmonic Hall, single-layer SOT, XRD strain determination and DFT SHC, which carry the headline. None for MBE growth or VSM (routine for these claims) or for current-pulse switching beyond what the core cards cover.

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is the planar Hall contribution measured and corrected for in extracting HDL and HFL (Hayashi's ξ = R_P/R_A correction)? | ad hoc | Hayashi et al. 2014 [C-001] | Eq. 1, Fig. 3 |
| P-25 | Is the field range small compared with HK, so the small-angle expressions of Eq. 1 hold? | ad hoc | Hayashi et al. 2014 [C-001] | Fig. 3a, b |
| P-26 | Are thermoelectric (anomalous Nernst, from a vertical temperature gradient) contributions to V2ω separated from the damping-like signal? | ad hoc | Avci et al. 2014 [C-002] | Fig. 3b–d |
| P-27 | For a single magnetic layer, are torques generated at the two surfaces (whose net value depends on any asymmetry between the interfaces) considered and separated from a bulk mechanism? | ad hoc | Wang et al. 2019 [C-004] | pp. 7–8, 10–11 |
| P-28 | Is the current direction relative to the crystal axes stated and kept the same for all thicknesses? | ad hoc | Aoki et al. 2023 [C-005] | Fig. 2a, 3a |
| P-29 | Are both in-plane (a) and out-of-plane (c) lattice constants measured, so that c/a and the strain state are known? | ad hoc | Kubota et al. 2022 [C-003] | Fig. 1c, f; pp. 4, 8 |
| P-30 | Are the SHC tensor component and its dependence on Fermi-level position reported, so the sign robustness can be judged? | ad hoc | Jadaun et al. 2020 [C-006] | Fig. 4b; p. 9 |

## Part B: Reference triage

Record checks: `verify_citations.py` was run on 37 references with DOIs found through Crossref bibliographic search (the paper prints no DOIs); all 37 records match on first author, year and title, by the script's test or by hand where the record title is in MathML. Reference [36] is a software repository URL with no DOI.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [37] Hayashi et al., PRB 89, 144425 (2014) | basis of a method (Eq. 1) | p. 7 | matches (doi:10.1103/physrevb.89.144425) | none found | high |
| [33] Qin et al., APL 124, 202406 (2024) | comparison: "typical 1/t" SOT efficiency in HM/Heusler; also PMA in tetragonal Heusler | pp. 3, 4, 7 | mismatch in title: cited "Mn1+xCo1−xAl", record "Mn1+xCo2−xAl" (doi:10.1063/5.0200132) | none found | high (comparison behind the "bulk" claim) |
| [38] Jadaun et al., PNAS 117, 11878 (2020) | sole support: t2g/eg Fermi-level positioning "in Heusler compounds" favours large SHC | p. 10 | matches (doi:10.1073/pnas.1922556117) | none found | medium |
| [26] Ouardi et al., PRL 110, 100401 (2013) | one of three supports for "Weyl semimetal Co2MnGa exhibits a large SHE" | p. 2 | matches (doi:10.1103/physrevlett.110.100401) | erratum: PRL 122, 059901 (2019), doi:10.1103/physrevlett.122.059901 (found in the Crossref search; not read) | medium |
| [27] Xu et al., pss RRL 18, 2300499 (2024) | as [26] | p. 2 | matches (doi:10.1002/pssr.202300499) | none found | medium |
| [28] Shahi et al., PRB 106, 245137 (2022) | as [26] | p. 2 | matches (doi:10.1103/physrevb.106.245137) | none found | medium |
| [32] Kubota et al., PRMaterials 6, 044405 (2022) | Mn concentration expands lattice; tetragonal MnCoGa with PMA | pp. 3, 4 | matches (doi:10.1103/physrevmaterials.6.044405) | none found | medium |
| [31] Yu et al., CPL 36, 067502 (2019) | growth and Al capping procedure; PMA in tetragonal Heusler | pp. 3, 4 | matches | none found | medium |
| [7]–[9] Liu PRB 2020; Zhang PRB 2020; Dong Engineering 2022 | "correlation between bulk SOT and intrinsic SHE" | pp. 2, 8 | match | none found | medium |
| [12], [13] Zheng NC 2021; Xie NC 2021 | composition-gradient bulk SOT | p. 2 | match | none found | low |
| [18], [19] Zheng Adv. Mater. 2026; Liu APR 13 (2026) | polarity of bulk SOT sensitive to structural asymmetry | p. 2 | match; [19] is cited without article number | none found | medium |
| [22], [23] Leiva PRB 2021; Aoki Nano Lett. 2023 | intrinsic SHE in Co2MnGa; self-induced SOT in Co2MnGa | p. 2 | match | none found | medium ([23] also used as a standard-practice benchmark) |
| [34], [35] FPLO papers | basis of a method (DFT) | p. 3 | match | none found | low |
| [36] Zelezny, wannier-linear-response | basis of a method (SHC) | p. 3 | not checked (URL, no identifier) | n/a | low |

Background, low priority, records checked and matching: [1]–[6], [10], [11], [14]–[17], [20], [21], [24] (carries a correction, doi:10.1002/advs.202504185, cited only as background), [25], [29], [30].

### Incomplete or placeholder citations

- [19] gives volume 13 (2026) without an article number.
- [18] gives "e73219 (2026)" without a volume.
- [36] is a code repository cited without version or commit.
- Supporting Information sections S1–S7 are cited throughout but were not supplied with the preprint.
- [26]–[28] are attached to a sentence about Co2MnGa, a Weyl semimetal, but their titles concern Mn2CoAl and Mn2CoGa spin-gapless semiconductors (checked in Phase 4).

### Relevant work not cited

- Avci et al., PRB 90, 224427 (2014) [C-002]: thermoelectric (ANE) contributions to the second-harmonic Hall voltage can have the symmetry of the damping-like torque and lead to its overestimation. A reader would expect it to be addressed, because the paper's χDL and its thickness dependence rest entirely on second-harmonic Hall signals in a single metallic magnetic layer.
- Wang et al., Nat. Nanotechnol. 14, 819 (2019) [C-004]: in a single magnetic layer, the spin-Hall-like current produces opposite torques on the top and bottom surfaces, so an asymmetry between the two interfaces allows a net torque (in Wang et al.'s Py controls it was small). A reader would expect it because the paper's films have different top (Al) and bottom (GaAs) interfaces in every case.
