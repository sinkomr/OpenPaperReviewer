# Review of "Stacking order dependence of interfacial spin transmission and spin–orbit torque in CoFeB - IrO2 bilayers"

| | |
|---|---|
| Paper | arXiv:2612.25702v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares amorphous IrO2 placed below (IrO2-B) or above (IrO2-T) CoFeB, using harmonic Hall torque measurements and FMR damping. The measurements show a large difference between the two orders: a net damping-like efficiency near 0.08 below, a much smaller net torque of the same sign above, and much stronger thickness-dependent damping below. The interpretation goes further than the data. The IrO2-T torque mixes IrO2 with an unmeasured second source, and the two Geff values are not shown to be interface spin-mixing conductances. The most important reason is that no reference sample isolates what IrO2 does; in addition, 34.3×10¹⁴ Ω⁻¹m⁻² is far above what spin pumping into IrO2 of this resistivity and spin diffusion length can give.

**In plain language.** The researchers stacked a magnet and iridium oxide in two orders and found they behave very differently. That difference is real in their data. How much of it is due to electron spin being blocked at an oxidized surface is likely but not yet shown, and the headline numbers for "how easily spin crosses" should not be taken at face value.

## 2. What the paper establishes

- A net damping-like torque efficiency of about 0.08 in IrO2-B (B-04), comparable to the authors' earlier IrO2 values (B-11).
- The net damping-like effective field has the same sign in both orders (B-07), so IrO2's bulk spin Hall effect does not dominate it in IrO2-T; the paper correctly says its IrO2 efficiency cannot be separated (B-10).
- CoFeB in IrO2-T shows lower Ms, lower anomalous Hall resistance and higher resistance, consistent with oxidation (A-02, A-04, A-05).
- Linewidth fits and damping constants reproduce from the plotted data (C-01, C-02, C-03); effective magnetization and anisotropy trends hold (C-04, C-05, A-03).
- The paper states that the negative α0 limits the spin-pumping model (C-09).
- Also supported: B-01, E-01.

The separation of the field-independent thermal signal by field dependence is well done (Topic 2).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The IrO2-top torque does not measure how much IrO2 spin gets through (B-08, D-04)

The measured +0.31 mT per 10¹¹ A/m² is a sum of the IrO2 term and an unknown source X: |IrO2 term| = X − 0.31. In efficiency units (allowing for the lower Ms), full transmission as in IrO2-B would need a second source of about 0.10, strong suppression one near 0.02, and it is not measured. A small one is the more likely reading, since 0.10 would exceed the whole IrO2-B value (published Ti/CoFeB interface torques are small or absent [C-006, C-007], though none concerns oxidized Ti). "Suggests suppression" is therefore reasonable as a hypothesis, not as a measured result. The comparison with Ni81Fe19 (p. 10) rests on the same net numbers, and the two studies differ in protective oxide and thickness as well as in the magnet [C-002]. A reference grown as IrO2-T without IrO2 would resolve it.

#### I-2: The Geff values are apparent damping slopes, not demonstrated mixing conductances (C-07, C-08, C-10)

With spin backflow, Geff ≤ 1/(2ρλ) [C-004, C-005]. With ρ = 350 µΩ cm and λ = 1.7 nm from the authors' earlier IrO2 films [C-003, C-001] this is about 0.8×10¹⁴ Ω⁻¹m⁻²: 34.3×10¹⁴ is about 40 times larger and 2.4×10¹⁴ about 3 times larger. The inputs come from other films, but even λ = 0.2 nm gives only 7×10¹⁴. The excess must be damping that is not pumping into bulk IrO2, such as two-magnon scattering or spin memory loss, which the paper mentions only as possible. The fit is also fragile: the drawn error bars are far smaller than the scatter, an unweighted fit of the read points gives 27 ± 4 and 1.6 ± 1.2 (×10¹⁴), and the IrO2-T slope depends on the 4 nm film. The contrast in raw damping is large and survives; its reading as a tenfold loss of spin transmission does not yet. Reference films without IrO2, a spacer or IrO2 thickness series, and a constrained fit would resolve it.

#### I-3: Oxidation is indicated but not shown to be the cause (D-01)

Oxidation of CoFeB in IrO2-T is well indicated (p. 5-6). Growth order also changes what CoFeB is grown on, intermixing and the TiOx interface. The authors' Ni81Fe19 study attributed its stacking effect mainly to intermixing [C-002], with thinner oxide. A series that changes only the oxygen exposure, with XPS or TEM, would decide.

## 4. Minor and cosmetic points

- TiOx "neither influence interfacial roughness nor contribute to current shunting" cites work that used TaOx [C-002] or only tested a TiOx cap for torque [C-003] (A-01).
- The 0.8 T second-harmonic trace of IrO2-B departs from Eq. (2) by up to about 0.07 mΩ (B-02).
- ± 0.01 and ± 0.001 are fit errors; resistivities and current fraction are not given (B-03, B-05).
- No field-like data are shown (B-06).
- The CoFeB/TiOx Rashba-Edelstein source is untested (B-09).
- α for IrO2-T does not rise monotonically with 1/t (C-06).
- The Ni81Fe19 IrO2-bottom efficiency quoted as 0.10 reads about 0.093-0.095 in the ref. [27] preprint, so the "24% smaller" on p. 10 is nearer 20 % (B-11).
- "Weakly dependent on stacking order" understates ref. [27], which reports a significant effect and a field-like sign reversal (E-03).
- The oxidation literature cited does not compare Fe-rich with Ni-rich alloys as far as its abstracts show (D-02); "thicker oxide" is labelled speculation (D-03).
- Stacking "tolerance" omits the field-like sign change the source reports (E-02).
- The source for 35×10¹⁴ was not found in the references read (E-04).
- The broad design-guideline sentence rests on one oxide (D-05).
- ΔB is drawn in Fig. 3a as a peak-to-peak width but used as a full width (C-01).
- The arXiv title reads "CoFe"; the PDF keeps "(< 250 words for APL)" and "(247 words)" (Topic 5).

## 6. References

Ref. [26] supports its use. Refs. [27] and [29] support theirs in part (A-01, B-11, E-02, E-03). Ref. [50] supports the two-magnon caveat; ref. [49] supports the form of Eq. (5) but not the size of the values. Ref. [53] supports in part. Refs. [43], [44], [51] and [52] could not be judged from what was reached. Two works the paper does not cite, on Ti/CoFeB interface torques, bear on B-09 [C-006, C-007].

## 7. Methods

Sound: linewidth and damping extraction; separation of the thermal offset. Gaps: no interface characterization (Topic 1); unreported resistivities and fit-only errors (Topic 2); no reference samples (Topic 3); Geff fit and limits (Topic 4); data on request only (Topic 5).

## 8. What would settle the open questions

1. Reference films without IrO2 in both growth orders, measured by harmonic Hall and FMR. **(minimal set)**
2. IrO2 thickness series or Cu spacer in both orders, to test pumping and backflow. **(minimal set)**
3. An oxidation-only variation with XPS or TEM.
4. Refit of α vs 1/t with stated weights, per-film Ms and more thin films.
5. Report resistivities, current fraction, γ, linewidth definition and all field traces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: SOT efficiency about 0.08 for IrO2-B | established |
| B-08: strong suppression of spin injection in IrO2-T | established in part |
| C-07: Geff = 34.3×10¹⁴ for IrO2-B | established in part |
| C-08: Geff = 2.4×10¹⁴ for IrO2-T | established in part |
| C-10: tenfold lower Geff shows suppressed transmission | established in part |
| D-01: suppression likely due to CoFeB oxidation | established in part |
| D-04: FM choice matters for SOT in IrO2-T | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TiOx layers neither roughen nor shunt | 1 | Partially Supported | Minor | Medium |
| A-02 | CoFeB surface oxidized in IrO2-T | 1 | Supported | none | Medium |
| A-03 | Anisotropy constants from Hall data | 1 | Supported | none | Medium |
| A-04 | Larger R and smaller Ms indicate oxidation | 1 | Supported | none | High |
| A-05 | Equivalent dead layer 1.1 nm | 1 | Supported | none | Medium |
| B-01 | Magnetization saturated in plane | 1 | Supported | none | Medium |
| B-02 | Second harmonic well fitted by Eq. (2) | 1 | Partially Supported | Minor | High |
| B-03 | BDL/J for IrO2-B | 2 | Partially Supported | Minor | Medium |
| B-04 | SOT efficiency of IrO2-B about 0.08 | 2 | Supported | none | Medium |
| B-05 | Efficiency uncertainty of 0.001 | 2 | Partially Supported | Minor | High |
| B-06 | Damping-like larger than field-like | 1 | Cannot Evaluate | Minor | High |
| B-07 | Same sign of BDL/J in both orders | 2 | Supported | none | High |
| B-08 | Suppressed spin injection in IrO2-T | 2 | Partially Supported | Major | Medium |
| B-09 | Extra torque from CoFeB/TiOx interface | 2 | Unsupported | Minor | Medium |
| B-10 | IrO2 efficiency undeterminable in IrO2-T | 1 | Supported | none | High |
| B-11 | IrO2-B comparable to IrO2-Ni81Fe19 | 1 | Partially Supported | Minor | Medium |
| C-01 | FMR fitted with Lorentzian derivatives | 1 | Supported | none | Medium |
| C-02 | Kittel equation fits | 1 | Supported | none | Medium |
| C-03 | Damping constants at 4 and 8 nm | 1 | Supported | none | High |
| C-04 | μ0Meff nearly independent of t | 1 | Supported | none | High |
| C-05 | FMR and Hall anisotropy trends agree | 1 | Supported | none | High |
| C-06 | α increases with 1/t in both orders | 2 | Partially Supported | Minor | High |
| C-07 | Geff of IrO2-B | 3 | Partially Supported | Major | Medium |
| C-08 | Geff of IrO2-T | 2 | Partially Supported | Major | Medium |
| C-09 | Negative α0 limits the model | 1 | Supported | none | High |
| C-10 | Tenfold lower Geff shows suppressed transmission | 2 | Partially Supported | Major | Medium |
| D-01 | Suppression likely due to oxidation | 2 | Partially Supported | Major | Medium |
| D-02 | Literature on Fe- versus Ni-rich oxidation | 1 | Partially Supported | Minor | Low |
| D-03 | Thicker oxide on CoFeB than on Ni81Fe19 | 2 | Partially Supported | Minor | Medium |
| D-04 | FM choice matters for SOT in IrO2-T | 2 | Partially Supported | Major | Medium |
| D-05 | Guidelines for device design | 2 | Partially Supported | Minor | Medium |
| E-01 | 5d oxides are good spin current sources | 1 | Supported | none | Medium |
| E-02 | Large spin Hall angle and stacking tolerance | 1 | Partially Supported | Minor | High |
| E-03 | Earlier NiFe result weakly order dependent | 1 | Partially Supported | Minor | Medium |
| E-04 | Range of reported Geff | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Ueda (2020) | full_text | confirmed |
| C-002 | K. Ueda (2021) | full_text | corrected |
| C-003 | T. Morimoto (2025) | full_text | confirmed |
| C-004 | L. Zhu (2019) | full_text | confirmed |
| C-005 | Y. Tserkovnyak (2002) | full_text | confirmed |
| C-006 | S.-h. C. Baek et al. (preprint) | full_text | confirmed |
| C-007 | L. Zhu (preprint) | full_text | confirmed |
| C-008 | G. Choi et al. (2022) | abstract | confirmed |
| C-009 | I. M. Miron et al. (2010) | metadata | unverified |
| C-010 | P. Poulopoulos et al. (2010) | abstract | confirmed |
| C-011 | H. Dawczak-Dębicki et al. (2017) | abstract | confirmed |
| C-012 | M. Salou et al. (2008) | metadata | unverified |
| C-013 | G. Yu et al. (2014) | abstract | confirmed |
| C-014 | C. O. Avci et al. (2014) | full_text | confirmed |
| C-015 | A. Conca et al. (2017) | full_text | confirmed |
| C-016 | M. Belmeguenai et al. (2018) | abstract | confirmed |
| C-017 | C. Swindells (2019) | abstract | unverified |
| C-018 | T. Fache et al. (2020) | abstract | corrected |
| C-019 | Y. You et al. (2021) | abstract | confirmed |
| C-020 | S. Panda et al. (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Plot values were read from rendered figures; the refits are estimates from those readings, not from the authors' data.
- The backflow limit uses resistivity and spin diffusion length from the authors' earlier films, read as preprints; the films here were not characterized.
- Refs. [44] and [51] were not reached; the abstract of [20] gives no value for the range it is cited for; [19], [21], [22], [38], [43], [52] and [53] were read as abstracts only.
- Long sources marked full text were read in the sections relevant to the statements they support.
- Records of most background references were not checked.
- No supplementary material exists for this paper; raw data were not available.
