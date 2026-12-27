# Phase 1: Checklist and reference triage

Date written: 2026-12-15. Single-agent run: no sub-agent was used for Part A, so the core cards were opened and applied directly.

## Part A: Checklist

### Cards selected

- Core cards (all seven, from `references/checklists/core/`): C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Paths: `references/checklists/core/availability.md`, `uncertainty.md`, `controls.md`, `processing.md`, `evidence.md`, `consistency.md`, `statistics.md`.
- Technique and claim cards: no technique cards installed (ablation).
- User concerns: none (standard review, intake stated in the request).

Techniques used in the paper, all of which count as techniques with no card: reactive dc sputtering with nitrogen ion-beam assistance (IBAS); profilometry for thickness; θ-2θ X-ray diffraction; cross-section scanning electron microscopy with columnar-width measurement and structure-zone classification; four-probe resistance measurements R(T) in a PPMS (and a dilution refrigerator for some films); magnetoresistance and Hc2 extraction from the transition midpoint; model fitting of Hc2(T) (parabolic, WHH, free-exponent) and derivation of ξ(0); variable-range-hopping (VRH) analysis of ln R against T^-1/4, T^-1/2 and 1/T; correlation of T0 and Tc with sheet resistance and a granular-column interpretation.

### Dropped card items

- C-CONTROLS item 2 (randomised allocation, blinding): not applicable to a materials-growth study with no human or animal subjects. Analysis flexibility is covered by C-STATISTICS item 3 (P-21).

### Items from the core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, and is the location stated? | C-AVAILABILITY 1 | whole paper (no availability statement) |
| P-2 | Is the analysis (fit procedures, windows, software) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 4 to 8 |
| P-3 | Does each reported quantity carry an uncertainty, with its source stated? | C-UNCERTAINTY 1 | n, μ0Hc2(0), ξ(0), T0, Tc, R□, columnar width, peak positions |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | ξ(0) from Hc2(0); T0 from the fit slope; Hc2 extrapolations |
| P-5 | Is calibration described (temperature, field, thickness, XRD alignment)? | C-UNCERTAINTY 3 | PPMS, dilution refrigerator, profilometer, diffractometer |
| P-6 | Is there a control comparison in which the claimed effect should be absent? | C-CONTROLS 1 | IBAS claims; nitrogen-flow trends; "platform" claim |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | VRH identification; WHH rejection; decoupling and granular picture; disorder versus composition |
| P-8 | Is each step between raw data and plotted or quoted result described? | C-PROCESSING 1 | normalisations, smoothing in Fig. 6, midpoint criterion, fit windows, R□ definition |
| P-9 | Is the unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 6 smoothing; full-range R(T); Hc2 transitions |
| P-10 | Do the claimed features survive reasonable changes to processing choices? | C-PROCESSING 3 | VRH fit window and T0; Hc2 criterion and fitted range |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | decoupling (H-6) and column explanation (H-10) |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | VRH mechanism; granular picture; disorder-driven localisation |
| P-13 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Section IV |
| P-14 | Does any quoted or plotted value lie beyond established limits or far from the best reported values, and is it accounted for? | C-EVIDENCE 4 | Hc2(0) against the paramagnetic limit; T0 against T; Tc and resistivity against best ZrN |
| P-15 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | power density, temperature range, fit window, R□ span, Tc |
| P-16 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | ξ(0); R² comparisons; ion power density; T0 from Fig. 5 |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1, 2, 5, 6, 7, 8 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 1 traces; Fig. 6 panels; Figs. 7 and 8 |
| P-19 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | films per condition; Figs. 3(d), 7, 8 |
| P-20 | Are conclusions based on effect sizes with uncertainties, not only thresholds or R²? | C-STATISTICS 2 | model comparison by R²; Tc-T0 correlation |
| P-21 | Are choices that affect the result (inclusion, windows, representative examples) disclosed? | C-STATISTICS 3 | which films appear in Figs. 3(d), 7, 8; fit windows; smoothing |
| P-22 | Is the scatter what the measurement should give, and are calculated curves marked? | C-STATISTICS 4 | Fig. 5 smooth curves; Fig. 4 fits; Fig. 3(d) |

### Ad hoc items (techniques with no card)

Each names a benchmark source. Sources opened in this run are marked; items whose benchmark could not be opened are marked as unverified judgement.

| Item | Question | Technique | Benchmark | Status |
|---|---|---|---|---|
| P-23 | Is Mott's condition for variable-range hopping, that the hopping distance exceeds the localisation length, R/a = (3/8)(T0/T)^(1/4) > 1, met over the fitted temperature window? | VRH analysis (H-4, H-5) | C. Lu et al., Appl. Phys. Lett. 105, 082407 (2014), arXiv:1408.6798 (opened, full text) | verified |
| P-24 | Is the hopping exponent determined by a method that does not rely on judging linearity by eye (for example the logarithmic derivative w = d ln σ / d ln T of Zabrodskii), over a resistance range wide enough to separate exponents 1/4, 1/3 and 1/2? | VRH analysis | Lu et al. 2014 (opened; uses the Zabrodskii form); judgement on required range unverified | partly verified |
| P-25 | Are alternative forms for a weak, smooth resistance rise (logarithmic or power-law corrections of granular or disordered metals) tested against the VRH forms? | VRH analysis | I. S. Beloborodov et al., arXiv:cond-mat/0603522 (opened, full text; RMP 79, 469 (2007)) | verified |
| P-26 | Does the WHH comparison include the Maki (paramagnetic) parameter and spin-orbit scattering, and is the fitted Hc2(0) compared with the free-electron paramagnetic limit 1.86 Tc (T per K)? | Hc2 model fitting (H-7, H-8) | B. Y. Wang et al., arXiv:2012.06560 (opened, full text) | verified |
| P-27 | Are the zero-temperature extrapolations anchored by data at T well below Tc, and are fits compared with a penalty for the number of free parameters and with stated uncertainties? | Hc2 model fitting | standard practice; no source opened | unverified judgement |
| P-28 | Before shifts or crystallinity changes are asserted, are peak positions, widths and lattice parameters extracted with uncertainties and with sample-height or zero-offset correction? | XRD (H-3) | benchmark for what a ZrN diffraction study reports: A. B. Mei et al., J. Vac. Sci. Technol. A 31, 061516 (2013), abstract opened (lattice parameter 0.4575 nm, x-ray coherence lengths) | abstract only; judgement on correction unverified |
| P-29 | Is the nitrogen content measured (for example by XPS), since nitrogen flow is the main control parameter and "disorder" is attributed to it? | IBAS deposition (H-1, H-2, H-11) | D. Liang and W. Dai, Scanning 2023, 3604077, abstract opened (composition by XPS against N2 fraction) | abstract only |
| P-30 | Is the column-scale picture tested (for example Tc against column width or intergrain conductance), and is phase coherence across boundaries treated as set by the same intergrain coupling that controls transport? | granular interpretation (H-6, H-10) | Beloborodov et al. (opened, full text) | verified |

## Part B: Reference triage

Record checks: all 36 reference entries have no printed DOI except entry 20 (which prints a URL containing one). I found a DOI for each by a Crossref bibliographic search and ran `scripts/verify_citations.py` once on the whole list (list kept in the work folder). Result: 36 matches on first author, year and title (entries 26 and 27 matched by hand: their records read "Temperature and Purity Dependence of the Superconducting Critical Field, Hc2. III. Electron Spin and Spin-Orbit Effects" and "... Hc2. II"). One notice: entry 23 (Anders) has an erratum, a Corrigendum published in Thin Solid Films 808 (2024), doi:10.1016/j.tsf.2024.140574. Its content could not be opened (publisher host not reachable).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 8 Potjan et al., APL 123, 172602 (2023) | source of a number: "the 7 nm reported for reactively sputtered ZrN" | p. 4, below the ξ(0) formula | matches (doi:10.1063/5.0176060) | none found | high |
| 26 Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | theoretical basis of Eq. 2 and the rejection of "the WHH model" | p. 3-4, Eq. 2 | matches (doi:10.1103/physrev.147.295) | none found | high |
| 27 Helfand, Werthamer, Phys. Rev. 147, 288 (1966) | theoretical basis of Eq. 2 | p. 3-4, Eq. 2 | matches (doi:10.1103/physrev.147.288) | none found | high |
| 4 Draher et al., Sci. Rep. 13, 6315 (2023) | one of two supports for "IBAS has been reported to increase the superconducting transition temperature (Tc ) of NbN and TiN films" and for "enhance film texture"; basis of the method | p. 1 (intro), p. 2, p. 3 | matches (doi:10.1038/s41598-023-31549-0) | none found | medium |
| 18 Polakovic et al., APL Mater. 6, 076107 (2018) | same as ref. 4 (NbN) | p. 1, p. 2, p. 3 | matches (doi:10.1063/1.5031904) | none found | medium |
| 19 / 20 Liang, Dai, Scanning 2023, 3604077 (duplicate entries) | one of several supports for "elevated nitrogen partial pressure produces nitrogen-rich ZrNx films with enhanced disorder" and the "established reports of disorder-driven transport evolution" | p. 2 and p. 3 | matches (doi:10.1155/2023/3604077) | none found | medium |
| 1 = 22 Pilloud et al., Surf. Coat. Technol. 174-175, 338 (2003) (duplicate entries) | same | p. 1 (as 1-3), p. 2 and p. 3 (as 19-22) | matches (doi:10.1016/s0257-8972(03)00613-3) | none found | medium |
| 21 Patsalas, Logothetidis, J. Appl. Phys. 90, 4725 (2001) | same (a TiN study) | p. 2, p. 3 | matches (doi:10.1063/1.1403677) | none found | medium |
| 29 Chen et al., Sci. Bull. 68, 674 (2023) | support for "lower deposition temperatures lead to more insulating behavior"; the title reports a superconducting dome against nitrogen concentration, which bears on the nitrogen trend | p. 5 | matches (doi:10.1016/j.scib.2023.03.018) | none found | medium |
| 28 May et al., AIP Adv. 14, 125327 (2024) | support for the deposition-temperature trend | p. 5 | matches (doi:10.1063/5.0242982) | none found | medium |
| 23 Anders, Thin Solid Films 518, 4087 (2010) | basis of the zone T, 2 and 3 assignments | p. 3 (cited as "Anders, 2009") | matches (doi:10.1016/j.tsf.2009.10.145); year in text differs from the list | erratum (corrigendum, doi:10.1016/j.tsf.2024.140574), content not opened | medium |
| 24 Bardeen, Cooper, Schrieffer, Phys. Rev. 108, 1175 (1957); 25 Gorter, Casimir, Physica 1, 306 (1934) | theoretical basis of Eq. 1 ("BCS/Gorter-Casimir interpolation") | p. 3 | match (doi:10.1103/physrev.108.1175; doi:10.1016/s0031-8914(34)90037-9) | none found | medium |
| 5, 6, 7, 9, 10, 11, 12, 13, 14 | background (applications of nitrides and ZrN) | p. 1 | match | none found | low |
| 1, 2, 3 | background (hardness, stability) | p. 1 | match | none found | low |
| 15, 16, 17 | one of several supports for IBAS "has been shown to enhance film densification and adhesion, reduce void formation, and improve crystalline texture" | p. 1 | match | none found | low (medium: three old papers, none opened) |
| 30 to 36 | listed but not cited in the text (see below); 30 and 32 to 36 are benchmarks the review uses | not cited | match (30, 31, 32, 33, 34, 35, 36) | none found | low |

Background references on one line, low priority, records match and no notice: 1, 2, 3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 30, 31, 32, 33, 34, 35, 36. The only record carrying a notice is 23.

Reading list status for Phase 4 is fixed at the end of Phase 2.

### Incomplete or placeholder citations

- No "[ref]" placeholders and no citation number without an entry.
- Duplicate entries: 19 and 20 are the same paper; 1 and 22 are the same paper.
- References 30 to 36 appear in the list but are not cited anywhere in the text. They include four papers on hopping or transport in ZrNx or oxynitride films (32, 33, 34, 35) that would be the natural comparisons for the T0 values.
- Text "Anders, 200923" against list year 2010.

### Relevant work the paper does not cite

- Beloborodov et al., Granular electronic systems (RMP 79, 469 (2007); arXiv:cond-mat/0603522). A reader would expect it because the paper's explanation for the lack of Tc-T0 dependence is a granular-superconductor argument; the review treats superconductivity and intergrain conductance together and reports low-temperature conductivity of granular metals resembling an Efros-Shklovskii form. Opened in this run.
- Saritas et al., ref. 9 (cited only in the introduction), reports ZrN films with Tc 4.9 to 7.3 K at sheet resistances of 23 to 64 Ω/sq in films 18 to 49 nm thick, a direct benchmark for the Tc and resistivity of the present films. Opened in this run (arXiv:2509.17272).
