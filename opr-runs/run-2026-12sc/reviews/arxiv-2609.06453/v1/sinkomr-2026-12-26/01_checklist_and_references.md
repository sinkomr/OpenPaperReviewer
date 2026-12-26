# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: 139La NQR lineshape (frequencies, linewidths), NQR spin-lattice relaxation, and hydrostatic pressure in a clamp cell. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis choices available or described well enough to repeat? | C-AVAILABILITY | Data availability, Sec. II |
| P-2 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | T_DW, T*, rates, η, widths |
| P-3 | Are uncertainties carried into derived values? | C-UNCERTAINTY | Figs. 2(d), 4 |
| P-4 | Are pressure and temperature calibrations described? | C-UNCERTAINTY | Sec. II, Fig. 4 |
| P-5 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | T*, G component |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. III A, III B |
| P-7 | Is each processing step described? | C-PROCESSING | two-component fits, T1 fits |
| P-8 | Do features survive other processing choices? | C-PROCESSING | G component, width split |
| P-9 | Is there more than one independent line of evidence for each headline? | C-EVIDENCE | abstract |
| P-10 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Sec. IV |
| P-11 | Do any values conflict with established limits or others' values? | C-EVIDENCE | rates, η, f values |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY | text, Figs. 3(b,e), 4 |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | rates, η, widths |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1 to 4, S2 |
| P-15 | Is the number of samples and pressures stated and sufficient? | C-STATISTICS | two pressures, one NQR sample |
| P-16 | Does the scatter fit the quoted error bars? | C-STATISTICS | Figs. 2(d), 3(b,d,e) |
| P-17 | Is the separation of magnetic and quadrupolar widths valid for the direction of the internal field at La(2)? | ad hoc (lineshape; benchmark: Dou et al. 2026, Luo et al. 2025) | Eqs. (3), (4) |
| P-18 | Are two-component fits supported by residuals, component weights and a comparison with one asymmetric line? | ad hoc (lineshape; benchmark: none verified, reviewer judgement) | Figs. 1, 3(a) |
| P-19 | Are intensities and T2 effects reported where signal loss is interpreted? | ad hoc (lineshape; benchmark: none verified, reviewer judgement) | wipe-out below T_DW |
| P-20 | Is the recovery law right for the transition measured? | ad hoc (relaxation; checked by calculation) | Eq. (1) |
| P-21 | Is T_DW taken from a maximum that the data actually bracket? | ad hoc (relaxation; benchmark: Dou et al. 2026, peak in 1/T1T) | Figs. 2(c), 3(b) |
| P-22 | Is pressure measured at the temperature of the data, with its uncertainty? | ad hoc (pressure; benchmark: Kitagawa et al. 2010 for the Cu2O gauge) | Sec. II, Fig. 4 |

Dropped card items: C-CONTROLS 2 (randomization and blinding), not applicable to this kind of measurement; C-CONSISTENCY 4 is covered by P-14 (no repeated panels suspected); C-PROCESSING 2 is covered by P-1.

## Part B: Reference triage

Records were checked with `verify_citations.py` on the 52 references with a DOI or arXiv link: 48 matched; refs [3], [16], [18], [39] were flagged for year only because the reference string passed to the script was cut before the year, and compare as matching by hand. Refs [34], [36], [45] have no identifier and were not checked. A correction notice is recorded on ref [27].

| Ref | Role | Where cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| [23] Luo 2025 | comparator for "stark contrast"; basis of Eq. (3) | I, III A | matches | none | high |
| [29] Dou 2026 | prior La(2) NQR; intertwined DW | I, II, III A | matches | none | high |
| [42] Wang 2026 | prior report of short-range order | III A, III B | matches | none | high |
| [30] Khasanov 2026 | prior pressure study; cited only for intertwining | I | matches | none | high |
| [28] Zhang 2020 | intertwined DW in La4Ni3O10 | I, IV | matches | none | medium |
| [18] Zhu 2024 | T_DW(p), Tc(p) in Fig. 4 | III B | matches | none | medium |
| [16] Zhang 2025 | T_DW(p) point in Fig. 4 | III B | matches | none | medium |
| [24] Zhao 2025, [26] Khasanov 2025 | La3Ni2O7 SDW under pressure | I, III B | matches | none | medium |
| [25] Meng 2024 | La3Ni2O7 DW | I | matches | none | medium |
| [10] Shi 2025 | SDW and superconductivity in La3Ni2O7 | I | matches | none | medium |
| [47] Chen 2020 | source of covariance term, Eq. (4) | III A | matches | none | high |
| [46] Grafe 2010 | Eq. (3) | III A | matches | none | medium |
| [44] Samila 2020 | "Bayer-Kushida relation" | III A | matches | none | medium |
| [41] Kakoi 2024 | La(1) frequency, η | II, III A | matches | none | medium |
| [37] Kitagawa 2010 | pressure gauge | II | matches | none | medium |
| [53]-[56] theory | "reduces density of states" | III B | matches | none | medium |
| [48]-[51] | possible origins of negative coupling | III A | matches | none | low |

Background, low priority: [1]-[9], [11]-[15], [17], [19]-[22], [27] (carries a correction notice; cited only as background), [31]-[33], [35], [38]-[40], [43].

**Incomplete citations:** ref [36] reads "See Supplemental Material at ***".

**Relevant work not cited:** none named; the closest prior work ([29], [30], [42]) is cited, but its pressure rates and La(2) results are not compared.
