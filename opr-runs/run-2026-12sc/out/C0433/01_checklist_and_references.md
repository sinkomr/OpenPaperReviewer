# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: FTIR reflectance with in situ overcoating and ellipsometry; Kramers-Kronig analysis; Drude-Lorentz and Fano fitting. Ad hoc items (P-17 to P-21) are written for these. C-STATISTICS item 2 (effect sizes and thresholds) is dropped: the paper uses no significance test.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | pp. 2–9 |
| P-3 | Are samples, values and units the same everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Table 1, Fig. 6 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–6 |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY | Figs. 2, 5 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | 1430 line, broad band |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS | fitting |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | magnon assignments, coexistence |
| P-10 | Does evidence match the size of each claim? | C-EVIDENCE | headline claims |
| P-11 | Is there a second independent line of evidence? | C-EVIDENCE | headline claims |
| P-12 | Are conclusions matched to results? | C-EVIDENCE | abstract, Sec. 4 |
| P-13 | Does any value exceed an established limit? | C-EVIDENCE | σ1, R, ρ |
| P-14 | Is every processing step described and robust? | C-PROCESSING | KK, fits |
| P-15 | Are uncertainties stated, carried through, and instruments calibrated? | C-UNCERTAINTY | all quantities |
| P-16 | Are sample number, analysis choices and scatter stated and consistent? | C-STATISTICS | all spectra |
| P-17 | Does the probed surface show a superconducting response below Tc, as other reports on this family do? Benchmark: C-002, C-003. | ad hoc | Fig. 2, Fig. 5 |
| P-18 | Are Drude-Lorentz parameters given with uncertainties or covariance? Benchmark: C-002 (table of mode parameters with errors). | ad hoc | Table 1, Fig. 6 |
| P-19 | Is the continuous background subtracted before a Fano fit stated? Benchmark: C-016. | ad hoc | Fig. 4 |
| P-20 | For an air-cleaved reactive surface, are surface reaction products excluded (e.g. carbonate, which absorbs strongly at 1400–1500 cm−1)? Benchmark: C-017. | ad hoc | 1430 line |
| P-21 | Is the low-frequency extrapolation justified and its effect on σ1 tested? Benchmark: none verified; unverified judgement. | ad hoc | KK analysis |

## Part B: Reference triage

Records were checked with `verify_citations.py` (Crossref) on 2026-12-26. No correction or retraction notice was reported for any reference. Identifiers broken across lines in the text extraction were completed by hand before lookup.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [40] | sole support for transport Tc, resistance curve, growth details | pp. 2–4, 9 | matches | high (not openly available) |
| [44] | comparison the paper says it contradicts | p. 5 | matches | high |
| [43] | support for the I4/m mode count; microscopic coexistence | p. 5 | matches | high |
| [48] | basis of the acoustic-magnon assignment | p. 8 | matches | high |
| [47] | basis of the Fano method | p. 6 | matches | medium |
| [30] | broad-band comparison | p. 6 | matches | high |
| [31] | broad-band comparison; phase separation | p. 6 | matches | high |
| [32], [33] | broad-band comparison; related optics | p. 6 | matches | high |
| [36] | comparison (authors' earlier related compound) | pp. 4, 6 | matches | high |
| [45], [46] | microscopic coexistence | p. 5 | matches | medium |
| [49], [50] | plasma-frequency comparison | p. 9 | matches | medium |
| [16] | source for Néel temperature | p. 2 | matches | medium |
| [3], [4] | FeSe under pressure | p. 1 | matches | low |
| [42] | I4/mmm mode count | p. 5 | matches | low |
| [38] | sodium doping | p. 2 | the printed DOI "0.1134/S0021364025605792" lacks the leading "1"; record matches with it restored | low |
| [25] | background | p. 1 | mismatch: first author printed "Mati", record "Maiti" | low |

Background, low priority, records match: [1], [2], [5]–[15], [17]–[24], [26]–[29], [34], [35], [37], [39], [41].

Incomplete citations in the text: a private communication for the phase identification (p. 4), with no published source.

Relevant work not cited: none identified beyond the references already listed.
