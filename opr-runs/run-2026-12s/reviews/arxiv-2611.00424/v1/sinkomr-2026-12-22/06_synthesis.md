# Review of "Effect of Rapid Thermal Annealing on the Superconductivity of ALD-Grown TiN thin films"

| | |
|---|---|
| Paper | arXiv:2611.00424v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals 60 nm plasma-ALD TiN for 30 s in N2 at 400-900 °C and reports higher Tc, narrower transitions, lower sheet resistance, structural changes and less oxygen. The central experimental result holds: in the plotted data Tc rises from 2.38 to 2.94 K, the transition narrows, the sheet resistance falls, the lattice parameter shrinks and the measured O/Ti ratio halves. No finding is Critical. The main problems are in what is read into the data: the abstract's (111) preferred orientation is not shown, the diffraction-width figure does not show the claimed disappearance of the (200) excess on which the two-stage explanation partly rests, an unindexed diffraction line is visible at 400 °C, and the abstract states as cause what is a correlation. Two further caveats do not overturn claims: an estimate of the zero-temperature critical field does not rise, and the largest gains need temperatures above usual back-end limits. Several numbers in the text also disagree with the figures.

**In plain language.** Briefly heating these thin superconducting films after they are made does improve them: they become superconducting at a somewhat higher temperature and conduct better. Some of the explanations offered for why are not backed by the paper's own graphs. The best results also need heat that many chip-making steps cannot tolerate.

## 2. What the paper establishes

- Tc rises monotonically with annealing temperature, 2.38 to 2.94-2.95 K (B-01, B-02; 23-24 %, quoted as 25 %).
- The transition narrows, and lower annealed sheet resistance and higher RRR follow (B-04, B-08, B-10, B-12). The sheet resistances agree with the raw R(T) curves through a single geometry factor.
- Tc in field moves up, so at measured temperatures the films tolerate more field (B-13, B-14); the sheet kinetic inductance must fall by the standard BCS estimate, about 6.1 to 3.5 pH/□ (B-15; the estimate is this review's, not the paper's).
- Rocksalt TiN is retained; the apparent lattice parameters fall towards the bulk value and converge; line widths are smaller after 900 °C (C-01, C-03, C-04, C-06, C-07, C-09, C-10, C-15).
- Measured O/Ti roughly halves while C and N stay constant (D-01 to D-04, D-06 to D-08).
- A 30 s anneal right after deposition is a practical post-deposition treatment, within the thermal limits the introduction mentions (F-01, F-02).
- The correlation between these changes and the statement that they cannot be disentangled are both fair (E-02, E-03, E-04, E-07).

Showing raw R(T) and XPS spectra, stating several limitations (grain boundaries against point defects, unconfirmed texture, XPS re-adsorption) and using a consistent sputtering protocol are sound practice.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The structural narrative and the two-stage explanation (C-14, C-16, E-05)

Sec. 3.2 says the excess (200) broadening of the as-deposited and 400 °C films disappears from 500 °C. From the widths in Fig. 2c, the excess of β cosθ for 200 above the 111-220 line is 0.06° (as deposited), 0.29° (400), 0.10° (500) and 0.16-0.20° (600-900 °C). Only 400 °C stands out, the as-deposited film has the least, and it does not vanish. An instrumental width up to 0.4° does not change this. The first Tc step is attributed to this disappearance, so that attribution is not established, and the early stage of the two-stage picture (E-08, rated Minor because the paper hedges it) loses its specific evidence. Fig. S5 was not available. Would resolve it: Fig. S5 with fit uncertainties, TEM of the 400, 500 and 900 °C films.

#### I-2: No (111) preferred orientation is shown (C-08)

The abstract reports a stronger (111) preferred orientation with increasing temperature. Peak-area ratios 111/200 estimated from Fig. 2a and 2c are about 0.11, 0.38, 0.59, 0.51, 0.42, 0.40, 0.45: the ratio peaks near 500-600 °C and then falls, and never clearly exceeds the roughly 0.6 estimated for untextured powder (an approximate kinematic calculation). The body says preferred orientation is unconfirmed. What holds is a higher relative (111) intensity after annealing than before. Would resolve it: θ-2θ scans or pole figures.

#### I-3: An extra diffraction line (C-02)

Sec. 3.2 and the conclusion report no secondary crystalline phase. Fig. 2a shows a separate peak near 39.6° at 400 °C, about as tall as 111, and a weaker one near 39.3° at 500 °C. Rocksalt TiN has no reflection there. The source is unknown. Would resolve it: indexing it, and repeating the measurement.

#### I-4: Causal wording in the abstract (E-01)

"These structural and chemical changes result in" the Tc rise. All quantities change with one variable, on one film per condition. The annealing raises Tc; which change does it is not shown, as the paper's conclusion itself says.

## 4. Minor and cosmetic points

- Field tolerance (B-14, supported in the measured 1.9-3 K range): the slope dHc2/dT falls from about 0.83 to 0.65 T/K and the dirty-limit estimate 0.69 Tc |dHc2/dT| [C-011] stays at 1.31-1.41 T, so no gain near zero temperature is shown. The paper claims none.
- Process window (F-01, supported with the paper's own condition of thermally compatible stages): back-end processing is usually kept below about 450 °C [C-009]; at 400 °C the gains are Tc +0.06 K of 0.56 K and sheet resistance -4 % of -29 %.
- The two-stage picture is hedged and its early stage is not shown (E-08).
- Sheet resistance at 900 °C is 7.4 Ω/□ (29 %) in Figs. 1a and 1c, not 7.1 Ω/□ (32 %) (B-09).
- Width: 15 mK in Sec. 3.1, 17 mK in Fig. 1b and Sec. 4 (B-05).
- RRR: plotted 1.143 to 1.207, not 1.140 to 1.215 (B-11).
- Lattice parameters at 900 °C: plotted 4.2385, 4.2415, 4.2431 Å, not 4.231, 4.239, 4.239 Å (C-05).
- Tc is not saturating: the last step is the largest (B-03).
- The as-deposited film does not show a strong (200) excess (C-12); stacking faults are one candidate for the 400 °C excess (C-13); the split of narrowing between grain growth, strain and defects is not shown (C-11).
- A Coulomb-repulsion mechanism would change Tc by under 1 % at these sheet resistances (E-06).
- "Increased Ti-N and N 1s contributions" is not visible: N/Ti is flat (D-05). Oxygen-removal mechanisms are unmeasured (D-09).
- Xue et al. say oxygen "likely contributes"; the paper drops the hedge (F-04). "TiN Tc between 1 and 4 K" conflicts with the 5.7 K cited just above (F-05).
- The conditioning-step reproducibility has no data (A-02). The XPS steady state (A-03) and the 20 nm result (B-07) rest on missing supplementary figures.
- The abstract mentions an estimated kinetic inductance that the paper never gives (B-15).
- Reference [9] is not cited in the text. Typos: "naroows", "the reported the reported", "Sheet ressistance", "attribute that", capital "The films" on p. 2.

## 6. References

All 35 entries match their records where an identifier could be looked up; no notices were reported. [25], [14], [10] and [27] support their use. [22] and [23] support it in part, [21] is stated more firmly than the source. [35], [26] and [33] could not be judged from what was reached.

## 7. Methods

Transport: adequate for the direction and size of the changes; lacks uncertainties, sweep-direction check, geometry and RRR definition. Replication: none stated. Field data: no Hc2 analysis. GI-XRD: lattice trend sound; indexing, anisotropy and texture readings have gaps. XPS: relative O trend reasonable; no sensitivity factors or fits. Availability: data on request only; supplement absent.

## 8. What would settle the open questions

1. Pole figures or θ-2θ scans, and identification of the 39.6° line (I-2, I-3).
2. Fig. S5 with uncertainties, and TEM at 400, 500, 900 °C (I-1).
3. Replicate anneals, and oxygen-controlled anneals at fixed temperature (I-1, I-4).
4. Corrected numbers and the supplement.
5. Useful additions: Hc2(T) with slope and orientation; gains at or below 450 °C.

There are no Critical findings; items 1 and 2 address the most consequential Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Tc +25 % | established |
| B-04: narrower transition | established |
| B-08: lower sheet resistance | established |
| B-10: higher RRR | established |
| B-14: better field tolerance | established (measured range) |
| C-03: reduced broadening | established |
| C-04: smaller lattice parameter | established |
| C-08: stronger (111) preferred orientation | established in part |
| D-01: O/Ti halves | established |
| D-03: less oxygen bonding | established |
| D-04: Ti-N-dominated shift | established |
| E-01: changes result in the Tc rise | established in part |
| E-03: correlation established | established |
| F-01: compatible, practical route | established, with the paper's thermal condition |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film growth | 1 | Supported | none | Medium |
| A-02 | conditioning step | 1 | Unsupported | Minor | High |
| A-03 | XPS steady state | 1 | Cannot Evaluate | Minor | High |
| B-01 | monotonic Tc | 1 | Supported | none | High |
| B-02 | size of the Tc increase | 2 | Supported | none | High |
| B-03 | saturation | 1 | Contradicted | Minor | High |
| B-04 | narrowing of the transition | 1 | Supported | none | Medium |
| B-05 | final width | 1 | Contradicted | Minor | High |
| B-06 | disorder reading of both trends | 2 | Supported | none | Medium |
| B-07 | 20 nm film | 2 | Cannot Evaluate | Minor | High |
| B-08 | sheet resistance falls | 1 | Supported | none | High |
| B-09 | final sheet resistance and percentage | 1 | Contradicted | Minor | High |
| B-10 | RRR rises | 1 | Supported | none | Medium |
| B-11 | final RRR | 1 | Contradicted | Minor | High |
| B-12 | joint transport reading | 2 | Supported | none | Medium |
| B-13 | transitions shift in field | 1 | Supported | none | High |
| B-14 | field tolerance | 2 | Supported | none | Medium |
| B-15 | kinetic inductance | 1 | Supported | none | High |
| C-01 | rocksalt retained | 1 | Supported | none | High |
| C-02 | no secondary phase | 2 | Contradicted | Major | High |
| C-03 | broadening reduced | 1 | Supported | none | Medium |
| C-04 | lattice parameter falls | 1 | Supported | none | High |
| C-05 | 900 °C lattice values | 1 | Contradicted | Minor | High |
| C-06 | approach to bulk value | 1 | Supported | none | High |
| C-07 | spread narrows | 1 | Supported | none | High |
| C-08 | (111) preferred orientation | 2 | Partially Supported | Major | High |
| C-09 | texture evolution | 2 | Supported | none | Medium |
| C-10 | (111) narrows most | 1 | Supported | none | Medium |
| C-11 | cause of narrowing | 2 | Partially Supported | Minor | Medium |
| C-12 | as-deposited (200) excess | 2 | Contradicted | Minor | High |
| C-13 | 400 °C (200) excess is from stacking faults | 2 | Partially Supported | Minor | Medium |
| C-14 | excess disappears | 2 | Contradicted | Major | Medium |
| C-15 | (111) plane tilt | 1 | Supported | none | High |
| C-16 | reduced reflection-dependent broadening | 2 | Partially Supported | Major | Medium |
| D-01 | O/Ti halves | 2 | Supported | none | Medium |
| D-02 | carbon unchanged | 1 | Supported | none | Medium |
| D-03 | less oxygen bonding | 1 | Supported | none | Medium |
| D-04 | shift toward Ti-N | 1 | Supported | none | Medium |
| D-05 | increased Ti-N and N 1s | 1 | Unsupported | Minor | Medium |
| D-06 | carbon origin | 1 | Supported | none | Medium |
| D-07 | re-adsorption does not affect trend | 1 | Supported | none | Medium |
| D-08 | shape of O/Ti curve | 1 | Supported | none | High |
| D-09 | mechanisms of oxygen loss | 2 | Unsupported | Minor | Low |
| E-01 | changes result in the Tc rise | 2 | Partially Supported | Major | High |
| E-02 | reduced disorder | 2 | Supported | none | Medium |
| E-03 | correlation established | 2 | Supported | none | Medium |
| E-04 | contributions not isolable | 1 | Supported | none | High |
| E-05 | first Tc step from disorder | 2 | Unsupported | Major | High |
| E-06 | Coulomb suppression | 2 | Unsupported | Minor | Medium |
| E-07 | second step coincides with chemistry | 1 | Supported | none | High |
| E-08 | two-stage response | 2 | Partially Supported | Minor | Medium |
| F-01 | compatible low-budget route | 2 | Supported | none | Medium |
| F-02 | applications | 2 | Supported | none | Medium |
| F-03 | record Tc elsewhere | 1 | Supported | none | Medium |
| F-04 | Xue et al. | 1 | Partially Supported | Minor | Medium |
| F-05 | TiN Tc range | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C.-S. Shin et al. (doi:10.1063/1.1629155) | abstract | confirmed |
| C-002 | E. Baeva et al. (arXiv:2202.06310) | full_text | confirmed |
| C-003 | E. F. C. Driessen et al. (arXiv:1205.2463) | full_text | confirmed |
| C-004 | T. Zhang et al. (doi:10.1103/vk73-drrn) | abstract | confirmed |
| C-005 | Z. Z. Xue et al. (doi:10.1063/5.0336132) | abstract | confirmed |
| C-006 | A. Zintler et al. (doi:10.1021/acsomega.1c05505) | full_text | confirmed |
| C-007 | M. A. Skvortsov and M. V. Feigel'man (arXiv:cond-mat/0504002) | full_text | confirmed |
| C-008 | A. J. Annunziata et al. (arXiv:1007.4187) | full_text | confirmed |
| C-009 | D. Neumaier (arXiv:1912.04090) | full_text | confirmed |
| C-010 | S. Peng et al. (doi:10.1063/5.0008431) | abstract | confirmed |
| C-011 | X. Zhang et al. (arXiv:2002.08714) | full_text | confirmed |
| C-012 | D. R. Baer et al. (doi:10.1116/1.5065501) | abstract | corrected |
| C-013 | F.-H. Lu and J.-L. Lo (doi:10.1016/S0955-2219(01)00444-7) | metadata | unverified |
| C-014 | S. Kruhlov et al. (doi:10.1063/5.0333757) | abstract | unverified |
| C-015 | C. M. Yen et al. (doi:10.1063/1.1709868) | abstract | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S2, S4, S5 not supplied or found.
- [35] and [26] read as abstracts only; [33] not read. These stay unverified.
- Several sources were read as abstracts only (see Appendix B).
- [C-012] has a published erratum (doi:10.1116/6.0000822) that was not read; only a general statement rests on it.
- Values were read from embedded figure images; no raw data.
- The powder intensity ratio and the Finkelstein estimate are this review's approximate calculations.
- Web search and fetch were limited by the network policy to some hosts.
