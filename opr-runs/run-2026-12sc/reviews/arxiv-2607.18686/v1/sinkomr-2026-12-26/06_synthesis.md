# Review of "Incommensurate modulation with Q = 0 A-type Antiferromagnetic Order in CeRh2As2 revealed by NQR studies"

| | |
|---|---|
| Paper | arXiv:2607.18686v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 75As NQR and NMR on a cleaner crystal of CeRh2As2. It clearly shows a split As(2) line, a broadened but centred As(1) line, and a static field appearing close to the superconducting transition, above the 0.25 K of the earlier crystal. The interpretation goes further than the data. The As(1) line shape does not single out a two-dimensional incommensurate modulation; the stated simulation parameters do not reproduce the plotted As(1) field in this review's dipole calculation; and the NMR shift offered as confirmation of the 25 mT field is about twice what such a field produces, although the 25 mT from the zero-field splitting does not depend on it. The fluctuating-order and superconductivity-induced-order readings are possibilities, not demonstrations.

**In plain language.** The measurements show that in a better crystal the magnetism sets in at almost the same temperature as superconductivity. The detailed picture of how the magnetic moments are arranged is one possibility among several. Some of the supporting numbers do not add up as written.

## 2. What the paper establishes

- A cleaner crystal: narrower NQR lines and a sharper superconducting transition (A-01, A-02; A-03, A-04 as cited background).
- A resolved splitting at As(2) and a centred broadening at As(1) (B-01, B-06), with an abrupt onset of static field (B-08).
- In this crystal TN is within a few hundredths of a kelvin of TSC, and higher than in the earlier crystal (B-03, B-04). The RF heat-up test behind this is a real strength (A-05).
- No line-shape change at T0, but a loss of signal, stronger than before (E-04, E-05).
- The As(2) field is mainly along c and the As(1) field mainly in plane (C-02, C-04, C-05).
- A single-harmonic one-dimensional field distribution does not fit As(1) (D-02); q near π with in-plane moments gives the wrong As(1) field direction (D-09); the spectrum does not fix a small q (D-07); the UPt2Si2 precedent is correctly reported (D-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The in-plane incommensurate modulation is a candidate, not a finding (D-01, D-03)

A single broadened As(1) line shows a spread of static fields weighted toward zero. A two-dimensional modulation gives that; so could random or short-range in-plane components, or a long-period commensurate order (the paper notes q has little effect). The comparison uses one chosen broadening. Fig. S3(f), a rejected structure, matches the As(1) NQR line better than the chosen one and is excluded only by H||ab NMR with noisy baselines. Neutron data opened here find dynamic (π,π) correlations and do not test small-q order. Resolution: diffraction satellites, or a quantitative comparison with random-field models.

#### I-2: The stated simulation parameters do not give the plotted spectrum (D-04)

With the stated in-plane component of half the c-axis moment (c moment 0.20 µB from the As(2) field), a dipole sum gives at most 5.1 mT at As(1), against the 13 mT label of Fig. 4(d). The label needs an in-plane amplitude about 1.27 times the c moment, and the plotted width about 1.45 times (05_methods, Topic 4), which would make the in-plane part the larger one. A different convention or an extra coupling could explain this; none is stated.

#### I-3: The size of the moment increase (B-02)

The 25 mT zero-field splitting is compared with 16 mT obtained at 1.2 T from linewidth differences in the early crystal. The source of 16 mT is the 2024 NMR paper; the preprint of the cited 2023 letter says about 20 mT. The 2024 paper also says the early zero-field distribution is larger than the in-field one. A ratio of 1.5 is not established.

#### I-4: First-order-like onset (B-11)

The step lies between two temperature points, the coexisting signals are weak, and RF heating of the skin depth could produce coexistence without phase separation. A published specific-heat study reports a first-order magnetic transition on other crystals, which favours the idea but does not show it here.

#### I-5: Fluctuating order from T0 (E-02)

The signal loss and the later static field are observed. The quoted T2 change could account for the loss only with an echo delay near 4.7 ms (not stated); no 1/T1 is given for this crystal; T0 is not measured on it. That the loss comes from antiferromagnetic fluctuations rests mainly on µSR and on the earlier crystal's 1/T1T, which rises from T0; an ordered state is not shown.

#### I-6: Superconductivity inducing the static order (E-03)

The evidence is that TN and TSC coincide in one crystal. In the earlier crystal the static broadening appeared at 0.25 K, well below TSC = 0.37 K, which the paper ascribes to inhomogeneity. The µSR study the paper cites states that its data rule out TN coinciding with Tc (different crystals, Tc 0.3 K); the paper does not mention this. The same study does see fluctuations slowing below Tc, which favours a coupling without showing the cause.

## 4. Minor and cosmetic points

- B-07: Fig. S1(b) gives early normal-state and new AFM-state As(1) widths of about 84 and 157 kHz, not comparable.
- B-09: β = 0.025 is not determined; only β below about 0.15 follows.
- B-05, B-10: disorder sensitivity and phase coexistence need more crystals and pulse conditions.
- C-03: a 25 mT c-axis field shifts the As(2) line at 0.8 T by about 30 kHz, against 57-60 kHz observed (about 35 mT would be needed); Fig. S4(b) itself shows about 28 kHz. The 25 mT from the zero-field splitting stands.
- D-05: agreement of the model with the NMR spectra is qualitative.
- C-01: the 370 kHz splitting rests on fits without a stated background.
- D-06: the As(2) simulation lacks the central intensity seen at 0.09 K.
- D-08: the neutron and ARPES works report fluctuations and nesting near (π,π), not incommensurate modulations.
- D-11: no measurement ties a modulation to phase I.
- E-01: the timescale argument needs a fluctuation rate in a window of a factor of about 4, and was proposed in the cited µSR paper.
- E-06 (not evaluated), E-07: analogy and novelty statements.
- Cosmetic: TN is "~0.35 K" in one column of p.5 and about 0.37 K elsewhere; SM I refers to As(2) where As(1) seems meant; Fig. S3 caption "(g)(f)"; Fig. S4 axis labelled NQR for NMR data.

## 6. References

[13], [15], [10], [11], [14], [6], [29], [16], [31] (abstract) and [21] support their use. [26], [27] support in part. [17]: the preprint gives about 20 mT, published text not reached. [30] could not be opened.

## 7. Methods

Sound: matched normal-state comparison of crystals, immersion cooling, a heat-up test, stated field estimators, spectra shown over temperature, simulations shown against data. Gaps: thermometer temperature axis and unstated pulse power; unstated echo delay and no 1/T1; simulation moments and code not given; no uncertainties on β or TN; no data statement.

## 8. What would settle the open questions

1. Moment values, coupling and code for Figs. 4, S3, S4 (smallest step for I-2 and C-03).
2. The shift-to-field conversion for C-03.
3. Diffraction around Q = 0 for satellites, or lineshape fits against random-field models (I-1).
4. Pulse power and heating-corrected temperatures; volume fractions against temperature (I-4).
5. T2-corrected intensity and 1/T1 between T0 and TN (I-5).
6. TN and TSC tracked under field or across crystals (I-6); a common analysis of both crystals (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: larger moment, 1.5 times | established in part |
| B-03: TN almost identical to TSC | established |
| B-04: TN higher, transition more pronounced | established |
| B-08: abrupt onset of internal field | established |
| B-11: first-order-like onset | established in part |
| D-01: As(1) line indicates 2D incommensurate modulation | established in part |
| D-03: A-type plus incommensurate structure | established in part |
| E-02: slowly fluctuating order from T0 | established in part |
| E-03: superconductivity induces static order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Narrower NQR lines | 1 | Supported | none | High |
| A-02 | Sharper superconducting transition | 1 | Supported | none | High |
| A-03 | Better crystals raise TSC and T0 | 1 | Supported | none | High |
| A-04 | muSR and Hall probe see magnetism from T0 | 1 | Supported | none | High |
| A-05 | Heat-up test of electronic temperature | 2 | Supported | none | Medium |
| B-01 | As(2) line splits | 2 | Supported | none | High |
| B-02 | Larger moment than in early sample | 2 | Partially Supported | Major | Medium |
| B-03 | TN nearly equals TSC | 2 | Supported | none | Medium |
| B-04 | TN higher than in early sample | 2 | Supported | none | Medium |
| B-05 | AFM state intrinsic, disorder-sensitive | 2 | Partially Supported | Minor | Medium |
| B-06 | As(1) line broadens, stays centred | 2 | Supported | none | High |
| B-07 | Early normal width compared with new AFM width | 1 | Contradicted | Minor | High |
| B-08 | Abrupt onset of internal field | 2 | Supported | none | Medium |
| B-09 | Critical exponent 0.025 | 2 | Partially Supported | Minor | High |
| B-10 | Phase coexistence at 0.3 K | 2 | Partially Supported | Minor | Medium |
| B-11 | First-order-like onset | 2 | Partially Supported | Major | Medium |
| C-01 | As(2) NMR splitting | 2 | Partially Supported | Minor | Medium |
| C-02 | As(2) peak shift | 1 | Supported | none | High |
| C-03 | Shift-derived field of 25 mT | 2 | Contradicted | Minor | High |
| C-04 | Superconducting Knight shift small | 1 | Supported | none | Medium |
| C-05 | Internal field directions | 2 | Supported | none | Medium |
| D-01 | As(1) line implies 2D incommensurate order | 2 | Partially Supported | Major | Medium |
| D-02 | 1D modulation rejected | 1 | Supported | none | Medium |
| D-03 | Proposed magnetic structure | 2 | Partially Supported | Major | Medium |
| D-04 | Stated simulation parameters | 2 | Contradicted | Major | Medium |
| D-05 | Model reproduces NMR | 2 | Partially Supported | Minor | Medium |
| D-06 | NQR simulations against data | 2 | Partially Supported | Minor | Medium |
| D-07 | Small q not determined | 1 | Supported | none | Medium |
| D-08 | What [26, 27] report | 1 | Partially Supported | Minor | High |
| D-09 | q near π rejected | 2 | Supported | none | Medium |
| D-10 | UPt2Si2 precedent | 1 | Supported | none | High |
| D-11 | Modulation tied to phase I | 2 | Unsupported | Minor | Medium |
| E-01 | Timescales explain muSR against NQR | 2 | Partially Supported | Minor | Medium |
| E-02 | Fluctuating order from T0 | 2 | Partially Supported | Major | Medium |
| E-03 | Superconductivity induces static order | 3 | Partially Supported | Major | Medium |
| E-04 | No line-shape change at T0 | 1 | Supported | none | High |
| E-05 | Stronger intensity loss | 1 | Supported | none | High |
| E-06 | Analogy with CeCu2Si2 A phase | 2 | Cannot Evaluate | Minor | Low |
| E-07 | Novelty of superconductivity-induced order | 2 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kibune 2022 | full_text | confirmed |
| C-002 | Ogata 2024 | full_text | confirmed |
| C-003 | Ogata 2023 (preprint read) | full_text | confirmed |
| C-004 | Khim 2025 | full_text | confirmed |
| C-005 | Juraszek 2025 | full_text | confirmed |
| C-006 | Chen 2024 (neutrons) | full_text | confirmed |
| C-007 | Chen 2024 (ARPES) | full_text | confirmed |
| C-008 | Chajewski 2024 | full_text | confirmed |
| C-009 | Semeniuk 2023 | full_text | confirmed |
| C-010 | Kon 2024 | full_text | confirmed |
| C-011 | Feyerherm 1997 | abstract | confirmed |
| C-012 | Ishida 1999 | metadata | unverified |
| C-013 | Ishida 2020 | full_text | confirmed |
| C-014 | Jakubczyk 2025 | full_text | confirmed |
| C-015 | Khim 2021 (structure report, preprint read) | full_text | confirmed |
| C-016 | Khanenko 2025 (record check of ref. [8]) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened; arXiv copies were read. [30] was not opened; [31] only as an abstract.
- Raw spectra and simulation code are not available. Values were read from figures.
- The recalculation uses point dipoles and coordinates from the compound's structure report [C-015].
- Sources not behind any claim were checked for their record only.
