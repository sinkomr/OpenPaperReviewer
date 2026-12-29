# Review of "Tailored VxOy Metal–Insulator-Transition Oxides for Temperature-Triggered Smart Insulation in Superconducting Coils"

| | |
|---|---|
| Paper | arXiv:2610.16581v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper asks whether vanadium oxides can make a turn-to-turn layer that insulates a superconducting coil until a hot spot warms it. It reports synthesis, resistance, heat-capacity and first simulation results. Much of the exploratory work stands: V2O3–epoxy composites mostly switch near 141–155 K, the redox route gave mixed phases, and the V3O7 route gave material far too resistive to use. The central new result does not stand. The paper reports a multi-phase powder with an "effective transition near 127 K", but the only 127 K mark in its figures is a star on a threshold line that no curve crosses there (I-1). Several other statements are not supported by the figures or have no data: the range of the hysteresis, field and cycling robustness, the V8O15 fraction, the cp comparison and the current sharing.

**In plain language.** The authors want a material that switches from blocking to carrying current when part of a magnet overheats. The known material switches at too high a temperature, and they report lowering that temperature. The graphs shown do not demonstrate the lowering. The other results are useful first steps, but several need the missing data.

## 2. What the paper establishes

- V2O3 is the known coil-tested MIT oxide (A-01, limited search), and the imported vanadium-oxide transition temperatures and doping behaviour are correct where checked (A-04, A-05).
- The TGA route gives multi-phase powders with repeatable mass plateaus (B-02, B-03); the hydrothermal product is V3O7·H2O (B-05).
- V3O7, hydrated or annealed, was far too resistive for this use as made (E-01).
- No further cp anomaly is visible down to 4 K (F-05).
- The simulated terminal resistance rises as stated (G-02).
- Narrower forms also stand: most V2O3–epoxy specimens keep a transition (C-01); all three samples measured both ways read higher on warming over part of the range (D-06); the measured cp has a sensible magnitude (F-04); a coupled coil model runs (G-01).

Good practice visible in the paper: the abandoned route and the non-converging runs are reported; suspect Stycast samples are excluded with the reason; sweep direction is assigned from the measured dT/dt; the limits of the 3-turn simulation are stated.

## 3. Main problems

### 3.1 Critical

#### I-1: The 127 K lowered transition is not shown (D-02, D-03, D-04)

*From the paper's data.* In Fig. 11 a star labelled 127 K sits on the "metal-like limit" line (about 30 Ω). Read from the figure at 400 dpi, no curve passes through it. The closest, labelled "1.5:1 wt, grinded, air curing V2O3-x", is at about 90 Ω at 127 K and crosses the line near 143 K. It rises smoothly, with no step. The text assigns 127 K to a different material, a V6O13/VO2/V3O7/V2O3 mixture, in a figure whose caption says it shows V2O3–epoxy composites. None of those phases is known here to switch near 127 K (V6O13 155 K [C-003]). In Fig. 12 the one TGA specimen with a step (#37) has it at about 145–170 K, where V2O3 switches. The claim that changing stoichiometry moved the transition rests on this value (D-03), and the "20–25 further samples" come with no data (D-04).

*Hypothesis.* The number may be a threshold crossing of a data set that is not plotted. That would still not be a transition temperature: it moves with filler loading and contact resistance. It would be falsified if the named batch's own R(T) showed a maximum in |d ln R/dT| near 127 K.

*What would resolve it.* R(T) of the named batch in both directions, its XRPD fractions, and the definition of "effective transition temperature".

![Fig. 11 of the paper, cropped, showing the 127 K star with no curve through it](figures/fig11_127K.png)

*What to look at. The star on the dashed line at 127 K; the orange curve passes well above it. From Fig. 11 of Ortino et al., arXiv:2610.16581v1; cropped from the page, nothing else changed.*

### 3.2 Major

#### I-2: The temperature window and the next targets conflict with the paper's own model (A-07, H-01)

§4.3 reports that with a transition at 50 K, above the current-sharing temperature of about 37 K, the layer opens only locally and the hot spot rises to 146–201 K, against about 124 K with a transition at 25 K, and concludes that the transition must lie below the current-sharing temperature. §5 still gives 30–70 K as the window and names V8O15 (65–70 K) as the main stoichiometric target. On the paper's own case the window is about 30–37 K, and V8O15 lies outside it. The case is one operating point, from an unpublished model, so the conflict is with the paper's statements and not an independent result. Doped V2O3 has a smaller jump, not tested against the stated 10^5 contrast.

#### I-3: The V2O3–epoxy reference is less uniform than stated, and its limit is loose (C-01, C-02)

Five of seven curves in Fig. 11 step at 141–155 K. Of the other two, one has no transition at all and one (V2O3-x) no step; also, room-temperature resistances span about 0.25–230 Ω. The acceptance line corresponds to 3 Ω m on the figure's axis, or 7.5 Ω m from the stated geometry, 30–75 times above the paper's metallic target of 0.1 Ω m. A room-temperature criterion also passes a specimen that never switches.

#### I-4: Binder, cycling and field robustness have no data (C-03, C-04, C-05)

Fig. 11 does not vary the binder. No cycling curves or cycle count are given. No described set-up reaches 15 T (ENEA: 2 T). These three statements carry "robust" and are repeated in the conclusions.

#### I-5: The V8O15 fraction above 50% is not shown (B-04)

No figure or table contains V8O15, and §2.3 says it typically appears as a minor fraction. A powder mostly V8O15 would be the key specimen of the study; its pattern and R(T) are needed.

#### I-6: Hysteresis range is not the same in all samples, and lag is not excluded (D-06, D-07)

All three samples measured both ways read higher on warming somewhere, but not over the stated ∼140–250 K: #40 splits at about 100–155 K and above 245 K and coincides between about 160 and 240 K. #29 splits widely only against its first cooling sweep. #37 has the clearest repeated loop, around a V2O3-like step at 145–170 K. Thermal lag is dismissed without a rate or dwell test.

![Fig. 12 of the paper](figures/fig12_hysteresis.png)

*What to look at. Brown (#40): two lines near 100–155 K, one line near 160–240 K; purple (#37) has a loop near 160 K. From Fig. 12 of Ortino et al., arXiv:2610.16581v1; reproduced from the page, nothing else changed.*

#### I-7: The factor-of-100 heat-capacity comparison is not shown (F-04)

The literature input said to differ by "close to two orders of magnitude" is never plotted. *Hypothesis:* its source is titled as electronic specific heat [C-011, not read], so an electronic part may have been used as the total, or molar and per-gram units mixed (factor 150). Overlaying the input curve on Fig. 14 would decide this.

#### I-8: Current sharing is not quantified (G-01)

Fig. 15 shows current density in the insulation segments at most about 4×10² A/m² against 10⁵–10⁸ A/m² in the conductor. Areas differ, so this is not a current ratio, but no layer current and no run with the layer held insulating are given. The temperature also falls from 12 to 10.7 K before the trigger. The stated limits (virtual material, raised inductance) do not cover these points.

#### I-9: The response time and what follows from it are asserted (A-08, H-02)

No "interface-scale modelling" appears. The 0.5–2 s, and the conclusion that HTS quench dynamics match the layer, rest on it.

#### I-10: The refined-model targets are unpublished (G-04)

The 10^5 contrast and the transition below current sharing are listed among the main results, with no figure or inputs.

## 4. Minor and cosmetic points

- A-02: several curves in Fig. 2 show no step at 150–170 K; the CERN curve steps near 185 K.
- A-03: [16]–[19] lack titles; their values could not be traced.
- A-06: [24], [25] concern vanadium oxides, not Al:ZnO or PYCCO.
- A-09, A-10: LTS exclusion needs the response time; resistivity targets need a thickness.
- B-01: Fig. 5 goes to 1000 °C, not "not extended above 700 °C".
- B-06, D-01: patterns not shown.
- C-06: in the matched pair of Fig. 11, ground powder has the lower resistance, opposite to the text.
- C-07, C-08: curing-atmosphere and epoxy-penalty statements lack data.
- C-10: the contrast of "about 300" fits only the 1.5:1 V2O3-x specimen of Fig. 11; five other composites change by 3×10^6 to 2×10^7. The sentence should name the specimen.
- C-09: room-temperature values are compared with the insulating target; Stycast fails the metallic one by about 2×10⁵.
- D-05: #37 also has a distinct step at 145–170 K, as residual V2O3 would give.
- E-02: in-plane pellets cannot be compared in ohms with sandwiches.
- E-03: Fig. 13 does not show hundreds of kΩ at room temperature for all pellets.
- E-04: [30] could not be read.
- F-01: coupling is not a thermal-conductivity measurement.
- F-02: relaxation points 5 K apart do not capture the latent heat. V2O3 has about 1650 J/mol, 11 J/g [C-002]; spread over 10 K that is about 1.1 J/g K, more than twice the plotted 0.4 J/g K. It belongs in the model input.
- F-03: cp rises as about T^2.0–2.3, not T^3.
- G-03: the temperature at 2 s is 1.7 K above the start (cosmetic).
- No uncertainties, data statement or code statement.

## 6. References

[4] and [15] support their use. [32] supports it in part (abstract: it reports suppression of the insulating phase by Ti, not the Cr or oxygen-excess behaviour). [24] does not support the Al:ZnO/PYCCO sentence; [25] could not be read in full and its abstract suggests the same. [30] and [37] could not be read. [20] and [21] were read at abstract level. [16]–[19] could not be identified. All identified records matched; no notices were found.

## 7. Methods

Sound: synchrotron XRPD with Rietveld, open reporting of multi-phase results, both sweep directions plotted, calorimetry coupling reported, simulation limits stated. Gaps: no definition of transition temperature; no replicates; no rate test or stated readout ceiling; phase fractions not tied to the measured specimens; latent heat not treated; no energy balance or reference run; no uncertainties or data.

## 8. What would settle the open questions

The first two are the smallest set that resolves the Critical finding.

1. R(T), both directions, of the batch behind 127 K, with the criterion stated.
2. XRPD fractions of that batch, #29, #37 and the V8O15-rich batches.
3. Replicate V2O3–epoxy specimens; binder, cycling and 15 T data.
4. Loops at two sweep rates.
5. DSC of V2O3, and the model cp input plotted against Fig. 14.
6. Layer current and a no-bypass run in the simulation; the refined-model results.
7. Hot-spot temperature against transition temperature at several operating points.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: V2O3 only MIT compound tested in a coil | established |
| A-07: 30–70 K window | established in part |
| D-02: 127 K effective transition | not established |
| D-03: stoichiometry moved the transition | not established |
| E-01: V3O7 too resistive | established |
| C-01: V2O3–epoxy robust reference | established in part |
| C-02: acceptance criterion | established in part |
| D-06: reproducible hysteresis | established in part |
| F-04: cp corrects model input by ~100 | established in part |
| G-01: model reproduces current sharing | established in part |
| H-01: doped V2O3 and V8O15 next targets | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | V2O3 is the only MIT compound tested in a coil | 1 | Supported | none | Medium |
| A-02 | All literature V2O3 curves switch at 150–170 K | 1 | Contradicted | Minor | High |
| A-03 | Coil V2O3 layers switch by 10^5–10^6 with 20 K hysteresis | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Magnéli-phase transition temperatures | 1 | Supported | none | High |
| A-05 | Doping and oxygen excess shift the V2O3 transition | 1 | Supported | none | Medium |
| A-06 | Al:ZnO and PYCCO are tunable MIT compounds | 1 | Unsupported | Minor | Medium |
| A-07 | REBCO window of 30–70 K | 2 | Partially Supported | Major | Medium |
| A-08 | MIT response time 0.5–2 s | 2 | Unsupported | Major | High |
| A-09 | LTS self-protection appears excluded | 2 | Partially Supported | Minor | Medium |
| A-10 | Resistivity targets for an SI layer | 2 | Unsupported | Minor | Medium |
| A-11 | Smart insulation could combine both coil concepts | 1 | Supported | none | Medium |
| B-01 | Reactions confined to 310–700 °C | 1 | Contradicted | Minor | High |
| B-02 | Repeated runs give reproducible plateaus | 1 | Supported | none | Medium |
| B-03 | TGA route gives multi-phase powders | 1 | Supported | none | Medium |
| B-04 | V8O15 fraction raised above 50% | 2 | Unsupported | Major | High |
| B-05 | Hydrothermal product is the hydrate V3O7·H2O | 1 | Supported | none | Medium |
| B-06 | Annealing gives anhydrous V3O7 with V2O5 | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | V2O3–epoxy provides a robust reference | 2 | Partially Supported | Major | High |
| C-02 | Metal-like acceptance limit | 2 | Partially Supported | Major | High |
| C-03 | Transition temperature independent of binder | 2 | Unsupported | Major | High |
| C-04 | No degradation on cycling | 2 | Unsupported | Major | High |
| C-05 | No field effect up to 15 T | 2 | Unsupported | Major | High |
| C-06 | Finer grinding raised resistance | 1 | Contradicted | Minor | High |
| C-07 | Curing atmosphere has no major effect | 1 | Unsupported | Minor | High |
| C-08 | Epoxy raises warm resistivity by 100–1000 | 1 | Unsupported | Minor | Medium |
| C-09 | Stycast composite is well above target | 1 | Contradicted | Minor | High |
| C-10 | Measured composite contrast only about 300 | 2 | Partially Supported | Minor | Medium |
| D-01 | Composition of first TGA batch | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Effective transition near 127 K | 2 | Unsupported | Critical | High |
| D-03 | Stoichiometry moved the transition | 2 | Unsupported | Critical | High |
| D-04 | Further samples confirmed the trend | 2 | Unsupported | Major | High |
| D-05 | TGA samples show a broad transition | 1 | Partially Supported | Minor | High |
| D-06 | Reproducible thermal hysteresis | 2 | Partially Supported | Major | Medium |
| D-07 | The loop is intrinsic | 2 | Unsupported | Major | Medium |
| E-01 | V3O7 far too resistive, no usable transition | 1 | Supported | none | Medium |
| E-02 | V3O7 is 10–1000 times more resistive than TGA samples | 1 | Partially Supported | Minor | High |
| E-03 | Bare pellets showed hundreds of kΩ at room temperature | 1 | Contradicted | Minor | High |
| E-04 | The 5 K anomaly of V3O7 is Néel ordering | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | Coupling step shows electronic thermal conductivity | 2 | Unsupported | Minor | Medium |
| F-02 | cp anomaly is only about 5% | 2 | Unsupported | Minor | Medium |
| F-03 | cp follows T^3 below the transition | 1 | Contradicted | Minor | High |
| F-04 | Measured cp corrects model input by about 100 | 2 | Partially Supported | Major | Medium |
| F-05 | No further anomaly down to 4 K | 1 | Supported | none | Medium |
| G-01 | First model reproduces current sharing | 2 | Partially Supported | Major | Medium |
| G-02 | Terminal resistance rises nine orders | 1 | Supported | none | Medium |
| G-03 | Coil returns to within a kelvin by 2 s | 1 | Contradicted | Cosmetic | Medium |
| G-04 | Refined model: contrast 10^5 and TMIT below Tcs protect the coil | 2 | Cannot Evaluate | Major | High |
| H-01 | Doped V2O3 and V8O15 are the next targets | 1 | Partially Supported | Major | Medium |
| H-02 | HTS quench dynamics match the MIT layer response | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. Fisher, J. Genossar and G. M. Reisner, Systematics in the metal-insulator transition temperatures in vanadium oxides, Solid State Communications 226, 29 (2016) | full_text | confirmed |
| C-002 | T. Bar and B. Bansal, Absolute calibration of the latent heat of transition using differential thermal analysis (arXiv 2021) | full_text | confirmed |
| C-003 | P. Hu et al., Vanadium Oxide: Phase Diagrams, Structures, Synthesis, and Applications, Chemical Reviews 123, 4353 (2023) | full_text | confirmed |
| C-004 | M. Ortino, N. Bykovskiy, X. Sarasola, P. Bruzzone et al., Numerical Analysis of Non-Insulated DEMO TF Coils, IEEE Trans. Appl. Supercond. (2025) | full_text | confirmed |
| C-005 | D. B. McWhan et al., Metal-Insulator Transitions in Pure and Doped V2O3, Phys. Rev. B 7, 1920 (1973) | abstract | corrected |
| C-007 | M. Bonura, G. Bovone, P. Cayado and C. Senatore, Contact Resistance Between REBCO Coated Conductors in the Presence of a V2O3 Inter-Layer, IEEE Trans. Appl. Supercond. 33 (2023) | abstract | confirmed |
| C-008 | Z. Yang et al., Vanadium oxide coatings to self-regulate current sharing in high-temperature superconducting cables and magnets, J. Appl. Phys. 128, 055105 (2020) | abstract | confirmed |
| C-010 | A. L. Pergament et al., On the Problem of Metal-Insulator Transitions in Vanadium Oxides, ISRN Condensed Matter Physics 2013, 960627 | abstract | confirmed |
| C-011 | V. I. Surikov et al., Electronic Specific Heat of Vanadium Compounds at Low Temperatures, Russian Physics Journal 64, 376 (2021) | metadata | unverified |
| C-012 | C. Li et al., Crystal growth and anisotropic magnetic properties of V3O7, J. Solid State Chem. 182, 3222 (2009) | metadata | unverified |

## Appendix C: Limits of this review

- [16]–[19], [22], [23] and [38] were not identified or not read; [1]–[3] and [27] were not checked. [39] is unpublished.
- [30] and [37] were not read after the searches listed in `04_references/`.
- Publisher and repository hosts refused by this environment's network policy left [21], [20], [25] at abstract level.
- Values read from plots carry the stated reading uncertainty; no raw data are available. The paper has no supplementary material.
- Items marked reviewer judgement in the checklist have no verified benchmark.
- No person has checked this review.
