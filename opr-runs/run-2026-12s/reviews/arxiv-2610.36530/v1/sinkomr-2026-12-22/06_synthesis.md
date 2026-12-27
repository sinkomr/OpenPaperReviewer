# Review of "Laser-induced 90-degree magnetization switching for single-element 2D sensing"

| | |
|---|---|
| Paper | arXiv:2610.36530v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes a magnetoresistive cross of two ellipses, one under a gold shield, whose sensing axis is rotated by 90° with a single laser pulse. The design is sensible, the device shows the expected AMR and planar Hall angular behaviour, and after one pulse the transverse response to a field along x changes with the predicted sign from two starting states. That supports a first indication of optically driven reorientation. It does not yet support toggling, a measured x-to-y change of sensitivity, near-complete rotation or a vector sensor: only one pulse per starting state and only one field axis are shown. The most specific problem is that the figure's own slopes give 69 % and 119 % switched fractions, while the printed 88 % and 94 % match, to within rounding, each slope divided by the other panel's reference. The supplement's equations also give a planar Hall slope √2 larger than stated, a correctable slip.

**In plain language.** The authors built a tiny magnetic sensor meant to change which direction it senses when hit by a laser flash. They show that one flash changes its electrical response in the expected way. They do not show that a second flash changes it back, or that it measures a field's direction. Some numbers need correcting.

## 2. What the paper establishes

- The macrospin model reproduces the butterfly shape of the measured loops (B-10).
- Elongated ellipses give the expected shape anisotropy, and the patterned device shows butterfly loops with jumps near 3.2 mT and standard angular AMR and planar Hall curves (A-01, B-04, B-06, B-07).
- The full Ta/Py/Co/Gd/Ta film shows 0.66 % AMR (B-01).
- The stated tip fluence is consistent with the stated beam profile (C-02).
- After one pulse, the planar Hall response to Hx has a slope with the predicted sign from both starting states (C-04), with modest statistical weight.
- Saturated states set with a permanent magnet are used as references, and the beam profile is documented.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: One pulse and one field axis do not show toggling or a vector sensor (C-07, C-08, C-09, C-10, D-01)

Fig. 4 has one pulse from M→ and one from M←. No state receives a second pulse, so toggling is not shown. Only Hx is swept, so loss of the y response is never measured. The opposite post-pulse signs indicate that the two ellipses switch unequally, but the shielded one is not observed to stay unswitched. No field vector is reconstructed and no noise or cross-axis figure is given. Single-pulse toggling is well established in related materials [C-002, C-003, C-009, C-010], which makes the mechanism plausible but does not show it in this stack. Resolution: PHE after each of many pulses, Hx and Hy sweeps in each state, and magnetic imaging.

#### I-2: The switched percentages do not follow from the figure (C-05, C-06)

From the vector data of Fig. 4, the slopes are +0.320 (4b) and −0.404 (4d) ×10⁻³ %/mT; the dashed references are 0.461 and 0.341. Measured over reference gives 69 % and 119 %. To within rounding, the printed 94 % is 0.320/0.341 and 88 % is 0.404/0.461, which suggests the references were exchanged in the calculation (an inference; the 4b dashed line agrees with the M↑ slope in Fig. S3c). After subtracting the pre-pulse slopes the values are 50 % and 66 %. A fraction above 100 % and references that differ by 35 % between states equal by symmetry show that "almost completely rotated" is not determined. Resolution: state the fits and references, with errors that include correlated noise.

#### I-3: The null response and the drift correction are not secure (C-03, B-03)

Fig. 4c, described as flat, has a slope of −0.18×10⁻³ %/mT, about half the post-pulse signals. A linear drift correction is applied without description to sweeps whose result is a linear slope. Resolution: raw forward and backward sweeps and the subtracted drift.

#### I-4: Quantitative agreement with the model and the film is not shown (B-08, B-09)

At zero field, Fig. S3a puts the two remanent states at 0.91 and 0.75 of the range from R⊥ to R∥, while the model requires their mean to be 0.50 for any f. Current partly following the arms, or arm magnetization away from ±45°, could explain this (hypotheses, untested). Separately, dilution by shunting is plausible, but a permalloy-only magnetoresistance (0.69 %) from a resistor model is compared with the whole-stack film value (0.66 %). The model uses bulk ρTa = 12.4 µΩ cm; sputtered β-Ta has been measured near 185 µΩ cm [C-008] (the paper's Ta phase is not stated), and the electrode geometry is missing. Resolution: measured sheet resistances, the same model for film and device, and a current and magnetization simulation of the cross.

#### I-5: The 500 nm resolution is a design argument, not a result (D-02)

No spatial measurement is made. AMR comes mainly from the 8 µm arms. The planar Hall locality relies on arm cancellation in a uniform field, which fails in a gradient. Resolution: scan a localised field source.

## 4. Minor and cosmetic points

- A-02: 4×10⁻³ Msat matches a 2 nm film, not the 6 nm trilayer (the review gets 14.6 mT at 1 MA/m for 6 nm). Supp. Sec. 2 writes HK with Msat² (dimensionally wrong).
- A-05: the supplement's Eqs. S1–S4 give a planar Hall slope fΔρ/√2, not fΔρ/2 (Eq. 1b, Table I).
- B-11: with that correction and one Δρ (0.022 %), the f estimates are 0.16, 0.26 and 0.19, so f ≈ 0.2 largely survives; with the Δρ apparently used for the planar Hall value (0.034 %) the third is 0.12. State the Δρ and errors.
- A-03, A-04: the simulation is a Py-only cross with unstated damping.
- A-07: tip cancellation holds only for an ideal symmetric cross in a uniform field.
- B-02: "typical for a 2 nm NiFe film" is uncited.
- B-05: HK = 2Hswitch assumes coherent rotation.
- C-01: no data for the 10 mJ/cm² threshold.
- D-03: the resolution comparison is by nominal footprint; ref. 11's size was not checked.
- D-04, D-05: single-element two-axis sensing with crossed ellipses is prior work [C-011]; the optical route appears new.
- D-07: ref. 9 supports picotesla noise in large devices, not sub-micron ones.
- Wording: "a single laser pulses", "eaxy axis", "patterend"; the first paragraph of Supp. Sec. 3 ends mid-sentence; p. 3 points to Supp. Sec. 3 for Oersted-field data that it does not contain; the supplement calls the device 1.0 µm wide, the main text 0.5 µm ellipses; the equation number S1 is reused across Supp. Secs. 2, 3 and 4.

## 6. References

Refs. 2, 12, 21, 24, 25, 15 and 16 support their use (16 and 15 for related, not identical, systems). Ref. 9 supports its sentence only in part. Ref. 11 could not be judged for device size (abstract only).

## 7. Methods

Sound: angular sweeps, saturated-state references, beam characterisation, the minimisation in the macrospin model. Gaps: undescribed drift correction, single traces, no device count, no error budget, one pulse per state, no imaging, a model with a √2 slip and a zero-field level mismatch, no data statement.

## 8. What would settle the open questions

1. PHE after each of at least ten consecutive pulses, with Hx and Hy sweeps (I-1).
2. Magnetic imaging of the cross before and after pulses (I-1, I-2, I-4).
3. Raw up/down sweeps, drift model and fits for Fig. 4 (I-2, I-3).
4. A current-distribution simulation and corrected Eq. 1b (I-4).
5. Measured sheet resistances and geometry (I-4).
6. A local-field scan (I-5).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-07: single pulse toggles the centre by 90° | established in part |
| C-08: sensitivity toggled between x and y | established in part |
| C-09: toggles with each successive pulse | established in part |
| D-01: single-element 2D vector sensor | established in part |
| D-02: both components at one place, 500 nm resolution | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | shape anisotropy | 1 | Supported | | High |
| A-02 | HK estimate | 1 | Partially Supported | Minor | Medium |
| A-03 | micromagnetic check | 1 | Partially Supported | Minor | Medium |
| A-04 | 2 ns settling | 1 | Partially Supported | Minor | Medium |
| A-05 | PHE slope formula | 1 | Contradicted | Minor | High |
| A-06 | one component per state | 1 | Supported | | High |
| A-07 | tip cancellation | 2 | Partially Supported | Minor | Medium |
| A-08 | AMR from tips | 1 | Supported | | Medium |
| B-01 | film AMR | 1 | Supported | | High |
| B-02 | typical AMR, Gd | 1 | Partially Supported | Minor | Medium |
| B-03 | drift correction | 2 | Cannot Evaluate | Major | High |
| B-04 | switching field | 1 | Supported | | High |
| B-05 | HK = 2Hswitch | 1 | Partially Supported | Minor | Medium |
| B-06 | angular dependence | 1 | Supported | | High |
| B-07 | device AMR/PHE values | 1 | Supported | | Medium |
| B-08 | permalloy vs film | 2 | Partially Supported | Major | High |
| B-09 | quantitative agreement | 2 | Partially Supported | Major | High |
| B-10 | model reproduces loop | 2 | Supported | | Medium |
| B-11 | three f estimates | 2 | Partially Supported | Minor | High |
| C-01 | threshold fluence | 2 | Unsupported | Minor | High |
| C-02 | applied fluence | 1 | Supported | | Medium |
| C-03 | flat null | 2 | Contradicted | Major | Medium |
| C-04 | slopes after pulse | 2 | Supported | | Medium |
| C-05 | switched percentages | 2 | Contradicted | Major | High |
| C-06 | near-complete rotation | 2 | Unsupported | Major | High |
| C-07 | single-pulse 90° toggle | 2 | Partially Supported | Major | Medium |
| C-08 | x to y sensitivity | 2 | Partially Supported | Major | High |
| C-09 | successive pulses | 2 | Partially Supported | Major | High |
| C-10 | shield protects ellipse | 2 | Partially Supported | Major | High |
| C-11 | AOS field-free | 1 | Supported | | High |
| C-12 | AOS repeatable | 1 | Supported | | Medium |
| D-01 | 2D vector sensor | 2 | Partially Supported | Major | Medium |
| D-02 | 500 nm local sensing | 2 | Partially Supported | Major | High |
| D-03 | better resolution | 2 | Partially Supported | Minor | Medium |
| D-04 | unexplored path | 2 | Partially Supported | Minor | Medium |
| D-05 | milestone | 2 | Partially Supported | Minor | Medium |
| D-06 | existing designs | 1 | Supported | | Medium |
| D-07 | sub-micron, picotesla | 1 | Partially Supported | Minor | Medium |
| D-08 | TMR compatibility | 1 | Supported | | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chaves et al. 2008 (ref. 9) | abstract | confirmed |
| C-002 | Peeters et al. 2022 (ref. 21) | full text | confirmed |
| C-003 | Lalieu et al. 2017 (ref. 16) | abstract | confirmed |
| C-004 | Das et al. 2020 (ref. 24) | full text | confirmed |
| C-005 | Shiogai et al. 2021 (ref. 12) | full text | confirmed |
| C-006 | Becker et al. 2022 (ref. 2) | full text | confirmed |
| C-007 | Li et al. 2021 (ref. 11) | abstract | confirmed |
| C-008 | Allen et al., arXiv:1411.0601 | full text | confirmed |
| C-009 | Lin et al. 2023 (ref. 15) | abstract | confirmed |
| C-010 | Geiskopf et al., arXiv:2412.16005 | abstract | confirmed |
| C-011 | Das et al. 2024 (ref. 25) | abstract | confirmed |
| C-012 | Munafò et al. 2017 | full text | corrected |

## Appendix C: Limits of this review

- No raw data; Fig. 4 slopes come from the plotted (processed) points. Correlated-noise errors are a rough AR(1) estimate.
- The assignment of the exchanged references is inferred from a numerical match.
- Ref. 11 was read as abstract only; refs. 6, 22, 23 and 29 were not record-checked; refs. 13 and 14 were not re-read.
- The literature search for prior optical reprogramming was brief.
