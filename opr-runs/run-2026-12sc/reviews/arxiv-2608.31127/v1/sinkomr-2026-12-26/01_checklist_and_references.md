# Phase 1: Checklist and reference triage

## A. Checklist

Core cards (all seven apply):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | [23], p. 8 |
| P-2 | Are calibrations and uncertainties given and propagated, including the baseline subtraction? | C-UNCERTAINTY | Fig. 2, pp. 4-6 |
| P-3 | Are there controls and nulls that would show a signal if an artefact produced it? | C-CONTROLS | p. 8, Fig. 2A |
| P-4 | Is every processing step (referencing, zeroing, truncation of the plotted range) stated and justified, and applied to model and controls too? | C-PROCESSING | Fig. 2B |
| P-5 | Is the evidence proportional to a first observation? | C-EVIDENCE | abstract |
| P-6 | Do text, captions, figures and numbers agree? | C-CONSISTENCY | throughout |
| P-7 | Is significance judged with stated statistics, adequate sample size and replication? | C-STATISTICS | pp. 4-6, 8 |

Ad hoc items. Techniques: (a) lock-in Hall transport under modulated microwave drive; (b) IFE magnetization theory applied to a superconducting film; (c) vortex entry and washboard analysis. Items were written for all three.

| Item | Question | Technique | Benchmark |
|---|---|---|---|
| P-8 | Is the Hall signal shown to be odd in bias current (reversal, zero bias)? | a | unverified judgement: standard Hall practice |
| P-9 | Can ohmic contacts register the claimed Hall voltage in the condensed state? | a | C-011 (Lipavský et al.) |
| P-10 | Are the noise floor and error bars consistent with the stated preamplifier noise and filter? | a | paper's own specifications (p. 8); ENBW arithmetic |
| P-11 | Is ambient flux controlled, given the vortex-expulsion field of a wide film? | c | C-012 (Stan et al.) |
| P-12 | Is the field inside the film, after screening, used in the IFE estimate? | b | C-002 (Mironov et al.), C-001 (Majedi) |
| P-13 | Is washboard locking supported by a dc vortex drift of the required speed and an ordered lattice? | c | C-008 (Harris et al.), C-007 (Bogush et al.) |

No user items (standard review).

## B. Reference triage

Record checks by DOI lookup (the paper prints no DOIs; DOIs were found by title search).

High priority:

| Ref | Role | Where cited | Record | Notices |
|---|---|---|---|---|
| [15] Majedi 2021 | theoretical basis (Eq. 2, prediction) | pp. 2 | matches | none |
| [23] Supplementary Information | basis of Eqs. 1-3, simulations, J_mw, η | pp. 2-8 | not found (placeholder URL) | - |
| [26] Wördenweber 2006 | support for Hall quenching by vortices | pp. 4, 6, 7 | matches (10.1016/j.physc.2005.11.014) | none |
| [27] Doria 2008 | support for geometric field enhancement | p. 4 | matches | none |
| [28] Yang 2021/22 | optical benchmark | p. 6 | matches | none |
| [30] Bogush 2025 | driven flux-lattice dynamics | p. 7 | matches | none |
| [31] Harris 1995 | washboard condition | p. 7 | matches | none |
| [32] Pantoja & Strickland 2023 | a0 = 25 nm | p. 7 | found as a figshare dataset (10.6084/m9.figshare.23904504) | none |
| [33] Mallayya 2024 | mode-locked sliding vortex state | p. 7 | matches | none |

Medium priority: [16] Mironov 2021 (theory, matches); [25] Chapman 1995 (Magnus force and phase-slip field, matches).

Background, records match: [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [14], [18], [19] (the record carries a publisher correction dated 2024-10-28; no claim leans on it), [20], [21], [22], [29], [34], [35]. Not checked (no DOI looked up, background): [1], [12], [13], [17], [24], [36], [37].

Placeholder citations: [23] "URL will be inserted by publisher".

Uncited work a reader would expect: Stan, Field and Martinis (2004) on vortex trapping in wide films (C-012); Lipavský et al. on contact measurements of superconductor Hall potentials (C-011).
