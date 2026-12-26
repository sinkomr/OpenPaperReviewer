# Checklist and reference triage

## Part A: Checklist

All core cards apply. Dropped: C-CONTROLS §2 (blinding/randomization; not meaningful for these measurements).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | Data statement |
| P-2 | Do headline values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2, 3, 5 |
| P-3 | Is there a control that separates phase change from other annealing effects? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Are intensity ratios and lattice numbers processed as described? | C-PROCESSING | Figs. 3b, 5e |
| P-5 | Is each headline claim supported by independent evidence in proportion? | C-EVIDENCE | all |
| P-6 | Do samples, values and figures agree across the paper? | C-CONSISTENCY | all |
| P-7 | How many independent devices per condition? | C-STATISTICS | Fig. 2 |
| P-8 | Is contact transparency quantified (IcRn, contact resistance, excess current, interference) with junction geometry? | ad hoc, Josephson transport; benchmark Calado et al. [C-004] | Fig. 2 |
| P-9 | Are electrode Tc and composition measured for each anneal? | ad hoc, Josephson transport; unverified judgement | Methods |
| P-10 | Are XRD peaks all indexed, the lattice constant extracted and compared with the phase card? | ad hoc, XRD; benchmark: A15 Mo3Re card as cited in [C-001]; otherwise unverified judgement | Fig. 3 |
| P-11 | Is the phase at the contact identified by lattice imaging or diffraction there? | ad hoc, STEM; unverified judgement | Fig. 4 |
| P-12 | Is the DFT model an interface with graphene, with a stated orientation and composition? | ad hoc, DFT; benchmark Lee et al. [C-003] | Fig. 6 |

Techniques listed: low-temperature transport, XRD, STEM/EDS, DFT, Raman (no items; peripheral).

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 2 (Calado) | main support for ballistic MoRe contacts | Intro | matches (read as arXiv:1501.06817) | none seen | high |
| 44 (Stewart) | A15 chains and Tc | p. 7 | matches (read as arXiv:1505.06393) | none seen | high |
| 42 (Andreone) | source of a = 4.95 Å | p. 5 | matches title, volume, pages (doi:10.1007/BF00627562) | none seen | high; not accessible |
| 43 (Knapton) | hcp lattice parameters | p. 5 | not checked | — | low (values agree with observed hcp peaks) |
| 41 (Huang) | mismatch formula | p. 5 | matches | — | low (formula is elementary) |
| 4–6, 29, 30 | ballistic MoRe junctions | Intro | 4, 5, 29, 30 match; 6 not checked | — | medium |

Crossref lookups returned matching records for refs 1, 4, 5, 8-11, 13-19, 21, 23, 24, 26, 27, 29, 30, 34-36, 41, 46, 48-52, with no update notices listed; the other lookups were rate-limited and those references are not checked.

Background, low priority: refs 1, 3, 7-28, 31-40, 45-53.

Incomplete citations: ref 43 has no page numbers.

Relevant work not cited:
- Lee, Hwang, Zhang, Cho, arXiv:1905.10465 [C-003]: first-principles study of why MoRe–graphene edge contacts are transparent; the reader would expect it against the "long-standing puzzle" framing.
- Gavaler, Janocko, Jones, doi:10.1063/1.1654334 [C-002]: the A15 phase in sputtered Mo–Re films near Mo0.7Re0.3.
