# Phase 1: Checklist and references

## Checklist
All seven core cards apply. Techniques: resonator loss / participation analysis, tunnel-junction transport, XPS/TEM, qubit T1/T2 statistics, TLS swap spectroscopy. Ad hoc items are written for the first, second and fifth.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.6 |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | abstract, Tables 1, 5 |
| P-3 | Are uncertainties of derived ratios propagated? | C-UNCERTAINTY | factor 30, TLS ratios |
| P-4 | Are comparisons made against a control matched in everything but the junction dielectric? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | barrier, stability |
| P-6 | Is every processing step described and robust to choices? | C-PROCESSING | TLS fits |
| P-7 | Is evidence proportionate (independent lines)? | C-EVIDENCE | barrier replacement |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, p.3 |
| P-9 | Same values and samples everywhere? | C-CONSISTENCY | text vs SI |
| P-10 | Can quoted numbers be recomputed? | C-CONSISTENCY | Tables 1, 5, 6; SI loss |
| P-11 | Are the independent units stated (chips, runs)? | C-STATISTICS | all comparisons |
| P-12 | Are representative and excluded data disclosed? | C-STATISTICS | Figs. 2–4 |
| P-13 | Loss extraction: participation and permittivity appropriate to the material, with all inputs given? (Crowley et al., arXiv:2301.07848) | ad hoc | Fig. 1a, SI |
| P-14 | Is the loss comparison like-for-like with published SiO2 and AlOx values? (Martinis et al., arXiv:cond-mat/0507622; O'Connell et al., arXiv:0802.2404) | ad hoc | factor 30 |
| P-15 | Junction transport: does R scale as 1/area and exponentially with thickness as tunnelling requires, and is the barrier thickness compatible with AlOx values (Zeng et al., arXiv:1407.0173)? | ad hoc | Fig. 1e, ED 5, 6 |
| P-16 | TLS statistics: are densities normalised for junction area and field, since junction-defect number scales with area (Bilmes et al., arXiv:2108.06555)? | ad hoc | Fig. 3 |

No user concerns. No core card dropped.

## Reference triage

| Ref | Role | Where | Record / notices | Priority |
|---|---|---|---|---|
| [8] Bland et al., Nature 647, 343 (2025); read as arXiv:2503.14798 | source of numbers, comparator data, process, factor 30 | pp.1–4, 11 | preprint matches title; publisher version not opened | high |
| [16] Hedrick et al., MRS Bulletin (2026); arXiv:2603.13183 | AlOx loss, factor 30, lead participation | pp.2, 3, 15, 26 | DOI resolves at Crossref | high |
| [26] Ganjam et al., Nat. Commun. 15, 3687 (2024); arXiv:2308.15539 | support for factor 30 | p.2 | matches | high |
| [6] arXiv:2611.21578 | TLS as cause of correlated errors | pp.1, 3 | exists; paper's entry gives no authors | high |
| [11] manuscript in preparation | reduced-Al2O3 and Ta2O5 data, state-of-art Q | pp.1, 7, 26 | cannot be opened | high |
| [17] arXiv:2610.34485 | TLS causes of fluctuations; method | pp.1, 3, 20 | exists | medium |
| [13] Bilmes et al., arXiv:2108.06555 | junction TLS location | p.1 | exists | medium |
| [25] Crowley et al., PRX 13, 041005; arXiv:2301.07848 | loss model | pp.2, 12, 14 | exists | medium |

Background, low priority: [1]–[5], [7], [9], [10], [12], [14], [15], [18]–[24], [27]–[49]. Identifiers in the list were checked by script in Phase 7 only where the review cites them; the others were not checked.

**Incomplete citations:** [6] lacks authors; [11] is unpublished and unavailable.

**Relevant work not cited:** Martinis et al., Phys. Rev. Lett. 95, 210503 (2005) and O'Connell et al., Appl. Phys. Lett. 92, 112903 (2008): both report large loss in deposited SiO2, which a reader would expect to see discussed against the 30× statement.
