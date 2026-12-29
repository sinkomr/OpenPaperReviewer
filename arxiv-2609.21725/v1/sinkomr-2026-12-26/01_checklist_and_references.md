# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: low-temperature STS with an Nb tip on a double-barrier (tip–island–film) junction; Coulomb-blockade spectroscopy; magnetic-field suppression of superconductivity. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Do peak energies carry uncertainties, and are they propagated into E_C, ε, Ω? | C-UNCERTAINTY | Figs. 1–4 |
| P-3 | Is there a control in which the mode should be absent and is (normal tip, gapless film, even layers)? | C-CONTROLS | Figs. 1, 2, 4 |
| P-4 | Is every ordinary alternative tested by a measurement? | C-CONTROLS | ε, Ω |
| P-5 | Are fits and the LDOS extrapolation described well enough to repeat, and robust? | C-PROCESSING | Figs. 1–4, S6 |
| P-6 | Does each conclusion follow from a result, at the same strength? | C-EVIDENCE | abstract, conclusion |
| P-7 | Is a second, independent kind of measurement behind each headline claim? | C-EVIDENCE | headline |
| P-8 | Same samples and values everywhere; numbers recomputable; figures show what the text says? | C-CONSISTENCY | whole paper |
| P-9 | How many independent islands stand behind each trend, and how were they chosen? | C-STATISTICS | Figs. 2–4 |
| P-10 | Is the tip's density of states (superconducting gap) measured and removed from island energies? | ad hoc (benchmark: C-004, C-006) | p. 4, all spectra |
| P-11 | Are Coulomb-blockade features compared with a double-junction (orthodox) description: gap, step period, lever arm? | ad hoc (benchmark: C-001, C-005) | Figs. 2–4 |
| P-12 | Is island size controlled when charging energies are compared? | ad hoc (benchmark: C-001, C-002) | Fig. 2 |
| P-13 | Is quenching of superconductivity at the applied field shown for tip, island and film, not assumed? | ad hoc (benchmark: C-002, C-003, C-004) | Fig. 4 |

None of the core cards was dropped. The blinding/randomisation item of C-CONTROLS plainly does not apply.

## Part B: Reference triage

All 37 entries were looked up (Crossref via `verify_citations.py`, or a title search). Four identifiers first tried by the reviewer did not resolve; the works were then found under their correct DOIs (refs 4, 16, 17, 19) and match as cited.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 12 | support for QWS persisting to ~50 ML and modulating superconductivity | p. 2 | matches | none found | medium |
| 15 | theory basis and comparison: parity effect, Δ scale | pp. 3, 8, 9 | matches | none found | high |
| 23 | support for NaCl thickness via π phase shift | p. 4 | matches | none found | medium |
| 24 | benchmark for underlayer gap | p. 4 | matches | none found | medium |
| 25 | electron–phonon energy for γ | p. 6 | matches | none found | medium |
| 26–28 | red-shift comparison | p. 6 | match | none found | medium |
| 33 | critical field far below 2 T | p. 8 | matches | none found | high |
| 34 | critical field; Δε scale | pp. 8, 9 | matches (PRL 135, 226001) | none found | high |
| 35 | superconductivity down to ~8600 atoms; Δε scale | pp. 8, 9 | matches | none found | high |
| 37 | parity energy gain | p. 9 | matches (PRL 136, 056201) | none found | medium |

Background, low priority: 1–7, 9–11, 13, 14, 16–22, 29–32, 36 (records match); 8 (matches; carries an erratum, doi:10.1038/nphys3898; no claim leans on it beyond background).

**Incomplete citations:** none found.

**Relevant work not cited:** A. Kohen et al., arXiv:cond-mat/0412095 (superconducting Nb STM tips and their critical fields) bears directly on how the Nb tip enters the spectra. S. Rolf-Pissarczyk et al., arXiv:1702.03686 (critical fields of several tesla in small Pb islands) bears on the 2 T quench assumption.
