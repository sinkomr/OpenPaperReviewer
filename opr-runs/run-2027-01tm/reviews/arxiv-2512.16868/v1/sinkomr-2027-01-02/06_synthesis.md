# Review of "Wiedemann-Franz violation and thermal Hall effect in kagome metal TbCr6Ge6"

| | |
|---|---|
| Paper | arXiv:2512.16868v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports thermal and thermal Hall conductivity of the ferrimagnetic kagome metal TbCr6Ge6 from 0.5 to 20 K and compares them with electrical transport through the Lorenz ratio. What holds: a large, field-dependent heat conduction at 8 K, and a transverse thermal signal that changes sign near 3.3 K. What does not: that the low-temperature ratio below one is established as a property of the material, and that it shows charge-neutral carriers, or that the transverse data show Berry-curvature-carrying excitations. The most important reason is that extra neutral carriers can only add heat, so they cannot explain a longitudinal ratio below one, and a ratio of 0.2 where electron scattering is almost entirely elastic is what the WF law says should not happen, with no reference or calibration test shown. Several statements also disagree with the paper's own figures.

**In plain language.** Metals normally carry heat and electric current in a fixed proportion. The authors report that this proportion breaks down in one magnetic metal and suggest that exotic chargeless particles are responsible. The measurements are interesting, but the low-temperature breakdown has not been checked well enough. Extra chargeless carriers of some kind could explain the excess near 8 K, but which kind, and the exotic part of the proposal, have not been tested.

## 2. What the paper establishes

- Electrical transport: metallic resistivity of a few µΩ cm from 2 to 20 K (B-09), with a low-field magnetoresistance that grows toward the magnetic transition (B-01, B-03 in part).
- Susceptibility shows a transition near 10 K, consistent with earlier reports (A-02); lattice constants are reported (A-01).
- The transverse thermal conductivity changes sign smoothly near 3.3 K, followed in 0.1 K steps (D-01), and is non-monotonic in temperature (D-10). This is the cleanest new observation.
- Total heat conduction at 8 K is several times the electronic WF estimate and depends strongly on field (C-01, C-03, C-04, each in part).
- Methods done well: in-situ thermometer calibration in temperature and field is stated, the transverse pair is read differentially, and wide field and temperature ranges are covered with error bars.

## 3. Main problems

### 3.1 Critical

#### I-1: The low-temperature ratio below one is not established (C-05)

Fig. 3d gives Lxx/L0 = 0.47 at 2 K and about 0.2 at 0.5 K. At 2 K the resistivity is within 2% of its residual value (Fig. 2f), so scattering is essentially elastic, where the WF law is expected to hold [C-001]. Estimate (calculation): writing L/L0 = ρ/(ρ0 + r), with r the thermal-channel resistivity, a value of 0.47 needs r to exceed the inelastic electrical part (about 0.04 µΩ cm) by about 4 µΩ cm, some 100 times. Large downward violations are known where inelastic scattering dominates, in very clean WP2, which still obeys WF at 2 K [C-001]. Small-angle inelastic scattering could make r large, but it weakens on cooling, and the plotted ratio keeps falling. The two crystals used for κ and σ differ (F-01), no reference sample or calibration data are shown, and electrical data are plotted only down to 1.5 K.

What would resolve it: κ and σ on one crystal with shared contacts down to 0.5 K, a WF reference in the same setup, and published calibration and raw ΔT.

### 3.2 Major

#### I-2: The neutral-carrier reading is not demonstrated at low temperature, nor Berry curvature anywhere (C-07, E-01, E-05, D-06)

κ is a sum of non-negative terms, so neutral carriers raise L; dominant neutral carriers cannot give the longitudinal L below L0 from which the paper infers them. The excess near 8 K does imply neutral heat carriage if the data hold, which is the part of E-01 that survives, but phonons or ordinary magnons would serve. The spin-excitation inelastic channel (E-05) does not follow: the T³ range and the suppressed ratio barely overlap. A negative transverse ratio would point to a non-electronic term (D-06), but σxy is not shown. No magnon bands or κxy calculation supports a Berry-curvature origin; the paper says (p. 6) that identifying topological magnons needs further work, while the Abstract states the reading without that caveat.

What would resolve it: a validated low-temperature measurement, σxy, and measured magnons with a calculated κxy.

#### I-3: The transition-region "breakdown" rests on one temperature and on total conductivity (C-03, C-04, D-05, E-03)

Lxx/L0 is 2.6, 8.6 and 1.0 at 7.5, 8 and 10 K; there is no 9 K thermal point although ρ was measured there. Fig. 1e puts the low-field transition near 10.3 K, about 2 K above the peak (the resistivity kink is near 9 K). A ratio above one shows heat beyond the electronic estimate, which phonons or magnons ordinarily supply; it does not by itself show that electrons violate WF. The field dependence at 8 K does point to magnetism. The thermal Hall angle there, about 0.17 against an electrical angle near 0.04 (D-05), is notable and worth repeating. The first-observation statement (E-03) is Partially Supported for the same reasons; one search found no earlier report.

#### I-4: The ratios depend on two crystals and, for the transverse one, on data not shown (F-01, D-03)

The electrical and thermal crystals have different dimensions and no geometry uncertainty is given. No ρxy or σxy appears, so Lxy/L0 cannot be recomputed. The sign change of κxy itself stands (D-01).

#### I-5: Phonons are not ruled out (C-11)

Zero-field κ goes from about 5.6 to 17.5 W/(m K) between 10 and 20 K (Fig. 3b), leaving about 7 W/(m K) above the electronic estimate at 20 K. The Discussion calls phonon involvement relatively negligible and uses this to favour magnetic channels; the Results (p. 5) say electrons and phonons account for heat transport there. Fig. 3c shows the same excess as ratios above one.

![Lorenz ratios above 10 K in Fig. 3c sit above one](figures/fig3c.png)

*Look at the region IV points, which lie between 1 and 2 rather than at the dashed line. From Fig. 3c of Choi et al., arXiv:2512.16868v1; cropped.*

#### I-6: Magnetic control of the thermal response is shown only near the transition (E-02)

Strong field dependence appears at 7.5-8 K; no non-magnetic analogue was measured.

## 4. Minor and cosmetic points

- Above 10 K, Fig. 3c gives Lxx/L0 of 1.0-1.9, about 1.7 at 20 K, not "≈ 1" (C-09), and the transverse values in Fig. 4e are about 1.5-4 (E-04). The paper's electrons-plus-phonons account of this range allows it.
- Fits to points read from Fig. 2f support ρ ∝ T³ from about 3 to 8 K, but not clearly down to 1.5 K (B-07). The paper's ratios and resistivities give κ rising about as T^1.8-2.3 between 0.5 and 4 K, not T³ (C-10).
- No measurement assigns the heat carriers to the Cr or Tb layers (C-06).
- The Fig. 1d caption describes a maximum near 10 K; the curves have none (A-04). The text says the transition moves down with field; Fig. 1e rises above 0.35 T (A-05).
- The short-range-order assignments are not tested (A-06, A-07). Anisotropy is stated but only H∥c is shown (A-08). The moment angles could not be checked (A-03).
- Fig. 2b shows a dip where the caption says peak (B-02). At 2 K the magnetoresistance is not "strong" (B-01, Cosmetic). The resistivity model's parameters M0 and ρS are described more regularly than plotted (B-04, B-05), the fits are not shown (B-03), and T² and single-magnon assignments are unsupported (B-06, B-08).
- Field suppression of κ is seen only at 7.5-8 K (C-01, C-02). The 5-7 K ratio is 1.15-1.24, not one (C-08).
- |κxy| is largest at 8 K, not at the lowest temperatures (D-02). "Order unity" (D-04) and the map stripe (D-09) need σxy and more temperatures. The sign change shows competing terms, not necessarily two channels or two bands (D-07, D-08); the two-band magnon theory named in the contributions is absent.
- Ref. [38] does not resolve as printed (E-06); [13]/[39], [18]/[20] and [48]/[57] are duplicates. The transverse resolution is asserted without data (F-02). The flux metal is not named.

## 6. References

Refs [40], [41], [59] and [53] support their use; [8] in part. Refs [55] and [58] concern half-metals, and [56] an antiferromagnet below 0.6 K, so they support the power-law arguments only in part. Ref. [38] does not support as printed. Ref. [44] could not be read. Refs [34] and [35] were read as abstracts.

## 7. Methods

The main gaps are the two-crystal design, no shown calibration or reference test, sparse temperature sampling at the transition, unshown background and Hall data, and absent supplementary material. The cryogenic readout scheme and field-dependent calibration are reasonable as described.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) and (2).

1. κ and σ on one crystal with shared contacts, with a WF reference sample, down to 0.5 K.
2. Calibration curves, heater powers, raw ΔT for both field signs, and repeat cooldowns.
3. Dense thermal points from 7 to 11 K, including 9 K.
4. ρxy and σxy, and the numerical data behind Figs. 2-4.
5. A non-magnetic analogue to bound phonon and electronic terms.
6. Neutron-measured magnons and a calculated κxy before a Berry-curvature assignment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: WF breakdown across the transition | established in part |
| C-05: low-temperature suppression, about 0.2 | not established |
| D-01: sign change of low-field κxy | established |
| D-03: suppressed, sign-changing Lxy/L0 | established in part |
| D-10: κxy sign-changing and non-monotonic | established |
| E-01: neutral excitations with Berry-curvature response | established only in part: neutral heat near 8 K; not the Berry-curvature response |
| E-02: ferrimagnetism governs both responses | established in part |
| E-03: first large field-tunable WF departure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | Medium |
| A-02 | Ferrimagnetic transition | 1 | Supported | none | Medium |
| A-03 | Moment angles from neutron data | 1 | Cannot Evaluate | Minor | Low |
| A-04 | Susceptibility maximum | 1 | Contradicted | Minor | High |
| A-05 | Transition moves down with field | 1 | Partially Supported | Minor | High |
| A-06 | Short-range-ordered regime | 2 | Partially Supported | Minor | Medium |
| A-07 | Correlations above Tc | 2 | Unsupported | Minor | Medium |
| A-08 | Anisotropy of magnetization | 1 | Partially Supported | Minor | High |
| B-01 | Negative low-field magnetoresistance | 1 | Partially Supported | Cosmetic | High |
| B-02 | Sign of the subtracted peak | 1 | Contradicted | Minor | High |
| B-03 | Resistivity follows M squared | 1 | Partially Supported | Minor | Medium |
| B-04 | Crossover scale M0 | 1 | Partially Supported | Cosmetic | Medium |
| B-05 | Extremum of rho_S | 2 | Partially Supported | Minor | Medium |
| B-06 | T squared above 10 K | 2 | Unsupported | Minor | Medium |
| B-07 | T cubed below the transition | 2 | Partially Supported | Minor | Medium |
| B-08 | Single-magnon scattering | 2 | Unsupported | Minor | High |
| B-09 | Metallic from 2 to 20 K | 1 | Supported | none | High |
| C-01 | Low-field enhancement of kappa_xx | 2 | Partially Supported | Minor | Medium |
| C-02 | Suppression at high field | 1 | Partially Supported | Minor | High |
| C-03 | Wiedemann-Franz breakdown across the transition | 3 | Partially Supported | Major | Medium |
| C-04 | Peak at the critical point | 2 | Partially Supported | Major | Medium |
| C-05 | Low-temperature suppression of Lxx | 3 | Unsupported | Critical | Medium |
| C-06 | Freezing of heat carriers in both layers | 3 | Unsupported | Minor | High |
| C-07 | Neutral channels inferred from L below one | 3 | Unsupported | Major | High |
| C-08 | Region II near unity | 2 | Partially Supported | Minor | High |
| C-09 | Region IV at unity | 2 | Contradicted | Minor | High |
| C-10 | T cubed thermal conductivity | 2 | Contradicted | Minor | High |
| C-11 | Phonons negligible | 2 | Unsupported | Major | Medium |
| D-01 | Sign change of kappa_xy | 2 | Supported | none | Medium |
| D-02 | Where kappa_xy is largest | 1 | Partially Supported | Cosmetic | Medium |
| D-03 | Suppressed, sign-changing Lorenz ratio | 3 | Partially Supported | Major | Medium |
| D-04 | Transverse ratio near unity in region II | 2 | Partially Supported | Minor | Medium |
| D-05 | Maximum of Lxy at the transition | 3 | Partially Supported | Major | Medium |
| D-06 | Non-electronic channel dominates at low T | 3 | Unsupported | Major | Medium |
| D-07 | Two contributions of opposite sign | 2 | Partially Supported | Minor | Medium |
| D-08 | Two energy bands | 2 | Unsupported | Minor | High |
| D-09 | Stripe in the kappa_xy map | 2 | Partially Supported | Minor | Medium |
| D-10 | Non-monotonic, sign-changing kappa_xy | 2 | Supported | none | Medium |
| E-01 | Neutral excitations with Berry-curvature response | 3 | Partially Supported | Major | Medium |
| E-02 | Ferrimagnetism governs the thermal responses | 2 | Partially Supported | Major | Medium |
| E-03 | First observation of a field-tunable departure | 3 | Partially Supported | Major | Low |
| E-04 | Unity at high temperature and field | 2 | Contradicted | Minor | Medium |
| E-05 | T cubed and low Lorenz ratio imply spin excitations | 3 | Unsupported | Major | High |
| E-06 | Kagome-magnet literature | 1 | Partially Supported | Minor | High |
| F-01 | Conditions for the Lorenz ratios | 2 | Partially Supported | Major | High |
| F-02 | Transverse resolution | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jaoui et al., WP2 Wiedemann-Franz study | full_text | confirmed |
| C-002 | Furukawa 2000 | full_text | confirmed |
| C-003 | Akimoto et al. 2000 | full_text | confirmed |
| C-004 | Zhao et al. 2015 | full_text | confirmed |
| C-005 | Hirschberger et al. 2015 | full_text | confirmed |
| C-006 | Laurell and Fiete 2018 | full_text | confirmed |
| C-007 | Zhu et al. 2021 | full_text | confirmed |
| C-008 | Zhang et al. 2024 | full_text | confirmed |
| C-009 | Yao et al. 2025 | full_text | confirmed |
| C-010 | Yang et al. 2024 | abstract | confirmed |
| C-011 | Sugii et al. 2017 | full_text | confirmed |
| C-012 | Schobinger-Papamantellos et al. 1997 | metadata | unverified |
| C-013 | Romaka et al. 2024 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary information the paper refers to was not supplied and was not found.
- Values read from figures carry the reading uncertainties stated; the power-law exponents rest on digitized points.
- Ref. [44] was not read (no open copy found). Sources were read mostly as arXiv preprints; published versions were not opened.
- Most background references were checked for their record only.
- The remark that quadratic ferromagnetic magnons give ballistic κ ∝ T² is textbook knowledge not checked against a source here.
- The novelty check was a single web search.
- No person has checked this review.
