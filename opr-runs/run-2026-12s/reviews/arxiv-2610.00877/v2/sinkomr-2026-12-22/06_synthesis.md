# Review of "Complex Magnetic Phases and Unconventional Skyrmion Thermodynamics in Magnetically Intercalated Cr1+xTe2 Compounds"

| | |
|---|---|
| Paper | arXiv:2610.00877, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies Cr1.205Te2 crystals and reports a phase diagram, field-induced Néel skyrmions with thermal hysteresis, and an origin in disorder-induced local Dzyaloshinskii–Moriya interaction (DMI) balanced against anisotropy and dipolar energies. The measurements show ferromagnetism near 226 K with a perpendicular easy axis, Néel-like stripe walls at zero field, and bubble domains in an applied field whose size changes with field and temperature. The explanation is much weaker than the observations. No DMI or chirality is measured; Fig. 2(c) does not show what the text says about the zero-field-cooled curve; a zero-field susceptibility anomaly is assigned to a field-induced skyrmion regime; and the energy argument fails on the paper's own numbers.

**In plain language.** The microscope images do show small round magnetic domains that change with temperature and magnetic field. The paper's account of why they form is not demonstrated. Several statements about its own curves do not match the figures.

## 2. What the paper establishes

- An average lattice consistent across diffraction and imaging, with partially occupied intercalant sites in the refinement (A-02, A-04).
- Ferromagnetism with T_C near 226 K, an out-of-plane easy axis and about 1.9 µB per Cr (B-01, B-02, B-05, C-01).
- A second broad AC susceptibility anomaly near 170 K and a weak in-plane shoulder near 247 K, as observations (C-03, C-04).
- Stripe domains at zero field whose walls pass the standard tilt test for Néel character, with a clear zero-tilt null (D-01). This is a well-chosen test.
- Bubble domains under field that shrink and thin out as the field rises (D-10).
- Saturation magnetization rising on cooling, and a lamella thick enough relative to domain size that finite-thickness magnetostatics is needed (B-13, E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The local-DMI origin is not shown (E-07, A-01)

Only partial site occupancy is measured. No DMI is measured or calculated, and tilted Fresnel contrast does not give wall chirality [C-002], so "chiral" is itself not established. The structure was refined as centrosymmetric with no reported test for an acentric superstructure, yet the closest related study found one, with bulk DMI and Néel skyrmions, at δ ≈ 0.3 [C-001]. That study is cited for local DMI averaging to zero, and another cited experiment also reports global inversion breaking [C-007]. The best precedent for the paper's mechanism is its own ref. [38], which reports Néel skyrmions with local but not global inversion breaking in Fe3GaTe2 [C-010]; there the local displacements were imaged, which is not done here. Resolution: chirality-resolved imaging, a superstructure refinement and a DMI estimate.

### 3.2 Major

#### I-2: The anisotropy–dipolar argument fails on its own terms (B-10, B-11, B-12, B-14, E-01, E-02, E-04)

With Ms = 2.0 µB/Cr and µ0Hk = 7.5 T the paper's Ku ≈ 10⁶ J/m³ is about 21 times ½µ0Ms² ≈ 5×10⁴ J/m³, not comparable. The rise in the dipolar term on cooling is about 2% of Ku, so it cannot shift Keff appreciably. Hk above 7 T has no stated extraction, the plotted curves stop near 4 T (the Methods mention sweeps to 7 T, not shown), and the 200 K curve bends over near 1.5 T; Ku is not measured against temperature. The energy E = aR − bR² described on p. 13 has a maximum, and larger Ms moves it to smaller R; the Zeeman term has the wrong sign. Field-dependent size points to dipolar fields but does not exclude DMI: it is also seen for skyrmions with bulk DMI in a sister compound [C-001]. What survives: stray fields are likely one of the energies involved. A thickness series and a micromagnetic model with measured parameters would settle it.

#### I-3: The zero-field-cooled analysis does not match Fig. 2(c) or the LTEM (B-06, B-07, B-08, B-09)

The text says ZFC magnetization approaches nearly zero; the figure shows about 3.5 against 9.7 ×10⁻³ emu for FC. The splitting is about 0.34 at 200 K and 0.28 at 170 K (10⁻³ emu) and grows gradually below; this shows no distinct onset and no link to skyrmions. The text says skyrmions form during zero-field cooling, while its LTEM found only stripes in that protocol. Ordinary domain-wall pinning is not excluded. Coercivity versus temperature and ZFC/FC at several fields would settle it.

#### I-4: The 172 K anomaly and the phase diagram (C-05, C-06, C-07, D-05, F-02)

The anomaly was measured at zero DC field, where only stripes are imaged, while bubbles under 300 Oe already exist at 215 K. The peak is broad, not sharp. The bubble-size step is located only between 200 and 175 K. The cited earlier study of x = 0.202 crystals (preprint) reports T_C = 172 K and an in-plane cusp at 229 K [C-003]; the paper does not discuss this. Two separately ordering compositions or regions are therefore an untested alternative (hypothesis; it would be ruled out by composition mapping and reproducible single transitions on several crystals). Fig. 2(f) is a schematic combining zero-field and in-field boundaries.

#### I-5: Skyrmion topology is inferred, not shown (D-02)

The bubbles are clear, but no tilt series of the bubbles is shown, the tilt angle is not given, and chirality is not determined [C-002]. Néel-like walls are likely by analogy with the zero-field stripes.

#### I-6: Thermal hysteresis and history dependence (D-07, D-12)

The size difference between cooling and warming is clear at one temperature (200 K) in one cycle, with undefined error bars. The comparison between cooling from room temperature and after heating to 350 K has no data.

#### I-7: The general conclusion on intercalation lacks a comparison (F-04)

One composition is measured. The broader statement is plausible from the literature but is not demonstrated here.

## 4. Minor and cosmetic points

- Fig. 1(f) is a mirrored half-spectrum and does not say so (A-07).
- STM in-plane constant differs from b/2 by 3.7% with no uncertainty (A-05).
- "(100)" denotes the direction normal to the layers; the (100) plane of the stated cell is not the basal plane.
- Text gives 172 K and Fig. 2(d) 170 K for the resistivity kink (C-02).
- Introduction says skyrmions remain robust to electric and magnetic fields; the paper's own bubbles are removed by about 1600 Oe.
- Transport methods, sizing procedure, numbers of crystals and tilt angles are missing (D-03, D-04, D-06).
- Also minor: A-03, A-06, A-08, A-09, B-03, B-04, D-08, D-09, D-11, E-03, F-03.
- The lower end of the "100–215 K window" is only the lowest temperature imaged (E-05).
- Refs. [19–21], cited for local DMI that averages to zero, are not examples of it; [17, 18, 38] are the relevant ones (F-01).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[33] supports the tilt method but also limits it. [21] does not support its use for local DMI; [20] and [19] (abstracts) likewise. [38] (preprint) supports local-only inversion breaking. [17] and [18] (abstracts), [30], [31], [32] and [7] support their uses in part. [31] was read as the preprint; the published full text was not reachable. 37 of 38 references with DOIs matched their records on the first pass, and the remaining one matched once the correct DOI was used.

## 7. Methods

Sound: multiple structural probes; consistent T_C from three bulk probes; the zero-tilt Néel test; temperature and field series in LTEM. Gaps: no refinement statistics or superstructure test; undisclosed ARPES mirroring; no stated anisotropy extraction; bulk and LTEM conditions not matched; no chirality-sensitive imaging; no sizing or replication information; no data statement.

## 8. What would settle the open questions

The first three form the smallest set addressing the Critical finding.

1. Chirality-resolved imaging (for example 4D-STEM DPC or surface SPLEEM/NV) on many walls and bubbles.
2. Long-exposure SCXRD with acentric superstructure refinement, deposited CIF.
3. DMI estimate from DFT or measurement.
4. Composition mapping and magnetometry on several crystals, explaining the difference from [31].
5. AC χ and ρ at 300 Oe; ZFC/FC and coercivity versus field and temperature.
6. Ku(T) from torque or area method; thickness series and micromagnetic modelling.
7. Repeated LTEM thermal cycles with both histories, N, and defined uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-07: four magnetic phase regimes | established in part |
| D-02: field-cooled Néel skyrmions near 215 K | established in part |
| D-12: thermal hysteresis and coexistence with stripes | established in part |
| E-01: size and density governed by PMA–dipolar competition | established in part |
| E-07: textures originate from disorder-induced local DMI | not established |
| F-04: intercalation can reshape TMD magnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Globally centrosymmetric structure | 2 | Partially Supported | Major | Medium |
| A-02 | Partial occupancies | 1 | Supported | none | Medium |
| A-03 | Stoichiometry | 1 | Partially Supported | Minor | Medium |
| A-04 | SAED agrees with SCXRD | 1 | Supported | none | High |
| A-05 | STM in-plane constant | 1 | Partially Supported | Minor | High |
| A-06 | STM step height | 1 | Cannot Evaluate | Minor | High |
| A-07 | ARPES hole pockets | 1 | Partially Supported | Minor | High |
| A-08 | Resemblance to CrTe2 bands | 1 | Partially Supported | Minor | Medium |
| A-09 | Fermi-level shift from intercalation | 2 | Cannot Evaluate | Minor | High |
| B-01 | Out-of-plane easy axis | 1 | Supported | none | High |
| B-02 | Saturation moment | 1 | Supported | none | Medium |
| B-03 | Coercive field | 1 | Cannot Evaluate | Minor | High |
| B-04 | Itinerant origin of reduced moment | 2 | Unsupported | Minor | Medium |
| B-05 | Curie temperature | 1 | Supported | none | High |
| B-06 | ZFC approaches zero | 1 | Contradicted | Major | High |
| B-07 | Compensated metastable state | 2 | Unsupported | Major | High |
| B-08 | Bifurcation onset at 170 K | 2 | Partially Supported | Major | Medium |
| B-09 | Skyrmions formed on zero-field cooling | 2 | Contradicted | Major | High |
| B-10 | Anisotropy field above 7 T | 2 | Unsupported | Major | Medium |
| B-11 | Ku independent of temperature | 2 | Unsupported | Major | High |
| B-12 | Anisotropy comparable to dipolar energy | 2 | Contradicted | Major | High |
| B-13 | Ms growth and 70% dipolar increase | 1 | Supported | none | Medium |
| B-14 | Keff reduction drives balance | 2 | Unsupported | Major | High |
| C-01 | Resistivity slope change at T_C | 1 | Supported | none | High |
| C-02 | Resistivity kink at 172 K | 1 | Partially Supported | Minor | Medium |
| C-03 | IP susceptibility knee at 247 K | 1 | Supported | none | Medium |
| C-04 | Second OOP anomaly at 172 K | 1 | Supported | none | High |
| C-05 | Sharp transition to modulated texture | 2 | Contradicted | Major | Medium |
| C-06 | 172 K marks skyrmion-bubble onset | 2 | Contradicted | Major | High |
| C-07 | Four magnetic phase regimes | 2 | Partially Supported | Major | Medium |
| D-01 | Néel-type stripe walls at zero field | 2 | Supported | none | High |
| D-02 | Field-cooled Néel skyrmions near 215 K | 2 | Partially Supported | Major | Medium |
| D-03 | Initial diameter 180 nm | 1 | Partially Supported | Minor | Medium |
| D-04 | Growth and dilution on cooling | 1 | Partially Supported | Minor | Medium |
| D-05 | Expansion onset at 175 K | 2 | Unsupported | Major | High |
| D-06 | Irreversibility on warming | 2 | Partially Supported | Minor | Medium |
| D-07 | Dependence on heating to 350 K | 2 | Unsupported | Major | High |
| D-08 | Heating resets disorder | 2 | Unsupported | Minor | Medium |
| D-09 | Hysteresis needs more than DMI | 2 | Unsupported | Minor | Medium |
| D-10 | Field evolution at 170 K | 1 | Supported | none | Medium |
| D-11 | Stripes return at zero field | 1 | Unsupported | Minor | High |
| D-12 | Thermal hysteresis and coexistence | 2 | Partially Supported | Major | Medium |
| E-01 | PMA–dipolar competition governs size and density | 2 | Partially Supported | Major | Medium |
| E-02 | Energy argument for expansion | 2 | Contradicted | Major | High |
| E-03 | Field shrinks bubbles | 1 | Partially Supported | Minor | High |
| E-04 | Unlike bulk-DMI skyrmions | 2 | Unsupported | Major | Medium |
| E-05 | Finite 100–215 K window | 2 | Unsupported | Minor | High |
| E-06 | Thickness comparable to size | 1 | Supported | none | Medium |
| E-07 | Origin in disorder-induced local DMI | 3 | Unsupported | Critical | Medium |
| F-01 | Local DMI precedent from refs 17–21 | 2 | Partially Supported | Minor | Medium |
| F-02 | In-plane fluctuation consistent with prior work | 2 | Partially Supported | Major | Medium |
| F-03 | ZFC–FC splitting from domains | 1 | Partially Supported | Minor | Medium |
| F-04 | Intercalation reshapes magnetism | 1 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Saha et al., Nat. Commun. 13, 3965 (2022) | full_text | confirmed |
| C-002 | McVitie et al., Sci. Rep. 8, 5703 (2018) | full_text | confirmed |
| C-003 | Conner et al., arXiv:2411.13721v2 | full_text | confirmed |
| C-004 | Bigi et al., Nat. Commun. 16, 4495 (2025) | full_text | corrected |
| C-005 | Yi et al., 2D Mater. 4, 011005 (2017) | full_text | confirmed |
| C-006 | Zhang et al., Nat. Commun. 12, 2492 (2021) | full_text | confirmed |
| C-007 | Chakraborty et al., Adv. Mater. 34, 2108637 (2022) | abstract | confirmed |
| C-008 | Cui et al., Nano Lett. 24, 7358 (2024) | abstract | confirmed |
| C-009 | Büttner, Lemesh and Beach, Sci. Rep. 8, 4464 (2018) | full_text | confirmed |
| C-010 | Lee et al., ACS Nano 19, 28702 (2025), read as arXiv:2507.23068v1 | full_text | confirmed |
| C-011 | Wang et al., Phys. Rev. B 111, 054417 (2025) | abstract | confirmed |
| C-012 | Hayami, Lin and Batista, Phys. Rev. B 93, 184413 (2016) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material was supplied: simulated SAED and ARPES, STM step heights, Figs. S4 and S5.
- Published version of [31] not reached; [18] and [19] read as abstracts only; most background references checked for record only.
- Plot values were read from rendered panels; uncertainties are reading estimates.
- Raw data were not available. The mirroring finding rests on the images embedded in the arXiv PDF.
- Checklist items P-28 and P-29 are unverified judgement with no cited benchmark.
