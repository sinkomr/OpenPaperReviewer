# Review of "A static-core framework for the slump of an axisymmetric granular column"

| | |
|---|---|
| Paper | arXiv:2611.41275v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports collapses of quarter-cylinder columns of 5 mm glass beads on a rough base, with aspect ratio a from 0.25 to 21.5, and builds a geometric model on a static inner core. The observations largely stand: the three deposit shapes, the persistence of a static core for a below about 12, the height and radius scalings, the measured mass fractions with their parameter-free model, and the final potential-energy loss. The framework built on them is weaker than stated. The main reason is that the core angle θ2 ≃ 37° is computed from the deposit height (or flat-top radius), not measured on the core boundary. It rises from about 30° to above 40° with a in regime II, and so it cannot by itself explain the height plateau. The conical model also holds about 1.5 times the initial volume, and the field comparison of dissipation shows little beyond the shared mass factor. No finding is Critical; six are Major.

**In plain language.** The authors dropped columns of glass beads and measured the heaps that formed. The measurements look sound: a cone-shaped part in the middle stays put while the outside slides. Some of the explanations go further than the measurements: a key slope angle is worked out from the heap height it is then used to explain. The comparison with real landslides supports only a rough similarity in travel distance.

## 2. What the paper establishes

- Three deposit shapes with increasing a, with the finite-size caveat for the third (B-01).
- A static core at the base near the axis, visible in motion maps (C-01).
- H∞/R0 ≈ a then ≈ 0.79, and R∞/R0 ≈ 2.4 a^1/2, for these beads (B-03, B-05), with a compact E0 scaling (B-06).
- Flowing and exiting mass fractions, well described by expressions with no parameter fitted to them (E-01). This is a good result of the paper.
- A bulk flowing thickness of about 0.2 H∞ (E-03).
- The dissipated potential-energy fraction from 0.2 to nearly 1, closely matching eqs. (4.12)–(4.13) (F-01), and the rise of the defined ratio μeff from about 0.5 to 0.9 (F-05), with an empirical fit against I* (F-08).
- Laboratory runout scaling is consistent with field runout at the order-of-magnitude level (G-01).
- Sound practice shown in the paper: a measured repose angle and wall friction, a solid-fraction closure φ∞/φ0 = 0.99 ± 0.11, two independent data sets overlaid, stated limits of the model in regime I and of the field comparison, and algebra that was re-derived here and is consistent.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The static-core angle is inferred from the shape it is used to explain (C-02, C-03, D-01)

Table 2 defines θ2 as atan[H0/(R0 − Rc)] in regime I and atan(H∞/R0) in regime II. Neither is measured on the motion-map boundary; the red lines in Fig. 4 are drawn between geometric points. So "C = tan θ2" holds by definition in regime II (C-03), and "a_c = tan θ2" comes from one fit to the truncation-radius data, about four non-zero points (D-01). The angle is also not constant (C-02): in Fig. 5b it goes from about 30° at a = 0.8 to 38–44° at a = 4–10.

![Fig. 5b of the paper: the angles θ2 and θ1 against aspect ratio](figures/fig5b.png)

*What to look at: the orange stars (θ2 in regime II) rise from about 30° at a ≈ 0.8 to mostly 37–44° at larger a, while the dashed line marks arctan(0.7). From Fig. 5b of Le Pivert–Jolivet et al., arXiv:2611.41275v1; cropped.*

The plateau of H∞ and the existence of a core are not in question. What would resolve it: boundary slopes fitted to the motion maps for every run, against a and R0/d, and a prediction of H∞ and a_c from them.

A related Minor point: Lube et al. report an undisturbed cone of about 59° for other grains [C-001], which the paper does not discuss while calling its observation fully consistent with that work (C-04). The angle is therefore best read as specific to these beads and base, as the paper itself allows on p. 14.

#### I-2: The conical idealisation does not conserve volume (D-02, D-05)

The model treats the regime-II deposit as a cone "neglecting the slight curvature". With the paper's own H∞/R0 = 0.79 and R∞/R0 = 2.4 a^1/2, a quarter cone holds 0.79 × 2.4²/3 = 1.5 times the initial volume (D-05), while the measured solid fraction changes by 0.99 ± 0.11. The real profile is strongly concave. The a^1/2 exponent still follows for any fixed profile shape with H∞ ∝ R0, but the cone predicts a prefactor 14–17 % low (D-02), which p. 14 attributes partly to the non-conical shape. A measured shape factor would fix both.

#### I-3: The field comparison of dissipation is mostly the shared mass (G-04)

Fig. 10b plots M0 g H against M0 g (L² + H²)^1/2 over about 24 decades, so an approximately straight log–log trend is expected for any events. The ratio that carries information is 0.5–0.9 in the laboratory and 0.095–0.39 in the field (median 0.18, from Table 3), smallest for the largest events. The runout comparison survives at order of magnitude (G-01). A dimensionless comparison would settle what else transfers.

## 4. Minor and cosmetic points

- A-01: the cited gate-speed criterion, V ≥ 0.4 (gH0)^1/2 [C-005], is met at the stated mean speed of 0.6–0.8 m/s only up to H0 ≈ 23–41 cm; columns reach 60 cm and no test data are shown.
- A-02: axisymmetry and negligible wall confinement are stated, not shown.
- A-03: μw/tan θr = 0.42 does not by itself make wall friction negligible.
- B-02: the present R∞ lies about 20 % above the full-cylinder data at large a.
- B-04: the literature plateau values could not be checked; the paper also attributes an a^1/6 law to Lube et al.
- C-04: see I-1.
- D-03: with θ2 = 37°, D_model is 2.0, not 2.1.
- D-04 (cosmetic): 38.2° changes D_model by 5.7 % relative to 2.1.
- D-06: [3/(2 tan θr)]^1/2 = 1.84, not the model value.
- E-02: (Mf − Me)/Me is about 15 % at a = 3, and falls below 10 % only near a = 5.
- E-04: model h*/H0 is high by up to about 1.5 times in regime II.
- F-02: the Fig. 7a model lies 10–25 % below the data.
- F-03: the Fig. 7a curve matches a_c ≈ 0.74, not the captioned 0.7 (traced from the figure; medium confidence).
- F-04: in Fig. 9a the barycentre path is at least 30 % longer than the net displacement, not "a little".
- F-06: μeff = Ed/(M0 g ΔG) = ΔzG/ΔG, the sine of the barycentre's descent angle. Writing Ed = μeff M0 g ΔG is a definition with a coefficient varying from 0.47 to 0.9, so it does not show that friction sets the dissipation. The paper says μeff is a global estimate, not a local friction coefficient (p. 19). Varying base or bead friction at fixed a would test a frictional reading.
- F-07: several flowing-grain μeff values exceed 1, which the stated identity forbids.
- G-02: the exponent 0.56 lies outside the quoted 0.58–0.68.
- G-03: the field coefficient 0.1 comes from a linear fit dominated by two large events; the median is 0.18.
- Also: Table 1 limits give a ≤ 20, not 21.5; the stated 0.30 m tank height is half the tallest column (A-04); Fig. 6b shows error bars its caption says are omitted.
- F-08 is Supported as an empirical fit, but its largest I* (about 3) rest on a flowing "layer" of about one bead, and a is not separated from I*.

## 6. References

Lube et al. supports a static core but reports a very different angle (abstract read) [C-001]. Sarlin et al. supports the repose angle; its gate criterion does not cover the tallest columns [C-005]. Fischer et al. [C-003], Lajeunesse et al. 2006 [C-004], Cerbus et al. [C-007], Staron & Hinch [C-008] and Man et al. 2021b [C-006] support their uses, the first only partly (drum avalanches). Dade & Huppert's abstract gives an exponent 2/3; the quoted range was not seen [C-002]. Lajeunesse et al. 2004 and Legros 2002 could not be read [C-009, C-010]; all field numbers are taken from the paper's Table 3 and are unverified against Legros.

## 7. Methods

Side-wall imaging is a reasonable method and the static core is clearly seen, but wall influence is not demonstrated. The interface angle is never measured from the motion maps. Volume and barycentre reconstruction is algebraically sound; the flowing-grain values show unstated error. Run list, repeat spread, error-bar construction and fit uncertainties are missing. Large-a trends are mixed with R0/d and packing fraction. Data, movies and code are not attached to the arXiv version.

## 8. What would settle the open questions

1. Fit the core boundary on the motion maps for all runs (I-1).
2. Overlay the cone on measured profiles and give a shape factor (I-2).
3. Repeat some a values with a different base, bead friction and R0 (I-1, F-06).
4. Compare field and laboratory with a dimensionless ratio (I-3).
5. Release the run table, profiles and scripts; regenerate Fig. 7a.

No finding is Critical, so no experiment is marked as needed to resolve one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: three regimes | established |
| B-03: height laws | established |
| B-05: R∞ = 2.4 a^1/2 | established |
| C-01: static core | established |
| C-02: constant θ2 ≃ 37° | established in part |
| C-03: plateau explained by θ2 | established in part |
| D-01: a_c ≃ tan θ2 | established in part |
| D-02: runout law from the cone | established in part |
| E-01: mass fractions | established |
| F-01: dissipated fraction | established |
| F-05: μeff rises with a | established |
| F-08: μeff(I*) fit | established |
| G-01: field runout trend | established |
| G-04: useful reference for field events | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gate speed has no influence | 1 | Partially Supported | Minor | Medium |
| A-02 | Deposits stay axisymmetric despite two walls | 2 | Unsupported | Minor | Medium |
| A-03 | Wall friction expected to be small | 1 | Partially Supported | Minor | Medium |
| A-04 | Aspect ratio range | 1 | Supported |  | High |
| B-01 | Three deposit regimes | 1 | Supported |  | High |
| B-02 | Agreement with full-cylinder data | 2 | Partially Supported | Minor | High |
| B-03 | Height laws | 1 | Supported |  | High |
| B-04 | Literature plateau values | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Radius scaling | 1 | Supported |  | High |
| B-06 | Energy scaling | 1 | Supported |  | High |
| C-01 | A static core persists | 1 | Supported |  | High |
| C-02 | Nearly constant interface angle of 37° | 2 | Partially Supported | Major | High |
| C-03 | Height plateau explained by θ2 | 2 | Partially Supported | Major | High |
| C-04 | Consistent with earlier observations | 1 | Partially Supported | Minor | Medium |
| D-01 | Transition at a_c ≃ tan θ2 | 2 | Partially Supported | Major | High |
| D-02 | Square-root runout law from volume conservation | 2 | Partially Supported | Major | High |
| D-03 | D_model ≈ 2.1 from tan θ2 | 1 | Partially Supported | Minor | High |
| D-04 | Either mean angle changes D_model by under 5 % | 1 | Partially Supported | Cosmetic | High |
| D-05 | Curvature of the regime-II surface is slight | 2 | Contradicted | Major | High |
| D-06 | Prefactor written with the repose angle | 1 | Contradicted | Minor | High |
| D-07 | Regime-I runout with a smaller fitted a_c | 1 | Supported |  | High |
| D-08 | Outer-angle prediction in regime II | 1 | Supported |  | High |
| E-01 | Mass-fraction expressions match the data | 2 | Supported |  | High |
| E-02 | Flowing and exiting mass within 10 % for a ≳ 3 | 1 | Contradicted | Minor | High |
| E-03 | h* ≈ 0.2 H∞ | 1 | Supported |  | High |
| E-04 | Model h*/H0 close to data | 1 | Partially Supported | Minor | High |
| F-01 | Dissipated-energy fraction | 2 | Supported |  | High |
| F-02 | Barycentre-displacement model | 1 | Partially Supported | Minor | High |
| F-03 | Model curves drawn with a_c = 0.7 | 1 | Contradicted | Minor | Medium |
| F-04 | Net displacement a little smaller than path length | 1 | Contradicted | Minor | High |
| F-05 | μeff rises from 0.5 to 0.9 | 2 | Supported |  | High |
| F-06 | Dissipation set by frictional work | 2 | Unsupported | Minor | High |
| F-07 | Flowing-grain estimate agrees | 1 | Partially Supported | Minor | High |
| F-08 | μeff(I*) parametrisation | 2 | Supported |  | Medium |
| G-01 | Field runout follows the laboratory trend | 2 | Supported |  | Medium |
| G-02 | Area exponent consistent with Dade & Huppert | 1 | Partially Supported | Minor | Medium |
| G-03 | Field coefficient of 0.1 | 1 | Partially Supported | Minor | High |
| G-04 | Laboratory trends are a useful reference | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lube et al. 2004 | abstract | confirmed |
| C-002 | Dade & Huppert 1998 | abstract | confirmed |
| C-003 | Fischer et al. 2008 | abstract | confirmed |
| C-004 | Lajeunesse et al. 2006 | abstract | confirmed |
| C-005 | Sarlin et al. 2021 | full_text | confirmed |
| C-006 | Man et al. 2021b | full_text | confirmed |
| C-007 | Cerbus et al. 2024 | full_text | confirmed |
| C-008 | Staron & Hinch 2005 | full_text | confirmed |
| C-009 | Lajeunesse et al. 2004 | metadata | unverified |
| C-010 | Legros 2002 | metadata | unverified |
| C-011 | Man et al. 2021a | metadata | unverified |
| C-012 | Lajeunesse et al. 2005 | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary movies and data named in the paper are not on arXiv and were not seen.
- Lajeunesse et al. 2004 and 2005, Lube et al. 2004 (full text), Legros 2002 and Dade & Huppert (full text) were not read. Searches: OpenAlex, arXiv title search, and web search; hal.science, www.ipgp.fr and the EPJ site were refused by the session's network policy. The C-04 finding rests on the Lube abstract.
- Four full-text sources were read as arXiv copies and only in the relevant parts.
- Values read from plots carry the stated reading uncertainties; the Fig. 7a tracing has medium confidence.
