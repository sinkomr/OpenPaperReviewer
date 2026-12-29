# Review of "Superconducting proximity effect in a strongly correlated charge-transfer insulator"

| | |
|---|---|
| Paper | arXiv:2607.13873v1 |
| Notices on the paper | none found on arXiv; a version is listed in Phys. Rev. Lett. 137, 196201 (2026) and was not read |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds two kinds of lateral junction between monolayer H-NbSe2 (a superconductor) and T-NbSe2 (a correlated insulator), one by pushing islands together and one by a tip pulse, and reports meV-scale gaps on the T side, with weak sub-gap features near the continuous junction. The junction construction and the existence of gap-like features on T-NbSe2 near both junctions are shown. The physics built on them is weaker than stated. The single most important reason is that the H-NbSe2 gap is about five times the value reported for this monolayer on this substrate, including by a paper the authors cite (0.38 meV), while the main text says nothing about the tip that would decide whether this is a property of the sample or of the measurement. In addition, the in-gap features are small, clearly paired in only one spectrum, and not tested for Yu-Shiba-Rusinov (YSR) behaviour; the gap values in the text also differ from those marked in Fig. 2f.

**In plain language.** The authors joined a superconductor to an insulator at the atomic scale and saw signs that superconducting behaviour leaks across. That is plausible, but the measurements shown do not yet rule out that part of the signal comes from the microscope tip. The more exotic claim, bound states caused by tiny magnets at the junction, is a possibility rather than a demonstration.

## 2. What the paper establishes

- Both polytypes are identified by their charge-density-wave patterns, and T-NbSe2 shows the expected insulating spectrum (A-01, A-07).
- A lateral contact can be made by pushing one island against another (B-01), and T-phase regions can be written into an H-phase island by a tip pulse (C-01). Before-and-after images make both convincing.
- Next to the continuous junction, the outer spectral peaks on the T side coincide with those on the H side within about 0.1 mV (C-03).
- The peak position is lower on the T side of the pushed junction than on its H side (B-03, B-04, in narrower form).
- No sub-gap features appear in the pushed-junction spectra (C-08).
- The YSR energy expression quoted is the standard one (D-06).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form; each survives in a narrower one.

### 3.2 Major

#### I-1: The H-NbSe2 gap is far from the established value and the tip is not described (A-04, A-05)

Fig. 1e and Fig. 2f show peaks near ±2.2 mV, Fig. 3f near ±1.75 mV; the text says 1.8 meV. The paper's ref. [23] reports 0.38 meV at 0.34 K for monolayer NbSe2 on bilayer graphene (C-001), and ref. [15] gives an onset Tc of 1.9 K (C-002), for which BCS gives 0.29 meV. Even with the paper's 3 K, BCS gives 0.46 meV. One explanation (speculation, not tested here) is a superconducting tip, whose gap adds to the peak position. If so, a normal region would also show a gap without any proximity effect, and features inside the tip gap could not be ordinary YSR peaks. If the tip is normal, the large gap is itself a new result that needs temperature and field tests. A tip gap alone would not explain why the T-side peaks in Fig. 3f are as wide as the H-side ones. A spectrum with the same tip on graphene far from any NbSe2 island would help decide; graphene near such islands can itself show a proximity gap (ref. [22], C-011).

#### I-2: The weak-coupling proximity gap is narrower in support than stated (B-02, B-05, B-09)

A reduced gap-like feature on T-NbSe2 is shown at two points within about 1.8 nm of the interface. "Weak coupling" is assumed from the broken lattice, not measured. There is no isolated-island control, temperature or field dependence, or second junction, so "robust" and "conventional" are not shown.

#### I-3: The interfacial metallic state rests on unavailable data (B-06, B-08)

The suppression of the correlated gap, and the edge channel inferred from it, are shown only in Fig. S3, which was not obtained. Both are Cannot Evaluate: this is a limit of the review as much as of the paper.

#### I-4: Strong proximity and in-gap states are weaker than described (C-04, C-05, C-07)

At the farthest T point the sub-gap maxima are near −0.27 and +0.40 mV; at the nearer point only one, near −0.45 mV, is resolved. They are small, and their symmetry cannot be tested at the figure's resolution. One topograph cannot exclude defects or boundary states. The equal outer peaks support proximity only as far as the gap is shown to be superconducting.

#### I-5: Moments are not shown where the states are (D-04, D-05, D-08)

Fig. 4 is a T-on-H stack, not the lateral junction. Its Kondo peak is absent at about 0.8 and 1.7 nm from the edge, the distance range of the Fig. 3 features (0.4 to 1.4 nm). Absence of the peak is then read as retained spin. Ref. [28] finds only about 30% of stars singly occupied on 1H-NbSe2 (C-004).

#### I-6: The YSR assignment is one possibility (D-09, D-10)

No field, temperature, transmissivity or spatial-map data are given. The abstract's "consistent with" is a fair hypothesis if the tip is normal; the conclusion's "originating from exchange coupling" goes further than the data.

#### I-7: The platform claim (E-02)

The junctions can be made; their value for separating coupling regimes awaits controls and repeats.

## 4. Minor and cosmetic points

- The text's 1.8 and 1.1 meV are each 0.4 below the 2.2 and 1.5 mV marked in Fig. 2f, with no extraction rule; the reduction itself stands (B-03).
- The T-side gap is followed to the second star of David, about 1.8 nm, not over "several" (B-04).
- Screening as the cause of the gap suppression cannot be judged without Fig. S3. Ref. [28] reports charge transfer, not screening (C-004); calculations of the stack do attribute a lower U to dielectric screening (C-013), and p. 6 of the paper names several causes (B-07).
- The range of the in-gap states rests on Fig. S4; Fig. 3 shows no point beyond them (C-06).
- The broad V-shaped dip of Fig. 1e is not shown to be the CDW gap, reported as 8 meV wide (A-03).
- Tc of about 3 K is the exfoliated-device value; on graphene it is 1.9 K (A-06).
- The claimed agreement with earlier work does not extend to the gap value (A-08).
- Growth details are only in the Supplemental Material (A-02).
- Pulse duration: 20 ms in the text, 50 ms in the Fig. 3 caption (C-02).
- "Strong exchange coupling" is not a requirement for a YSR state; it sets the energy (D-07).
- One-moment-per-star holds for undoped monolayers (D-01). The Kondo assignment has no temperature or field test (D-02), and the two edge spectra differ from each other and from Fig. 1f (D-03).
- The priority claim depends on the YSR assignment (E-01).
- Cosmetic: ref. [33] is Nat. Commun. volume 15, not 5; "tempearature", "priscion", "mangetic", "illustrate" for "illustrated".

## 6. References

[15], [16] and [17] support their use in whole or part; [15] gives 1.9 K, not 3 K. [23] contradicts the gap magnitude. [28] does not itself support the screening argument. [32] is a TaSe2 study, so it supports the Kondo comparison only by analogy. [18], [29] and [31] support their use. [33] supports it, with a wrong volume number. [22] could not be judged from its abstract. Calculations not cited by the paper (arXiv:2403.03302) find interlayer charge transfer and dielectric screening in the stacked geometry (C-013).

## 7. Methods

Sound: in-situ construction of both junctions with before-and-after imaging. Gaps: tip state and spectroscopy settings not in the main text; no negative control or temperature/field dependence; one junction per type and short line cuts; moment and bound-state diagnostics missing; no processing description or data repository.

## 8. What would settle the open questions

The first two resolve most of the Major findings.

1. Tip material, and a spectrum with the same tip on an isolated T-NbSe2 island and on graphene far from any NbSe2 island.
2. Temperature and magnetic-field dependence of the H gap, T-side gap and sub-gap features.
3. Dense line cuts and maps on several junctions of each type.
4. Moment diagnostics at the lateral type-2 boundary, and transmissivity dependence of the sub-gap peaks.
5. Fig. S3 in the main text, with band shifts against distance.
6. Raw spectra and the gap-extraction rule.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: lateral contact made by pushing | established |
| B-02: weak electronic coupling | established in part |
| B-05: proximity gap, reduced, under weak coupling | established in part |
| C-01: continuous junction by tip pulse | established |
| C-03: T-side gap equals H-side gap | established |
| C-04: strong proximity effect | established in part |
| C-05: symmetric in-gap resonances | established in part |
| D-09: consistent with YSR | established in part |
| D-10: YSR from exchange coupling | established in part |
| E-02: model platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Parent phases identified by CDW | 1 | Supported | none | High |
| A-02 | MBE growth | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Wide dip assigned to the CDW gap | 1 | Partially Supported | Minor | Medium |
| A-04 | Superconducting gap on H-NbSe2 | 2 | Partially Supported | Major | Medium |
| A-05 | Gap magnitude 1.8 meV | 2 | Contradicted | Major | High |
| A-06 | Tc of about 3 K | 1 | Partially Supported | Minor | High |
| A-07 | T-NbSe2 charge-transfer insulator | 1 | Supported | none | Medium |
| A-08 | Agreement with previous studies | 1 | Partially Supported | Minor | High |
| B-01 | Lateral contact made by pushing | 2 | Supported | none | High |
| B-02 | Weak electronic coupling | 2 | Partially Supported | Major | Medium |
| B-03 | Gap falls from 1.8 to 1.1 meV | 2 | Partially Supported | Minor | High |
| B-04 | Gap persists over several SOD lengths | 2 | Partially Supported | Minor | Medium |
| B-05 | Proximity gap under weak coupling | 2 | Partially Supported | Major | Medium |
| B-06 | Correlated gap suppressed near interface | 2 | Cannot Evaluate | Major | High |
| B-07 | Screening closes the local gap | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | Metallic edge channel carries pairs | 2 | Cannot Evaluate | Major | Medium |
| B-09 | Conventional proximity effect | 2 | Unsupported | Major | Medium |
| C-01 | Pulse makes continuous junction | 2 | Supported | none | Medium |
| C-02 | Pulse duration | 1 | Contradicted | Minor | High |
| C-03 | T-side gap equals H-side gap | 2 | Supported | none | Medium |
| C-04 | Strong proximity effect | 2 | Partially Supported | Major | Medium |
| C-05 | Symmetric in-gap resonances | 2 | Partially Supported | Major | Medium |
| C-06 | Range of the in-gap states | 2 | Cannot Evaluate | Minor | High |
| C-07 | Defects ruled out | 2 | Unsupported | Major | Medium |
| C-08 | No in-gap states at weak coupling | 1 | Supported | none | Medium |
| D-01 | One moment per star of David | 1 | Partially Supported | Minor | Medium |
| D-02 | Kondo resonance in the island interior | 1 | Partially Supported | Minor | Medium |
| D-03 | Edge spectra lose the Kondo peak | 2 | Partially Supported | Minor | Medium |
| D-04 | Spins retained near the edge | 2 | Unsupported | Major | Medium |
| D-05 | Cooperative origin of the in-gap states | 2 | Unsupported | Major | Medium |
| D-06 | YSR energy formula | 1 | Supported | none | High |
| D-07 | Strong exchange said to be required | 1 | Contradicted | Minor | High |
| D-08 | Conditions fulfilled at type-2 | 2 | Unsupported | Major | High |
| D-09 | Consistent with YSR | 2 | Partially Supported | Major | Medium |
| D-10 | YSR states from exchange coupling | 2 | Partially Supported | Major | Medium |
| E-01 | Priority claim | 2 | Partially Supported | Minor | Medium |
| E-02 | Model platform | 1 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wan et al. 2022 [23] | full_text | confirmed |
| C-002 | Ugeda et al. 2016 [15] | full_text | confirmed |
| C-003 | Xi et al. 2016 [16] | full_text | confirmed |
| C-004 | Huang et al. 2025 [28] | full_text | confirmed |
| C-005 | Liu et al. 2021 [18] | full_text | confirmed |
| C-006 | Wan et al. 2023 [32] | full_text | confirmed |
| C-007 | Balatsky et al. 2006 [31] | full_text | confirmed |
| C-008 | Li et al. 2024 [33] | full_text | confirmed |
| C-009 | Zhang et al. 2024 [17] | abstract | confirmed |
| C-010 | Chen et al. 2025 [29] | abstract | confirmed |
| C-011 | Chen et al. 2023 [22] | abstract | confirmed |
| C-012 | Published version, Phys. Rev. Lett. 137, 196201 | metadata | unverified |
| C-013 | Pico et al., arXiv:2403.03302 | full_text | confirmed |
| C-014 | Rolih and Žitko [10], arXiv:2602.14796 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (methods, Figs. S1-S4) was not obtained: no arXiv ancillary files, and APS returned HTTP 403. It may answer several points above, especially the tip condition.
- The published PRL version was not read.
- [17], [22] and [29] were read as abstracts only; other sources as arXiv versions.
- Figure values were read from images of about 115 dpi native resolution; peak positions ±0.1 mV (±0.05 mV for relative sub-gap maxima), distances ±0.4 nm.
- No raw data were available. Priority claims were not searched exhaustively.
