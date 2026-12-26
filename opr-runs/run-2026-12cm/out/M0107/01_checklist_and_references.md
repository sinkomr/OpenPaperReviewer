# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: confocal micro-PL spectroscopy (300 K and 12 K), photon correlation (g2), time-resolved PL, count-rate time-trace noise analysis, sample deposition. Ad hoc items were written for single-emitter spectroscopy and for noise analysis. Benchmarks not opened in this run are unverified judgement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities carry uncertainties, and are calibrations described? | C-UNCERTAINTY | pp. 4-9 |
| P-3 | Are controls shown and quantified for emission not from GQDs? | C-CONTROLS | SI p. 18 |
| P-4 | Are selection filters and exclusions stated and applied? | C-PROCESSING, C-STATISTICS | Fig. 6, p. 18 |
| P-5 | Does evidence match the size of each claim, with like-for-like references? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do numbers in text, figures and SI agree? | C-CONSISTENCY | whole paper |
| P-7 | Is n stated, with the unit of replication, and is subset selection explained? | C-STATISTICS | Fig. 6 |
| P-8 | Is single-emitter character verified for the spots entering statistics? | ad hoc, unverified judgement | pp. 4, 8 |
| P-9 | Is linewidth given with the instrument response and a fit? | ad hoc, unverified judgement | p. 8 |
| P-10 | Are Franck-Condon or Debye-Waller statements based on integrated intensities at matched temperature? | ad hoc, benchmark ref 12 (quotes an integrated-type FCDW factor) | pp. 5, 8-9 |
| P-11 | Are emitter assignments tested against hBN defect emitters' sideband pattern? | ad hoc, benchmark Wigger et al., arXiv:1903.11295 | p. 6, SI |
| P-12 | Are PSD fit ranges, parameters and resolvable frequencies stated? | ad hoc, unverified judgement | pp. 16-17 |

No core card was dropped.

## Part B: Reference triage

Record check: identifiers looked up with verify_citations.py (Crossref/arXiv).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 16 | synthesis, QY, tunability | pp. 3, 4, 9 | **mismatch: title**. Printed "Single-molecule luminescence of carbon nanotubes covalently functionalized with organic dyes"; the record at Nat. Commun. 14, 4728 is "Interplay of structure and photophysics of individualized rod-shaped graphene quantum dots with up to 132 sp² carbon atoms" (authors, venue, year agree) | high |
| 23 | reference spectra for ZPL/sideband ratio; low-energy modes | p. 6 | matches (arXiv:2611.41095) | high |
| 12 | precedent and mechanism for reduced vibronic coupling | pp. 3, 5, 9 | matches | high |
| 11 | hBN linewidths; TLS | pp. 2, 6 | matches | high |
| 26-29 | support for "dispersion reflects hBN inhomogeneity" | p. 9 | matches | high |
| 19 | metastable state | p. 4 | matches | medium |
| 22 | perovskite comparison | p. 6 | matches | medium |
| 13 | perylene in hBN | p. 2, 3 | matches | medium |
| 7, 8, 9 | literature linewidths | p. 2 | matches | medium |
| 20, 21 | theses: PS statistics, ISC rates | pp. 6 | no identifier; not checked | medium |

Other references (1-6, 10, 14, 15, 17, 18, 24, 25, 30): background, low priority; records with identifiers match. No correction or retraction was reported by the lookup for any of them.

- Incomplete citations: none.
- Uncited work a reader would expect: Wigger et al., "Phonon-assisted emission and absorption of individual color centers in hexagonal boron nitride" (arXiv:1903.11295), whose room-temperature fits of hBN colour centres use low-energy components at 14 and 30 meV and LO sidebands near 165 and 195 meV, close to (not identical with) the energies the paper uses to identify GQDs.
