# Review of "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering"

| | |
|---|---|
| Paper | arXiv:2609.13568, v1 |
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

The paper reports ZrN films grown by ion-beam-assisted sputtering whose behaviour changes from superconducting to non-metallic with growth conditions, attributes the normal-state transport to 3D Mott variable-range hopping, finds Tc unrelated to the hopping temperature T0, and extracts Hc2(0) ≈ 6.4 T and ξ ≈ 7 nm. The superconducting transitions, their suppression with nitrogen flow and field, and a persisting (111) phase are shown. The hopping interpretation does not stand: every T0 shown is below 1 K while the fits use 5 to 50 K, so the implied hop is much shorter than the localization length. The claims of localization as the governing mechanism and of its decoupling from superconductivity fall with it. The Hc2 analysis also disagrees with its own figures in two places.

**In plain language.** The films do superconduct, and changing the nitrogen supply changes how well. The paper explains their electrical resistance by electrons jumping between trapped states, but its own numbers show that this picture cannot apply. Some plotted curves do not match the descriptions given for them.

## 2. What the paper establishes

- Sheet resistance rises with nitrogen flow (A-02; Fig. 3 caption), though flow values are not listed for those films.
- Within one nitrogen-flow series, Tc falls and the resistance comes to rise on cooling as flow increases (A-03); the transitions move down and broaden in field (C-01); saturation or superconductivity appears at the lowest temperatures (B-10).
- ln R is closer to linear in T^-1/4 than in T^-1/2 or 1/T, as an empirical comparison of three forms (B-01).
- A dense field series to 5 T is a sound data set for the phase boundary near Tc, and the free-exponent fit reproduces when refitted to the plotted points (C-06). The paper states that zero-temperature extrapolation depends on the model.
- The quoted ξ agrees numerically with the cited 7 nm (C-08); IBAS raising Tc in NbN and TiN and nitrogen-rich disorder are correctly imported (E-01, E-03).
- XRD on four films shows a persisting (111) rock-salt reflection, the sound core of A-04.

## 3. Main problems

### 3.1 Critical

#### I-1: The fitted hopping temperatures rule out Mott hopping (B-02, B-04, D-02)

For 3D Mott hopping R_hop/ξ_loc = (3/8)(T0/T)^1/4 and W/kT = (1/4)(T0/T)^1/4, and the law applies when both exceed about 1 [C-001; C-012]. Fig. 7 gives T0 ≤ 0.7 K. At 5 K even this largest value gives R_hop/ξ_loc = 0.23 and W/kT = 0.15; a typical 0.01 K at 30 K gives 0.05. R_hop/ξ_loc above 1 at 5 K would need T0 above about 250 K. The film of Fig. 5 changes resistance by only 15% between 49 and 5 K, and on values digitized from that figure σ = a + b ln T, a form known for weakly insulating granular metals [C-013], fits better than the Mott form. Even the 6 sccm film of Fig. 1 implies R_hop/ξ_loc of only about 0.35 at 5 K. So the data show a weak upturn whose size grows with sheet resistance, not hopping between localized states. The "confirmation" of localization (B-04) and the "decoupling" of localization from superconductivity (D-02) have no measure of localization to stand on. To resolve: analyse the upturn for weak-localization and interaction corrections, with magnetoresistance; report R_hop/ξ_loc for any hopping fit.

#### I-2: The spatial-separation explanation is not shown (D-03)

That ξ ≈ 7 nm is smaller than a column width of about 25 nm does not show that pairing is set inside columns and transport at boundaries. Zero resistance needs phase coherence across boundaries, both quantities come from the same current path, ξ is from one unidentified film, and nothing local was measured. Local gap mapping and boundary composition would test it.

### 3.2 Major

#### I-3: The Hc2 points and the "BCS" fit do not match their descriptions (C-02, C-03, C-05)

Fig. 4b points are said to be resistive midpoints. The Fig. 4a curves cross half of R(4.5 K) at 1.83 K (5 T), 2.31 K (3 T) and 2.70 K (0.25 T); Fig. 4b plots 1.99, 2.56 and 3.03 K. The dotted "BCS/Gorter–Casimir" curve is not Eq. 1: it follows (1−t²)/(1+t²). Eq. 1 fitted to the plotted points gives R² = 0.993 and H(0) = 8.7 T, not 0.968 and 13.0 T. It beats WHH whether Tc is free or fixed at 3.06 K (0.972 against 0.950). The point offset alone changes little: refitted midpoints give 6.5 T and n = 3.65. The orbital-only WHH misfit survives, but the statement about "the standard BCS model" does not, and WHH with paramagnetic and spin-orbit terms was not tried although the orbital extrapolation is near twice the Pauli limit of 5.7 T [C-010].

#### I-4: Hc2(0) and ξ are not fixed by the data (C-06, C-07)

The data stop at T/Tc = 0.65. The two-shape-parameter law H0(1−T/Tc)^a fits as well as Eq. 3 (R² = 0.999) and gives 10.5 T against 6.3 T; forms with zero slope at T = 0 give 7.1 and 7.7 T. With orbital WHH (10.9 T), the range is roughly 6 to 11 T, or ξ about 5.5 to 7 nm, on one film. Refitting midpoints instead of the plotted points leaves the free-exponent value near 6.5 T, so I-3 does not by itself move it. The paper notes the model dependence (p. 4) but quotes 6.4 T and 7 nm without it in abstract and conclusions. Data to about 0.3 K would settle it.

#### I-5: The tuning range and growth conditions are weakly documented (A-01, E-06)

No film shown is clearly insulating: the 6 sccm film of Fig. 1 levels off at about six times R(90 K). There is no sample table, no plot of sheet resistance against flow, and Table I's 300 to 500 °C conflicts with the room-temperature and 250 °C films elsewhere. The platform claim holds for tunable resistance with superconductivity, not for a demonstrated localization regime. A sample table would resolve most of this.

#### I-6: "No measurable change" in XRD conflicts with the body (A-04)

The same data are later said to show a (111) shift, changing (200) intensity and increasing structural disorder. The narrower statement, that all films stay (111)-textured rock salt, holds.

#### I-7: The T0 and Tc correlations are weaker than stated (B-03, D-01)

T0 rises with sheet resistance but not monotonically, and is a fitted slope to the fourth power. Fig. 8 has 11 points at 3.29 W/cm2 where Fig. 7 lists 5, and a 4.39 W/cm2 group with T0 near 0.1 K that Fig. 7 does not contain. No single trend of Tc with T0 is visible, but the set mixes growth conditions and gives no Tc criterion.

#### I-8: Fig. 6 shows the opposite of the stated temperature ranges (B-06)

The fit lines follow the data at the low-temperature end and depart toward high temperature, below the stated 15 to 50 K window, in all panels. The text says room-temperature films agree down to 15 K and 250 °C films fail below 8 K. The join points are near those values, so the direction appears reversed: agreement up to them. That also puts these films' linear range largely outside the 15 to 50 K fit window. The panels lack deposition-temperature labels.

## 4. Minor and cosmetic points

- A-05: only the 1300 Ω/sq film shows a visible (111) shift.
- A-06: plotted sheet resistances span 1.9 decades, not almost three.
- A-07, A-08, A-09: linearity of width against R□ untested; a factor 1.6 in width cannot give 25 in resistance; structure zones not established from the images.
- A-10: nitrogen incorporation was not measured.
- B-05, B-07, B-09: superconducting films not marked in Fig. 7; deposition-temperature trend and high-temperature regimes not shown.
- B-08, E-02: [29] (preprint) does not study deposition temperature; [4] does not report texture enhancement.
- C-04, C-09, C-10, C-11, D-04: WHH misfit called consistency; dirty-limit curvature contradicts the paper's own departure; 9.8 T data absent; type-I remark rests on I-3; broadening does not single out granularity.
- E-04: power range in text excludes 2.41 W/cm2.
- E-05: Table I's deposition temperature (300 to 500 °C) conflicts with the room-temperature and 250 °C films.
- C-02: the Fig. 4b points lie 0.15 to 0.33 K above the Fig. 4a midpoints (see I-3).
- Figure ranges: Fig. 5 is labelled 15–50 K and spans about 5 to 49 K; T0 range in text (1e-5 to 1e-1 K) differs from Fig. 7 (about 6e-5 to 0.7 K).
- References [30]–[36] are not cited; [19]/[20] and [1]/[22] are duplicates. "Anders, 2009" is listed as 2010. The 4 sccm film's drop to zero resistance is not discussed.

## 6. References

[8] supports the ξ comparison (abstract), though its films have Tc 7.3 K. [18] supports the IBAS statements. [4] supports the Tc increase, not texture enhancement. [19] supports the disorder statement (abstract). [28] supports the deposition-temperature trend in MBE films (abstract); [29], read as preprint, varies nitrogen, not temperature. Epitaxial ZrN reaches Tc = 10.4 K [C-009], a baseline the text does not discuss. [23] and [24]–[27] were not opened.

## 7. Methods

The growth hardware and pre-clean are well described, four diffractograms span the resistance range, and the field series is dense. Gaps: no sample table and conflicting growth parameters; no composition; no uncertainties; the hopping analysis lacks validity checks and alternatives; the Hc2 criterion and one fit function do not match the figures; no data or code statement.

## 8. What would settle the open questions

1. (Resolves I-1) Report R_hop/ξ_loc; refit R(T) with logarithmic and power-law corrections; measure magnetoresistance above Tc.
2. (Resolves I-2) Local tunnelling spectroscopy and boundary composition.
3. A sample table linking all figures, with flow, power, temperature, R□, Tc criterion and T0.
4. The criterion and functions actually used in Fig. 4b, with data and code.
5. Hc2 to about 0.3 K, and a WHH fit with paramagnetic and spin-orbit terms.
6. Composition per film and fitted XRD peaks.
7. Fig. 6 with labelled panels, fit window and temperatures.

Items 1 and 2 are the smallest set for the Critical findings; withdrawing those claims would also remove them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: tunable from metallic/superconducting to insulating | established in part |
| A-02: nitrogen flow raises sheet resistance | established |
| A-03: flow suppresses Tc, non-metallic conduction | established |
| A-04: no measurable change in crystallinity | established in part |
| B-02: 3D Mott VRH describes the transport | contradicted |
| B-03: T0 rises monotonically with R□ | established in part |
| B-04: localization governs the normal state | not established |
| C-05: BCS and WHH do not describe the data | established in part |
| C-06: free exponent, Hc2(0) ≈ 6.4 T | established in part |
| C-07: ξ = 7 nm | established in part |
| D-01: no systematic Tc dependence on T0 | established in part |
| D-02: localization decoupled from superconductivity | not established |
| D-03: distinct regions set T0 and Tc | not established |
| E-06: tunable platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tunable range of behaviour | 1 | Partially Supported | Major | Medium |
| A-02 | Flow raises sheet resistance | 1 | Supported | none | Medium |
| A-03 | Flow suppresses Tc | 1 | Supported | none | High |
| A-04 | No structural change in XRD | 2 | Partially Supported | Major | High |
| A-05 | (111) shift | 1 | Partially Supported | Minor | Medium |
| A-06 | Range of sheet resistance | 1 | Unsupported | Minor | Medium |
| A-07 | Column width against R□ | 1 | Partially Supported | Minor | Medium |
| A-08 | Grain-boundary scattering | 2 | Unsupported | Minor | Medium |
| A-09 | Structure-zone assignment | 1 | Unsupported | Minor | Low |
| A-10 | Nitrogen content and metallicity | 1 | Partially Supported | Minor | Medium |
| B-01 | Mott functional form preferred | 1 | Supported | none | High |
| B-02 | 3D Mott VRH as the mechanism | 2 | Contradicted | Critical | High |
| B-03 | T0 rises with R□ | 2 | Partially Supported | Major | High |
| B-04 | Localization governs the normal state | 2 | Unsupported | Critical | High |
| B-05 | Superconducting films on the same trend | 1 | Cannot Evaluate | Minor | High |
| B-06 | Deposition temperature and fit range | 2 | Contradicted | Major | High |
| B-07 | Disorder falls with deposition temperature | 2 | Unsupported | Minor | Medium |
| B-08 | Prior growth studies | 1 | Partially Supported | Minor | Medium |
| B-09 | High-temperature regimes | 1 | Unsupported | Minor | Medium |
| B-10 | Low-temperature saturation or superconductivity | 1 | Supported | none | Medium |
| C-01 | Broadening and suppression in field | 1 | Supported | none | High |
| C-02 | Midpoint criterion | 1 | Contradicted | Minor | High |
| C-03 | Parabolic (BCS) form | 1 | Contradicted | Major | High |
| C-04 | WHH fit and extrapolations | 1 | Partially Supported | Minor | High |
| C-05 | BCS and WHH fail | 2 | Partially Supported | Major | High |
| C-06 | Free exponent and Hc2(0) | 2 | Partially Supported | Major | High |
| C-07 | Coherence length | 1 | Partially Supported | Major | High |
| C-08 | Agreement with reported ξ | 1 | Supported | none | Medium |
| C-09 | Dirty-limit curvature | 1 | Unsupported | Minor | High |
| C-10 | Data to 9.8 T | 2 | Cannot Evaluate | Minor | High |
| C-11 | No type-I scaling | 1 | Unsupported | Minor | High |
| D-01 | Tc unrelated to T0 | 2 | Partially Supported | Major | Medium |
| D-02 | Decoupling of localization and superconductivity | 3 | Unsupported | Critical | High |
| D-03 | Columns and boundaries explanation | 3 | Unsupported | Critical | High |
| D-04 | Broadening as granularity | 2 | Unsupported | Minor | Medium |
| E-01 | IBAS raises Tc elsewhere | 1 | Supported | none | High |
| E-02 | IBAS enhances texture | 1 | Partially Supported | Minor | Medium |
| E-03 | Nitrogen-rich disorder reports | 1 | Supported | none | Medium |
| E-04 | Power density range | 1 | Contradicted | Minor | High |
| E-05 | Deposition temperature | 1 | Contradicted | Minor | High |
| E-06 | Tunable platform | 1 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Jenderka, R. Schmidt-Grund, M. Grundmann, M. Lorenz, Electronic excitations and structure of Li2IrO3 thin films grown on ZrO2:Y (001) substrates (arXiv preprint) | full_text | confirmed |
| C-002 | A. Mobius, The metal-insulator transition in disordered solids: How theoretical prejudices influence its characterization (arXiv preprint) | abstract | corrected |
| C-003 | R. Potjan et al., 300 mm CMOS-compatible superconducting HfN and ZrN thin films for quantum applications, Appl. Phys. Lett. 123, 172602 (2023) | abstract | confirmed |
| C-004 | T. Polakovic et al., Room temperature deposition of superconducting niobium nitride films by ion beam assisted sputtering, APL Mater. 6, 076107 (2018) | full_text | confirmed |
| C-005 | T. Draher et al., Ion-beam assisted sputtering of titanium nitride thin films, Sci. Rep. 13, 6315 (2023) | full_text | confirmed |
| C-006 | B. J. May et al., Molecular beam epitaxy of superconducting zirconium nitride on GaN substrates, AIP Adv. 14, 125327 (2024) | abstract | confirmed |
| C-007 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Sci. Bull. 68, 674 (2023) | full_text | confirmed |
| C-008 | D. Liang, W. Dai, Effect of nitrogen partial pressure on structure, mechanical property, and corrosion behavior of ZrNx films, Scanning 2023, 3604077 | abstract | confirmed |
| C-009 | A. B. Mei et al., Physical properties of epitaxial ZrN/MgO(001) layers grown by reactive magnetron sputtering, J. Vac. Sci. Technol. A 31, 061516 (2013) | abstract | confirmed |
| C-010 | K. Ma et al., Superconductivity with high upper critical field in the cubic centrosymmetric eta-carbide Nb4Rh2C1-d (arXiv preprint, 2021) | abstract | confirmed |
| C-011 | A. Anders, A structure zone diagram including plasma-based deposition and ion etching, Thin Solid Films 518, 4087 (2010) | metadata | unverified |
| C-012 | F. Yan, Z. Mi, J. Chen et al., Revealing the role of interfacial heterogeneous nucleation in metastable thin film growth of rare-earth nickelates electronic transition materials (arXiv preprint) | full_text | confirmed |
| C-013 | D. Bartov, A. Segal, M. Karpovski, A. Gerber, Absence of the ordinary and extraordinary Hall effects scaling in granular ferromagnets at metal-insulator transition, arXiv:1410.0491 | abstract | confirmed |

## Appendix C: Limits of this review

No supplement or data were available; all refits use values digitized from figures (about ±0.03 K, ±0.002 in ln R of a single curve). The Fig. 8 point count is of visible markers. [8], [28], [19], [30] were read as abstracts; [4], [18], [29] as arXiv preprints; [23]–[27], [21] and background references were not opened. The Anders erratum was not read. The published version of [29] may differ from the preprint. The Mobius review [C-002] is recorded as abstract access: only its abstract and some sections were read. Phase 7's log records what was re-checked.
