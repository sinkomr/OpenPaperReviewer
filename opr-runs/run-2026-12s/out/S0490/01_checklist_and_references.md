# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: THz time-domain polarimetry (TDTP), Kramers-Kronig (KK) analysis of σxy(ω), exact-diagonalization Kubo numerics. Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY 1, 2 | whole paper |
| P-2 | Do samples, temperatures, signs and values agree between text, captions, figures and supplement? | C-CONSISTENCY 1 | Figs. 1–4, S1–S6, p. 6 |
| P-3 | Can derived numbers and equations be recomputed from what is given? | C-CONSISTENCY 2 | Eqs. 1, 4, 5; Fig. 3 |
| P-4 | Does each figure show what the text says? | C-CONSISTENCY 3 | all figures; "Drude transport parameters" |
| P-5 | Is there a comparison where the claimed low-frequency contribution should be absent, and is it? | C-CONTROLS 1 | Fig. 3 |
| P-6 | Is each ordinary alternative (finite KK window, cyclotron-resonance tail) tested? | C-CONTROLS 3 | Fig. 3 |
| P-7 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract, conclusion |
| P-8 | Does more than one independent line support each headline? | C-EVIDENCE 2 | abstract |
| P-9 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, p. 4–5 |
| P-10 | Is every processing step (spectral extraction, KK evaluation, extrapolation) described? | C-PROCESSING 1 | p. 3, p. 6 |
| P-11 | Do the Fig. 3 results survive changes of the integration range and extrapolation? | C-PROCESSING 3 | Fig. 3 |
| P-12 | Are samples and repeats stated? | C-STATISTICS 1 | two samples |
| P-13 | Are uncertainties given, explained and carried into derived numbers? | C-UNCERTAINTY 1, 2 | Figs. 2, 3; Γ values |
| P-14 | Is the polarimetry calibration described? | C-UNCERTAINTY 3 | p. 6 |
| P-15 | Are Drude fits and fit parameters shown where the text says the model describes the data? | ad hoc; benchmark: Ikebe et al. [18], which plots the Drude-like prediction beside the data | p. 2 |
| P-16 | Is the KK integral given with its low- and high-frequency extrapolations and their weight? | ad hoc; unverified judgement | Fig. 3 |
| P-17 | Are basis size, system size and convergence of the exact diagonalization stated? | ad hoc; benchmark: Morimoto et al. [26], which states the number of Landau levels kept and that it was checked | Fig. 4 |
| P-18 | Do the simulated filling factor and disorder correspond to the measured case? | ad hoc; unverified judgement | Fig. 4 vs Fig. 3 |

No core-card item was added by a user concern. Dropped: C-CONTROLS 2 (blinding/randomization), C-CONSISTENCY 4 (no repeated panels presented as separate measurements were seen), C-PROCESSING 2 (covered by P-1), C-STATISTICS 2–4 (no significance tests), C-EVIDENCE 4 (no value beyond an established limit is claimed).

## Part B: Reference triage

Record check: `verify_citations.py` on all entries with a DOI or arXiv link in the PDF. Entries matched except as noted: [26] lookup failed (HTTP 429) in both runs, and one further lookup failed in the first run; [24], [25], [36] match on author and year with MathML titles. [26] matched on a repeat lookup in Phase 7. [2] (book chapter) and [12] (JETP Lett. URL) not checked. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [17] Arakawa 2022 | motivates the low-frequency mechanism | p. 3 | matches | high |
| [26], [27] Morimoto | prior theory of ac Hall plateaus | p. 2 | [26] not checked, [27] matches | high |
| [18] Ikebe 2010 | prior THz plateau experiment | p. 1 | matches | high |
| [32] Abelev 2026 | ω² correction | p. 3 | matches | medium |
| [33] Yoshioka 2007 | lz → lz ± 1 states | p. 3 | matches | medium |
| [22]–[25] | origin of the extra absorption | p. 2 | match | medium |
| [28]–[31] | SdH-like oscillations of CR parameters | p. 2 | match | medium |
| [19] Dziom 2019 | prior THz measurement | p. 1 | matches | medium |
| [34] Tagay 2024 | basis of method | p. 6 | matches | medium |

Background, low priority: [1]–[16], [20], [21], [35]–[37].

**Incomplete or placeholder citations:** none found.

**Relevant work not cited:** none that the argument depends on was identified.
