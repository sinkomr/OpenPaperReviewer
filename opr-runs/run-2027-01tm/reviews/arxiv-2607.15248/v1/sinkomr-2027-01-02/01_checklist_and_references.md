# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: torque and VSM de Haas–van Alphen, Landau-fan and Lifshitz–Kosevich analysis, DFT with extremal-orbit extraction, heat capacity. Ad hoc items are written for the first three; heat capacity is covered by the core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | Data statement |
| P-2 | Is each analysis step (background, window, filter, peak fit, Dingle range) repeatable? | C-AVAILABILITY, C-PROCESSING | pp. 4–8 |
| P-3 | Do reported quantities carry uncertainties, propagated correctly? | C-UNCERTAINTY | Table I |
| P-4 | Is there a control or null for artefacts (addenda, cantilever, 74 K feature)? | C-CONTROLS | Figs. 1, 3 |
| P-5 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | Figs. 4, 8, 10 |
| P-6 | Do features survive changes of window and background? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Is the evidence proportionate to each claim? | C-EVIDENCE | abstract, summary |
| P-8 | Are values the same in text, table, figures and captions? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I, fits |
| P-10 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 5, 6 |
| P-11 | How many samples stand behind each result? | C-STATISTICS | pp. 5–8 |
| P-12 | Is the Landau-index convention derived from the measured quantity and applied alike to every orbit? | ad hoc; benchmark Zheng et al. 2024 [C-003], Hu et al. 2017 [C-004] | Fig. 8 |
| P-13 | Is a topological conclusion robust to δ, spin-damping sign and extrapolation length? | ad hoc; benchmark Hu et al. 2017 [C-004], Ando 2013 [C-005] | Fig. 8 |
| P-14 | Are angle dependences and masses consistent with one pocket shape, including azimuth? | ad hoc; benchmark unverified judgement (Shoenberg 1984, not opened) | Figs. 4, 7 |
| P-15 | Is the Dingle and LK field (window average) stated and consistent? | ad hoc; benchmark Hu et al. 2017 [C-004] | Fig. 7 |
| P-16 | Are DFT frequencies compared for the phase that was measured? | ad hoc; benchmark Shrestha et al. 2023 [C-010] | Fig. 10 |

No core card was dropped. Blinding and randomization (C-CONTROLS 2) do not apply in a meaningful way.

## Part B: Reference triage

Records were resolved through Crossref (titles absent from most entries) and checked with `verify_citations.py`: 72 identifiers looked up, 71 match. Reference [60] (a book) was not checked by identifier.

Mismatches and notices:

- [2]: the volume is given as 612; the record is Nat. Rev. Mater. 9, 420 (2024). Mismatch.
- [22]: carries a publisher correction, doi:10.1038/s41467-025-55878-y. Background only.
- [73]: cited as "S. R. Julian"; the record lists two authors, Rourke first. Mismatch.
- [58] has a published erratum (Phys. Rev. Lett. 102, 039902); [65] has a publisher's note.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [49] Ortiz 2025 | source of TCDW = 68 K, structure, hysteresis | pp. 3–4, 9 | matches | high |
| [60] Shoenberg 1984 | basis of LK and δ | pp. 4, 6, 7 | not checked | high (not accessible) |
| [52] Yang 2025 | 70 K, frustration scenario | pp. 3–4 | matches | high |
| [47], [48], [8] ScV6Sn6 | comparison and "nontrivial phase" | pp. 5, 9 | matches | high |
| [50] Lou 2025 | band-structure consistency | p. 8 | matches | high |
| [26], [45], [67] | mass comparison | p. 6 | matches | medium |
| [54] Yan 2017 | growth method | p. 3 | matches | medium |
| [53] Meier 2025 | pressure | p. 3 | matches | medium |
| [61] Ando 2013 | Onsager, frequency-geometry | pp. 5, 9 | matches | medium |
| [4], [13] | two frequencies in RV6Sn6 | p. 5 | matches | medium |
| [65], [66] | ellipsoid model | p. 5 | matches | medium |
| [68]–[71] | anisotropic transport | p. 7 | matches | medium |

Background, low priority: all other references ([1]–[3], [5]–[7], [9]–[12], [14]–[25], [27]–[44], [46], [51], [55]–[59], [62]–[64], [72], [73]).

Incomplete citations: none found.

Relevant work not cited:

- Avers et al., arXiv:2606.21694 (19 June 2026): dHvA of Lu1−yYy(Nb1−xTax)6Sn6, including y = 0.00, x = 0.004. A reader would expect it beside the statement that oscillations in this compound had not been reported. It appeared four weeks before this preprint, which the published record shows had been submitted to a journal earlier (received 2026-03-27).
- Later work: Beekmann et al., Phys. Rev. B 114, 175127 (2026), 41 T torque study of the same compound (abstract read). The preprint could not have cited its published form.
