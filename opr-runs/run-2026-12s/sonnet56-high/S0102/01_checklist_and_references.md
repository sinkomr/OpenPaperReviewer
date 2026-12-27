# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: zero-field and longitudinal-field µSR on polycrystals (ad hoc items written), Redfield analysis of λ(H) (ad hoc), and electrostatic muon-site plus dipolar-field calculation with a machine-learned code (ad hoc).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and code behind the results available, and does the paper say where? | C-AVAILABILITY 1, 2 | whole paper |
| P-2 | Do fitted and derived quantities carry uncertainties, and are they propagated? | C-UNCERTAINTY 1, 2 | Table I, dipolar fields |
| P-3 | Are α, the background and the instruments described well enough? | C-UNCERTAINTY 3 | p. 2–3 |
| P-4 | Is there a comparison in which the claimed inhomogeneity should be absent, measured the same way (Gd with LF, or a paramagnetic reference)? | C-CONTROLS 1 | Ho vs Gd |
| P-5 | Is each headline interpretation tested against ordinary alternatives (two muon sites, unresolved precession, fit degeneracy, impurity phase)? | C-CONTROLS 3 | pp. 3–9 |
| P-6 | Is each fitting step and each fixed parameter stated? | C-PROCESSING 1 | Eqs. 2–4 |
| P-7 | Do the fitted features survive reasonable changes of model or fixed parameters? | C-PROCESSING 3 | Figs. 3, 4, 6, 8 |
| P-8 | Is there more than one independent line of evidence for each headline claim? | C-EVIDENCE 2 | abstract |
| P-9 | Do abstract and conclusion state no more than the results show? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-10 | Are the same quantities the same everywhere (values, moments, temperatures, figure numbers)? | C-CONSISTENCY 1 | whole paper |
| P-11 | Do the derived numbers follow from the plotted data and the stated equations? | C-CONSISTENCY 2 | Table I, Fig. 7, Fig. 4 |
| P-12 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 6, 8, 9 |
| P-13 | Is the number of samples stated and is the sample characterised? | C-STATISTICS 1 | p. 2 |
| P-14 | Is scatter in keeping with the error bars, and are all data shown? | C-STATISTICS 4 | Figs. 3, 6, 7 |
| P-15 | Given the pulsed-source frequency limit, can the absence of precession say anything about the field distribution? | ad hoc (µSR); benchmark: Blundell, arXiv:cond-mat/0207699 (pulsed-source frequency limit) | pp. 3, 11 |
| P-16 | Is the LF response tested against static-field decoupling (recovery when B_L is several times the internal field) as distinct from dynamic relaxation? | ad hoc (µSR); benchmark: Blundell, arXiv:cond-mat/0207699 (longitudinal-field decoupling) | pp. 5–8 |
| P-17 | Are multi-component amplitudes and rates identifiable, and consistent between nearly equivalent datasets? | ad hoc (µSR); benchmark: none opened; unverified judgement | Figs. 3, 4, 6, 8 |
| P-18 | Do the Redfield parameters reproduce the plotted λ(H) through the paper's Eq. 4? | ad hoc (Redfield); benchmark: the paper's own Eq. 4 | Table I, Fig. 7 |
| P-19 | Are the calculated sites, magnetic structures, moments and energies stated and the method validated on independent data for these compounds? | ad hoc (site calculation); benchmark: the method preprint [35] | p. 9, Fig. 9 |

No core card was dropped. C-CONTROLS item 2 (blinding, randomisation) is not applicable to this kind of measurement and carries no item.

## Part B: Reference triage

"Record" is the result of `verify_citations.py` (Crossref or arXiv), run on 44 references on 2026-12-22: 42 matched and 2 differed only in the year (online versus print: [4] 2021/2022; [31], where the reference text and record agree on 2014 and the script's parse of the reference text was at fault). No correction or retraction notice was returned.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Basu 2020, PRB 102, 020409 | magnetic structures, moments, TN1, phase coexistence; input to the calculations; support for the headline | pp. 1–2, 3, 5, 9 | matches | high |
| [35] Pandey, MEOWN preprint arXiv:2609.17063 | basis and only validation of the site and field calculation | pp. 2, 9 | matches | high |
| [21] Doi and Hinatsu 2002 | synthesis route; Gd transition | pp. 2, 4 | matches | high |
| [20] Kushwaha 2024 | two orderings, ferroelectricity, uniqueness of Ho | pp. 1–2, 10 | matches | medium |
| [36] Slichter | Redfield formula | p. 7 | matches (book; not opened) | medium |
| [22] Kumar 2026 | magnetocaloric comparison of Ho, Tb, Gd, Nd | p. 10 | matches | medium |
| [37] Jeevan 2011 | support for A1/A2 spectral-weight redistribution | p. 8 | matches | medium |
| [38] Gill 2022 | same | p. 8 | matches | medium |
| [41] Zorko 2014 | comparison: frustration-induced inhomogeneity | p. 11 | matches | medium |
| [42]–[46] | absence of such behaviour in d-f systems | p. 11 | match | medium |
| [16] Basu 2019 | magnetism of the heavy-Ln members | pp. 1–2 | matches | low |

Background, low priority, record matched unless stated above: [1]–[15], [17], [19], [23]–[28], [31]–[34], [39], [40]. [25] matches the cited PRB 87, 134402 by its DOI. [29] and [30] are books and [47] and [48] are beam-time proposals; none was checked.

### Incomplete citations and uncited work

- [47] and [48] are beam-time proposals cited without an identifier.
- [35], in its version 2 (9 December 2026), cites the present paper (its reference [58]) as the benchmark for the Ba3LnRu2O9 entries of its validation table. The calculation and the measurement therefore do not validate each other independently (opened in this run; see Phase 4). Version 1 (15 September 2026) does not treat these compounds.
- Uncited but relevant: S. J. Blundell, Contemporary Physics / arXiv:cond-mat/0207699, is not needed by the paper; it is used here only as a benchmark. No other specific omission is named.
