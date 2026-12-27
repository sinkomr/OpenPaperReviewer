# Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS 2 (blinding does not apply to an instrument calibration); C-CONSISTENCY 4 (no panels presented as separate measurements duplicate data).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY 1–2 | whole paper |
| P-2 | Does each headline value carry an uncertainty, including calibration? | C-UNCERTAINTY 1–2 | Ep, τth, Σ, α |
| P-3 | Is the energy calibration described? | C-UNCERTAINTY 3 | Fig. 2, SI S1 |
| P-4 | Do a control or null comparisons exist (dark counts, pulse off)? | C-CONTROLS 1 | Figs. 2–4 |
| P-5 | Are ordinary alternatives tested? | C-CONTROLS 3 | α, Σ, origin |
| P-6 | Are processing steps and fit ranges described and robust? | C-PROCESSING 1, 3 | CDF fits, Δt ≥ 12 ns |
| P-7 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 2–4 |
| P-8 | Is the strength of evidence in proportion for tier-3 claims? | C-EVIDENCE 1–2 | α, Σ, origin |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusions |
| P-10 | Are values compared with established limits and prior best? | C-EVIDENCE 4 | forefront claim |
| P-11 | Are values consistent between text, figures and panels? | C-CONSISTENCY 1, 3 | Figs. 2–4 |
| P-12 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | Ce, α, Σ |
| P-13 | Are sample and trial numbers stated (one device)? | C-STATISTICS 1 | whole paper |
| P-14 | Are analysis choices disclosed? | C-STATISTICS 3 | threshold criterion, fit range |
| P-15 | Is scatter consistent with stated noise? | C-STATISTICS 4 | Figs. 3, 4 |
| P-16 | Is the electron–phonon power law compared with a theory of the same exponent and units? | ad hoc (cooling) [C-001] | Σ |
| P-17 | Is the absorbed power or energy calibration given with its error, and is absorption in the graphene separated from other losses? | ad hoc (microwave calibration) [C-003] | Ep |
| P-18 | Is the pulse-probe thermometry response linear in the quantity fitted to one exponential? | ad hoc (JJ thermometry) [C-021] | Fig. 4b |
| P-19 | Are threshold, efficiency and dark-count rate defined together with their time window? | ad hoc (threshold detection) [C-014] | Ethres |

Techniques with ad hoc items: microwave power calibration, electron–phonon bolometry, Josephson switching thermometry, threshold detection.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the references with a DOI or arXiv id.

| Ref | Role | Cited for | Record | Priority |
|---|---|---|---|---|
| [20] Viljas & Heikkilä | theory value of Σ and γ | pp. 7, 13, 14 | matches | high |
| [14] Lee et al. 2020 | calibration method, prior device | pp. 5, 7, 14 | not checked (lookup failed; preprint opened) | high |
| [12] Walsh et al. 2017 | predicted sensitivity | pp. 3, 14 | matches | high |
| [10] Fong & Schwab | Ce, heat-diffusion suppression | pp. 3, 8 | not checked (preprint opened) | medium |
| [5] Gunyhó, [6] Govenius, [17] Kokkoniemi | prior sensitivity benchmark | pp. 3, 14 | [5], [6] found (preprint year differs for [6]); [17] preprint opened | medium |
| [18], [19] | single-photon prior art | p. 3 | match | medium |
| [16], [31], [37], [38] | similar anomalous dissipation | p. 15 | [31] matches; others preprints or repository copy | medium |
| [23] Borzenets | Andreev suppression, readout | pp. 5, 8 | matches | medium |
| [30], [32], [33] | disorder origin | p. 13 | [33] matches (preprint year differs) | medium |
| [28] Koechlin & Bonin | heat blocking by MoRe | p. 8 | matches | medium |

Background, low priority (records match or have no identifier; none carries a notice that was seen): [1]–[4], [7]–[9], [11], [13], [15], [21], [22], [24]–[27], [29], [34]–[36].

Incomplete citations: none found. Relevant uncited work: none named.
