# Review of "Thermal transport and low-temperature specific heat in 4Hb-TaS2"

| | |
|---|---|
| Paper | arXiv:2606.30874v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports specific heat and thermal conductivity of 4Hb-TaS2 and argues for a nodeless gap, a small residual density of states that carries no heat, a low-temperature upturn of nuclear origin, and a field response that is multigap-like for H∥c and faster in-plane. The data support a predominantly fully gapped superconductor, small residual terms in both probes, and a clearly faster recovery of conduction for in-plane fields. Several statements go further than the figures. The upturn is described as only weakly field dependent although Fig. 1 shows it growing several-fold. The zero-field linear term in κ is called vanishing without a printed bound, and free fits of the plotted data allow values at the level of the earlier non-zero report. The H∥c recovery, called rapid and consistent with that report, is slower than linear and about half of the reported value at mid-field.

**In plain language.** The authors cooled crystals of a layered superconductor and measured how much heat they store and how well they carry it. The results fit a material with no "holes" in its superconducting gap, with a few leftover electrons whose status is uncertain. Some stronger statements in the text do not match the plotted data.

## 2. What the paper establishes

- The specific heat is compatible with a fully gapped state and disfavours a dominant line-node gap (B-01); a gap of about 0.45 meV agrees with an earlier report (B-04), and the normal-state coefficients agree with other work (B-05).
- There is a large upturn at low temperature (B-07) with no matching feature in κ down to about 0.1 K, so it is not carried by mobile excitations (B-12).
- The thermal-conductivity curves are smooth and dense enough to be refitted independently; the finite-field electronic coefficients in Fig. 3a are approximately reproduced. Any zero-field linear term is small (C-04, narrowed). The sub-cubic phonon term is soundly attributed to the mean free path (C-02).
- Heat conduction recovers much faster with in-plane field than with H∥c on the reduced field scale (C-13, C-08), and this needs more than gap magnitudes to explain (C-14).
- The setup and samples of the specific heat are stated (A-01, A-02), and the cited statements from earlier work in the introduction are accurate (D-01, D-02, D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The anomaly is not weakly field dependent (B-08)

The text (p. 2) and abstract say the upturn evolves only weakly with field, and use this to support a nuclear origin. In Fig. 1c at 0.30 K, C_e/T is 3.1, 12.4, 16.7, 19.3 and 21.7 mJ/K² mol at 0, 2, 4, 6 and 8 T. After removing the flat part seen at 0.6-0.7 K, the anomaly grows about 4-fold by 2 T and 7-fold by 8 T. The unsubtracted data at about 0.2 K (Fig. 1b) rise about 5-fold from 0 to 6 T. For H∥c the change is smaller only at the lowest point, 0.10 K (about 1.6-fold to 6 T, 2.6-fold to 14 T), where it is compatible with quadrupole plus Zeeman splitting of Ta; at 0.15 K it is already more than two-fold by 6 T and about five-fold by 14 T. What would resolve it: a plot of anomaly against field at fixed temperature for both crystals, and a statement that matches it.

![Total specific heat for in-plane fields](figures/fig1b_total_C.png)

*Compare the zero-field (blue) points near 0.2 K with those at 2-6 T. From Fig. 1b of Gillig et al., arXiv:2606.30874; embedded figure image, unchanged.*

### 3.2 Major

#### I-2: Origin of the upturn not demonstrated (B-09, B-10, B-11)

A Ta nuclear contribution must be there, but it is not shown to be the whole anomaly. No quadrupole coupling is printed; the zero-field data suggest the Zeeman term is comparable to the quadrupole term above about 8 T, so dominance of the latter is not shown. The calculation said to reproduce the temperature dependence is in supplementary material that was not available. The zero-field points at 0.1-0.2 K fall faster than T⁻², which a nuclear tail cannot do; only a few points carry this. Local moments and calorimetric relaxation effects are not addressed. Resolve with a fit on log-log axes, parameters, molar basis and relaxation data.

#### I-3: Residual specific-heat term and where it lives (B-02, B-06)

γ_r/γ ≈ 0.1 is read from underneath the upturn with no fit shown. Refits of the digitized zero-field curve give anything from none to about 0.16, depending on range and upturn model. The superconducting volume fraction is not measured (Sec. II.A only says Se was added to raise it). Two other reports give about 0.05 and 0.26 of γ_n [C-002, C-001]; neither is compared. Resolve with stated fits, lower temperatures and a volume-fraction measurement.

#### I-4: "Vanishing" linear term and the contrast with the earlier report (C-04, C-05, C-06, D-04)

No α(0), uncertainty or bound is printed. Free fits of κ/T = α + ηT^(λ−1) to the digitized zero-field curves give α from 0 to 0.009 W K⁻² m⁻¹ for H∥c (0-6 % of normal) and 0.0017-0.0038 for H⊥c (2.3-5.5 %), depending on the upper fit limit. The earlier work reports 0.0024 W K⁻² m⁻¹, 2.3-2.7 % [C-001]. The data therefore exclude a large residual term, not one of the earlier size; "well below 2.5 %" is not shown, and the contrast between finite thermodynamic weight and absent mobile quasiparticles stays open. These refits are the reviewer's, from raster figures and with a free power law; the authors' own fit is not published. Resolve with printed fits on the same law and range as the earlier work, and both probes on one crystal.

#### I-5: Out-of-plane field dependence (C-09, C-10, C-11, C-12)

For H∥c, α/α_N is 0.34 at 0.56 of Hc2, below a linear rise, and there is no α point between zero and that. Fig. 4 changes by about 5 % of its range at 0.2 Hc2. So the rise is not "rapid" at fields well below Hc2; "grows rapidly" holds in-plane only. The earlier work gives about 0.66 at 0.52 Hc2 against 0.34 here [C-001]: the two agree in ordering and saturation, not in magnitude. The mid-field value lies above single-gap s-wave reference curves and below NbSe2 [C-001]. The slow onset suits a nodeless gap but does not by itself show several gaps [C-005]. Resolve with κ0/T at several fields below 0.5 T and an overlay with the earlier data.

![Electronic coefficient against reduced field](figures/fig3a_alpha.png)

*The orange series is H∥c (its legend uses ⊥ to mean perpendicular to the planes); note that it lies below the diagonal. From Fig. 3a of Gillig et al., arXiv:2606.30874; embedded figure image, unchanged.*

## 4. Minor and cosmetic points

- Sample number and geometry for thermal conductivity are not given, and zero-field κ/T differs by about 1.5 between Fig. 2a and 2b (A-03).
- Figs. 1 and 3 use ∥/⊥ relative to the planes, text and captions relative to c; Hc2∥c is 1 T in the text and about 0.9 T in Fig. 3 (A-04).
- The single-gap fit is not shown (B-03).
- Ref. 16 is described fairly, but the contrast with 1T-TaS2 falls with the weak-field-dependence statement (B-13).
- In-plane, κ still rises a few per cent from 12 to 16 T, and Ref. 13 puts Hc2 at or above 16 T at the lowest temperatures (C-01).
- The decomposition of Eq. (2) is fairly called phenomenological, but parameters are not printed (C-03); b(0) = 0 is imposed, so b is not "found" negligible at zero field (C-07).
- References [24] and [25] carry the leftover words "APS metadata accessed via official short DOI" (Phase 1 reference triage, affects no claim; see also A-04 on presentation).

## 6. References

Wang et al. [25] supports the 2.5 % attribution but agrees only qualitatively with the H∥c field dependence. Ribak et al. [13] supports the gap and Tc, and the in-plane Hc2 only over part of the temperature range. Zhou et al. [24] supports its use. Ribak et al. [16] supports the statement about 1T-TaS2. All four were read as arXiv versions. Other references were checked for their records only; [19] carries a publisher correction and is used only as background.

## 7. Methods

Thermometer calibration is stated and the normal state serves as a reference (sound). The gaps are: sample identity across measurements; no parameters, ranges or fit curves for κ, γ_r or the gap; an upturn assignment without shown calculation; few low-field points for H∥c; mixed ∥/⊥ conventions; no data statement and no supplement.

## 8. What would settle the open questions

1. Anomaly against field and temperature for both crystals, with nuclear parameters and relaxation data (resolves the Critical finding, with item 2).
2. A corrected statement of the field dependence of the anomaly.
3. Printed zero-field fits with uncertainties, on the same law and range as Ref. [25].
4. κ0/T at several H∥c fields below 0.5 T.
5. Specific heat and κ on one crystal, with its superconducting volume fraction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: compatible with a nodeless gap | established |
| B-02: finite residual linear term, about 0.1γ | established in part |
| B-06: residual states in the superconducting state | established in part |
| B-07: upturn at low temperature | established |
| B-08: upturn weakly field dependent | contradicted |
| B-09: localized, most likely nuclear | established in part |
| B-12: no feature in κ | established |
| C-04: vanishing zero-field linear term | established in part |
| C-06: no itinerant channel | established in part |
| C-10: H∥c consistent with previous work | established in part |
| C-11: multigap-like | established in part |
| C-12: transport grows rapidly in field | established in part |
| C-13: steeper in-plane | established |
| C-14: more than standard multigap | established |
| D-04: combined picture | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal growth and checks | 1 | Supported | none | Medium |
| A-02 | Two specific-heat samples | 1 | Supported | none | High |
| A-03 | Thermal-conductivity setup | 1 | Partially Supported | Minor | Medium |
| A-04 | Labelling of field direction in the plots | 1 | Partially Supported | Minor | High |
| B-01 | Consistency with a nodeless gap | 2 | Supported | none | Medium |
| B-02 | Finite residual linear term | 2 | Partially Supported | Major | Medium |
| B-03 | Single-gap BCS description | 2 | Partially Supported | Minor | Medium |
| B-04 | Gap agrees with earlier report | 1 | Supported | none | High |
| B-05 | Normal-state coefficients | 1 | Supported | none | Medium |
| B-06 | Residual density of states in the superconducting state | 2 | Partially Supported | Major | Medium |
| B-07 | Low-temperature upturn | 1 | Supported | none | High |
| B-08 | Weak field dependence of the anomaly | 2 | Contradicted | Critical | High |
| B-09 | Assignment to localized degrees of freedom and nuclear Schottky | 2 | Partially Supported | Major | Medium |
| B-10 | Quadrupole splitting dominates the Zeeman energy | 2 | Unsupported | Major | Medium |
| B-11 | Calculation reproduces the temperature dependence | 2 | Cannot Evaluate | Major | Medium |
| B-12 | No feature in thermal transport | 2 | Supported | none | Medium |
| B-13 | Contrast with 1T-TaS2 | 1 | Partially Supported | Minor | High |
| C-01 | Normal state above Hc2 | 1 | Partially Supported | Minor | Medium |
| C-02 | Phonon term limited by mean free path | 1 | Supported | none | High |
| C-03 | Phenomenological decomposition | 2 | Partially Supported | Minor | Medium |
| C-04 | Vanishing zero-field linear term | 3 | Partially Supported | Major | Medium |
| C-05 | Bound well below 2.5 % | 3 | Unsupported | Major | Medium |
| C-06 | No itinerant channel from the residual states | 3 | Partially Supported | Major | Medium |
| C-07 | Field dependence of b | 1 | Partially Supported | Minor | High |
| C-08 | Figure 4 agrees qualitatively with alpha | 1 | Supported | none | High |
| C-09 | Rapid rise for H parallel c | 2 | Contradicted | Major | Medium |
| C-10 | Agreement with previous measurements for H parallel c | 2 | Partially Supported | Major | High |
| C-11 | Resemblance to multigap behaviour | 2 | Partially Supported | Major | Medium |
| C-12 | Electronic heat transport grows rapidly in field | 2 | Partially Supported | Major | Medium |
| C-13 | Steeper increase in-plane | 2 | Supported | none | Medium |
| C-14 | Beyond the standard multigap picture | 2 | Supported | none | Medium |
| D-01 | Superconductivity and time-reversal symmetry breaking reported | 1 | Supported | none | High |
| D-02 | Penetration depth: nodeless two-band | 1 | Supported | none | High |
| D-03 | Earlier residual linear term | 1 | Supported | none | High |
| D-04 | Combined picture | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., arXiv:2412.08450 | full_text | corrected |
| C-002 | Zhou et al., arXiv:2507.07584 | full_text | confirmed |
| C-003 | Ribak et al., Sci. Adv. 6 (2020) | full_text | confirmed |
| C-004 | Ribak et al., PRB 96, 195131 | full_text | confirmed |
| C-005 | Shakeripour, Petrovic, Taillefer, NJP 11, 055065 | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available (not in the arXiv files; no published version found).
- All numbers from the figures were digitized from embedded raster images; no raw data are available. Refits are the reviewer's and are not the authors' analysis.
- Checklist items P-12 to P-14 rest on unverified judgement (textbook nuclear heat capacity), not on an opened source; no NQR measurement of Ta in this compound was opened.
- References were read as arXiv versions; published versions were not opened. References [1]-[12], [14], [15], [17]-[23] and [26] were checked for records only.
- Citation verification "all" covers the listed sources only. The nuclear heat-capacity form and ¹⁸¹Ta constants used in I-2 are recalled textbook values, not checked against a source.
