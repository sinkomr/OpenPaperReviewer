# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: MOSFET transfer characteristics; DC conduction and area scaling; PUND; pulsed weight update and retention; hardware-aware training simulation. Ad hoc items are written for area scaling, PUND, weight update and simulation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Data and code available or reason given? | C-AVAILABILITY | whole paper |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 3-6, Table II |
| P-3 | Uncertainties stated, defined and carried through? | C-UNCERTAINTY | numbers in Sec. III |
| P-4 | Instruments and floors calibrated or stated? | C-UNCERTAINTY | Figs. 2, 4 |
| P-5 | Controls where the effect should be absent? | C-CONTROLS | Figs. 2, 3 |
| P-6 | Alternatives to the headline interpretation tested? | C-CONTROLS | Sec. III-C |
| P-7 | Numbers consistent between abstract, text, tables, figures? | C-CONSISTENCY | all |
| P-8 | Derived numbers recomputable? | C-CONSISTENCY | Tables I-II, Figs. 4-6 |
| P-9 | Figures show what the text says? | C-CONSISTENCY | Figs. 2, 5 |
| P-10 | Evidence in proportion to each conclusion? | C-EVIDENCE | Abstract, Sec. IV |
| P-11 | Independent devices or chips stated? | C-STATISTICS | all |
| P-12 | Choice of representative data and windows disclosed? | C-STATISTICS, C-PROCESSING | Figs. 3, 6 |
| P-13 | Is area scaling used only to exclude filamentary conduction, since interface-type non-ferroelectric switching also scales with area? | ad hoc; C-004 | Fig. 4(a) |
| P-14 | Is PUND charge separated from leakage, with waveform stated? | ad hoc; C-005 | Fig. 4(b) |
| P-15 | Are conductance changes tied to switched polarisation (same pulses)? | ad hoc; C-002 (which pairs pulsed loops, PUND and area) | Sec. III-C |
| P-16 | Is nonlinearity compared over comparably chosen voltage windows? | ad hoc; unverified judgement | Fig. 6 |
| P-17 | Are simulation device parameters traced to measurements? | ad hoc; C-006 (the toolkit takes them as user-defined) | Table II |

The card items on randomisation and blinding were dropped as not applicable.

## Part B: Reference triage
| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | prior work, comparison data (Fig. 6), electrode control | Intro, III-B, III-D | matches | none seen | high |
| [18] | support for WOx role and mechanism | III-B, III-C | matches | none seen | high |
| [21] | Merz law | III-C | matches | none seen | medium |
| [20] | PUND method | III-C | matches | none seen | medium |
| [22] | simulator and parameter definitions | III-D | matches | none seen | medium |
| [10] | thermal budget vs thickness | III-A | matches (script flags the first-author form "M. H. Park"; record gives "Hyuk Park") | none seen | medium |
| [11]-[13] | W/TiN promote ferroelectric phase | III-B | match | none seen | medium |
| [14], [15] | Mo electrode | III-B | match | none seen | medium |
| [16], [17] | WOx supplies oxygen | III-B | match | none seen | medium |
| [8] | 180 nm BEOL ferroelectric capacitors | Intro | matches | none seen | medium |
| [19] | wake-up | III-B | matches | none seen | low |
| [7] | 130 nm BEOL | Intro | matches | none seen | low |

Background, low priority: [1]-[6]; all records match; [2] carries a published correction (doi:10.1038/s41565-020-0756-8), and no claim leans on it beyond background.

Record checks: `verify_citations.py` on all 22 DOIs: 21 matched, 1 first-author form difference ([10]).

Incomplete or placeholder citations: none.

Relevant uncited work: Nair et al., Solid-State Electronics (2025), doi:10.1016/j.sse.2025.109255 (C-003): two-terminal FTJs in the BEOL of a 180 nm CMOS chip with a 1T1C connection. A reader would expect it beside the "first time" claim.
