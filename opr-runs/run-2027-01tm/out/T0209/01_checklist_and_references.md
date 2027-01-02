# Phase 1: Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (fits, conversions, literature data)? | C-AVAILABILITY | pp. 3–9, 19–20 |
| P-3 | Do headline quantities carry uncertainties (σ_AHE, Δk/2π, exponents)? | C-UNCERTAINTY | abstract, Fig. 3 |
| P-4 | Are uncertainties and assumptions (thickness, literature thickness) carried into derived values? | C-UNCERTAINTY | Fig. 3b, p. 9 |
| P-5 | Is there a control in which the effects should be absent (second film, non-magnetic reference, Si substrate)? | C-CONTROLS | whole paper |
| P-6 | Is every ordinary alternative for the headline interpretations tested by measurement? | C-CONTROLS | pp. 5–9 |
| P-7 | Are processing steps (antisymmetrisation, ±B averaging, offset removal) described? | C-PROCESSING | pp. 7, 19–20 |
| P-8 | Do features survive other processing choices (fit windows, exponent fits)? | C-PROCESSING | Figs. 3c,d |
| P-9 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract, conclusion |
| P-10 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | abstract |
| P-11 | Is each concluding statement no stronger than its result? | C-EVIDENCE | p. 9 |
| P-12 | Does any value exceed established limits? | C-EVIDENCE | p. 9 |
| P-13 | Same samples, values and units everywhere, listing included? | C-CONSISTENCY | all |
| P-14 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 3–9 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4, S3–S5 |
| P-16 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | figures |
| P-17 | Number of independent films and devices stated? | C-STATISTICS | p. 19 |
| P-18 | Are conclusions based on effect sizes with uncertainties, and are exclusions disclosed? | C-STATISTICS | Fig. 3b |
| P-19 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 3, 4 |
| P-20 | AHE: is the scaling σ_xy vs σ_xx obtained for the conducting channel that carries the Hall signal, with parallel bulk conduction separated? | ad hoc (AHE); Nagaosa et al., doi:10.1103/RevModPhys.82.1539 | Fig. 3 |
| P-21 | AHE: is time-reversal breaking accounted for, with magnetisation measured in the same field geometry? | ad hoc (AHE); Burkov and Balents, arXiv:1105.5138 | pp. 5, 9 |
| P-22 | Chiral anomaly: is the longitudinal resistivity lower for B ∥ I than for B ⊥ I, with about B² dependence? | ad hoc (chiral-anomaly transport); Nandy et al., doi:10.1103/PhysRevLett.119.176804 | Fig. 4 |
| P-23 | Chiral anomaly: are ferromagnetic AMR/PHE and current jetting excluded? | ad hoc; Nandy et al. (notes PHE in ferromagnets); Petrova et al., arXiv:2406.12004 (current jetting) | Fig. 4 |
| P-24 | In-plane Hall measurements: is out-of-plane field leakage (sample tilt) measured? | ad hoc (planar Hall); unverified judgement, follows from geometry B_z = B sin(tilt) | Fig. 4 |
| P-25 | Self-heating: is the sample temperature at high current checked? | ad hoc (transport); unverified judgement | Figs. 4, S4a |

Techniques with ad hoc items: anomalous Hall scaling, chiral-anomaly magnetotransport, planar Hall measurement. No core item was dropped.

## Part B: Reference triage

All records with a DOI were checked with `verify_citations.py` and matched unless noted. No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Ohtsuka 2021 | MBE data; surface state; switching current | pp. 2, 5, 6, 8 | matches | high |
| [8] Hori 2023 | MBE data in Fig. 3; RT switching | pp. 2, 6, 20 | matches | medium |
| [9] Nagaosa 2010 | basis of intrinsic-AHE inference | pp. 2, 4, 5, 9 | matches | high |
| [14] Nandy 2017 | basis of PHE/AMR chiral-anomaly signature | p. 2 | matches | high |
| [17] Changdar 2020 | FeSi ARPES (background) | p. 2 | matches | medium |
| [18] Kübler 2013 | theory of the Berry phase said to be demonstrated | pp. 3, 9 | matches | high |
| [22] Paschen 1997 | crystal data in Fig. 3; RT ρ; AHE sign | pp. 3–6, 20 | matches | high |
| [23] Glushkov 2004 | crystal data in Fig. 3; gap of "polycrystalline films" | pp. 3–6, 20 | matches | high |
| [24] Petrova 2024 | RT ρ; negative MR | pp. 3, 4 | matches | medium |
| [25] Porter 2012 | source of σ_xy = (e²/h)Δk/2π; RT ρ | pp. 3, 9 | matches | high |
| [26] Sinha 2014 | surface conductivity in FeSi films; RT ρ | p. 3 | matches | medium |
| [6] Fang 2018 | surface conduction background | p. 2 | matches | medium |
| [13] Zhong 2023 | PHE angular forms | pp. 2, 7 | matches | low |
| [29] Lv 2021 | chiral anomaly review | pp. 6, 8 | matches | low |
| [32] Karel 2016 | amorphous data in Fig. 3 | pp. 6, 20 | matches | medium |

Background, low priority, records match: [1]–[5], [10]–[12], [15], [16], [20], [21], [27], [31]. [19] (book chapter) and [28] (JETP 1988) have no identifier and were not checked. [30]: the DOI printed (10.7868/S0370274X15070085) has no record in the registry queried; "JETP Letters 7, 459" could not be matched. Background.

Incomplete citations: "[17b]" in the Fig. 2 caption has no entry; [25], [26] lack full checks of volume; [26] is printed without a DOI.

Relevant work not cited: Avers et al., arXiv:2402.14006 (2D ferromagnetism at the FeSi surface and hysteretic Hall signal): a reader would expect it because it offers a competing origin for the AHE. Pan et al., arXiv:2609.28418 (surface AHE in FeSi crystals) appeared after v2 and is not held against the paper. Burkov and Balents, arXiv:1105.5138, for the Weyl Hall-conductivity formula.
