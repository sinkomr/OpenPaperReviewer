# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: multiport (16-port) homodyne detection; delay-dependent two-site correlation analysis; two-mode (Josephson) interpretation. Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code available for the main results? | C-AVAILABILITY | Declarations |
| P-2 | Uncertainties stated and carried through (ΔE, periods, ρ, Var)? | C-UNCERTAINTY | Figs. 1, 3, 4 |
| P-3 | Instruments calibrated (quadratures, channel balance, delay)? | C-UNCERTAINTY | Methods |
| P-4 | A control where the effect should be absent? | C-CONTROLS | Fig. 3c |
| P-5 | Ordinary alternatives excluded by measurement? | C-CONTROLS | Superposition claim |
| P-6 | Every processing step described? | C-PROCESSING | Methods |
| P-7 | Features robust to processing choices; raw data shown? | C-PROCESSING | Figs. 3, 4 |
| P-8 | Evidence proportionate; independent lines; abstract matched to results? | C-EVIDENCE | Abstract, Discussion |
| P-9 | Same samples and values everywhere; numbers recomputable? | C-CONSISTENCY | Text, Methods, supplement |
| P-10 | Figures show what the text says; panels independent? | C-CONSISTENCY | Figs. 3-5, Supp. 7-8 |
| P-11 | Sample sizes and independent units stated? | C-STATISTICS | All results |
| P-12 | Scatter consistent with the stated sample number? | C-STATISTICS | Figs. 3c, 4a |
| P-13 | Is the vacuum-noise unit of the quadratures calibrated and are pump-off shots excluded? Benchmark: Lvovsky and Raymer [C-001]. | ad hoc (homodyne) | Methods |
| P-14 | Is the delayed correlation shown to distinguish a mutually coherent superposition from two independently fluctuating modes? Benchmark: delay-resolved interferometry of two coupled condensates [C-002]; elementary two-mode algebra (this review). | ad hoc (correlations) | Eqs. 9-13 |
| P-15 | Are J, δ and the regime identified independently of the data they explain? Benchmark: Abbarchi et al. [C-003]. | ad hoc (Josephson) | Methods |

No core-card item was dropped. Blinding and randomization do not apply to this kind of measurement (part of P-4/P-5 as written on the card).

## Part B: Reference triage

Record check: identifiers for references with a DOI were looked up with `verify_citations.py`. "matches" means authors, year and title agreed with the registry record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] | theoretical and experimental basis: polariton Josephson | pp. 3, 6, 9 | matches | none found | high |
| [5] | support for J renormalization; two-mode condensation | pp. 2-5, 13 | matches | none found | high |
| [36] | basis of model; pulsed polariton Josephson | pp. 3, 5, 9 | matches | none found | high |
| [39] | pulsed-only precedent | pp. 3, 9 | no identifier (parse); DOI printed | none found | high |
| [4] | support for cw multimode emission | pp. 2 | matches | none found | medium |
| [8] | support: Josephson oscillations hidden under cw | p. 2 | matches | none found | medium |
| [13], [17], [23] | basis of the homodyne method | pp. 2, 6 | matches | none found | medium (abstracts) |
| [44], [45] | phase-space description; "discrete points" statement | pp. 9, 11 | matches | none found | medium |
| [52]-[54] | Eq. 10 "well established" | p. 13 | [52], [53] match; [54] not found in the registry | [52] correction (doi:10.1038/srep45803) | low |

Background, low priority: [1], [3], [6], [7], [9]-[12], [14]-[16], [18]-[21], [24]-[34], [35], [37], [38], [40]-[43], [46]-[51]. Records match where an identifier exists ([22], [50] books/articles without a parsed identifier: not checked; [47] title not comparable). Notices: [35] correction (doi:10.1038/s42254-022-00479-7); [37] correction (doi:10.1038/ncomms3313). No retraction found. No verdict depends on the corrections. [37] is among the references cited for F-01; its Josephson observation is pulsed (checked in Phase 7, C-009).

### Incomplete or placeholder citations

- Data availability: "[Link XXX]".

### Relevant work not cited

- J. D. Töpfer, H. Sigurðsson, L. Pickup, P. G. Lagoudakis, "Time-delay polaritonics", Commun. Phys. 3, 2 (2020) [C-002]: two coupled condensates under quasi-cw non-resonant pumping, delay-dependent coherence oscillating at the mode splitting, described as population transfer similar to that in bosonic Josephson junctions. A reader would expect it beside the statement that oscillations were only seen after pulsed excitation.
