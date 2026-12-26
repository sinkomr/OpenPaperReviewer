# Review of "High-field Josephson effect enabled by a moiré Hofstadter spectrum"

| | |
|---|---|
| Paper | arXiv:2607.11721v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ballistic graphene/hBN moiré Josephson junctions whose supercurrent survives to high magnetic fields in the electron moiré minibands, and attributes this to dispersive Hofstadter bands. The core observation holds: periodic I_c(B) interference is shown up to 4.5 T, above a non-aligned control junction and above the simple cyclotron bound. The stated reach of about 6 T is not shown as interference; at 5.7 T the data are a partial dV/dI dip with finite resistance. The Hofstadter explanation is plausible but rests on a visual comparison, with no measurement of where the high-field current flows.

**In plain language.** Magnetic fields normally destroy the lossless current that can pass between two superconductors through a thin conductor. Here a sheet of graphene laid at a slight angle on boron nitride keeps that current at unusually high fields. The data show this clearly up to 4.5 tesla, less clearly near 6 tesla. Why it happens is suggested by calculation but not yet tested.

## 2. What the paper establishes

- Fabry-Pérot oscillations of the supercurrent on both sides of the hole satellite point, checked in the normal state (A-04), and a uniform supercurrent near zero field (A-03).
- Landau fans and butterfly structure (B-01); the 2r_c = L boundary in the main Dirac cone (B-02, B-03).
- Periodic interference in the moiré minibands at 2.5 to 4.5 T with repeated scans (C-03), I_c near 48 nA at 2.5 T (C-04), with irregular amplitude (C-07), unlike chiral quantum Hall supercurrent (C-09, E-04).
- A non-aligned junction loses its pockets below the simple bound while the moiré junctions do not (C-12, E-01, D-01).
- The band calculation shows overlapping dispersive bands at higher filling (D-02, D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The evidence stops short of about 6 T (C-01, C-02, E-03)

The abstract states phase-coherent interference up to about 6 T. The highest interference pattern is at 4.5 T (Fig. S11c); GH2 stops at 3.5 T (Fig. S13c). At 5.7 T (Fig. 2b) the zero-bias dV/dI is about 75 Ω against about 330 Ω at high bias, with no coherence peaks. Zero resistance is shown to about 4 T. The conclusion's extension of the field limit to 6 T should read about 4.5 T unless interference near 6 T is added.

#### I-2: The Hofstadter-band mechanism is supported only qualitatively (D-05, D-06)

Calculated ⟨v²⟩ and measured 1/R both grow with filling and weaken with field, and some peaks coincide, but others do not and no correlation measure or null comparison is given (Fig. 3). ⟨v²⟩ was used as a normal-state conductivity proxy in its source [C-008], not as a predictor of supercurrent. The paper calls its crossover criterion a conjecture; the abstract does not.

#### I-3: Where the high-field current flows is not determined (C-08)

The irregular oscillations are attributed to chaotic bulk trajectories as in Ref. 20. That work places such states near the edges and states that bulk Andreev states cannot exist at high field [C-001]. The paper argues that Hofstadter bands lift that restriction (p. 6), which is the hypothesis at issue, and no high-field measurement here separates bulk, edge and filament paths.

## 4. Minor and cosmetic points

- D-03 (Contradicted): E_Th = ħv_H/L = Δ with Δ = 1.4 meV and L = 200 nm gives v_H = 4.25×10⁵ m/s, which is 0.53 v_F for the v_F = 0.8×10⁶ m/s of the calculation, not 0.42. The threshold ⟨v²⟩/v_F² is then 0.28, not 0.17. It is a soft short-junction criterion (p. 6), so the number needs correcting but no conclusion turns on it.
- A-06: the long-ballistic analysis is not self-consistent. δE changes by 1.6 while 1/L changes by 3 (Fig. S8c), and the paper's formula applied device by device gives v_F = 0.60, 0.76, 1.00 and 1.13×10⁶ m/s. The cited source of the formula finds δE suppressed in shorter junctions comparable to ξ [C-004]. The devices show ballistic signatures, not the long limit, which no headline conclusion needs.
- A-01: high-field results come from two of four devices.
- A-02: I_c vanishes near n/n_s = −1 and neutrality.
- A-05: text gives v_F 0.8×10⁶ m/s in the Dirac cone; SI gives 0.7 ± 0.1.
- A-07: the 0.34×10⁶ m/s from δE is a slope of a fit with a large intercept.
- B-05: the 2.5 T prior results are not all bulk states [C-001, C-002, C-003].
- C-05: eΔ/h (54 nA) is 2π below the standard single-mode eΔ/ħ (341 nA) [C-005].
- C-06: the Fraunhofer envelope at 4.3 T is about 0.16 nA, not 0.01 nA.
- C-10: faint fan lines cross the superconducting region above about 4 T.
- C-11: GH2 features above 3 T are resistive and none is shown at 5 T.
- E-02: Fraunhofer patterns are shown only in the electron miniband.
- Page 20: ±6×10¹² cm⁻² corresponds to n/n_s ≈ ±2.4, not ±2.7. Fig. 3 caption (one valley) differs from SI Eq. (55) (two valleys). Some SI calculation panels carry placeholder headers.

## 6. References

Ref. 20 supports the irregular pockets and the eΔ/h convention but not bulk states at high field. Refs. 13 and 21 support supercurrents to 2 and 2.4 T in quantum Hall settings. Ref. 30 supports the exponential law in the long limit only. Ref. 47 supports ⟨v²⟩ for normal-state conductivity. Ref. 38 is prior work in the diffusive regime. All were read as preprints.

## 7. Methods

Sound: slow, trained field sweeps with repeated scans; raw maps; a non-aligned control; normal-state maps at 200 nA; a documented band calculation. Gaps: no stated high-field superconductivity criterion, a by-eye theory comparison, no high-field current localisation, data on request and no code.

## 8. What would settle the open questions

1. Interference maps and temperature dependence at 5.5 to 6 T (I-1).
2. Point-by-point correlation of 1/R with ⟨v²⟩ against density-of-states and shifted-map nulls, with the threshold recomputed (I-2).
3. Width or length dependence at fixed twist angle to locate the current and test the velocity scaling (I-2, I-3).
4. A finite-ξ fit of δE across the four devices (A-06).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Fabry-Pérot across Dirac cone and minibands | established |
| C-01: superconductivity up to about 6 T | established in part |
| C-02: interference up to about 6 T | established in part |
| D-05: 1/R correlates with calculated velocity | established in part |
| D-06: dispersive bands explain survival | established in part |
| E-01: moiré junctions overcome the field constraint | established |
| E-03: field limit extended to 6 T | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Replication across devices | 2 | Partially Supported | Minor | High |
| A-02 | Zero resistance at all densities | 1 | Partially Supported | Minor | High |
| A-03 | Uniform supercurrent at low field | 1 | Supported | none | High |
| A-04 | Fabry-Pérot in the Dirac cone and minibands | 2 | Supported | none | Medium |
| A-05 | Miniband Fermi velocity | 2 | Partially Supported | Minor | High |
| A-06 | Long-ballistic regime | 2 | Partially Supported | Minor | Medium |
| A-07 | v_F from the thermal decay | 2 | Unsupported | Minor | High |
| A-08 | First ballistic Josephson effect across minibands | 2 | Supported | none | Medium |
| B-01 | Fan evolves into butterfly | 1 | Supported | none | High |
| B-02 | 2r_c = L matches onset of Landau levels | 1 | Supported | none | Medium |
| B-03 | Same boundary ends pockets in Dirac cone | 2 | Supported | none | Medium |
| B-04 | Chiral supercurrent thermally washed out | 1 | Supported | none | Medium |
| B-05 | Bulk Andreev states to 2.5 T in prior work | 2 | Partially Supported | Minor | High |
| C-01 | Superconductivity up to about 6 T | 3 | Partially Supported | Major | High |
| C-02 | Phase-coherent interference up to about 6 T | 3 | Partially Supported | Major | High |
| C-03 | Oscillating I_c shows coherence | 2 | Supported | none | High |
| C-04 | I_c of 48 nA at 2.5 T | 1 | Supported | none | High |
| C-05 | Comparable to single-mode limit | 2 | Partially Supported | Minor | High |
| C-06 | Expected Fraunhofer I_c at 4.3 T | 1 | Partially Supported | Cosmetic | High |
| C-07 | Irregular period and amplitude | 2 | Supported | none | Medium |
| C-08 | Attribution to chaotic billiard of trajectories | 3 | Unsupported | Major | Medium |
| C-09 | Not the chiral quantum Hall mechanism | 2 | Supported | none | Medium |
| C-10 | No Landau quantization where pockets appear | 2 | Partially Supported | Minor | Medium |
| C-11 | Second device shows equivalent trends | 2 | Partially Supported | Minor | High |
| C-12 | Non-moiré control ends below 2r_c = L | 2 | Supported | none | Medium |
| D-01 | Zero-field Fermi surfaces cannot explain the range | 2 | Supported | none | Medium |
| D-02 | Breakdown yields dispersive bands | 2 | Supported | none | Medium |
| D-03 | Threshold velocity | 2 | Contradicted | Minor | High |
| D-04 | Dispersive range narrows with field | 2 | Supported | none | Low |
| D-05 | 1/R map correlates with calculated velocity | 2 | Partially Supported | Major | Medium |
| D-06 | Dispersive bands are why superconductivity survives | 3 | Partially Supported | Major | Medium |
| E-01 | Moiré junctions overcome the field constraint | 3 | Supported | none | Medium |
| E-02 | Fraunhofer across Dirac cone and minibands | 2 | Partially Supported | Minor | High |
| E-03 | Field limit extended from 2.5 to 6 T | 3 | Partially Supported | Major | High |
| E-04 | Distinct from chiral Josephson effect | 2 | Supported | none | Medium |
| E-05 | New platform for high-field interferometry | 2 | Supported | none | Medium |
| E-06 | Brown-Zak oscillations | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ben Shalom et al., Quantum oscillations of the critical current and high-field superconducting proximity in ballistic graphene, Nature Physics 12, 318 (2016) | full_text | confirmed |
| C-002 | Amet et al., Supercurrent in the quantum Hall regime, Science 352, 966 (2016) | full_text | confirmed |
| C-003 | Villani et al., Quasi-Φ0-Periodic Supercurrent at Quantum Hall Transitions, ACS Nano 19, 27370 (2025) | full_text | confirmed |
| C-004 | Borzenets et al., Ballistic Graphene Josephson Junctions from the Short to the Long Junction Regimes, Physical Review Letters 117, 237002 (2016) | full_text | confirmed |
| C-005 | C. W. J. Beenakker, Three "universal" mesoscopic Josephson effects, Transport Phenomena in Mesoscopic Systems, Springer (1992) | full_text | confirmed |
| C-006 | Indolese et al., Signatures of van Hove Singularities Probed by the Supercurrent in a Graphene-hBN Superlattice, Physical Review Letters 121, 137701 (2018) | full_text | confirmed |
| C-007 | Barrier et al., One-dimensional proximity superconductivity in the quantum Hall regime, Nature 628, 741 (2024) | full_text | confirmed |
| C-008 | Krishna Kumar et al., High-order fractal states in graphene superlattices, PNAS 115, 5135 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

All outside sources were read as arXiv preprints, by searching for the relevant passages; published versions were not opened. Refs. 17 to 19 of the SI (comparison v_F) and the doctoral thesis were not opened. The calculations were not rerun. Values read from colour maps and plots carry the stated reading uncertainty. Raw data were not available. The search for earlier ballistic moiré junctions cannot show that none exists.
