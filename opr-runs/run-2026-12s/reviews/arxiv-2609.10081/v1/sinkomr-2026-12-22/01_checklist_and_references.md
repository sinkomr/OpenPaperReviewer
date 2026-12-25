# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headlines: magnetometry and anisotropy analysis; Hall transport with topological-Hall extraction; Lorentz TEM; electronic-structure calculation. Ad hoc items were written for the first three; the calculation is background to the headlines.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described enough to redo? | C-AVAILABILITY | p. 12 |
| P-2 | Do headline quantities carry uncertainties, propagated through derived values? | C-UNCERTAINTY | AHC, T_SR, Keff, temperature window |
| P-3 | Is there a comparison where the effect should be absent? | C-CONTROLS | THE, skyrmions |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | THE, AMR, dipolar origin |
| P-5 | Is every processing step described (demagnetization, THE subtraction, TIE)? | C-PROCESSING | Figs. 2b, 3, 4 |
| P-6 | Is the evidence proportional to each claim and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values agree between text, figures, tables and supplement, and recompute? | C-CONSISTENCY | all |
| P-8 | Do figures show what the text says, with correct labels and scales? | C-CONSISTENCY | Figs. 3, 4 |
| P-9 | How many samples, lamellae and objects stand behind each result? | C-STATISTICS | LTEM, transport |
| P-10 | Were magnetization and Hall data taken with the same internal field (same specimen, orientation, demagnetizing factor)? | ad hoc, C-001 | Fig. S3 |
| P-11 | Is the THE robust against the AHE scaling form and two-component or mismatch artefacts? | ad hoc, C-009 | Figs. 2b, S3 |
| P-12 | Is the demagnetization correction of the anisotropy energy stated with its sensitivity? | ad hoc, unverified judgement | Fig. 3f |
| P-13 | Are skyrmions told apart from bubbles with in-plane winding at each temperature claimed? | ad hoc, unverified judgement | Figs. 4, 5, S9-S13 |
| P-14 | Are LTEM phase boundaries tied to images at each temperature, with counts and criteria? | ad hoc, unverified judgement | Fig. 5a |

The core data-duplication question (separate panels, separate data) is covered by P-8; Figs. 4e and S10 repeat images by design. No core card was dropped.

## Part B: Reference triage

Record checks used scripts/verify_citations.py on all 66 references: 62 match, 1 differs in year only ([44], 2025 cited form against a 2026 record), 3 lookups failed ([16] rate limit; [30], [36] time-out) and were opened or looked up separately. Correction notices are on [17], [20] and [29].

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] | prior THE, TNE, AHE and Dirac topology in Fe3Ge; theoretical basis of the THE reading | pp. 4, 5, 8 | matches (journal); read as arXiv:2509.18590 | none found | high |
| [30] | prior THE below T_SR | pp. 4, 8 | opened on arXiv | none found | high |
| [27] | T_C, AHC anisotropy | pp. 4, 7 | read as arXiv:2507.12777 | none found | high |
| [28] | T_SR; Hk values plotted in Fig. 3f | pp. 4, 8, 10 | matches | none found | high |
| [25] | T_C, T_SR | p. 4 | matches | none found | medium |
| [29] | Dirac fermions, spin reorientation | p. 4 | matches | correction (doi:10.1038/s41467-024-55127-8) | medium |
| [36] | prior intrinsic AHE | p. 5 | opened on arXiv | none found | medium |
| [37] | prior intrinsic AHE | p. 5 | matches | none found | medium |
| [15] | comparison of temperature windows | pp. 3, 11 | matches | none found | medium |
| [16] | skyrmion host, Fe3Sn2 window | pp. 3, 11 | lookup by DOI through OpenAlex | none found | medium |

Background, low priority (all others, [1]-[14], [17]-[24], [31]-[35], [38]-[66]): records match apart from [44] (year); [17] and [20] carry corrections and support background only.

**Placeholders:** none found. **Uncited relevant work:** G. Kimbell et al., Communications Materials 3, 19 (2022), on ambiguities of Hall-based identification of chiral textures; a reader would expect the topological Hall extraction to be tested against them.
