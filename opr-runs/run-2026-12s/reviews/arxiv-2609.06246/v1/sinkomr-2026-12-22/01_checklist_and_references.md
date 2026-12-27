# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Techniques: pulsed and static magnetometry; THz (Fourier-transform) magneto-spectroscopy; magneto-Raman scattering. Ad hoc items are written for THz and Raman.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough? | C-AVAILABILITY | whole paper |
| P-2 | Do mode energies, critical fields and the g factor carry uncertainties and a stated extraction method? | C-UNCERTAINTY | Figs. 2–8 |
| P-3 | Are there comparisons where an effect should be absent (T > TN, other polarization)? | C-CONTROLS | Figs. 3, 10, 11 |
| P-4 | Is each processing step described, raw data visible, and features robust to it (median reference, colour scale, Bose correction, channel summing)? | C-PROCESSING | Figs. 4–7, 10 |
| P-5 | Does each headline claim have more than one line of evidence and match the results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are values the same everywhere, recomputable, and shown by the figures; are panels separate data? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of samples stated; are exclusions and assignment choices disclosed? | C-STATISTICS | methods |
| P-8 | Are mode assignments (magnon, spinon, bound state) tested against a calculation or a selection rule, not only energy proximity? | ad hoc (THz). Benchmark: inelastic neutron scattering on this compound, Zhang et al., arXiv:2006.10922 | III.B |
| P-9 | Do the THz polarization selection rules used in the text follow from the spin configuration and agree with what is seen in both channels? | ad hoc (THz). Unverified judgement (textbook magnetic-dipole selection rule) | III.B.2, III.B.4 |
| P-10 | Are critical fields from spectroscopy and thermodynamics compared at the same temperature? | ad hoc (THz). Benchmark: Reinold et al., arXiv:2411.09541 (temperature dependence of Bc) | III.B |
| P-11 | Is the Raman energy axis consistent between data sets and polarization channels (phonons as internal reference)? | ad hoc (Raman). Unverified judgement (phonon lines as internal calibration) | Figs. 9–11 |
| P-12 | Is a continuum identified as spinon scattering by its temperature, field and polarization behaviour? | ad hoc (Raman). Benchmark: cited reviews [36], [37], not opened; unverified judgement | III.C |

Dropped: nothing.

## Part B: Reference triage

All 38 references were run through `verify_citations.py`: 38 matched on first author and year. A correction notice is recorded on [9] (doi:10.1038/s41567-018-0248-z) and the lookup returned a self-referring correction entry on [12]; neither supports a claim of this paper.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] Zhang 2020, PRL | magnon/spinon assignments, gap, exchange values | p. 1–5, 9 | matches | none found | high |
| [18] Reinold 2025, PRB | Bcrit,b, plateau, dimensional reduction | p. 2, 4, 7, 8 | matches | none found | high |
| [23] Povarov 2024, PRB | ESR, spin-flop, spin reorientation | p. 2, 3, 5, 7 | matches | none found | high |
| [34] Reinold 2026, arXiv | E8 interpretation | p. 8 | matches | none found | high |
| [19] Khatua 2026, arXiv | dimensional reduction | p. 1, 8 | matches | none found | medium |
| [21] Zhao 2019 | sample growth, spin-flop, magnetic structure | p. 2, 3 | matches | none found | medium |
| [22] Xiao 2022 | ESR, spin-flop | p. 3, 5–7 | matches | none found | medium |
| [35], [36] | QES selection rule | p. 9 | matches | none found | medium |
| [37], [38] | spinon temperature behaviour | p. 10 | matches | none found | medium |
| [10], [24]–[28] | THz differential-spectrum method | p. 5 | matches | none found | low |

Background, low priority: [1]–[12], [14]–[17], [20], [29]–[33].

Citation-form problems: [10] and [32] are the same work, as are [24] and [30], and [25] and [31].

Uncited work: none that I can name from a source opened in this run.
