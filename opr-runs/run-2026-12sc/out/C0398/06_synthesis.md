# Review of "Enhanced and robust superconductivity in La0.8Sr0.2NiO2 membranes compressed up to 210 GPa"

| | |
|---|---|
| Paper | arXiv:2608.02042v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistance of three freestanding La0.8Sr0.2NiO2 membranes in diamond anvil cells, with the onset of the superconducting transition rising from about 16 K at ambient pressure to 70–75 K near 140–165 GPa and falling to about 57 K at 210 GPa. The rise is well shown: zero-resistance, midpoint and onset temperatures all move up, in more than one sample. The extreme end is weaker: zero resistance is shown to about 165–169 GPa, while from 174 to 210 GPa only one sample was measured, the drop is incomplete (about half at 210 GPa) and no field test was made. The quoted peak of 74.5 K at 146 GPa is the last point of one run within a broad plateau. The statement that La and Nd membranes both peak near 75 K is not shown, because the Nd data had not peaked.

**In plain language.** Squeezing this thin nickel oxide very hard raises the temperature at which it starts to superconduct, by a large factor. That part is convincing. At the very highest pressures the material no longer loses all its electrical resistance, so the claim that it still superconducts there is likely but not proven.

## 2. What the paper establishes

- The membranes superconduct at ambient pressure, with field suppression (A-02).
- Onset Tc rises strongly with pressure in three samples (B-02, B-05), with zero resistance still reached at 165 GPa (B-06).
- The rise is not produced by broadening: the derivative-peak midpoint rises about fourfold and the width grows much less (C-01, C-02). Showing raw curves, two onset definitions and a midpoint is a sound practice here.
- Resistance drops are visible up to 210 GPa (B-07).
- No oxide superconductor in the comparison, or found in a limited search, has been observed to stay superconducting to a comparable pressure; zero resistance at 165 GPa already carries this (E-01).
- At 80 GPa the transition is suppressed by field (C-04), and the Hc2 behaviour changes in the same direction as in Nd membranes (C-06).
- Below 60 GPa the La and Nd series rise at comparable rates, with La somewhat lower (D-03, D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Superconductivity at the highest pressures rests on an incomplete drop (B-01)

In Fig. 2f no curve from 174 to 210 GPa reaches zero; the resistance left at about 5 K rises from about 4 Ω to about 24.5 Ω of roughly 50 Ω. Only one sample covers this range and the only field sweeps under pressure are at 80 GPa. A partial drop continuous with lower-pressure transitions is plausibly superconducting, but other causes are not tested. The statement that no oxide has shown such robustness does not depend on the 210 GPa end. What is established: zero resistance to about 165–169 GPa and a transition-like drop to 210 GPa. Field- and current-dependent R(T) near 200 GPa would settle it.

#### I-2: The peak value, its pressure and the decline are less fixed than quoted (B-03)

74.5 K at 146 GPa is S#1's highest-pressure point, and S#1 is still rising there. S#2 and S#3 give about 72–73 K (72 K in the text) and 69 K at 147 GPa, a spread larger than the change across 140–165 GPa. The two-line onset peaks near 62–64 K. The fall to about 57 K is one sample with incomplete transitions, and no uncertainty on temperature or pressure is given. What is established: a plateau of onset near 70–75 K between about 140 and 165 GPa, followed by a decrease in S#3.

#### I-3: That La and Nd "both peak" near 75 K is not shown (D-05, E-02)

The paper's own abstract says the Nd transition temperature was still rising at 91 GPa, and Ref. 2 reports 74 K at its maximum pressure with no saturation [C-001]; its later journal abstract says the same [C-003]. The inference that f moments matter little and NiO2 planes govern superconductivity rests on the common peak and compares samples of different Sr content. What is established: both a La and a Nd membrane show large pressure enhancement.

#### I-4: Pairing strength is not measured (E-03)

Onset temperature falls and the transition becomes incomplete above about 170 GPa; no gap-sensitive probe or model supports a statement that pairing strength is not suppressed.

## 4. Minor and cosmetic points

- B-04: the Fig. 5 points below 60 GPa give about 0.55 K/GPa, not 0.62.
- B-08: the baseline of the 99.5% criterion is not stated, so the match with Ref. 2 cannot be checked.
- C-03: text gives Tcm = 57 K at 147 GPa; Fig. 3b shows about 53.5 K at 146 GPa.
- C-05: Hc2 rises at equal T/Tc but its slope per kelvin falls (about 3.5 to 2.4 T/K); state criterion and scale.
- A-03: the before-transfer curve shows survival of the transition, not that it is intrinsic.
- D-06: "decrease monotonically with increasing pressure above 7 GPa" does not fit several series in Fig. 5; Ref. 62's films turn over near 9 GPa [C-004].
- E-04: the Mott-physics argument is not quantified.
- D-01 (cosmetic): p. 2 gives Nd0.8Sr0.2NiO2; Ref. 2 is Nd0.85Sr0.15NiO2.
- D-02 (cosmetic): Ref. 1 gives an onset of 14.9 K for its main sample; only some of its other films start to fall near 17 K [C-002].
- D-08 (cosmetic): Ref. 16's preprint gives 23.2 GPa, not 20 GPa [C-008].
- D-09 (cosmetic): Ref. 8 is on Tl-2212, plotted as Tl-2201 [C-005].

## 6. References

Refs. 12 and 63 support their statements [C-006, C-007]. Ref. 2 supports the slope and onset comparisons but not a Nd peak or the composition on p. 2. Refs. 1, 16 and 62 support their statements in part. Ref. 13 reports a Bi-2212 sample that stays superconducting, outside the optimally doped case the paper describes [C-010]. Ref. 8 concerns a different compound from the label. Several sources were read as preprints. The other references behind the novelty statement were checked as records only.

## 7. Methods

Transport is the only probe; it is strong up to about 165 GPa and lacks a discriminating test above. Pressure calibration, gradient and uncertainty are deferred to a supplement that is not available; the medium, silicone oil, is one Ref. 2 associates with broadening [C-001]. Onset baselines and Hc2 criterion are unstated. Three samples support the rise; one supports the range above 165 GPa. No data statement is given.

## 8. What would settle the open questions

1. Field and current dependence of R(T) near 200 GPa (smallest set for I-1).
2. A second sample measured from 140 GPa to above 200 GPa, with tabulated onsets, zero-resistance temperatures and uncertainties (I-2).
3. The Supplementary Information: Raman spectra, gauge calibration, gradient.
4. Nd membranes beyond 91.5 GPa at matched doping (I-3).
5. A magnetic or gap-sensitive probe at high pressure (I-4).
6. Deposited R(T) data and the fit behind the 0.62 K/GPa slope.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: superconductivity persists up to 210 GPa | established in part |
| B-02: onset rises from the ambient value under pressure | established |
| B-03: peak 74.5 K at 146 GPa, 57.4 K at 210 GPa | established in part |
| C-01: superconductivity is enhanced under ultrahigh pressure | established |
| E-01: robustness not seen before in high-Tc oxides | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase of the as-grown film | 1 | Supported | none | Medium |
| A-02 | Ambient-pressure transition | 1 | Supported | none | High |
| A-03 | Before-transfer curve and intrinsic superconductivity | 1 | Partially Supported | Minor | Medium |
| B-01 | Superconductivity up to 210 GPa | 3 | Partially Supported | Major | High |
| B-02 | Rise of onset Tc under pressure | 2 | Supported | none | High |
| B-03 | Peak value, peak pressure and decline | 2 | Partially Supported | Major | Medium |
| B-04 | Low-pressure slope | 2 | Contradicted | Minor | Medium |
| B-05 | Third sample reproduces the trend | 2 | Supported | none | High |
| B-06 | S#2 at 165 GPa | 2 | Supported | none | High |
| B-07 | Drops seen at 174 and 210 GPa | 2 | Supported | none | High |
| B-08 | Onset criterion matched to Ref. 2 | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Enhancement is not a broadening artefact | 2 | Supported | none | High |
| C-02 | Width growth is secondary | 1 | Supported | none | High |
| C-03 | Quoted midpoint values | 1 | Contradicted | Minor | High |
| C-04 | Field suppression at 80 GPa | 1 | Supported | none | High |
| C-05 | Hc2 increase under pressure | 2 | Partially Supported | Minor | Medium |
| C-06 | Agreement with Nd membranes in Hc2 | 1 | Supported | none | Medium |
| D-01 | Composition of the Nd membrane | 1 | Contradicted | Cosmetic | High |
| D-02 | Onset Tc of the discovery film | 1 | Partially Supported | Cosmetic | Medium |
| D-03 | Similar slopes in La and Nd below 60 GPa | 2 | Supported | none | High |
| D-04 | La onset lies below Nd at equal pressure | 2 | Supported | none | Medium |
| D-05 | Both compounds peak near 75 K | 2 | Unsupported | Major | High |
| D-06 | Other oxides fall above 7 GPa | 1 | Contradicted | Minor | Medium |
| D-07 | Suppression pressures of Bi-2212 and PLCCO | 1 | Supported | none | Medium |
| D-08 | Suppression pressure of BKBO | 1 | Partially Supported | Cosmetic | Medium |
| D-09 | Tl compound label in Fig. 5 | 1 | Contradicted | Cosmetic | High |
| E-01 | Unprecedented robustness among oxides | 3 | Supported | none | Medium |
| E-02 | Role of f moments and NiO2 planes | 2 | Unsupported | Major | High |
| E-03 | Pairing strength not suppressed | 3 | Unsupported | Major | High |
| E-04 | Mott-physics expectation | 2 | Unsupported | Minor | Medium |
| E-05 | First study of this membrane under pressure | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., arXiv:2604.09525 | full_text | confirmed |
| C-002 | Li et al., Nature 2019 (accepted manuscript) | full_text | confirmed |
| C-003 | Lee et al., Nature 2026 (journal version of Ref. 2) | abstract | confirmed |
| C-004 | Li et al., Ref. 62 (preprint) | full_text | confirmed |
| C-005 | Zhang et al., Ref. 8 (preprint) | full_text | confirmed |
| C-006 | Zhou et al., Ref. 12 (preprint) | full_text | confirmed |
| C-007 | Zhao et al., arXiv:2512.11439 | full_text | confirmed |
| C-008 | Han et al., Ref. 16 (preprint) | full_text | confirmed |
| C-009 | Li et al., Ref. 15 (preprint) | full_text | confirmed |
| C-010 | Deng et al., Ref. 13 (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information was not available and the arXiv listing has no ancillary files; no data files were available.
- Values were read from embedded raster figures (200 ppi).
- Refs. 8, 12, 13, 15, 16 and 62 were read as preprints and Ref. 1 as its accepted manuscript. The journal version of Ref. 2 was read as an abstract only.
- Refs. 3–7, 9–11 and 14, used for Fig. 5 and the novelty statement, were not opened; their records (except Ref. 11) matched. The plotted literature points were not checked against them; the assessment of E-01 takes their pressure ranges as Fig. 5 plots them, and the search for a comparable report was limited.
- Refs. 60 and 61 were opened only in passing and no finding rests on them. The benchmarks named by the checklist cards were not opened.
