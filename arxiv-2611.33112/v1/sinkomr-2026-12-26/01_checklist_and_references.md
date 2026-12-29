# Checklist and reference triage

## Part A: Checklist

Techniques behind the headlines: sputter growth with θ-2θ XRD and AFM phase identification; CPW resonator loss spectroscopy (power and temperature sweeps); surface-participation analysis; transmon T1. Ad hoc items are given for the first three.

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data for the main results available, with an identifier? | p. 11 |
| P-2 | C-AVAILABILITY | Are code and analysis choices available or reproducible? | p. 11, Methods |
| P-3 | C-CONSISTENCY | Same samples and values everywhere? | whole paper |
| P-4 | C-CONSISTENCY | Can quoted derived numbers be recomputed? | Figs. 3, S7, S11, S14 |
| P-5 | C-CONSISTENCY | Do figures show what the text says? | Figs. 1-4 |
| P-6 | C-CONSISTENCY | Are separate measurements separate data? | Figs. 1, 4, S10 |
| P-7 | C-CONTROLS | Is there a control where each effect should be absent? | Table S1, S2 |
| P-8 | C-CONTROLS | Blinding or fixed analysis? | loss fits |
| P-9 | C-CONTROLS | Are ordinary alternatives tested? | stress, activated loss, cleaning ranking |
| P-10 | C-EVIDENCE | Strength of evidence for exceptional claims (no tier-3 claim found) | - |
| P-11 | C-EVIDENCE | Independent lines of evidence for each headline? | phase, loss |
| P-12 | C-EVIDENCE | Conclusions matched to results? | abstract, Sec. 5 |
| P-13 | C-EVIDENCE | Any value beyond established limits or best reports? | QTLS,0, T1 |
| P-14 | C-PROCESSING | Every processing step described? | fits, AFM |
| P-15 | C-PROCESSING | Unprocessed data available? | p. 11 |
| P-16 | C-PROCESSING | Do features survive reasonable processing choices? | tan δeff fit |
| P-17 | C-STATISTICS | Number of independent samples per result? | films, devices |
| P-18 | C-STATISTICS | Effect sizes with uncertainties? | comparisons |
| P-19 | C-STATISTICS | Analysis choices and exclusions disclosed? | Fig. 3b, Fig. S13 |
| P-20 | C-STATISTICS | Is scatter consistent with error bars? | Fig. S7 |
| P-21 | C-UNCERTAINTY | Uncertainty on each headline quantity? | QTLS,0, roughness |
| P-22 | C-UNCERTAINTY | Uncertainty carried into derived quantities? | tan δeff, T1 estimate |
| P-23 | C-UNCERTAINTY | Calibrations described? | Ti thickness, photon number |
| P-24 | ad hoc (XRD) | Is phase purity checked by more than coupled θ-2θ (off-axis, grazing incidence, transport), given that a fibre-textured minority phase can hide? Benchmark: Alegria et al. (C-007), which combines XRD with transport and microscopy. | Figs. 1, 2 |
| P-25 | ad hoc (CPW) | Are loss comparisons made at matched participation ratio and with the TLS and power-independent parts separated? Benchmark: Crowley et al. (C-001). | Figs. 3, S7 |
| P-26 | ad hoc (CPW) | Is device-to-device spread for one treatment measured, so that treatment effects can be told from chip effects? Benchmark: Crowley et al. (C-001), which fits many devices per treatment. | Table S2 |
| P-27 | ad hoc (participation) | Does a participation fit describe the data within its errors? Benchmark: Crowley et al. (C-001). | Fig. S7 |

Dropped: none of the core cards; P-10 does not bite because no claim is tier 3.

## Part B: Reference triage

Record checks ran with `verify_citations.py` on 2026-12-26 (title/first author/year against the DOI or arXiv record). No retraction or correction notice was reported for any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [29] Crowley 2023 | basis of the TLS model; comparison for QTLS,0 | pp. 2, 5-9 | matches | high |
| [8] Lozano 2025 | hydrogen loss after oxide etch | pp. 2, 7 | matches | high |
| [20] Bahrami 2026 | interpretation of activated loss | pp. 2, 6-7, 33 | matches | high |
| [9] Marcaud 2025 | Nb-seed route; comparison | pp. 2, 8 | matches | high |
| [11] Alegria 2025 | high-temperature recipe, screw dislocations, comparison | pp. 2, 4, 5 | matches | high |
| [12] Bu 2025 | interfacial energetics; comparison | pp. 2-3, 5 | matches | high |
| [30] Søndergård 2004 | monolayer thickness of Ti | p. 2 | cited without DOI; record found (doi:10.1016/S0039-6028(04)00340-1) | medium |
| [17] Jia 2023 | compressive-stress attribution | p. 3 | matches | medium |
| [13] Karuppannan 2025 | seed layers, including Ti on Si | p. 2 | matches | medium |
| [18], [27] Dhundhwal, Moshel | comparison QTLS,0 | pp. 5, 7 | matches | low |

Background, records checked, no mismatch: [3], [4], [5], [6], [10], [14], [15], [21], [23], [24], [31], [32], [42], [48], [51]. Background not checked (no identifier looked up): [1], [2], [7], [16], [19], [22], [25], [26], [28], [33]-[41], [43]-[47], [49], [50], [52]-[62].

Incomplete citations: [22] has a garbled entry (editors listed as authors). No placeholder citations in the text.

Relevant work: none added. Prior Ti-seeded room-temperature α-Ta exists on silicon and is in the paper's own list ([13]); the text does not say that [13] used Ti.
