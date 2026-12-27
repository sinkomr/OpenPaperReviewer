# Review of "Effect of molybdenum content on phase transformations during continuous heating of metastable β Ti-Mo alloys"

| | |
|---|---|
| Paper | arXiv:2611.04858, v1 (submitted 3 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (read 2026-12-18); the paper cites ref. [16], which carries a publisher correction (2025) whose text could not be read |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6). Phase 7 ran in a separate sub-agent: Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Citation verification is `partial`.** `citations.json` records 44 outside sources: 7 confirmed, 2 corrected and 35 unverified. The publisher hosts (Springer, MDPI, Elsevier, RSC) were not reachable, so most sources were reached at bibliographic-record level only (Crossref); abstracts were read for 17 sources and the arXiv versions of two (refs. [34] and [39]) in full. Statements that rest on a source not opened beyond its record or abstract are marked unverified, and no Contradicted verdict or Major finding rests on one; they rest on the paper's own figures and text.

## 1. Summary

The paper follows phase evolution in solution-treated Ti-12Mo, Ti-15Mo and Ti-18Mo (wt.%) heated at 5 °C/min, with in-situ resistance, DSC and dilatometry and ex-situ SEM and TEM after quenching from selected temperatures. What stands: all three alloys pass through a sequence of ω evolution, ω dissolution near 545–572 °C and α precipitation (G-01); the four techniques agree on that sequence and, within about 20 K, on where ω dissolution ends; ω evolution is weakest in Ti-18Mo (dilatometry, TEM); and α is far more abundant in Ti-12Mo than in the other two at 600 °C. What does not stand as written: the claims that Mo "progressively" suppresses ω evolution and α precipitation and "narrowed" the ω interval (G-02, G-03, G-04), and that all signatures in all methods become weaker with Mo (G-05, C-06). The most important reason is that the paper's own resistance and DSC data are not monotonic in Mo (the first resistance decrease and the DSC ω-exotherm peak are largest in Ti-15Mo), while Ti-15Mo is also the only alloy made by a different route (A-02), and α is compared at one temperature only (G-03). The DSC axis units are also implausible as printed.

**In plain language.** Titanium alloys with more molybdenum hold on to their high-temperature crystal structure better. The authors heated three such alloys and watched, with four different methods, how a small intermediate phase (ω) first grows and then dissolves before a second phase (α) forms. The general story is well supported, and the methods are used sensibly together. The claims that each step weakens in a smooth, step-by-step way with more molybdenum are only partly supported, because one of the three alloys was made differently, each measurement was run once, and several of the plotted signals do not follow a simple trend.

## 2. What the paper establishes

- **The sequence in each alloy (G-01, B-07, C-04, F-01, F-03, F-07).** In all three alloys, resistance, DSC and dilatometry show features in the order of ω evolution, ω dissolution and α precipitation. TEM shows fine ω after solution treatment (Fig. 6), coarser and fewer ω at 400 and 500 °C (Fig. 7, 8), ω nearly absent in Ti-18Mo at 540 °C while still abundant in Ti-12Mo and Ti-15Mo (Fig. 9), and α laths at 600 °C in all three (Fig. 10). The labels ω_ath and ω_iso follow earlier Ti-15Mo work.
- **Where ω dissolution ends (B-07, C-04, G-06).** The resistance minima (≈568, 558, 548 °C), the DSC endotherm minima (≈553, 553 °C for Ti-12Mo and Ti-15Mo) and the dilatometric return to the baseline (570, 570, 560 °C) agree within about 20 K, and slightly lower in Ti-18Mo.
- **Weakest ω evolution in Ti-18Mo (D-05, F-02, F-03).** Dilatometric deviations at 400 °C fall monotonically with Mo (≈ −38, −26, −2 µm) and TEM shows the lowest ω density in Ti-18Mo at 400 and 500 °C.
- **More α in Ti-12Mo at 600 °C (F-06, C-05).** Ti-12Mo has far more α than the others, with a sharp DSC peak at ≈576 °C.
- **Early-stage temperatures rise with Mo (G-06, B-02, C-02).** The end of the first resistance decrease, the sharper DSC exotherm and the resistance maximum all move to higher temperature with Mo.
- **Multi-technique value (H-01).** Each technique contributes different information, and several assignments rest on cross-checks.
- Methods done well: the same heating rate, atmosphere and maximum temperature for the three in-situ methods; ex-situ TEM at five states spanning the sequence; explicit recognition that ω re-forms on quenching from 600 °C; frank statements of what the resistance data cannot identify (Sec. 3.1, 4.1).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: Mo is not the only variable, and the claimed progressive suppression of ω evolution is not monotonic in resistance and DSC (A-02, G-02)

Ti-12Mo and Ti-18Mo are cast and solution treated at 900 °C for 2 h; Ti-15Mo is a forged supplier rod solution treated at 810 °C for 20 min, with finer grains (Sec. 2.1, Fig. 4). Compositions are nominal, with no analysis of Mo or oxygen. In the resistance data the first decrease is 0.014, 0.023 and 0.013 in R/R_min (Ti-12Mo, -15Mo, -18Mo; ±0.0014) and the following rise to the maximum is 0.011, 0.025 and none, largest in Ti-15Mo (B-03, G-02); in DSC the ω-region exotherm peak is 6.0, 8.1 and 5.9 mW/mg and, against the plotted zero, the endotherm is deepest in Ti-15Mo (C-06). Dilatometry (deviations ≈ −38, −26, −2 µm at 400 °C) and TEM give a monotonic order (D-05, F-02, F-03), as do the resistance fall from the maximum to R_min (0.073, 0.055, ≈0) and the DSC trough depth measured from the 400 °C level (9.2, 8.2, 2.4 mW/mg). The Ti-12Mo against Ti-18Mo comparison (same route) does show clearly weaker ω evolution at higher Mo. What would resolve it: measured compositions, a Ti-15Mo made by the same route and repeat runs.

#### I-2: DSC intensities do not decrease with Mo, and the units and baseline are undefined (C-06, G-05)

Fig. 2 caption: "The intensity of all thermal effects decreases with increasing molybdenum content." In the figure the ω exotherm peak is largest in Ti-15Mo (8.1 against 6.0 and 5.9), the endotherm is deepest in Ti-15Mo against the plotted zero (measured from the 400 °C level it does decrease with Mo), and the 560–740 °C signal is larger in Ti-18Mo than in Ti-15Mo (digitized areas 7.1, 2.2, 4.8 in nominal units). The conclusion that "the transformation signatures observed by all in-situ methods became less pronounced" (Concl. 3) therefore holds without qualification for dilatometry only (resistance and DSC are monotonic in some measures and not in others). In addition the heat-flow axis is labelled mW/mg, but 24.6 mW/mg on a 40 mg sample is 0.98 W, about 570 times the sample's own heat-capacity signal at 5 °C/min (≈0.043 mW/mg), so the unit or scaling is wrong; curves are "shifted vertically", start and end at zero, and no baseline or enthalpy is given (Topic 3). What would resolve it: a calibrated DSC with a stated baseline and integrated enthalpies for each feature.

#### I-3: The amount of α is judged from one temperature (G-03)

α is imaged only after heating to 600 °C, 30–55 K above the resistance minima, in single fields per alloy (Fig. 5, 10). At that temperature Ti-12Mo is far into the α reaction and Ti-15Mo at its start (Fig. 2). A snapshot cannot separate delayed from reduced precipitation, DSC does not fall monotonically (I-2), and the resistance curve gives no α baseline (B-09). The supported statement is that Ti-12Mo has far more α at 600 °C. What would resolve it: α fraction after quenching from 650–750 °C, or in-situ diffraction.

#### I-4: The claim that Mo narrows the ω interval is not progressive or defined (G-04)

From the paper's temperatures, the interval widths are, in dilatometry (onset to return), 440, 390, 390 K; in the DSC broad exotherm 380, 310, 360 K; and in resistance (end of first decrease to minimum) 392, 320, 295 K. Each is narrower for both higher-Mo alloys than for Ti-12Mo (a single 1 µm criterion applied to Fig. 3 gives dilatometric widths of about 431, 352 and 366 K, the same pattern), but only resistance is monotonic, with markers that are not the onset (B-08). Edges are read by eye, from one run each, with no uncertainty (the quoted dilatometric onsets of Ti-15Mo and Ti-18Mo can be placed to only about ±40 K from the figure, D-01); shifts of 10–30 K are comparable to unquantified inter-instrument offsets (A-03). What would resolve it: a stated interval definition, uncertainties and repeat runs.

#### I-5: "Excellent agreement" between techniques is overstated (E-04)

Agreement is good in sequence and in the end of ω dissolution (within ≈20 K). It fails in signal size (I-2), in the DSC–dilatometry correspondence of the two ω-evolution features (35–45 K offsets, with the sharp/broad mapping flipping between alloys, E-01), and in Ti-18Mo, where the DSC dip never goes endothermic against the plotted zero (C-03). No overlay, table or uncertainty quantifies the agreement. What would resolve it: a table of characteristic temperatures and signal sizes per technique with uncertainties.

## 4. Minor and cosmetic points

- B-03 (Unsupported): the claim that the initial resistance decrease diminishes gradually with Mo is not borne out (0.014, 0.023, 0.013), and the first 75 K of the run are not plotted.
- B-05, B-08, B-09, B-10, B-11: interpretations of resistance features are hedged by the authors in places but rely on no baseline (B-09) or on literature for Ti-15Mo; B-11 is an acknowledged hypothesis.
- A-03: no temperature calibration or thermal lag is described for any instrument.
- C-02: the sharper Ti-12Mo DSC peak is at ≈235 °C in Fig. 2, not "around 220 °C".
- C-03, E-03, F-02, F-04, F-05, F-06: qualitative TEM and DSC statements without counts, thickness, diffraction or baseline.
- D-01 (Partially Supported), D-02, D-03: the dilatometric baselines are chords through the first and last data point (expansion coefficients ≈6.2, 4.5, 4.9 × 10⁻⁶ K⁻¹ for the three alloys), and onsets are by eye; the Ti-15Mo and Ti-18Mo onsets (180, 170 °C) cannot be placed from Fig. 3 to better than about ±40 K.
- D-06 (Cannot Evaluate): [36] is a 1951 phase-diagram paper cited with [35] for β/ω partitioning and lattice parameters; neither could be opened.
- G-09, G-10, H-02: "kinetics" are not analysed (one heating rate); driving force and diffusion are not separated; resistance is not the most sensitive method for the Ti-18Mo second stage.
- H-03 (Cannot Evaluate): the novelty statement could not be checked. H-04 (Cosmetic): "a powerful framework" has no criterion or test.
- Reference and text points: ref. [16] carries a 2025 correction not mentioned in the paper; [36] has no year and a duplicated page range; [39] and [34] have incomplete titles; [28] is dated 2006 (the volume is 2007); Sec. 3.4 cites "Section 2.2" for processing (it is 2.1); the same statement is cited to [23, 33] in Sec. 3.1 and [17, 33] in Sec. 4.1; the Zenodo DOI in the data statement returned HTTP 404 on 2026-12-18.
- Source notes from Phase 7: the arXiv version of ref. [34], opened in full, states that "the number of particles cannot be determined from TEM observation", while the paper cites [34] (with [16] and [12]) for ω becoming "coarser and less numerous" (see F-03); the abstract of ref. [23] supports the ω_ath assignment of the first resistance decrease (B-05).

## 5. Concerns raised at intake

Not applicable: this was a standard review with no concerns given.

## 6. References

Of the 44 sources in `citations.json` (Appendix B), 7 are confirmed, 2 corrected and 35 unverified. Records match for all that have an identifier (ref. [14], a 1968 report, has none and was not found; the year of [28] is 2007, not the paper's 2006). Seven references were put on the reading list ([15], [16], [32], [34], [35], [36], [39]). In Phase 7 the abstract of [15] was read (at 5 °C/min in Ti-15Mo "the ω phase dissolves before the α phase forms": supports in part); [32] was found to include the non-deformed, solution-treated alloy as well as the ultra-fine-grained one (the earlier description was corrected; the 250–300 °C ω_iso onset the paper takes from it is not in its abstract); the arXiv versions of [34] and [39] were read in full ([34] confirms a broad exotherm with a sharper one superimposed, in Zr15Nb, but says that the number of ω particles cannot be determined from TEM; [39] supports semi-coherent ω/β interfaces and loss of coherency on coarsening, and says nothing about resistance). [16] carries a publisher correction of 4 Nov 2025 (C-022) whose content is unknown; [16], [35] and [36] could not be opened and no abstract was available. [36] is a phase-diagram paper cited for a statement on ω partitioning, so its fit is doubtful. [19] is a mechanical, corrosion and biocompatibility study of Ti-12Mo (its abstract does not mention ω) cited among works on the ω → α sequence. [6] is an ab initio study of the β → ω energy barrier in Ti1−xMox (the earlier description as a β-stability paper was corrected); [3]'s abstract supports the premise that more Mo gives a more stable β matrix (G-08).

## 7. Methods

Eight topics (05_methods.md). Sample comparability (Topic 1): the Ti-12Mo/Ti-18Mo pair is clean, Ti-15Mo differs in route. Resistance (Topic 2): sound technique, no baseline, normalization at different temperatures, plot starts at 100 °C. DSC (Topic 3): units cannot be correct as printed (calculation above), baseline undefined. Dilatometry (Topic 4): chord baselines. Electron microscopy (Topic 5): five informative states, unquantified. Calibration and replication (Topic 6): none stated. Consistency between techniques (Topic 7): sound for the sequence and the end of ω dissolution, not for signal sizes. Data availability (Topic 8): statement present, DOI not resolving. Done well: the same heating rate across techniques, ex-situ checks at five states, and hedged wording in several interpretations.

## 8. What would settle the open questions

Smallest set that resolves the Major findings (there are no Critical findings):

1. Measured compositions (Mo, O, N) for all three alloys, and Ti-15Mo made by the same cast and solution-treatment route as the others (I-1).
2. Repeat runs (second specimen per alloy per technique) with temperatures and uncertainties (I-1, I-4, I-5).
3. Calibrated DSC with a stated baseline, the correct unit, integrated enthalpies per feature, and a second heating rate (I-2).
4. α fraction at the end of the reaction (quench from 650–750 °C, or in-situ diffraction) (I-3).

Further: dilatometry against a cooling-curve baseline with d(dl)/dT; counted DF-TEM with foil thickness and the Ti-18Mo diffraction pattern; resistance from room temperature with a phonon baseline; a resolving Zenodo record.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: sequence ω_ath → ω_iso → ω dissolution → α in all alloys | established |
| G-02: Mo progressively suppresses ω evolution | established in part |
| G-03: Mo progressively suppresses α precipitation | established in part |
| G-04: Mo narrows the ω-related temperature interval | established in part |
| E-04: excellent agreement among techniques | established in part |
| H-01: benefits of combining complementary techniques | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Solution-treated state is β with ω_ath and no α | 1 | Supported | none | Medium |
| A-02 | The three alloys form a suitable compositional series | 2 | Partially Supported | Major | Medium |
| A-03 | Identical heating conditions | 1 | Partially Supported | Minor | Medium |
| A-04 | Grain structures in the solution-treated state | 1 | Supported | none | High |
| B-01 | Resistance minima at 572, 560 and 545 °C | 1 | Supported | none | Medium |
| B-02 | Initial decrease ends near 180, 240 and 250 °C | 1 | Supported | none | Medium |
| B-03 | Magnitude of the initial decrease diminishes with Mo | 1 | Unsupported | Minor | Medium |
| B-04 | Maxima near 280 and 360 °C, shoulder near 360 °C in Ti-18Mo | 1 | Supported | none | Medium |
| B-05 | The first resistance decrease is partial ω_ath dissolution | 1 | Partially Supported | Minor | Medium |
| B-06 | A shoulder near 500 °C at similar positions in all three alloys | 1 | Supported | none | Low |
| B-07 | Resistance minima mark full or near-full ω dissolution | 2 | Supported | none | Medium |
| B-08 | Interval of ω-related resistance changes narrows with Mo | 2 | Partially Supported | Minor | Medium |
| B-09 | α contribution to R decreases with Mo | 2 | Partially Supported | Minor | Medium |
| B-10 | The second event "must" involve a larger electron mean free path | 2 | Partially Supported | Minor | Medium |
| B-11 | Semicoherent β/ω interface relaxation explains the resistance decrease | 2 | Unsupported | Minor | High |
| C-01 | Two partially overlapping exothermic events at 150–500 °C | 1 | Supported | none | Medium |
| C-02 | Sharper exotherm centred near 220, 320 and 450 °C | 1 | Partially Supported | Minor | Medium |
| C-03 | Endothermic deviation in all alloys, weaker in Ti-18Mo | 1 | Partially Supported | Minor | Medium |
| C-04 | The endotherm is ω dissolution | 1 | Supported | none | Medium |
| C-05 | High-temperature exotherm: sharp in Ti-12Mo, shoulder in Ti-15Mo, none in Ti-18Mo | 1 | Supported | none | Medium |
| C-06 | The intensity of all thermal effects decreases with Mo | 2 | Contradicted | Major | Medium |
| D-01 | Onset and return temperatures of the dilatometric deviation | 1 | Partially Supported | Minor | Low |
| D-02 | Deviation caused by Mo partitioning during ω stabilization and growth | 2 | Partially Supported | Minor | Medium |
| D-03 | Two-stage character in the dilatometric curves | 1 | Partially Supported | Minor | Medium |
| D-04 | Limited dilatometric sensitivity to α; detectable only in Ti-12Mo | 1 | Supported | none | Medium |
| D-05 | Dilatometric deviations less pronounced with more Mo | 2 | Supported | none | Medium |
| D-06 | Partitioning of Mo reduces the lattice parameters of β and ω [35, 36] | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Dilatometric and DSC features correspond closely | 2 | Partially Supported | Minor | Medium |
| E-02 | Two features correspond to distinct stages of ω evolution | 2 | Partially Supported | Minor | Medium |
| E-03 | ω_ath dissolution is not detected by DSC or dilatometry | 1 | Partially Supported | Minor | Medium |
| E-04 | "Excellent agreement" between techniques is a main outcome | 2 | Partially Supported | Major | Medium |
| F-01 | ω_ath at high number density in the solution-treated state | 1 | Supported | none | High |
| F-02 | At 400 °C ω is larger and fewer; lower density in Ti-18Mo | 1 | Partially Supported | Minor | Medium |
| F-03 | At 500 °C ω is coarser and fewer, especially in Ti-18Mo | 1 | Supported | none | Medium |
| F-04 | Almost no ω in Ti-18Mo at 540 °C, dissolution "close to completion" | 2 | Partially Supported | Minor | Medium |
| F-05 | The 540 °C TEM result "agrees remarkably well" with DSC | 1 | Partially Supported | Minor | Medium |
| F-06 | α density falls systematically with Mo at 600 °C | 2 | Partially Supported | Minor | Medium |
| F-07 | Fine ω at 600 °C is quench-formed | 1 | Supported | none | Medium |
| G-01 | All alloys show the ω_ath → ω_iso → ω dissolution → α sequence | 2 | Supported | none | Medium |
| G-02 | Increasing Mo progressively suppresses ω evolution | 2 | Partially Supported | Major | Medium |
| G-03 | Increasing Mo progressively suppresses α precipitation | 2 | Partially Supported | Major | Medium |
| G-04 | Increasing Mo narrows the ω-related temperature interval | 2 | Partially Supported | Major | Medium |
| G-05 | The signatures in all in-situ methods become less pronounced with Mo | 2 | Partially Supported | Major | Medium |
| G-06 | Early-stage temperatures rise with Mo, dissolution temperatures fall slightly | 2 | Supported | none | Medium |
| G-07 | No fundamentally different pathway between alloys | 2 | Supported | none | Medium |
| G-08 | Mo progressively stabilizes the β phase | 1 | Supported | none | Medium |
| G-09 | Mo significantly affects transformation temperatures and kinetics | 2 | Partially Supported | Minor | High |
| G-10 | Mo lowers the thermodynamic driving force, so suppresses ω and α | 2 | Partially Supported | Minor | Medium |
| H-01 | Combining complementary techniques is beneficial | 1 | Supported | none | Medium |
| H-02 | Resistance is the most sensitive technique | 1 | Partially Supported | Minor | Medium |
| H-03 | No systematic comparison of Ti-Mo alloys under identical heating exists | 1 | Cannot Evaluate | Minor | Low |
| H-04 | "A powerful framework for investigating complex transformations" | 1 | Unsupported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Zháňal et al., Transformation pathway upon heating of metastable β titanium alloy Ti-15Mo investigated by neutron diffraction, Materials 12, 3570 (2019) [ref. 15] (doi:10.3390/ma12213570) | abstract | confirmed |
| C-002 | P. Zháňal et al., Evolution of ω phase during heating of metastable β titanium alloy Ti–15Mo, J. Mater. Sci. 53, 837 (2018) [ref. 16] (doi:10.1007/s10853-017-1519-2) | metadata | unverified |
| C-003 | K. Bartha et al., In-situ investigation of phase transformations in ultra-fine grained Ti15Mo alloy, J. Alloys Compd. 867, 159027 (2021) [ref. 32] (doi:10.1016/j.jallcom.2021.159027) | abstract | corrected |
| C-004 | J. Šmilauerová et al., Growth of ω inclusions in Ti alloys: An X-ray diffraction study, Acta Mater. 61, 6635 (2013) [ref. 35] (doi:10.1016/j.actamat.2013.07.059) | metadata | unverified |
| C-005 | M. Hansen, E. L. Kamen, H. D. Kessler, D. J. McPherson, Systems Titanium-Molybdenum and Titanium-Columbium, JOM 3, 881 (1951) [ref. 36] (doi:10.1007/bf03397396) | metadata | unverified |
| C-006 | A. Veverková et al., Phase transformations in metastable β-Zr15Nb alloy revealed by in situ methods, J. Mater. Sci. 61, 577 (2026) [ref. 34] (doi:10.1007/s10853-025-11846-x) | full_text | confirmed |
| C-007 | Y. N. Gornostyrev, M. I. Katsnelson, Misfit stabilized embedded nanoparticles in metallic alloys, Phys. Chem. Chem. Phys. 17, 27249 (2015) [ref. 39] (doi:10.1039/c5cp04641f) | full_text | confirmed |
| C-008 | M. Hájek, J. Veselý, M. Cieslar, Precision of electrical resistivity measurements, Mater. Sci. Eng. A 462, 339 (2007) [ref. 28] (doi:10.1016/j.msea.2006.01.175) | metadata | unverified |
| C-009 | W. J. Boettinger, U. R. Kattner, K.-W. Moon, J. H. Perepezko, DTA and heat-flux DSC measurements of alloy melting and freezing, in Methods for Phase Diagram Determination, Elsevier (2007), pp. 151-221 [ref. 31] (doi:10.1016/b978-008044629-5/50005-7) | metadata | unverified |
| C-010 | E37 Committee, ASTM International: ASTM E967, Test Method for Temperature Calibration of Differential Scanning Calorimeters and Differential Thermal Analyzers (doi:10.1520/e0967-08) | abstract | confirmed |
| C-011 | ASTM International, Committee E37 (record E37 Committee): ASTM E228, Test Method for Linear Thermal Expansion of Solid Materials With a Push-Rod Dilatometer (doi:10.1520/e0228-22) | abstract | unverified |
| C-012 | J. Ballor, T. Li, F. Prima, C. J. Boehlert, A. Devaraj, A review of the metastable omega phase in beta titanium alloys: the phase transformation mechanisms and its effect on mechanical properties, Int. Mater. Rev. 68, 26 (2023) [ref. 9] (doi:10.1080/09506608.2022.2036401) | abstract | unverified |
| C-013 | T. Li et al., New insights into the phase transformations to isothermal ω and ω-assisted α in near β-Ti alloys, Acta Mater. 106, 353 (2016) [ref. 11] (doi:10.1016/j.actamat.2015.12.046) | metadata | unverified |
| C-014 | P. Zháňal et al., In situ detection of stability limit of ω phase in Ti–15Mo alloy during heating, J. Appl. Cryst. 52, 1061 (2019) [ref. 17] (doi:10.1107/s1600576719010537) | abstract | unverified |
| C-015 | P. Zháňal et al., Phase Transformations in Ti-15Mo Investigated by in situ Electrical Resistance, Acta Phys. Pol. A 128, 779 (2015) [ref. 23] (doi:10.12693/aphyspola.128.779) | abstract | confirmed |
| C-016 | F. Prima, J. Debuigne, M. Boliveau, D. Ansel, Control of omega phase volume fraction precipitated in a beta titanium alloy: Development of an experimental method, J. Mater. Sci. Lett. 19, 2219 (2000) [ref. 33] (doi:10.1023/a:1006708420478) | metadata | unverified |
| C-017 | J. Nejezchlebová et al., The effect of athermal and isothermal ω phase particles on elasticity of β-Ti single crystals, Acta Mater. 110, 185 (2016) [ref. 37] (doi:10.1016/j.actamat.2016.03.033) | metadata | unverified |
| C-018 | W. Xu et al., Mechanical properties, in vitro corrosion resistance and biocompatibility of metal injection molded Ti-12Mo alloy for dental applications, J. Mech. Behav. Biomed. Mater. 88, 534 (2018) [ref. 19] (doi:10.1016/j.jmbbm.2018.08.038) | abstract | confirmed |
| C-019 | A. Devaraj et al., Experimental evidence of concurrent compositional and structural instabilities leading to ω precipitation in titanium–molybdenum alloys, Acta Mater. 60, 596 (2012) [ref. 8] (doi:10.1016/j.actamat.2011.10.008) | metadata | unverified |
| C-020 | J. Coakley, B.-S. Seong, D. Dye, M. Ohnuma, Isothermal omega kinetics in beta-titanium alloys, Philos. Mag. Lett. 97, 83 (2017) [ref. 4] (doi:10.1080/09500839.2017.1282633) | abstract | unverified |
| C-021 | P. Cao, F. Tian, Y. Wang, Theoretical investigation of β-ω phase transformation mechanism in Ti-Mo alloys, Comput. Mater. Sci. 171, 109277 (2020) [ref. 6] (doi:10.1016/j.commatsci.2019.109277) | abstract | corrected |
| C-022 | P. Zháňal et al., Correction to: Evolution of ω phase during heating of metastable β titanium alloy Ti–15Mo, J. Mater. Sci. 60, 24049 (2025) [correction to ref. 16] (doi:10.1007/s10853-025-11753-1) | metadata | unverified |
| C-023 | C. Leyens, M. Peters (eds.), Titanium and titanium alloys: fundamentals and applications, Wiley-VCH (2003) [ref. 1] (doi:10.1002/3527602119) | abstract | unverified |
| C-024 | R. P. Kolli, A. Devaraj, A Review of Metastable Beta Titanium Alloys, Metals 8, 506 (2018) [ref. 2] (doi:10.3390/met8070506) | abstract | unverified |
| C-025 | S. Luo, P. Castany, S. Thuillier, Microstructure, thermo-mechanical properties and Portevin-Le Chatelier effect in metastable β Ti-xMo alloys, Mater. Sci. Eng. A 756, 61 (2019) [ref. 3] (doi:10.1016/j.msea.2019.04.018) | abstract | confirmed |
| C-026 | J. Y. Zhang, F. Sun, C. Brozek, S. Nowak, F. Prima, Microstructural and mechanical characterizations of a ductile metastable β titanium alloy subjected to low temperature annealing, Adv. Mater. Res. 922, 856 (2014) [ref. 5] (doi:10.4028/www.scientific.net/amr.922.856) | abstract | unverified |
| C-027 | M. Li, X. Min, K. Yao, F. Ye, Novel insight into the formation of α″-martensite and ω-phase with cluster structure in metastable Ti-Mo alloys, Acta Mater. 164, 322 (2019) [ref. 7] (doi:10.1016/j.actamat.2018.10.048) | abstract | unverified |
| C-028 | D. De Fontaine, N. E. Paton, J. C. Williams, The omega phase transformation in titanium alloys as an example of displacement controlled reactions, Acta Metall. 19, 1153 (1971) [ref. 10] (doi:10.1016/0001-6160(71)90047-2) | metadata | unverified |
| C-029 | A. Devaraj et al., Three-dimensional morphology and composition of omega precipitates in a binary titanium–molybdenum alloy, Scr. Mater. 61, 701 (2009) [ref. 12] (doi:10.1016/j.scriptamat.2009.06.006) | metadata | unverified |
| C-030 | S. Nag et al., ω-Assisted nucleation and growth of α precipitates in the Ti–5Al–5Mo–5V–3Cr–0.5Fe β titanium alloy, Acta Mater. 57, 2136 (2009) [ref. 13] (doi:10.1016/j.actamat.2009.01.007) | metadata | unverified |
| C-031 | M. J. Blackburn, J. C. Williams, Phase transformations in Ti-Mo and Ti-V alloys, Trans. Met. Soc. AIME 242, 2461 (1968) [ref. 14] (no identifier) | none | unverified |
| C-032 | F. Sun, F. Prima, T. Gloriant, High-strength nanostructured Ti–12Mo alloy from ductile metastable beta state precursor, Mater. Sci. Eng. A 527, 4262 (2010) [ref. 18] (doi:10.1016/j.msea.2010.03.044) | metadata | unverified |
| C-033 | B. Tang et al., A phase-field approach to athermal β → ω transformation, Comput. Mater. Sci. 53, 187 (2012) [ref. 20] (doi:10.1016/j.commatsci.2011.09.011) | metadata | unverified |
| C-034 | H. K. Yeddu, T. Lookman, Phase-field modeling of the beta to omega phase transformation in Zr–Nb alloys, Mater. Sci. Eng. A 634, 46 (2015) [ref. 21] (doi:10.1016/j.msea.2015.03.035) | metadata | unverified |
| C-035 | J. Kozlík et al., Multiwell phase-field model for arbitrarily strong total-spreading case, Int. J. Eng. Sci. 221, 104474 (2026) [ref. 22] (doi:10.1016/j.ijengsci.2026.104474) | abstract | unverified |
| C-036 | M. Sabeena et al., Microstructural characterization of transformation products of bcc β in Ti-15Mo alloy, J. Alloys Compd. 658, 301 (2016) [ref. 24] (doi:10.1016/j.jallcom.2015.10.200) | metadata | unverified |
| C-037 | J. Gubicza, Effect of lattice imperfections on electrical resistivity of nanomaterials, in Defect Structure and Properties of Nanomaterials (2017), pp. 247-269 [ref. 25] (doi:10.1016/b978-0-08-101917-7.00009-8) | metadata | unverified |
| C-038 | P. L. Rossiter, The Electrical Resistivity of Metals and Alloys, Cambridge University Press (record 1987; the paper cites 2010) [ref. 26] (doi:10.1017/cbo9780511600289) | abstract | unverified |
| C-039 | P. Zháňal et al., Thermal stability of ultrafine-grained commercial purity Ti and Ti–6Al–7Nb alloy investigated by electrical resistance, microhardness and scanning electron microscopy, Mater. Sci. Eng. A 651, 886 (2016) [ref. 27] (doi:10.1016/j.msea.2015.11.029) | metadata | unverified |
| C-040 | M. Hunkel, Dilatometry, in Handbook of Thermal Analysis and Calorimetry vol. 6 (2018), pp. 103-129 [ref. 29] (doi:10.1016/b978-0-444-64062-8.00019-x) | metadata | unverified |
| C-041 | M. Wagner, Differential scanning calorimetry, in Thermal Analysis in Practice, Hanser (record 2017; the paper cites 2018), pp. 66-143 [ref. 30] (doi:10.3139/9781569906446.007) | metadata | unverified |
| C-042 | D. De Fontaine, Mechanical instabilities in the b.c.c. lattice and the beta to omega phase transformation, Acta Metall. 18, 275 (1970) [ref. 38] (doi:10.1016/0001-6160(70)90035-0) | metadata | unverified |
| C-043 | W. Zhang et al., Elastic modulus of phases in Ti–Mo alloys, Mater. Charact. 106, 302 (2015) [ref. 40] (doi:10.1016/j.matchar.2015.06.008) | metadata | unverified |
| C-044 | J. P. Bania, Beta titanium alloys and their role in the titanium industry, JOM 46, 16 (1994) [ref. 41] (doi:10.1007/bf03220742) | metadata | unverified |

## Appendix C: Limits of this review

- Only two cited works were opened in full, as their arXiv versions (refs. [34] and [39]; the published versions were not opened). Abstracts were read for 17 sources; the others are at bibliographic-record level (Crossref) or, for ref. [14], not reached. The publisher hosts were not reachable from this environment. DOIs for the paper's references were found by bibliographic search because the paper gives none.
- The content of the 2025 correction to ref. [16] is unknown.
- The Zenodo data record (doi:10.5281/zenodo.23367020) returned HTTP 404; no raw data could be checked. Values from plots were read from 300–400 dpi crops (reading uncertainty ≈ ±0.001 in R/R_min, ±5 °C, ±0.3 mW/mg, ±2 µm); DSC areas were digitized from the figure against the plotted zero line and are given in nominal units.
- The electron diffraction pattern mentioned for Ti-18Mo at 540 °C is "not shown" in the paper and could not be evaluated.
- In Phase 7 Figs. 1–3 were digitized again by pixel tracing; the dilatometric deviations in the first draft were misread and are corrected above (D-05), and the dilatometric onsets of Ti-15Mo and Ti-18Mo cannot be placed to better than about ±40 K.
- Heat capacity (Dulong–Petit estimate) and the enthalpy of fusion of Ti used in the DSC unit check are general values, not looked up in a source in this run.
- This is an AI-assisted draft for a qualified person to check.

