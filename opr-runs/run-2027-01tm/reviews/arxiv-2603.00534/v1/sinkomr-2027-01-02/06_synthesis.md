# Review of "Pressure-tuned double-dome superconductivity in KZnBi with honeycomb lattice"

| | |
|---|---|
| Paper | arXiv:2603.00534v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, Hall, magnetoresistance and XRD under pressure on KZnBi, with DFT calculations. The central observation stands: resistive superconductivity appears under pressure, with two maxima of onset Tc separated by a dip near 7 GPa, and the crystal changes structure near 2 GPa. The explanation offered does not stand as written. Tc keeps rising through the structural transition, rather than only until it sets in; the Hall data do not show a carrier switch, and the reported carrier densities cannot reproduce the Hall and magnetoresistance data together; the calculated electronic change is at 15.6 GPa, not 7 GPa; and the superconducting phase above about 3 GPa has no honeycomb layers. Several numbers need correction (Hc2 slopes, Tc criterion, discontinuity pressure). The single most important point: the mechanism and honeycomb interpretation rest on links that the paper's own figures do not support.

**In plain language.** Squeezing this crystal makes it superconduct at up to about 7–8 K, and the temperature goes up, down, up and down again as pressure rises. That pattern is reasonably well shown. Why it happens is not: the crystal rearranges at low pressure into a form without the honeycomb sheets, and the proposed change in the electrons near 7 GPa has not been demonstrated.

## 2. What the paper establishes

- A structural transition between 1.7 and 2.8 GPa with a volume drop of about 12 % (A-04), and an unchanged diffraction pattern below it (A-03).
- Superconductivity with zero resistance from about 1.2 GPa (B-03), a first maximum of about 7 K near 2.5 GPa (B-06), and two maxima of onset Tc in two independent runs (B-08, B-05); the shape survives a midpoint criterion in Run I.
- A gradual fall of Tc from the completion of the structural transition to about 7 GPa (E-04).
- Field suppression of the transition, Hc2(0) of about 3.3 T at 15.3 GPa and the derived coherence length, below the Pauli limit (B-10 to B-13).
- Non-monotonic magnetoresistance and a multi-carrier Hall response (C-01, C-02), with room-temperature resistivity falling sharply to about 3 GPa (C-08).
- In the calculations, a surface-state crossing at X-bar (D-04) and a semimetallic band structure along the plotted paths (D-01).

Background statements that stand: A-01, A-02, B-01, B-02, B-04, F-01.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The Tc rise does not end where the structural transition sets in (E-05, E-06)

XRD shows mixed phases at 1.7–2.2 GPa and only the new phase from 2.8 GPa (Fig. 3a). Onset Tc goes from 3.5 K at 1.9 GPa to 6.95 K at 2.7 GPa (Run III) and peaks at 2.6 GPa in Run I. So in these runs the enhancement proceeds with the transition, and the first maximum belongs to the high-pressure or mixed phase; Tc falls only once the transition is complete. The conclusion's "until a structural phase transition occurs around 2 GPa" needs rewording. Run II (6.7 K at 1.3 GPa, flat to 4.1 GPa) is the exception and may reflect pressure differences. Same-medium XRD and transport would settle it.

#### I-2: The two-carrier analysis does not support its densities (C-03, C-05, E-01, C-07)

ρyx is positive at every pressure and field. Electrons are nevertheless reported as majority by about 100 times. With the Fig. 5a densities, Eq. (1) can roughly follow the 0.8 GPa Hall curve only with an unphysical resistivity and magnetoresistance; once MR(9 T) = 20 % is required, the Hall error is 12 % (methods Topic 2). Above 7 GPa the sign does not change; a slight curvature fades. What remains is that MR and Tc change trend near 7 GPa.

![Two-band model against digitised data](figures/two_band_0p8GPa.png)

*Blue dashed: Eq. (1), paper's densities, fitted to Hall only; orange dotted: same densities, fitted to Hall and MR(9 T); green: densities free. Points digitised from Fig. 2 of Pei et al., arXiv:2603.00534v1 (CC BY-NC-ND 4.0); model curves added by this review.*

#### I-3: The proposed electronic transition is not linked to the second dome (E-02, E-03, D-07)

The calculated hole pocket appears between 11.0 and 15.6 GPa, and the text says the bands are largely unchanged below 15.6 GPa. This does not support a transition near 7 GPa. The DOS has a dip near 7 and a peak near 10 GPa, but covers nothing below 2.8 GPa, varies by about 15 % and does not follow Tc point by point. Electron-phonon calculations of Tc would test it.

#### I-4: The second-dome value and run-to-run reproducibility (B-07, B-09)

Only Run III reaches about 8 K (8.1 K at 9.1 GPa, 7.85 K at 10.5 GPa); Run I gives 6.95 K. Near 2 GPa the runs give about 3 to 7 K. The "consistent and reproducible" statement holds for the occurrence of superconductivity, not for Tc values. Per-run curves and media are needed.

#### I-5: Structure identification and topology cannot be checked (A-07, D-03)

The refinements and the Z2 figures are in supplements that are not posted, and spin-orbit coupling is never mentioned. These may well be correct; they cannot be judged.

#### I-6: The honeycomb correlation and framing (F-04, F-05, F-06, F-07)

The high-pressure phase is a 3D Zn–Bi network (p. 10), so most of the phase diagram is not a honeycomb superconductor. Fig. 6 has two hand-drawn bands. Its "α-Ga" point at 10 K matches a theoretical prediction for monolayer gallenene, not bulk gallium [C-003, C-004]. The statement that "honeycomb lattice compression universally enhances Tc" is contradicted by MgB2, the figure's anchor, where dTc/dP is about −1.1 K/GPa [C-002].

## 4. Minor and cosmetic points

- B-14: the Hc2 slopes are in the wrong units and should be corrected: at 15.3 GPa the plotted points give about 0.6 T/K, not 4.03 T/K; both quoted values match slopes against T/Tc, in tesla.
- B-15: with correct units the two pressures may not differ at all (Tc at 2.4 GPa is not stated; Run IV has 3.1 K).
- C-04: the densities peak at 2.9 GPa as plotted, but they are not established and the Tc maximum is broad.
- D-05: no measurement probes topology; the abstract's and conclusion's "calculations indicate" is the supportable wording.
- A-05: the 1.5 GPa calculated transition pressure is not shown.
- A-06: hull and phonon figures unavailable.
- A-08: volume step is at about 1.7 GPa, not 2.8 GPa.
- A-09: Birch–Murnaghan curves announced but not drawn.
- B-16: caption says 10 %, data and text use 90 %.
- C-06: carrier increase as cause of Tc rise is untested.
- D-02: no critical pressure is located.
- D-06: (010) surface states not checked.
- F-02: correlation rests on chosen compounds.
- F-03: ref. 27 finds superconductivity in FePSe3, not FePS3.
- F-08: no transport pressure medium stated.

## 6. References

Refs. 9, 13, 25 and 30 support their use; 8 in part; 28 in part (abstract only); 27 only for FePSe3; 46 supports the CaSi2 structure but not the 14 K value, whose source is not cited; 47 does not support the "α-Ga" point; 3 was confirmed by record only.

## 7. Methods

Sound: several transport runs, zero resistance, field suppression, dense XRD series. Gaps: no transport medium or uncertainties, undefined onset, unvalidated two-carrier fits, mis-scaled slopes, spin-orbit treatment unstated, supplement not posted (05_methods.md).

## 8. What would settle the open questions

1. Release ρxx(B), ρyx(B), fits, mobilities and uncertainties (with item 2, the smallest set for I-1 and I-2).
2. Per-run Tc table (onset, midpoint, zero) with pressure media, and XRD under matching conditions.
3. Post the Supporting Information with refinements and Z2 data; state spin-orbit treatment.
4. Electron-phonon Tc and band structures on a fine pressure grid through 2–16 GPa.
5. A bulk probe of superconductivity at both maxima.
6. Refit Hc2 in T/K; rebuild Fig. 6 from measured values with a stated selection.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Structural transition | established |
| A-07: Pnma identification | not established |
| B-06: Maximum of 7 K at 2.5 GPa | established |
| B-07: Reentrant phase at 8 K | established in part |
| B-08: Double-dome phase | established |
| D-03: Z2 invariant | not established |
| E-01: Electronic transition near 7 GPa | established in part |
| E-04: Decrease after the transition | established |
| E-05: Enhancement until the transition | established in part |
| E-06: Two mechanisms | established in part |
| F-07: Honeycomb platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient structure | 1 | Supported | — | Medium |
| A-02 | Surface superconductivity at ambient | 1 | Supported | — | Medium |
| A-03 | Hexagonal phase retained at low pressure | 1 | Supported | — | Medium |
| A-04 | Structural transition | 2 | Supported | — | High |
| A-05 | Predicted Pnma onset pressure | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | Stability of Pnma | 2 | Cannot Evaluate | Minor | High |
| A-07 | Pnma identification | 2 | Cannot Evaluate | Major | High |
| A-08 | Discontinuity pressure | 1 | Contradicted | Minor | High |
| A-09 | Equation-of-state fits | 1 | Contradicted | Cosmetic | High |
| B-01 | 220 K anomaly | 1 | Supported | — | High |
| B-02 | Metallic above 3 GPa | 1 | Supported | — | High |
| B-03 | Onset of superconductivity | 2 | Supported | — | High |
| B-04 | Run I first maximum | 2 | Supported | — | Medium |
| B-05 | Second Run I maximum and decline | 2 | Supported | — | High |
| B-06 | Maximum of 7 K at 2.5 GPa | 2 | Supported | — | Medium |
| B-07 | Reentrant phase at 8 K | 2 | Partially Supported | Major | High |
| B-08 | Double-dome phase | 2 | Supported | — | Medium |
| B-09 | Reproducibility across runs | 2 | Partially Supported | Major | High |
| B-10 | Field suppression at 15.3 GPa | 1 | Supported | — | High |
| B-11 | Upper critical fields | 1 | Supported | — | High |
| B-12 | Coherence lengths | 1 | Supported | — | High |
| B-13 | Below Pauli limit | 1 | Supported | — | High |
| B-14 | Hc2 slopes | 2 | Contradicted | Minor | High |
| B-15 | Different superconducting states | 2 | Unsupported | Minor | Medium |
| B-16 | Criterion for Tc in Fig. 1d | 1 | Contradicted | Minor | High |
| C-01 | Non-monotonic MR | 1 | Supported | — | High |
| C-02 | Multiband Hall response | 1 | Supported | — | High |
| C-03 | Two-band fits | 2 | Unsupported | Major | Medium |
| C-04 | Carrier peak and Tc | 2 | Unsupported | Minor | Medium |
| C-05 | Electron majority | 2 | Unsupported | Major | Medium |
| C-06 | Carrier increase raises Tc | 2 | Unsupported | Minor | Medium |
| C-07 | Switch to hole-type conduction | 2 | Unsupported | Major | High |
| C-08 | Resistivity and MR trends | 1 | Supported | — | High |
| D-01 | Semimetal with gap | 2 | Supported | — | Low |
| D-02 | Hole pocket at 15.6 GPa | 2 | Partially Supported | Minor | Medium |
| D-03 | Z2 invariant | 2 | Cannot Evaluate | Major | High |
| D-04 | Surface Dirac cone | 2 | Supported | — | Medium |
| D-05 | Coexistence demonstrated | 3 | Unsupported | Minor | High |
| D-06 | Earlier surface states | 1 | Cannot Evaluate | Minor | Low |
| D-07 | DOS explains Tc | 2 | Unsupported | Major | Medium |
| E-01 | Electronic transition near 7 GPa | 2 | Partially Supported | Major | High |
| E-02 | Reentrance from electronic transition | 2 | Unsupported | Major | High |
| E-03 | Support from calculations | 2 | Contradicted | Major | High |
| E-04 | Decrease after the transition | 2 | Supported | — | Medium |
| E-05 | Enhancement until the transition | 2 | Partially Supported | Major | Medium |
| E-06 | Two mechanisms | 2 | Partially Supported | Major | High |
| F-01 | Honeycomb superconductor Tc values | 1 | Supported | — | High |
| F-02 | Negative correlation of Tc | 2 | Partially Supported | Minor | High |
| F-03 | FePX3 under pressure | 1 | Partially Supported | Minor | High |
| F-04 | Inverse linear correlation | 3 | Unsupported | Major | High |
| F-05 | Universal enhancement under pressure | 3 | Contradicted | Major | High |
| F-06 | Design principle | 3 | Unsupported | Major | High |
| F-07 | Honeycomb platform | 2 | Partially Supported | Major | High |
| F-08 | Clean tuning parameter | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Song et al. 2021 | abstract | confirmed |
| C-002 | Tomita et al. 2001 | full_text | confirmed |
| C-003 | Petrov et al. 2021 | full_text | confirmed |
| C-004 | Zeng et al. 2022 | full_text | confirmed |
| C-005 | Wang et al. 2018 | full_text | confirmed |
| C-006 | Sanfilippo et al. 2000 | abstract | confirmed |
| C-007 | Bordet et al. 2000 | abstract | confirmed |
| C-008 | Zhang et al. 2025 | full_text | confirmed |
| C-009 | Ryu et al. 2011 | abstract | confirmed |
| C-010 | Carnicom et al. 2018 | full_text | confirmed |
| C-011 | Pei et al. 2023 | full_text | confirmed |
| C-013 | Nagamatsu et al. 2001 | metadata | unverified |

## Appendix C: Limits of this review

- Figs. S1–S11 and Table S1 were not available; no published version was found.
- Ref. 28 was read as abstract only; several sources were read as arXiv preprints, published versions not opened.
- Plot values were read by eye or by pixel colour from the PDF; uncertainties are given in 00_extraction.md.
- Phase 7 was run by a separate agent; its changes are logged in 07_verification.md.
- The two-band test rests mainly on the 0.8 GPa data (one check at 2.9 GPa); where zero-field resistivity is used it is interpolated from Run I.
- Standard-practice benchmarks marked "unverified judgement" rest on the reviewer's knowledge, not on an opened source.
