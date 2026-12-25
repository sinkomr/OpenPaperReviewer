# Review of "Tough and high-temperature stable nacre-like Bi4Ti3O12-based piezoceramics"

| | |
|---|---|
| Paper | arXiv:2609.27576, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes textured, plate-grained Bi4Ti3O12-based ceramics by magnetically assisted slip casting and SPS, and reports higher toughness, 30 pC/N, a 661 °C Curie point and fatigue resistance. The texture, the crack deflection along the platelets, the room-temperature d33 and the dielectric peak are shown. The improvements are mostly not: no random ceramic made the same way is shown for any property, the abstract compares strain with random BCWNT data that appear nowhere, the toughness numbers depend on unreported specimen dimensions and on analysis applied to a crack that turns sideways, and several values disagree within the paper. The single most important gap is the missing control.

**In plain language.** The authors stacked tiny ceramic flakes so cracks have to take a detour, and the cracks do. How much tougher this makes the material is less certain than the numbers suggest, and there is no like-for-like ordinary ceramic to compare against. The electrical performance is in the normal range for this family, not above it.

## 2. What the paper establishes

- A dense-looking, strongly <00l> fibre-textured Ce/W/Nb-doped BiT ceramic, seen by EBSD, pole figure and XRD (A-01); the platelet powder's size statistics and synthesis route (E-04).
- Room-temperature d33 of about 30 pC/N transverse to the texture, about twice the longitudinal value (C-01, C-02).
- A dielectric anomaly near 661 °C (C-03).
- d33* of roughly 42-46 pm/V at 160 °C (C-06).
- In the tl notched bars, cracks deflect strongly along the platelets and apparent resistance rises (B-04, B-08, in part). Showing all strength and load-displacement traces, and marking R-curve points outside the size limit, is sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Comparison with random BCWNT strain has no data (C-07)

The abstract states less remanent strain than random BCWNT. No strain data for any random BCWNT sample are in the main text or Figs S1-S6; a reference sample is mentioned only for its poling field (p.16). The narrower statement holds: the textured ceramic shows little remanent strain up to 160 °C (p.8, Fig 3e), which is all the Conclusion claims. Showing the random loops at matched field and temperature would resolve it.

#### I-2: Toughness values are not secured by the data shown (B-05, B-06, B-09, E-01)

Specimen dimensions are not listed. With the geometry of the bar photographed in Fig 2c (W about 3.3 mm, a/W about 0.57, read from the scale bar) and B = 3.0-3.3 mm, Eqs 4-5 and the Fig S3 peak loads give a mean of about 1.6-1.8 MPa·m^0.5 against the reported 2.2 ± 0.4. This does not refute 2.2, but the weakest bar (about 1.0-1.1) falls below every initial point in Fig 2b, if these are the same bars. The crack turns 83 ± 6° and runs about 1.7 mm along the beam, while the J-R relations treat extension as consuming the ligament, so 4.2 is an apparent, geometry-dependent number. The fourfold gain over ferroelastic toughening and the "likely highest" ranking inherit this and also compare unlike quantities (indentation or initiation values against a crack-extension value) [C-006]. The ferroelastic range [C-009] is unverified. Per-specimen dimensions and a crack-path-aware or work-of-fracture analysis would resolve it.

#### I-3: No matched controls for the architecture (B-08, D-02, E-03)

No random ceramic from the same powder and cycle is measured, so deflection is shown but its added toughness is not quantified, and the pure-BiT result does not show a general improvement. Toughness was tested with the crack plane normal to t only; the plane along the platelets, where the deflected crack runs, was not tested, so "decoupled best directions" is shown only in part.

#### I-4: Strength fixture is contradictory (B-01)

Methods and Eq 12 give three-point bending; text and Fig 2a give four-point. If four-point data were put through the three-point formula, strengths are overstated by a factor set by the spans.

#### I-5: Thermal, fatigue and domain statements exceed the measurements (C-05, C-09, C-10, C-11)

d33 falls 20% after 450 °C and 30% after 600 °C, with no in situ or resistivity data; a related ceramic is reported under 10% variation to 500 °C [C-002]. Fatigue stops at 10^6 cycles (about 17 minutes), uses loop polarization with likely leakage, and has no control; 10^7 cycles are reported for a conventional domain-engineered BiT [C-001]. The causes of fatigue resistance and the domain-alignment explanation are not tested; a fibre texture does not align <h00> in-plane.

## 4. Minor and cosmetic points

- "Without any sacrifice" (p.10) conflicts with the next sentence, which says d33 is below that of the conventional ceramic of this composition (30 against about 34-40); the Conclusion does not repeat it (E-02).
- Relative density 96.6% (p.4) vs 91.0% (Table S2) (A-03); Table S2's ± 0.9 g/cm³ does not match ± 0.7%.
- Strength "improvements" 267% and 300% are ratios; increases are about 170% and 203% (B-02).
- "Pronounced anisotropy" is not seen in strength (B-03).
- Aspect ratio 15 is for powder, and there is no mortar phase (A-02).
- NL-BiT KIC is given as 2.4 ± 0.3, 2.5 ± 0.1 and 2.5 ± 0.5 (D-01); doping effect not resolved (D-03).
- About 6 pC/N remains after annealing above TC (C-04); apparent P values likely include leakage (C-08).
- Delayed-initiation mechanism untested (B-07).
- Wording: "Figure S", "Figure Sb, c" placeholders; Fig 3c inset missing; Fig 3e caption says room temperature; Fig 3g axis Pr vs text P*; d33 ± 3 vs ± 2; refs 37 and 38 duplicate; refs 25, 27, 28 incomplete or garbled; "BCNWT"; the registry records show corrections for references 1 [C-014] and 23 [C-013] (notices not opened).

## 5. Concerns raised at intake

None; standard review (the question could not be asked).

## 6. References

References 11 [C-002], 30 [C-004], 36 [C-003] and 47 [C-006] support the values cited. Reference 7 [C-001] supports in part (abstract only). References 12 [C-005], 3 [C-009], 46 [C-008] and 53 [C-007] could not be checked for the cited values; the BCWNT strength and toughness baselines rest on reference 12, which was not read. Reference 25, on snow, is cited for mixed-mode fracture [C-011] and supports only that layering changes toughness.

## 7. Methods

- Fracture: raw traces shown; specimen dimensions, modulus and crack-path validity missing.
- Strength: all curves shown; fixture contradiction.
- Controls: none matched.
- Sample description: texture well measured; density inconsistent; no sintered grain statistics.
- Electrical: room-temperature d33 sound; leakage not separated in P-E and fatigue.
- Statistics and availability: ± undefined; no data statement.

## 8. What would settle the open questions

1. Smallest first step: publish the random BCWNT unipolar loops.
2. A random BCWNT (and BiT) ceramic from the same powder and SPS cycle, tested for toughness, strength, d33, strain and fatigue.
3. Per-specimen SENB table; crack-path-aware analysis; toughness with the crack plane normal to l.
4. Correct fixture and formula; correct density.
5. PUND and resistivity(T); in situ or long-hold d33; fatigue beyond 10^7.
6. Domain imaging if the domain mechanism is kept.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: <00l> texture | established |
| B-05: KIC 2.2 | established in part |
| B-06: KJ 4.2 | established in part |
| B-08: toughening by deflection | established in part |
| C-01: d33 30 pC/N | established |
| C-03: TC 661 °C | established |
| C-05: high-temperature stable | established in part |
| C-06: d33* 46 pm/V | established |
| C-07: less remanent strain than random | established in part (low remanence shown; comparison not) |
| C-09: fatigue beyond 10^6 | established in part |
| C-11: aligned domains and mobility | established in part |
| D-02: general across BiT systems | established in part |
| E-03: decoupled directions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fibre texture | 1 | Supported | none | Medium |
| A-02 | Brick-and-mortar grains and aspect ratio | 1 | Partially Supported | Minor | High |
| A-03 | Relative density | 1 | Contradicted | Minor | High |
| B-01 | Flexural strength | 2 | Partially Supported | Major | Medium |
| B-02 | Percentage gain over reference 12 | 2 | Contradicted | Minor | High |
| B-03 | Pronounced mechanical anisotropy | 1 | Unsupported | Minor | High |
| B-04 | Stable crack growth with R-curve | 2 | Partially Supported | Minor | Medium |
| B-05 | Initiation toughness KIC | 2 | Partially Supported | Major | Low |
| B-06 | Crack-extension toughness KJ | 2 | Partially Supported | Major | Medium |
| B-07 | Delayed initiation by mixed mode | 2 | Unsupported | Minor | Medium |
| B-08 | Toughening by deflection and stable propagation | 2 | Partially Supported | Major | Medium |
| B-09 | Fourfold toughness amplification | 2 | Unsupported | Major | Medium |
| C-01 | Room-temperature d33 | 2 | Supported | none | High |
| C-02 | d33 ratios | 1 | Supported | none | Medium |
| C-03 | Curie temperature | 1 | Supported | none | Medium |
| C-04 | Depolarization consistent with TC | 2 | Partially Supported | Minor | Medium |
| C-05 | High-temperature stability | 2 | Partially Supported | Major | Medium |
| C-06 | Field-induced d33* at 160 °C | 2 | Supported | none | Medium |
| C-07 | Less remanent strain than random BCWNT | 2 | Partially Supported | Major | High |
| C-08 | Polarization under cycling | 2 | Partially Supported | Minor | Medium |
| C-09 | Fatigue resistance beyond 10^6 cycles | 2 | Partially Supported | Major | Medium |
| C-10 | Why fatigue resistance is superior | 2 | Unsupported | Major | Medium |
| C-11 | Improvement from aligned domains and mobility | 2 | Partially Supported | Major | Medium |
| D-01 | Toughness of textured BiT | 2 | Partially Supported | Minor | High |
| D-02 | Similar improvements in pure BiT and generality | 2 | Partially Supported | Major | Medium |
| D-03 | Doping lowers intrinsic toughness | 2 | Unsupported | Minor | High |
| E-01 | Highest toughness for piezoelectrics | 3 | Unsupported | Major | Medium |
| E-02 | No sacrifice of piezoelectric response | 2 | Contradicted | Minor | High |
| E-03 | Decoupled best directions | 2 | Partially Supported | Major | Medium |
| E-04 | Platelet synthesis route | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Xie et al., Realizing Super-High Piezoelectricity and Excellent Fatigue Resistance in D | abstract | confirmed |
| C-002 | X. Xie et al., Superior Piezoelectricity in Bismuth Titanate-Based Lead-Free High-Temperat | abstract | confirmed |
| C-003 | X. He et al., Textured Bi4Ti3O12 Ceramics: One-Step Spark Plasma Sintering and Their Singl | abstract | confirmed |
| C-004 | R. Yang et al., Strong lead-free bioinspired piezoceramics for durable energy transducers, | full_text | confirmed |
| C-005 | Q. Xu et al., Fracture behaviors and crack propagation anisotropy in multi-ions modified b | metadata | unverified |
| C-006 | S. Xie et al., Indentation behavior and mechanical properties of tungsten/chromium co-dope | full_text | confirmed |
| C-007 | M. Yasar et al., A study of epoxy based polymer composites: Tailoring mechanical and piezo | abstract | confirmed |
| C-008 | S. Xie et al., Flexural fracture mechanisms and fatigue behaviors of Bi4Ti3O12-based high- | abstract | confirmed |
| C-009 | K. G. Webber et al., Review of the mechanical and fracture behavior of perovskite lead-fre | abstract | unverified |
| C-010 | ASTM E1820, Standard Test Method for Measurement of Fracture Toughness | metadata | unverified |
| C-011 | B. Fyffe et al., Fracture toughness of snow: the influence of layered microstructure, J. M | abstract | confirmed |
| C-012 | J. F. Scott, Ferroelectrics go bananas, J. Phys.: Condens. Matter 20, 021001 (2008) | none | unverified |
| C-013 | F. Bouville et al., Strong, tough and stiff bioinspired ceramics from brittle constituents | metadata | unverified |
| C-014 | D. K. Pradhan et al., Materials for high-temperature digital electronics, Nat. Rev. Mater. | metadata | unverified |
| C-015 | Z. Peng et al., Microstructure and electrical properties in W/Nb co-doped Aurivillius phas | metadata | unverified |
| C-016 | A. Zeinedini, A novel fixture for mixed mode I/II/III fracture testing of brittle material | metadata | unverified |
| C-017 | F. Bouville, Strong and tough nacre-like aluminas: process-structure-performance relations | metadata | unverified |
| C-018 | R. M. Erb et al., Composites reinforced in three dimensions by using low magnetic fields,  | metadata | unverified |

## Appendix C: Limits of this review

- Reference 12 (the main baseline), references 7 and 11 beyond abstracts, references 10, 40, 46, 48-51 and 3 in full were not read; some hosts were blocked by the network policy or the publisher.
- References 1, 18, 19, 23, 26 and 40 were checked as records only [C-013 to C-018].
- ASTM E1820 text and Scott (2008) were not read; points resting on them are the reviewer's judgement.
- Specimen dimensions and raw data are not available; values read from figures carry the stated reading uncertainty.
- Phase 0-6 were run by one agent; Phase 7 by a separate one.
