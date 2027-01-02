# Review of "Anomalous Transverse Response in Nodal line Semimetal Mn3SnC"

| | |
|---|---|
| Paper | arXiv:2606.20182v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports anomalous Hall and Nernst data on Mn3SnC and argues that both are mainly intrinsic (Berry curvature). A small anomalous Hall conductivity, about 0.9 Ω⁻¹cm⁻¹ at low temperature, and the scaling ρA ∝ ρxx^1.75 are supported. The data support a largely scattering-independent Hall term, which may be intrinsic or side jump. The intrinsic origin of the Nernst effect is not established: one fitted exponent is unconstrained, the other is broad, and the size of |α/σ| does not identify a mechanism. Figs. 3(c) and 3(d,e) combine the same measurements with opposite signs, so either the Nernst conductivity and its fit or the quoted ratio is wrong. No analysis connects the Nernst signal to magnons.

**In plain language.** The authors measured two small sideways voltages in a magnetic metal. The measurements have recognisable shapes, but the explanation given for them goes further than the data. Several plots and numbers in the paper disagree with each other, in one case apparently because a plus and a minus sign were used for the same step. Those disagreements need to be fixed before the conclusion can be judged.

## 2. What the paper establishes

- Anomalous Hall and Nernst signals that follow the magnetization in field sweeps (B-01, C-01), with an anomalous Hall resistivity peaking near 2.1 µΩ cm at 180 K (B-02).
- A scaling exponent ρA ∝ ρxx^1.75 over 2–180 K, which refitting the plotted points reproduces (B-03).
- A small anomalous Nernst angle, at most about 0.72% (C-09). The magnetic ordering and site moments match the cited literature (A-02, A-03), as do the quoted Mn3ZnC values (A-04).
- The αxy(T) data of Fig. 3(c) are compatible with the standard Mott-relation scaling form, if the correct exponents are used (D-02, D-04) and if that panel has the right sign (I-1).

## 3. Main problems

### 3.1 Critical

#### I-1: The Nernst mechanism is not identified (E-02, E-06, E-03, E-04, E-08)

The case for an intrinsic anomalous Nernst effect rests on fitted exponents and on the size of |αxy/σxy|. The exponent from Sxy (1.6 ± 0.023) is not constrained by its six points, and the αxy fit allows about 0.9 to 2.2, which covers both the skew value 1 and the intrinsic or side-jump value 2 (see I-4). The ratio is ambiguous in the paper itself. Fig. 3(c) divided by Fig. 1(e) gives 1.4–10.5 µV/K (0.02–0.12 kB/e); Fig. 3(d) plots 11–24 µV/K (0.13–0.28 kB/e). Fig. 3(d) is reproduced, within 0.6 µV/K from 2 to 160 K, by adding the two terms of Eq. (5), and Fig. 3(c) by subtracting them. The paper states no sign convention, so this review cannot say which is right. Eqs. (2) and (5) as printed, with the negative Sxx of [19], give Fig. 3(c); the form written in the cited [29] points to Fig. 3(d) [C-002]. If 3(d) is right, the sign changes of αxy and the fit of Eq. (7) are wrong; if 3(c) is right, the quoted maximum of 20 µV/K, the trend with temperature and the placement in Fig. 3(e) are wrong. Neither reading identifies an intrinsic mechanism: a ratio of this size does not by itself point to Berry curvature.

![Left: |α/σ| from Fig. 3(d) against the quotient of Figs. 3(c) and 1(e). Right: measured anomalous Hall resistivity against the fitted intrinsic term](figures/replot.png)

*What to look at. Left, the two curves should coincide; the plotted one is what adding, not subtracting, the two terms of Eq. (5) gives. Right, the fitted part exceeds the whole above 180 K (claim B-10). Redrawn by this review from values in Figs. 1(c), 1(e), 2(a), 3(c) and 3(d) of Gangwar and Yadav, arXiv:2606.20182v1, extracted from the figure vector data.*

#### I-2: No evidence for magnon scattering in the Nernst signal (F-01, C-07, C-08, F-02)

The abstract states that FM and AFM magnon scattering is manifested in the Nernst signal. The paper contains no magnon analysis of that signal. The related text speaks of phonon or magnon drag at a "∼60 K peak", where Fig. 3(b) has a minimum. The earlier work it refers to states that both magnons contribute to the Nernst signal but fits magnon laws only to resistivity and Seebeck data, and it dismisses phonon drag for the Seebeck signal [C-001]. The low-temperature rise of the Nernst angle follows mainly from Sxx going to zero.

### 3.2 Major

#### I-3: The Hall data show a scattering-independent term, not specifically an intrinsic one (E-01, B-04, B-09, B-07)

Side jump scales as ρxx² exactly as the intrinsic term does [C-006, C-007]. The sample is a bad metal (σxx ≈ 600–1240 Ω⁻¹cm⁻¹). The line drawn in Fig. 1(f) gives an intrinsic term of 0.61 Ω⁻¹cm⁻¹ (66% at 2 K), not the quoted 0.71 (77%). The sublattice-cancellation explanation of its small size has no calculation behind it.

#### I-4: The Mott-relation analysis does not deliver the stated precision (D-02, D-03, D-04)

Refits of the plotted data show that Eq. (6) accepts any γ from 1 to 2 about equally, and Eq. (7), with the corrected exponent, about 0.9–2.2. The relation itself is the established one [C-002, C-003, C-012] (the last from its abstract only), not a new one.

#### I-5: The quoted parameters of Eq. (3) are not those of the drawn fit (B-08)

askew = 1×10⁻⁴ with σint = 0.71 gives 0.54 µΩ cm at 2 K; the data point is 0.60 and the drawn line 0.64. The drawn line corresponds to a = 3.0×10⁻⁴ and σ = 0.61, which an unweighted refit also gives. Fig. 2(a) is made with the quoted values.

#### I-6: The absolute size of the Nernst signal cannot be checked (C-06)

There is no methods section. The preprint of the authors' earlier report [19] shows Nernst coefficients of µV K⁻¹T⁻¹ size on Mn3SnC [C-001], hundreds to thousands of times larger in Sxy at 1–8 T than the nV/K here. One of the two scales, or the comparison between them, needs explaining. The published version of [19] was not opened.

#### I-7: "Nodal-line semimetal" is not shown for this compound (A-01)

It is an expectation by analogy with Mn3ZnC and Mn3GaC; no calculation or spectroscopy for Mn3SnC is presented or cited.

## 4. Minor and cosmetic points

- B-06: the AHC is not unchanged over the whole range (0.92 to 0.15 Ω⁻¹cm⁻¹); it is roughly constant in the 2–180 K window the paper analyses.
- B-10: above 180 K the fitted intrinsic term exceeds the measured resistivity (about five times at 270 K); the statement holds for 2–180 K only.
- C-02: Fig. 3(b) has a maximum near 160 K and a minimum at 60 K, not two peaks.
- E-05: the rise of |α/σ| with temperature holds in Fig. 3(d) only, and its shape is unlike that of Co3Sn2S2.
- B-05: AHC "peak ∼0.85" at 2 K; the figure shows 0.92 at 2 K, 0.96 at 40 K.
- B-11: plotted θAH is up to 25% below σA ρxx from Fig. 1.
- B-12: SH is flat only to about 200 K; its definition (ρA/MS) does not give the plotted unit V⁻¹.
- C-03: the maximum is 0.0106 µV/K in the figure, 0.012 in the text, and 1.7–4 times below the comparators.
- C-04: conclusion gives 1.2 nV/K for a signal of about 11 nV/K.
- C-05: text gives αxy ≈0.01 A/mK; figure 8×10⁻⁴.
- D-01: Eqs. (6) and (7) carry one power of ρxx too many compared with the standard result and the cited works.
- D-05: the parameter ratio has no units or uncertainty.
- E-07: "0.2–0.9 kB/e for all known topological materials" is a room-temperature statement [C-004]; cited work [37] reports about 2 kB/e at 47 K [C-005].
- Cosmetic: "Co1−xFe1+xCrGa" (p.1) should read Co1+xFe1−xCrGa; "SmMnB22" appears to mean SmMnBi2; the Fe0.7Ga0.3 point has no reference; the entropy-density formula on p.4 is garbled; θAN is plotted as zero at 250–270 K where SAxy is not zero.

## 6. References

[20], [15], [27], [5] and [1] support their uses ([15], [27] from abstracts). [19] supports σxx, Sxx and the ordering, not phonon drag, and its Nernst scale conflicts. [29] and [5] support the Mott formalism but give exponents that differ from the printed ones; [29] also writes the α combination with the sign that would correspond to Fig. 3(d). [33] supports the ratio band only at room temperature. [37] contradicts the "all known topological materials" range (preprint read). [17] and [32] could not be judged for the specific use (abstract only for [17]; plotted SrRuO3 values not checked for [32]).

## 7. Methods

No sample or measurement description is given. The antisymmetrization and high-field extrapolation are standard. The log–log exponent reproduces. Fig. 3(b), 3(c) and 3(f) are mutually consistent up to 200 K through Eq. (5), and the Seebeck values implied by them agree with the earlier report to about 1 µV/K. Figs. 3(d,e) conflict with Fig. 3(c); Figs. 2(a,b) and several text values are not consistent with the primary panels. No data or code statement is made.

## 8. What would settle the open questions

The first two items would resolve the Critical findings.

1. State the sign conventions for ρxy, Sxy and Sxx, correct whichever of Figs. 3(c) and 3(d,e) is wrong, publish σxy, αxy, Sxx, Sxy and ρxx tables and regenerate Figs. 2 and 3 from them.
2. A Nernst analysis that discriminates mechanisms: a disorder series, or a calculated αxy(T) including its sign changes; and a quantitative magnon analysis, or removal of that claim.
3. State sample, geometry, ΔT and noise floor, and reconcile with the earlier Nernst data.
4. Fit the Hall data with residual-resistivity scaling across several samples.
5. Correct Eqs. (6) and (7) and give χ² profiles for γ.
6. A band-structure calculation or ARPES for Mn3SnC.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Mn3SnC is a nodal-line semimetal | established in part |
| E-01: AHE mainly intrinsic | established in part |
| E-02: ANE mainly intrinsic | not established |
| D-02: unified AHE–ANE relation by Mott | established in part |
| F-01: FM and AFM magnons seen in ANE | not established |
| E-03: α/σ a sizable fraction of kB/e | established in part |
| E-06: ratio indicates Berry contribution | not established |
| B-09: intrinsic part ∼0.71 Ω⁻¹cm⁻¹ | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nodal-line semimetal | 2 | Partially Supported | Major | Medium |
| A-02 | Concurrent AFM/FM below 285 K | 1 | Supported | none | Medium |
| A-03 | Moments of the two Mn sites | 1 | Supported | none | High |
| A-04 | Mn3ZnC comparison values | 1 | Supported | none | Medium |
| B-01 | Anomalous Hall signal present | 1 | Supported | none | High |
| B-02 | Anomalous Hall resistivity maximum | 1 | Supported | none | High |
| B-03 | Scaling exponent 1.75 | 2 | Supported | none | High |
| B-04 | Mixed mechanisms from exponent | 2 | Partially Supported | Major | Medium |
| B-05 | AHC peak 0.85 at 2 K | 1 | Partially Supported | Minor | High |
| B-06 | AHC temperature independent | 2 | Contradicted | Minor | High |
| B-07 | FM/AFM cancellation of Berry curvature | 2 | Unsupported | Major | Medium |
| B-08 | Fit parameters of Eq. (3) | 2 | Contradicted | Major | High |
| B-09 | Intrinsic share of AHC | 2 | Partially Supported | Major | Medium |
| B-10 | Intrinsic dominates at all T | 2 | Partially Supported | Minor | High |
| B-11 | Hall angle 0.1% | 1 | Partially Supported | Minor | High |
| B-12 | SH temperature independent | 2 | Partially Supported | Minor | High |
| C-01 | Nernst field dependence | 1 | Supported | none | High |
| C-02 | Two peaks in anomalous Nernst signal | 1 | Contradicted | Minor | High |
| C-03 | Nernst maximum and comparison | 1 | Partially Supported | Minor | High |
| C-04 | Conclusion maxima | 1 | Contradicted | Minor | High |
| C-05 | Peak Nernst conductivity 0.01 | 1 | Contradicted | Minor | High |
| C-06 | Extraction of anomalous Nernst signal | 2 | Cannot Evaluate | Major | Medium |
| C-07 | 60 K feature as drag | 2 | Unsupported | Major | High |
| C-08 | Low-T Nernst angle from phonon drag | 2 | Unsupported | Major | Medium |
| C-09 | Nernst angle maximum | 1 | Supported | none | High |
| D-01 | Printed Mott-relation scaling forms | 2 | Contradicted | Minor | High |
| D-02 | Unified AHE–ANE relation | 2 | Partially Supported | Major | Medium |
| D-03 | γ from Nernst signal fit | 2 | Unsupported | Major | High |
| D-04 | γ from Nernst conductivity fit | 2 | Partially Supported | Major | Medium |
| D-05 | Ratio of fit parameters | 1 | Cannot Evaluate | Minor | Low |
| E-01 | AHE mainly intrinsic | 2 | Partially Supported | Major | Medium |
| E-02 | ANE mainly intrinsic | 2 | Unsupported | Critical | Medium |
| E-03 | α/σ a sizable fraction of kB/e | 2 | Partially Supported | Major | Medium |
| E-04 | Maximum ratio 20 µV/K | 2 | Unsupported | Major | High |
| E-05 | Ratio increases with T like Co3Sn2S2 | 2 | Unsupported | Minor | High |
| E-06 | Ratio points to Berry contribution | 2 | Unsupported | Critical | Medium |
| E-07 | Range for all topological materials | 2 | Contradicted | Minor | High |
| E-08 | Room-temperature comparison confirms Berry origin | 2 | Unsupported | Major | Medium |
| F-01 | Magnon scattering seen in Nernst signal | 2 | Unsupported | Critical | High |
| F-02 | Drag contributions near 50 K | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Gangwar, S. Bagga (listed as Sonika on the preprint), C. S. Yadav, Magneto-transport and thermoelectric studies of antiperovskite semimetal: Mn3SnC, J. Phys.: Condens. Matter 36, 375603 (2024) | full_text | confirmed |
| C-002 | A. Chanda, J. Nag, A. Alam, K. G. Suresh, M. H. Phan, H. Srikanth, Intrinsic Berry curvature driven anomalous Nernst thermopower in the semimetallic Heusler alloy CoFeVSb, Phys. Rev. B 107, L220403 (2023) | full_text | confirmed |
| C-003 | A. Chanda, D. Rani, J. Nag, A. Alam, K. G. Suresh, M. H. Phan, H. Srikanth, Emergence of asymmetric skew-scattering dominated anomalous Nernst effect in the spin gapless semiconductors Co1+xFe1-xCrGa, Phys. Rev. B 106, 134416 (2022) | full_text | confirmed |
| C-004 | L. Xu et al., Anomalous transverse response of Co2MnGa and universality of the room-temperature alpha_ij/sigma_ij ratio across topological magnets, Phys. Rev. B 101, 180404 (2020) | full_text | confirmed |
| C-005 | T. Asaba et al., Colossal anomalous Nernst effect in a correlated noncentrosymmetric kagome ferromagnet, Sci. Adv. 7, eabf1467 (2021) | full_text | confirmed |
| C-006 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-007 | Y. Tian, L. Ye, X. Jin, Proper scaling of the anomalous Hall effect, Phys. Rev. Lett. 103, 087206 (2009) | full_text | confirmed |
| C-008 | T. Miyasato et al., Crossover behavior of the anomalous Hall effect and anomalous Nernst effect in itinerant ferromagnets, Phys. Rev. Lett. 99, 086602 (2007) | full_text | confirmed |
| C-009 | E. T. Dias et al., Effect of local structural distortions on magnetostructural transformation in Mn3SnC, J. Phys. D: Appl. Phys. 48, 295001 (2015) | full_text | confirmed |
| C-010 | S. Gangwar, G. C. Tewari, C. S. Yadav, Berry curvature induced anomalous Hall and Nernst effects in a magnetic nodal line semimetal: Mn3ZnC, Phys. Rev. B 111, 195106 (2025) | abstract | confirmed |
| C-011 | D. Kan, Y. Shimakawa, Strain effect on thermoelectric properties of SrRuO3 epitaxial thin films, Appl. Phys. Lett. 115, 022403 (2019) | abstract | confirmed |
| C-012 | R. Ramos et al., Anomalous Nernst effect of Fe3O4 single crystal, Phys. Rev. B 90, 054422 (2014) | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from the figures' vector data; they are plotted values, not the authors' data files.
- Refits are unweighted and use Sxx either inferred from Eq. (5) or read by eye from [19] (about ±1 µV/K).
- [19], [1], [20], [32], [33], [37] and Tian et al. were read as arXiv preprints; [5] and [29] as accepted manuscripts. I-2 and I-6 rest partly on the [19] preprint.
- [15], [17], [27] were read as abstracts only. The other references were checked for their records, not their content; the literature curves in Fig. 3(d,e) were not checked.
- No band-structure literature for Mn3SnC was searched.
- No supplementary material exists or is referred to.
- The sign comparison behind E-04 takes |Sxx| from SAxy/θAN and σxx from 1/ρxx; 200–270 K could not be checked this way.
- Human check: none.
