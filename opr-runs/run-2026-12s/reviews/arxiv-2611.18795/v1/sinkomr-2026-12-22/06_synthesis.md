# Review of "Lower Bound of Thermal Conductivity in Graphene"

| | |
|---|---|
| Paper | arXiv:2611.18795, v1 |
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

The paper measures suspended bilayer graphene (BLG) ribbons of 1–30 µm on thermal microbridges and reports κ ≈ 570 W/(m·K), independent of length and flat from 250 to 350 K, then argues from cleaning tests, one SiNx-supported device and molecular dynamics that this is a robust lower bound set by amorphous surface scattering. The length series and the value itself hold. The wider conclusions do not follow from the controls: every measured sheet carries residue or residue-derived carbon, no dose series or clean reference exists, one annealed sample fell by about 8% in conductance, and nothing measured separates substrate from contamination effects. The most important reason is that last one: the stated challenge to the substrate-versus-contamination view has no test behind it.

**In plain language.** The authors made many tiny graphene bridges and measured how well they carry heat; that measurement looks solid. All the bridges were slightly dirty, so the study cannot tell how much the dirt matters compared with a supporting surface. Similar numbers in a few cases do not show that the value can never go lower.

## 2. What the paper establishes

- Suspended BLG bridges spanning 1–30.5 µm were made and imaged (A-01), with Raman evidence of bilayer, low-defect sheets (A-04, A-05).
- A linear R_total(L) at 90 K and above (B-01), giving length-independent κ (B-03) of about 573 W/(m·K) at 300 K (B-04), flat over 250–350 K (B-06), and a contact resistance of 2.05×10^6 K/W, 24% of the total at 10 µm (B-07, B-08, B-09). The slope recomputes to 574 W/(m·K). This length series is well suited to removing contact resistance.
- Gas and radiation losses are small (B-11). Laser treatment left conductance unchanged in two samples (C-03); all five polymer or support variants lie in 570–640 W/(m·K) (C-05).
- TEM and EELS show partial removal of residue and loss of oxygen after laser treatment (C-09, C-10, C-11).
- In the simulation, the out-of-plane share of κ falls to about 20% and levels off, and long mean free paths are cut (D-06, D-08, D-09).

## 3. Main problems

### 3.1 Critical

#### I-1: Substrate versus contamination is not tested (E-01)

The abstract says the findings challenge the view that rigid substrates suppress ZA phonons more than contamination. No clean sheet, suspended or supported, was measured; no substrate is simulated here. The one supported sheet is itself contaminated, so little further change is expected whichever mechanism is stronger alone. Pettes et al. attribute the suppression to polymer residue [C-001], and Jo et al. expect residue to play a similar role to an amorphous support [C-002]. Resolution: clean suspended, clean supported and contaminated suspended BLG length series from one source.

### 3.2 Major

#### I-2: The lower bound, its robustness and its attribution (C-04, C-07, E-02, E-04)

No residue-free control exists and residue amount was never varied, so saturation is inferred (C-07). Robustness to cleaning holds for the laser only: after CO2 annealing S2 fell from 1.66 to 1.53×10^-7 W/K at 303 K (about 11% in κ if the common contact resistance applies, an assumption), and after H2/Ar S1 was 5–26% lower below 300 K (C-04). A plateau over five tested conditions is not a floor (E-02). Encased single-layer graphene is below 160 W/(m·K) [C-003] and gold coverage lowers trilayer κ continuously [C-004]; neither is the same system, and no opened source gives a BLG value below about 560. The application statement needs the same narrowing (E-04). Resolution: a contamination dose series with measured coverage, including heavy and two-sided coverage.

#### I-3: The supported-sheet result (C-08)

One device, with R_total, R_bare, length and the contact resistance used not reported. The circuit puts the graphene contact resistance in series with a SiNx branch that is monolithic with the islands. The value, 630±25, agrees with supported BLG on SiO2 (about 640, read from Fig. 4 of Jo et al.) [C-002, C-013], so the number is plausible but not verifiable. Resolution: raw values and a supported length series.

#### I-4: Molecular-dynamics values and their correction (D-01, D-03, D-05)

One factor, 1.55, from the 0.01 ML model multiplies every coverage. The cited method extrapolates 1/κ against force error for each system [C-005]. Fig. S6 gives κ0 ≈ 526, not 585, with large error bars, and its additive term applied to the pristine raw value gives a negative 1/κ0. The raw trend (1280 falling to about 380 and flat) is clear; the absolute agreement with experiment is not established. "ZA" is inferred from an out-of-plane projection. The comparison work [C-006] is single-layer on SiO2. Resolution: per-coverage extrapolation, size convergence, mode-resolved analysis.

## 4. Minor and cosmetic points

- B-02: the 30 K data scatter by about an order of magnitude, not "slightly".
- C-01: the residue attribution is hedged and agrees with earlier work, but no clean control isolates PMMA.
- D-02: the ~70% drop is the uncorrected ratio for one potential and cell; a per-coverage correction is untested.
- B-05: ±10.3 omits thermometry, power and thickness systematics.
- B-12: SI Eq. S10 divides by the 15 µA DC current; with 0.5 µA the noise estimate is about 30 times larger.
- D-04: the printed log fit gives 1.44, not 1, at zero coverage.
- D-07: PDOS changes are a few percent, in plane as much as out of plane.
- A-02, A-03: "highly efficient" and "most extensive array" are not shown.
- C-02: no images of the other cleaning routes. C-06: PPC and substrate are about 10% higher; single devices cannot settle this. C-12, C-13: coverage not measured; annealing damage not excluded.
- E-03: cited works support substrate suppression, not its ranking against contamination. E-05: the later re-analysis of one of the cited samples (730±60) and a new sample (880±60) are not mentioned [C-002]. E-06: the range's lower end is above a value in its own cited set.
- "Ultra-high vacuum" is written for below 10^-5 mbar, which is high vacuum.

## 6. References

Refs 11 and 21 support their use. Refs 50, 40, 14, 31, 6, 42 and 43 support a narrower statement or a different system; ref 7 reports values below the paper's stated range. Most were read as abstracts only. An erratum exists for ref 48 (training data) and was not read. The other references were checked at record level only: refs 34 and 49 did not resolve on the first pass and ref 41 returned a title mismatch.

## 7. Methods

The length series is sound and is the main strength. The error budget omits thermometry systematics. Cleaning, polymer and substrate controls are single devices without a clean reference. The MD correction is not applied as the source describes. No data or code statement is given.

## 8. What would settle the open questions

1. Clean (polymer-free) suspended and supported BLG length series on the same platform. This, with item 2, is the smallest set that resolves I-1.
2. Contaminated series from the same crystal with measured coverage, extending well above present levels.
3. Replicated anneals with κ before and after.
4. Raw resistances and geometry for all devices, including the supported one.
5. Per-coverage MD extrapolation and convergence tests.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: bridges of 1–30 µm | established |
| B-03: length-independent κ | established |
| B-04: ~570 W/(m·K) at room temperature | established |
| B-06: nearly constant 250–350 K | established |
| C-04: robust to cleaning | established in part |
| C-08: robust to SiNx substrate | established in part |
| D-01: 0.01 ML suppresses ZA phonons (model) | established in part |
| E-01: challenges the substrate view | not established |
| E-02: robust lower bound | established in part |
| E-04: realistic device conditions, reference | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bridges fabricated, 1–30 µm | 1 | Supported | none | High |
| A-02 | technique is highly efficient | 2 | Unsupported | Minor | High |
| A-03 | most extensive array to date | 2 | Unsupported | Minor | Low |
| A-04 | D band negligible | 1 | Supported | none | High |
| A-05 | bilayer from 2D fit | 1 | Supported | none | Medium |
| A-06 | 4 µm width converged | 1 | Supported | none | Medium |
| B-01 | R_total linear in L above 30 K | 1 | Supported | none | High |
| B-02 | 30 K fit only 'slightly inferior' | 1 | Partially Supported | Minor | High |
| B-03 | κ independent of length | 2 | Supported | none | Medium |
| B-04 | κ ≈ 570 W/(m·K) at 300 K | 2 | Supported | none | Medium |
| B-05 | 572.7 ± 10.3 W/(m·K) | 2 | Partially Supported | Minor | Medium |
| B-06 | nearly constant 250–350 K | 1 | Supported | none | High |
| B-07 | R_c = 2.05±0.13×10^6 K/W | 2 | Supported | none | High |
| B-08 | R_c ≈ 24% of R_total at 10 µm | 1 | Supported | none | High |
| B-09 | intercept method decouples R_c | 2 | Supported | none | Medium |
| B-10 | below theory of ~2000 | 1 | Supported | none | Medium |
| B-11 | gas and radiation negligible | 1 | Supported | none | Medium |
| B-12 | sensitivity analysis | 2 | Partially Supported | Minor | Medium |
| C-01 | suppression from PMMA residue | 2 | Partially Supported | Minor | Medium |
| C-02 | vacuum laser cleans best | 1 | Unsupported | Minor | High |
| C-03 | no change after laser cleaning | 2 | Supported | none | Medium |
| C-04 | robust to rigorous cleaning | 2 | Partially Supported | Major | Medium |
| C-05 | values within 600±50 | 1 | Supported | none | High |
| C-06 | no distinction among samples | 2 | Partially Supported | Minor | Medium |
| C-07 | contamination scattering saturated | 2 | Unsupported | Major | Medium |
| C-08 | robust to SiNx substrate | 2 | Partially Supported | Major | Medium |
| C-09 | partial removal by laser | 1 | Supported | none | Medium |
| C-10 | oxygen signal removed | 1 | Supported | none | Medium |
| C-11 | laser carbonises PMMA | 2 | Supported | none | Medium |
| C-12 | carbon layer explains unchanged κ | 2 | Partially Supported | Minor | Medium |
| C-13 | D band not oxidation | 2 | Unsupported | Minor | Medium |
| D-01 | 0.01 ML suppresses ZA phonons | 2 | Partially Supported | Major | Medium |
| D-02 | ~70% reduction in κ | 2 | Partially Supported | Minor | Medium |
| D-03 | stabilised ~585 W/(m·K) | 2 | Partially Supported | Major | Medium |
| D-04 | log fit formula | 1 | Contradicted | Minor | High |
| D-05 | model and prior work match experiment | 2 | Partially Supported | Major | Medium |
| D-06 | out-of-plane share ~20% | 2 | Supported | none | Medium |
| D-07 | out-of-plane PDOS peaks fall | 2 | Partially Supported | Minor | Medium |
| D-08 | low-frequency MFP shortened | 1 | Supported | none | Medium |
| D-09 | explains absent size effect | 2 | Supported | none | Medium |
| E-01 | challenges substrate-over-contamination view | 3 | Unsupported | Critical | Medium |
| E-02 | robust lower bound of κ | 3 | Partially Supported | Major | Medium |
| E-03 | substrate view attributed to refs | 1 | Partially Supported | Minor | Medium |
| E-04 | realistic device conditions, reference | 2 | Partially Supported | Major | Medium |
| E-05 | consistent with Pettes | 1 | Partially Supported | Minor | High |
| E-06 | literature range 200–300 to 5000 | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. T. Pettes, I. Jo, Z. Yao, L. Shi, Influence of Polymeric Residue on the Thermal Conductivity of Suspended Bilayer Graphene, Nano Letters 11, 1195 (2011) | abstract | corrected |
| C-002 | I. Jo, M. T. Pettes, L. Lindsay, E. Ou, A. Weathers, A. L. Moore, Z. Yao, L. Shi, Reexamination of basal plane thermal conductivity of suspended graphene samples measured by electro-thermal micro-bridge methods, AIP Advances 5, 053206 (2015) | full_text | corrected |
| C-003 | W. Jang, Z. Chen, W. Bao, C. N. Lau, C. Dames, Thickness-Dependent Thermal Conductivity of Encased Graphene and Ultrathin Graphite, Nano Letters 10, 3909 (2010) | abstract | confirmed |
| C-004 | J. Wang, L. Zhu, J. Chen, B. Li, J. T. L. Thong, Suppressing Thermal Conductivity of Suspended Tri-layer Graphene by Gold Deposition, Advanced Materials 25, 6884 (2013) | abstract | confirmed |
| C-005 | X. Wu et al., Correcting force error-induced underestimation of lattice thermal conductivity in machine learning molecular dynamics, J. Chem. Phys. 161, 014103 (2024) | full_text | confirmed |
| C-006 | J. Chen, G. Zhang, B. Li, Substrate coupling suppresses size dependence of thermal conductivity in supported graphene, Nanoscale 5, 532 (2013) | full_text | confirmed |
| C-007 | M.-H. Bae et al., Ballistic to diffusive crossover of heat flow in graphene ribbons, Nature Communications 4, 1734 (2013) | full_text | confirmed |
| C-008 | X. Xu et al., Length-dependent thermal conductivity in suspended single-layer graphene, Nature Communications 5, 3689 (2014) | full_text | confirmed |
| C-009 | J. H. Seol et al., Two-Dimensional Phonon Transport in Supported Graphene, Science 328, 213 (2010) | abstract | confirmed |
| C-010 | L. Lindsay, D. A. Broido, N. Mingo, Flexural phonons and thermal transport in graphene, Phys. Rev. B 82, 115427 (2010) | abstract | confirmed |
| C-011 | B. Qiu, X. Ruan, Reduction of spectral phonon relaxation times from suspended to supported graphene, Appl. Phys. Lett. 100, 193101 (2012) | abstract | confirmed |
| C-012 | L. Lindsay, D. A. Broido, N. Mingo, Flexural phonons and thermal transport in multilayer graphene and graphite, Phys. Rev. B 83, 235428 (2011) | abstract | confirmed |
| C-013 | M. M. Sadeghi, I. Jo, L. Shi, Phonon-interface scattering in multilayer graphene on an amorphous support, PNAS 110, 16321 (2013) | abstract | confirmed |
| C-014 | E. Mercado, J. Anaya, M. Kuball, Impact of Polymer Residue Level on the In-Plane Thermal Conductivity of Suspended Large-Area Graphene Sheets, ACS Appl. Mater. Interfaces 13, 17910 (2021) | abstract | confirmed |
| C-015 | L. Shi et al., Measuring Thermal and Thermoelectric Properties of One-Dimensional Nanostructures Using a Microfabricated Device, J. Heat Transfer 125, 881 (2003) | abstract | confirmed |
| C-016 | Erratum: An accurate and transferable machine learning potential for carbon, J. Chem. Phys. 156 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Several sources were read as abstracts only (Appendix B); the erratum to ref 48 was not read.
- Values read from plots carry about ±2% (G), ±5 W/(m·K) (bars) uncertainty.
- Sample lengths in Fig. 3c are not given, so the κ change quoted for annealing assumes the common contact resistance.
- No raw data, code or MD inputs were available. No systematic literature search was made for the priority claim.
- References 34 and 49 and the other background references were not opened.
