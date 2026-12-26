# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: solid-immersion / lens-assisted optical microscopy; polymer-stamp dry transfer; PL mapping. Ad hoc items are written for the first two. No card was dropped. No user concerns (standard review).

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | p. 9 |
| P-2 | Do samples and values agree everywhere? | C-CONSISTENCY | whole paper |
| P-3 | Do derived numbers and units reproduce? | C-CONSISTENCY | Eqs. 1-8, Table 1 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-4 |
| P-5 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3, 4 |
| P-6 | Is there a comparison with a flat or lens-free stamp? | C-CONTROLS | success rate, selectivity, imaging |
| P-7 | Are alternatives to headline interpretations tested? | C-CONTROLS | resolution, cleanliness |
| P-8 | Is evidence in proportion to the claim? | C-EVIDENCE | industrial scalability |
| P-9 | Does each conclusion match a result? | C-EVIDENCE | abstract, Sec. 3 |
| P-10 | Are processing steps described? | C-PROCESSING | Figs. 1b, 3f |
| P-11 | Are trial numbers and units of replication stated? | C-STATISTICS | success rates |
| P-12 | Are uncertainties stated and carried? | C-UNCERTAINTY | accuracy, rates, resolution |
| P-13 | Are scale bars and calibration described? | C-UNCERTAINTY | Figs. 1b, 4 |
| P-14 | Is resolution measured on a target (USAF/edge response) with and without the lens? | ad hoc, lens imaging; benchmark Mansfield & Kino 1990 [C-002] | Sec. 2.1 |
| P-15 | Is the sample at the aplanatic point the NA factor assumes? | ad hoc, lens imaging; benchmark SIL description [C-001] | Eq. 3 |
| P-16 | Are placement error statistics given relative to a target over many transfers? | ad hoc, transfer; benchmark Patil et al. (80 flakes per stamper) [C-007] | p. 7 |
| P-17 | Is surface cleanliness measured (AFM, spectroscopy)? | ad hoc, transfer; benchmark Jain et al. [C-004] | cleanliness claims |

## B. Reference triage

Record checks by DOI lookup (verify_citations.py) or a Crossref bibliographic search. None of the records found carried an update notice.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [12] Wakafuji 2020 | contact-region benchmark | p. 2, 6 | matches | high |
| [13] Liu 2020 | heating causes residue | p. 2, 9 | matches | high |
| [14] Jain 2018 | PDMS "contamination-free"; heating residue | p. 2, 9 | matches | high |
| [17] Mansfield & Kino 1990 | basis of NA×n | p. 2-4 | matches | high |
| [21] Mansfield 1993 | basis of NA×n | p. 3-4 | matches | high |
| [40] Patil 2022 | ~20 µm comparison | p. 7 | matches | high |
| [19] Mitutoyo/Edmund page | working distances | p. 2 | not checked (host blocked) | medium |
| [15] MSE Supplies page | lens data | p. 2, 4, 9 | not checked (host blocked) | medium |
| [3] Liu 2023 | WSe2 source crystals | p. 1, 5 | matches | low |

Background, low priority: [1]-[2], [4]-[11], [16], [18], [20], [22]-[39]. For [2], [4]-[11], [17], [20], [21], [24]-[39] a matching record was found. [16], [18], [19], [22], [23] were not checked (web pages, a book, or a search that returned an unrelated record or was rate-limited).

Incomplete citations: [16] gives only the Thorlabs home page. The supplementary video is referred to but not supplied.

Relevant work not cited:
- Toyoda et al., arXiv:1904.13047 [C-008]: lens-shaped PDMS stamps for pinpoint pick-up of 2D crystals, at the centre of the paper's novelty statements.
- The transfer in arXiv:1908.01857 [C-009] notes that a hemispherical PDMS dome "acts as a lens" during alignment, which bears on the statement that the imaging trade-off had been overlooked.
