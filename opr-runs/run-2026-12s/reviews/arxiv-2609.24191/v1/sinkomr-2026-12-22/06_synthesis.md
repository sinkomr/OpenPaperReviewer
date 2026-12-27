# Review of "Ultrahigh Thermal Conductivity in Isotopically Ultrapure Single-Crystal Diamond"

| | |
|---|---|
| Paper | arXiv:2609.24191v1 |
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

The paper reports a CVD diamond layer with about 2.4 ppm 13C and a room-temperature thermal conductivity of about 3100 W m^-1 K^-1 by time-domain thermoreflectance (TDTR). The composition and the approximate conductivity are supported. The inference that something beyond isotope scattering limits this layer, and that vacancies may be it, is not. The main reason: a conductivity no higher than in less enriched crystals is expected, and the gap to the quoted ~3500 is not much larger than the plotted uncertainty and depends on which calculation is used.

**In plain language.** The authors made heat-flow measurements on a diamond that contains almost only one kind of carbon atom. It conducts heat very well, about as well as earlier, less pure samples. The measurement is not precise enough to show that it conducts less well than it should. No test for the suggested defect was made.

## 2. What the paper establishes

- A layer of about 17 µm with a few ppm 13C (A-02, A-06), with measured impurities at or below about 1 ppm near the surface (A-08). The substrate level near natural abundance is a useful check on the SIMS scale.
- No lower 13C content was found for diamond in a limited search (A-07).
- A conductivity of about 3100 W m^-1 K^-1 (B-07) from six fits at three spot sizes and several frequencies, with no clear frequency dependence (B-08) and a layer thick enough for the measurement (B-04).
- It is well above natural diamond (C-01) and comparable to less enriched crystals (C-02). The gain from further enrichment has saturated (C-04). Isotope and measured-impurity scattering are not significant here (C-06).

## 3. Main problems

### 3.1 Critical

#### I-1: No resolved deficit, so the case for extra scattering and vacancies does not stand (C-03, C-05, C-07, C-10)

**Deficit (C-03, Major).** 3500 − 3100 = 400, against a plotted bar of about ±250 whose content is not stated (the whole bar is below 3500). The paper's Ref. 6 does give 3500 from first principles [C-011]. Another three-plus-four-phonon calculation gives about 2960 at 300 K for 0.07% 13C [C-008, read from a figure], so roughly 3000–3100 for isotopically pure diamond. It also lies below measured enriched crystals shown with it, so it does not settle the true value; it shows the expectation is uncertain at the level of the claimed gap.

**Extra scattering (C-05, Critical).** Equal conductivity at 0.04% and 0.00024% 13C is what isotope scattering predicts, since its effect is already small at the higher value (the paper's Fig. 4). Most literature samples there also lie below the paper's Callaway curve, so the shortfall is not specific to extreme purity. Measurement error, a lower intrinsic value than predicted, dislocations or surface damage are not excluded.

**Vacancies (C-07, Critical; C-10, Major).** No vacancy measurement is shown; the paper says SIMS does not quantify them. If the whole 400 gap were vacancy resistance, the irradiation coefficient [C-006] implies about 1.5×10^18 cm^-3 (about 9 ppm; 0.5–2.7×10^18 for κ of 2850–3350; zero against a 3000 prediction). This is an order-of-magnitude estimate: the coefficient assumes no defect recombination. The recommendation to attend to vacancies (C-10) rests on C-07 alone.

**What would resolve it.** κ(T) on this layer and a reference on one setup, with an uncertainty budget, and a vacancy-sensitive measurement.

## 4. Minor and cosmetic points

- A-04: the enriched-layer Raman peak is 1331.8 cm^-1 in Fig. 2a but 1332.25–1332.30 in Fig. 1b.
- A-05: a 3.0 cm^-1 linewidth cannot exclude point defects or dislocations.
- B-02: results of the two TDTR configurations are not shown.
- B-03: Ref. 17, a Raman study, is cited for the heat-diffusion model.
- B-09, B-10: the spot-size trend is within the error bars.
- B-11: "high quality" has no criterion; TBC units should be MW m^-2 K^-1.
- Methods: axes without units, unsigned ±10% legend, incomplete Fig. 4 caption.
- The text says both "lowest value reported" and "among the lowest".

## 6. References

Refs. 28, 29 and 14 support their use as far as their abstracts show [C-005, C-006, C-002]. Ref. 21 supports quasi-ballistic reduction at small spots, not its size here [C-012]. Ref. 17 does not support the model citation [C-007]. Ref. 6 gives the ~3500 value [C-011]; Ref. 27 could not be checked for it from its abstract [C-010].

## 7. Methods

TDTR with several spots and frequencies is a sound design, but has no stated uncertainty budget or reference sample. SIMS is convincing in shape and scale but undocumented. Raman absolute positions disagree. The comparison with literature and theory lacks a spread of predictions. No defect probe was used.

## 8. What would settle the open questions

1. (Resolves I-1) κ(T), about 80–400 K, on this layer and a reference of about 0.05% 13C, same setup, with an itemized uncertainty.
2. (Resolves I-1) Neutral-vacancy absorption or calibrated luminescence, or positron annihilation.
3. X-ray rocking curves and surface-damage characterization.
4. A TDTR parameter and sensitivity table, and per-setup results.
5. Calibrated Raman repeat; SIMS calibration details.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: 13C about 0.00024% | established |
| A-07: most isotopically purified to date | established |
| A-08: negligible other impurities | established |
| B-07: κ about 3100 | established |
| C-01: well above natural diamond | established |
| C-02: comparable to less enriched crystals | established |
| C-03: below ~3500 expected | established in part |
| C-05: additional scattering may exist | not established |
| C-07: vacancies may contribute | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample provenance and size | 1 | Supported | none | Medium |
| A-02 | SIMS depth of the enriched layer | 1 | Supported | none | High |
| A-03 | Raman estimate of layer thickness | 1 | Supported | none | Medium |
| A-04 | Raman peak position inside the layer | 1 | Partially Supported | Minor | High |
| A-05 | crystalline quality | 1 | Partially Supported | Minor | Medium |
| A-06 | 13C concentration | 2 | Supported | none | Medium |
| A-07 | lowest 13C to date | 2 | Supported | none | Medium |
| A-08 | chemical purity | 1 | Supported | none | Medium |
| B-01 | transducer conductivity | 1 | Supported | none | Low |
| B-02 | two TDTR configurations | 1 | Unsupported | Minor | High |
| B-03 | citation for the heat-diffusion model | 1 | Partially Supported | Cosmetic | High |
| B-04 | TDTR probes the enriched layer | 1 | Supported | none | High |
| B-05 | model captures the heat flow | 1 | Supported | none | Medium |
| B-06 | sensitivity to conductivity | 1 | Supported | none | Medium |
| B-07 | room-temperature conductivity | 2 | Supported | none | Medium |
| B-08 | no frequency dependence | 1 | Supported | none | High |
| B-09 | spot-size dependence | 1 | Partially Supported | Minor | High |
| B-10 | quasi-ballistic origin | 2 | Partially Supported | Minor | Medium |
| B-11 | interface conductance and surface quality | 1 | Unsupported | Minor | Medium |
| C-01 | above natural diamond | 1 | Supported | none | High |
| C-02 | comparable to less pure 12C diamond | 1 | Supported | none | High |
| C-03 | below the ideal-diamond expectation | 2 | Partially Supported | Major | Medium |
| C-04 | diminishing gain from enrichment | 2 | Supported | none | Medium |
| C-05 | additional scattering at extreme purity | 3 | Unsupported | Critical | Medium |
| C-06 | isotope and impurity scattering excluded | 1 | Supported | none | Medium |
| C-07 | vacancies as the source | 3 | Unsupported | Critical | Medium |
| C-08 | vacancies scatter strongly (theory) | 1 | Supported | none | Medium |
| C-09 | irradiation links vacancies to conductivity | 1 | Supported | none | Medium |
| C-10 | implication for further enhancement | 2 | Unsupported | Major | Medium |
| D-01 | diamond highest among natural materials | 1 | Supported | none | High |
| D-02 | isotope purification raises conductivity | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Inyushkin et al. (doi:10.1103/PhysRevB.97.144305) | abstract | confirmed |
| C-002 | Anthony et al. (doi:10.1103/PhysRevB.42.1104) | abstract | confirmed |
| C-004 | Olson et al. (doi:10.1103/PhysRevB.47.14850) | abstract | confirmed |
| C-005 | Katcho (doi:10.1103/PhysRevB.90.094117) | abstract | confirmed |
| C-006 | Burgemeister and Ammerlaan (doi:10.1103/PhysRevB.21.2499) | abstract | confirmed |
| C-007 | Behr et al. (doi:10.1063/1.110266) | abstract | confirmed |
| C-008 | Ravichandran and Broido (doi:10.1103/PhysRevB.98.085205) | full_text | confirmed |
| C-010 | Inyushkin et al. (doi:10.1063/5.0255049) | abstract | confirmed |
| C-011 | Zhou et al. (doi:10.1063/5.0238592) | full_text | confirmed |
| C-012 | Wilson and Cahill (doi:10.1063/1.4935987) | abstract | confirmed |
| C-013 | Jiang (arXiv:1807.01258) | full_text | confirmed |
| C-014 | Yamamoto et al. (arXiv:2604.07439) | full_text | confirmed |
| C-015 | Liu et al. (arXiv:2610.24988) | full_text | confirmed |

## Appendix C: Limits of this review

- Most sources were read as abstracts only. Full text of Ref. 27 was not reached; several publisher and repository hosts were blocked by the session's network settings.
- Core-checklist benchmark sources were not opened; no finding rests on them.
- The literature search for lower 13C values was not exhaustive.
- Figure values were read from plots. No raw data were available.
- The vacancy concentration typical of CVD diamond is recalled, not verified.
