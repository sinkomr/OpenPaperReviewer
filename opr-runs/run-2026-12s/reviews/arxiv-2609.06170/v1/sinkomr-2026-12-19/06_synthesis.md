# Review of "A Transport Framework for Evaluating Nanoscale Interconnect Materials"

| | |
|---|---|
| Paper | arXiv:2609.06170v1 (cond-mat.mtrl-sci), submitted 5 Sep 2026; main text and Supporting Information in one PDF |
| Notices on the paper | none found on the arXiv landing page (opened 2026-12-18); no ancillary files |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: one handbook reference ([13]) was not opened, and most outside sources were read at abstract level only (the access level of each is in Appendix B).

## 1. Summary

The paper reports new steady-state thermoreflectance (SSTR) in-plane thermal conductivities κ and four-point-probe conductivities σ of Ir, Mo and Co films (25-100 nm), combines them with earlier Cu, Ru and W data, and ranks the metals by the product κσ, normalized and unnormalized, against a one-parameter size-effect model. It concludes that Cu loses its lead through thickness scaling and a Ta liner and that Ru and Mo are the most promising alternatives. What holds: the new κ and σ values are consistent with each other and with published phonon contributions at 50-100 nm; Cu's κσ falls strongly with thickness and annealing; Ru and Mo lose little κσ between 25-30 and 100 nm; and the literature (not the paper's data) supports barrierless integration of Ru and Mo. What does not: the main comparisons carry no uncertainty although κ is uncertain by ±45-50% at 25 nm; the "normalized" panel is normalized to the thickest film, not bulk, and so does not test the model; the Ta-liner magnitude (factors 2.7-5.2) cannot be reproduced from the stated inputs; and on the paper's own κσ metric Co ranks above Mo and Ru, so "most promising" rests on arguments not measured here. The single most important reason: a ranking built from a product of two quantities, with no uncertainty on either and no link to a circuit criterion, cannot carry the selection conclusion.

**In plain language.** The authors measured how well three metals conduct heat and electricity as thin films and compared them with earlier results for copper, ruthenium and tungsten. Copper is the best conductor in thicker films, and the numbers show it loses ground in very thin films. The paper concludes that ruthenium and molybdenum are the best replacements. The measurements are real and useful, but the figures show no error bars, one calculation about the copper liner cannot be repeated, and in the paper's own plot cobalt ranks above both metals; the case for ruthenium and molybdenum rests mostly on published work.

## 2. What the paper establishes

- The Cu κσ falls by a factor 2.6 (as-deposited) to 7.5 (annealed) from ≈110 to 27 nm, much more than any other metal, and Cu remains far above the alternatives in absolute κσ at ≥27 nm (C-01, C-02; data from the authors' earlier study, whose full text was read).
- Eq. 1 is the correct algebraic consequence of its assumptions and reproduces its Cu, Ru and Ir curves (B-01, B-03).
- Ru and Mo are reported barrierless with strong electromigration resistance (D-02, D-04); Mo's barrierless adhesion is documented in the review literature [5] (secondary; its own primary source was not opened), and an uncited Ru/Mo electromigration study adds only the diffusion point (D-03), although the two references the paper attaches to it concern Ru.
- Annealed Ru has about 1.5 times the κσ of as-deposited Ru (C-08), and Ru, Mo, Co, Ir lose less κσ than Cu between 25-30 and 100 nm (B-07, partly).
- Methods done well: a stated sapphire calibration and sensitivity formalism for SSTR, an uncertainty equation that combines fit residual, spot scatter and input uncertainties, honest statements that SSTR sensitivity and precision fall below 50 nm, and an independent κ and σ measurement that exposes the phonon share of κ (A-02, A-04 in part).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: Comparisons among metals carry no uncertainty (A-03)

The new SSTR values carry error bars only in Fig. S5 (read: about ±45-50% at 25 nm, ±22% at 50 nm, ±15-20% at 100 nm); Table S1, which the text says holds the SSTR uncertainties, does not. σ has no uncertainty and no description of probe geometry or thickness measurement. Figs 2b and 3 plot "nominal" values with no error bars, and no κσ uncertainty is derived. Every ranking in the main text (Mo, Ir lose nothing; Ru, Co fall to 0.7; Ir lowest; Co highest) is therefore within the uncertainty at 25 nm for several pairs, and the number of independent films is not stated. Resolution: propagate uncertainties into every plotted point, state the number of films and spots, and tabulate the values.

#### I-2: Fig. 2b is not normalized to bulk, so the model comparison is not a test (B-02, B-05, B-06)

Every series with a ≈100 nm film takes exactly 1.00 there (Cu 110 and 118 nm, Ru, Ir, Co, Mo 100 nm); Mo (1.20) and Ir (1.10) exceed 1 at 50 nm; absolute κσ of 100 nm films is ≈2.3-5.9e8 W S m^-2 K^-1 (Fig. 3a), several times to ten times below bulk handbook values (recalled, not opened). The axis says κσ/κbulkσbulk and Eq. S7 says bulk, but the data are normalized to each series' thickest film, while the model is normalized to bulk (model value 0.51-0.89 at 100 nm). In the comparison the model's Cu contrast is confirmed (0.12-0.38 against a model ratio 0.30), but for the alternatives the data show no fall for Mo and Ir (model 0.59, 0.70), reverse the model's ordering, and lie within the ±45-50% uncertainty, so "qualitatively agree" does not test the model. The model has one parameter (λ_bulk), omits grain-boundary scattering, and applies κ ∝ λ(d) to a total κ whose phonon share does not scale (the authors' earlier Ru and W work: 25.5 ± 2.7 and 47.1 ± 12.5 W/m·K, thickness-independent). The Co curve in Fig. 2a does not correspond to the stated λ(Co) = 11.8 nm (it matches ≈5.4 nm) (B-04). Resolution: state and use the bulk references, plot error bars, fit a size-effect model with grain-boundary parameters.

#### I-3: The Ta-liner result of Fig. 3b cannot be reproduced (C-03, E-04)

Eqs S10-S14 combine Cu and a 3 nm Ta layer "in series" without lengths, areas or the averaging that gives κeff and σeff. From the stated inputs (σ_Cu from κσ via WF, Ta: 3.69e5 S/m, 2.66 W/m·K) I obtain a κσ reduction of ≈73 (27 nm) and ≈18 (110 nm) for a series-through-thickness reading and ≈1.23 and ≈1.05 for a parallel (in-plane, shared cross-section) reading; mixed readings give ≈9.4 and ≈4.4; the paper's Fig. 3b implies ≈5.2 and ≈2.7. The text's own phrase "fraction of the interconnect cross section", and the in-plane nature of κ and σ, correspond to the parallel case, where the loss is ≈20% at 27 nm. The Cu data were measured on a Ta layer already, and the earlier study attributes the annealing loss to TaOx at grain boundaries. The caption's "eliminating its performance advantage" (C-04, Minor: the word occurs only in the caption) holds for annealed 27 nm Cu only: as-deposited Cu with Ta stays 2.5 times above Co. The conclusion that intrinsic performance is insufficient for selection (E-04) rests on these magnitudes. Resolution: give the geometry and formulas, compute the parallel (line) case, and report the Cu result with and without liner for lines of finite width.

#### I-4: On the paper's own κσ, Co ranks above Ru and Mo (D-01, D-06, D-07)

Fig. 3c (linear axis): Co ≈4.3-5.9e8 at every thickness; annealed Ru ≈3.8-5.4e8; Mo ≈3.0-3.6e8, about equal to as-deposited Ru and above Ir (≈2.3-2.7e8) and W. The intro statement of "enhanced transport efficiency relative to the other metals investigated" (D-07) is contradicted by this ordering, and in Fig. 2b Ru (0.71 at 30 nm) is below Co (0.74), W (0.88), Ir (0.94) and Mo (1.00) as well, so reading "efficiency" as the normalized ratio does not rescue the claim for both metals; Fig. S5 four-point data (read) show Mo retaining 0.30 of its 100 nm σ at 5 nm against 0.46 for Ir. Mo's flat normalized value is relative to the thickest film (I-2) and carries ±45-50% uncertainty at 25 nm. The arguments that put Ru and Mo ahead of Co are barrierless integration and EM, which are literature arguments (the review literature reaches the same conclusion and says Co's obstacle is the barrier needed to stop drift, not adhesion, D-05), not results of the paper. The claim that Ru and Mo "maintain favorable transport properties" survives as low thickness dependence and mid-field absolute κσ. Resolution: present Ru and Mo as consistent with the literature's candidates, and rank on resistance, EM and adhesion data at line dimensions.

#### I-5: κσ is not shown to be a selection criterion, and the dataset is thin (E-01)

Under the Wiedemann-Franz assumption of the model κσ = κ²/(L0T) = L0Tσ², so the product reproduces a ranking by σ (or κ); RC delay, self-heating and electromigration lifetime depend on ρ, κ and current density in different ways, and nothing links κσ to any of them. The confinement used is the film thickness; line width, aspect ratio and sidewall liners are not considered. The new dataset is nine SSTR values (Ir, Mo, Co at 25, 50, 100 nm), four-point-probe values to 5 nm, three TDTR values (which disagree with SSTR by 1.8-3 times, A-05), without tabulation, film characterization, replicate counts or a data-availability statement; the Cu, Ru, W data are earlier results. Resolution: derive the metric from a circuit criterion, give a data table with uncertainties and a repository, and state the scope as blanket films. (The missing table, replicate counts and film characterization alone, E-03, are Minor: the new κ values are plotted with error bars in Fig. S5 and the SI gives the method.)

## 4. Minor and cosmetic points

- Sample set: Cu films were 27 nm-5 µm, not 5-100 nm; the main text says 25-100 nm (A-01).
- SSTR sensitivity at 25 nm is ≈1/7 of that to SiO2 (computed at κ∥ 1.5-3 times the measured 100 nm values, Fig. S3); the Fig. S3(c) x-label says Ir for Co (A-02).
- The excess of SSTR κ over WF κ_e clears the error bars only for Ir and for Mo at 50, 100 nm; κ_e has no error bar (A-04).
- TDTR κ∥ (16-32 W/m·K) is below SSTR and below WF values and not discussed; the residual threshold is 1.5% (text), 2.0% (Fig. S4) and plotted at ≈2.0 and ≈2.4% (Fig. S2b) (A-05).
- W was deposited on 3 nm Ta yet appears in the "barrierless" Fig. 3c (A-07).
- "Retain their transport performance even below 10 nm": Eq. 1 gives 0.2-0.4 of bulk at 10 nm (B-04).
- "Mo and Ir retain the highest transport performance" holds only for the thickest-film-normalized ratio; Ir is lowest in absolute κσ (B-07, C-06).
- Ta inputs: 1/2.69e-6 = 3.72e5 S/m (stated 3.69e5), κ_Ta 2.68-2.70 (stated 2.66) W/m·K, and the measurement of the Ta resistivity is not described (C-05).
- "annealing produces only minor changes in the normalized performance of Cu" contradicts Fig. 2b (factor 3 at 27 nm) (C-07). "as discussed below" (annealed Ru) points to nothing (C-08).
- Fig. 3c is cited for "Ru, Mo and Cu", but Cu is not in it. Ref. [33] lacks a venue. Co adhesion statement [19] is not in the cited abstract (D-05). The Mo adhesion sentence cites [17], [18], which concern Ru (D-03); [5] gives the supporting statement.
- Fig. 3b caption: "eliminating its performance advantage at lower thicknesses" holds only for annealed 27 nm Cu; the abstract and p. 3 say "substantially reduced" (C-04).
- "A critical experimental dataset": nine thermal values, untabulated, with no replicate count, film characterization or data statement; "critical" is overstated (E-03).
- Novelty: quantitative size-effect frameworks and benchmarking criteria for these metals already exist in [5], [8], [12] (E-02).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full: [4] (Cu study), [5] (via its arXiv preprint), [15] (via its arXiv preprint), [38]. Abstracts only: [7], [8], [12], [14], [17], [18], [19], [37] and an uncited Ru/Mo electromigration paper (Kim et al.). [4] and [15] support their use and show the Cu and W data were taken on a Ta underlayer; [5] supports the barrierless and electromigration statements and reaches the same ranking of Ru and Mo as the paper; [38], [37], [7] support a finite phonon contribution; [17], [18] concern Ru and do not show the Mo adhesion statement (the statement is made in [5], which attaches the same two Ru papers to it and names a different primary source for Mo adhesion that was not opened; the uncited study adds the diffusion point only); [19]'s abstract is favourable to Co and silent on delamination; [12] was not opened beyond its abstract, so the λ values were not checked against it (they agree with the authors' earlier paper for Cu, Ru, W). [13], a handbook, was not opened. All 18 records with identifiers match (record lookup only for [3], [6], [9], [16], [26], [32], which no finding rests on); no correction or retraction notice was found.

## 7. Methods

SSTR is calibrated and its uncertainty formalism is sound, but its sensitivity at 25 nm is weak and was computed at unmeasured κ values, and the TDTR inputs disagree with SSTR. The electrical measurement is undescribed. The normalization and the model are algebraically correct but not equivalent to what the axis says and not validated. The Cu/Ta stack calculation lacks geometry. No sample characterization, replicate count or data statement is given for the new films. The comparison of κ and σ, which the paper itself argues for, is the most valuable element and works at 50-100 nm.

## 8. What would settle the open questions

1. Uncertainties on every κσ point, the number of films and spots, and a data table (resolves I-1, supports I-4 and I-5): the smallest set that resolves the Major findings together with item 2.
2. The reference values used in Fig. 2b and a plot normalized consistently with the model; a size-effect fit with grain-boundary and specularity parameters to σ(d), κ(d) (I-2).
3. Formulas, geometry and a parallel-stack calculation for Cu/Ta, with line width (I-3).
4. Linewidth-dependent resistance, electromigration and adhesion data for Ru, Mo, Co at the same dimensions, or a derivation tying κσ to a circuit metric (I-4, I-5).
5. Reconciliation of TDTR and SSTR κ∥ and SSTR sensitivity at the measured κ (A-02, A-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: Cu performance "substantially reduced by thickness scaling" | established |
| C-03: Cu performance reduced by "Ta liner resistance" | established in part |
| D-01: "Ru and Mo maintain favorable transport properties" | established in part |
| D-02: Ru "compatible with barrierless integration" | established (by the literature) |
| D-03: Mo "adheres well to dielectric materials" without barriers | established (by the literature; cited sources concern Ru) |
| D-06: Ru and Mo "the most promising candidates" | established in part |
| E-01: "we establish a transport framework" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample set and thickness range | 1 | Partially Supported | Minor | High |
| A-02 | SSTR sensitivity to the in-plane conductivity | 2 | Partially Supported | Minor | High |
| A-03 | Uncertainty budget of the thermal conductivity | 2 | Partially Supported | Major | High |
| A-04 | Measured κ exceeds the Wiedemann-Franz value | 2 | Partially Supported | Minor | Medium |
| A-05 | TDTR fits | 1 | Partially Supported | Minor | Medium |
| A-06 | Cu, Ru and W data are reused from earlier studies | 1 | Supported | none | High |
| A-07 | W labelled barrierless | 1 | Contradicted | Minor | High |
| B-01 | Eq. 1 follows from its assumptions | 1 | Supported | none | High |
| B-02 | The FOM as a predictor of scattering-limited performance | 2 | Partially Supported | Major | Medium |
| B-03 | Bulk mean free paths and the Cu curve | 1 | Supported | none | Medium |
| B-04 | Which metals "retain" performance below 10 nm | 1 | Contradicted | Minor | High |
| B-05 | Agreement of experiment with the model | 2 | Partially Supported | Major | Medium |
| B-06 | What the "normalized" axis is normalized to | 1 | Contradicted | Major | Medium |
| B-07 | Thickness dependence of the alternative metals | 2 | Partially Supported | Minor | Medium |
| C-01 | Cu has the highest κσ | 1 | Supported | none | High |
| C-02 | Cu degrades with thickness and annealing | 2 | Supported | none | High |
| C-03 | Effect of the Ta liner on Cu | 2 | Partially Supported | Major | High |
| C-04 | Cu advantage "eliminated" | 2 | Partially Supported | Minor | High |
| C-05 | Ta input values | 1 | Partially Supported | Minor | Medium |
| C-06 | Ir and W lowest | 1 | Partially Supported | Minor | Medium |
| C-07 | Effect of annealing on Cu | 1 | Contradicted | Minor | High |
| C-08 | Annealing improves Ru | 2 | Supported | none | Medium |
| D-01 | "Ru and Mo maintain favorable transport properties" | 2 | Partially Supported | Major | Medium |
| D-02 | Ru and barrierless integration | 2 | Supported | none | Medium |
| D-03 | Mo adhesion | 2 | Supported | none | Medium |
| D-04 | Cohesive energy and electromigration | 1 | Supported | none | Medium |
| D-05 | Co adhesion concern | 2 | Partially Supported | Minor | Medium |
| D-06 | Ru and Mo as the most promising candidates | 2 | Partially Supported | Major | Medium |
| D-07 | Ru and Mo against the other metals | 2 | Contradicted | Major | Medium |
| E-01 | "We establish a transport framework" | 2 | Partially Supported | Major | Medium |
| E-02 | Novelty of the framework | 2 | Partially Supported | Minor | Medium |
| E-03 | "A critical experimental dataset" | 2 | Partially Supported | Minor | Medium |
| E-04 | "Intrinsic transport performance alone is insufficient" | 2 | Partially Supported | Major | Medium |
| E-05 | Cu resistivity rise | 1 | Supported | none | Medium |
| E-06 | Interconnects limit circuit performance | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Islam et al., Evaluating size effects on the thermal conductivity and electron-phonon scattering rates of copper thin films for experimental validation of Matthiessen's rule, Nature Communications 15, 9167 (2024) | full_text | confirmed |
| C-002 | Soulié et al., Selecting alternative metals for advanced interconnects, Journal of Applied Physics 136(17) (2024) | full_text | confirmed |
| C-003 | Gall, The search for the most conductive metal for narrow interconnect lines, Journal of Applied Physics 127(5) (2020) | abstract | confirmed |
| C-004 | Braun et al., A steady-state thermoreflectance method to measure thermal conductivity, Review of Scientific Instruments 90(2) (2019) | abstract | confirmed |
| C-005 | Islam et al., Unveiling phonon contributions to thermal conductivity and the applicability of the Wiedemann-Franz law in ruthenium and tungsten thin films, Advanced Functional Materials 36(12), e11592 (2026) | full_text | confirmed |
| C-006 | Tong et al., Comprehensive first-principles analysis of phonon thermal conductivity and electron-phonon coupling in different metals, Physical Review B 100, 144306 (2019) | full_text | confirmed |
| C-007 | Leśniewska et al., Dielectric reliability study of 21 nm pitch interconnects with barrierless Ru fill, 2020 IEEE International Reliability Physics Symposium (IRPS) (2020) | abstract | confirmed |
| C-008 | Leśniewska et al., Reliability of a DME Ru semidamascene scheme with 16 nm wide airgaps, 2021 IEEE International Reliability Physics Symposium (IRPS) (2021) | abstract | confirmed |
| C-009 | Kim et al., Electromigration reliability of barrierless ruthenium and molybdenum for sub-10 nm interconnection, ACS Applied Electronic Materials (2023) (first author added in Phase 7) | abstract | corrected |
| C-010 | Griggio et al., Reliability of dual-damascene local interconnects featuring cobalt on 10 nm logic technology, 2018 IEEE International Reliability Physics Symposium (IRPS), 6E.3 (2018) | abstract | confirmed |
| C-011 | Gall, Electron mean free path in elemental metals, Journal of Applied Physics 119(8), 085101 (2016) | abstract | confirmed |
| C-012 | Wen et al., Large lattice thermal conductivity, interplay between phonon-phonon, phonon-electron, and phonon-isotope scatterings, and electrical transport in molybdenum from first principles, Physical Review B 102, 064303 (2020) | abstract | confirmed |
| C-013 | Perez et al., Dominant energy carrier transitions and thermal anisotropy in epitaxial iridium thin films, Advanced Functional Materials 32(45), 2207781 (2022) | abstract | confirmed |
| C-014 | Haynes, CRC Handbook of Chemistry and Physics, CRC Press (2016) | none | unverified |
| C-015 | Zhan et al., Effect of thermal boundary resistance between the interconnect metal and dielectric interlayer on temperature increase of interconnects in deeply scaled VLSI, ACS Applied Materials & Interfaces 12(19), 22347 (2020) | metadata | unverified |
| C-016 | Boakes et al., Selection of alternative local interconnect metals, arXiv:2401.02864 (2024) | metadata | unverified |
| C-017 | Black, Electromigration - a brief survey and some recent results, IEEE Trans. Electron Devices 16(4), 338 (1969) | metadata | unverified |
| C-018 | Lo et al., Enhancing interconnect reliability and performance by converting tantalum to 2D layered tantalum sulfide at low temperature, Advanced Materials 31(30), 1902397 (2019) | metadata | unverified |
| C-019 | Wilson and Cahill, Experimental validation of the interfacial form of the Wiedemann-Franz law, Physical Review Letters 108(25), 255901 (2012) | metadata | unverified |
| C-020 | Cahill, Analysis of heat flow in layered structures for time-domain thermoreflectance, Review of Scientific Instruments 75(12), 5119 (2004) | metadata | unverified |

## Appendix C: Limits of this review

- The λ_bulk values in [12], the primary Mo adhesion source named in [5], and the full texts of [7], [8], [14], [17], [18], [19], [37] and the uncited Ru/Mo EM study were not opened (closed access); statements resting on them are at abstract level. [13] (handbook) was not opened (unverified).
- [5] and [15] were read as arXiv preprints of the published articles; wording may differ.
- Bulk handbook values of κ and ρ for Ir, Mo, Co and Ta (used only in order-of-magnitude comparisons in B-06 and C-06) are recalled, not opened.
- Values read off figures carry the reading uncertainties given in `00_extraction.md`; no tabulated data were supplied, so the plotted points could not be checked against numbers.
- The calculations in C-03 assume σ_Cu from κσ via the Wiedemann-Franz law (supported for Cu in [4]) and neither of two simple stack geometries; the geometry the authors used is not given.
- The scope of the SI is limited to what the PDF contains; no data, code or ancillary files were available.
