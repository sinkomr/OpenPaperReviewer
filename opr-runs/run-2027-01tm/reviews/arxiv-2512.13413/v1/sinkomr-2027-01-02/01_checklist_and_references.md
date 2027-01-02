# Checklist and reference triage

## Part A: checklist

Techniques behind the headline: high-field magnetotransport in gated 2D Hall bars; curvature fitting of magnetoresistance; two-band k·p theory with quantum metric. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis reproducible from the text? | C-AVAILABILITY | Methods, SI 4 |
| P-2 | Do curvatures, fit parameters and densities carry uncertainties? | C-UNCERTAINTY | Figs. 5, p.6 |
| P-3 | Is there a control where the effect should be absent and is? | C-CONTROLS | Figs. 1, 3 |
| P-4 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Secs. 3-5 |
| P-5 | Are processing steps (symmetrisation, downsampling, filters, F term) described and harmless? | C-PROCESSING | SI 4 |
| P-6 | Is the evidence proportionate to tier-3 claims, with independent lines? | C-EVIDENCE | headline |
| P-7 | Do samples, values and conditions agree everywhere, and do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-8 | Are the number of devices and the selection of data disclosed? | C-STATISTICS | Methods, SI 4 |
| P-9 | Is Rzz → 0 with quantized Rzx separated from negative MR? (benchmark: Qiu et al. 2020, C-001) | ad hoc, magnetotransport | Figs. 2, 3d, S2 |
| P-10 | Is the interaction correction, ρxx = 1/σ0 + (μB)²δσee/σ0², evaluated? (benchmark: Li et al. 2003, C-002; Paalanen et al. 1983, C-003) | ad hoc, magnetotransport | p.3, Sec. 5 |
| P-11 | Is longitudinal (B ∥ I) negative MR compared with chiral-anomaly or current-jetting explanations? (benchmark: Zhang et al., C-004) | ad hoc, magnetotransport | Fig. 3a |
| P-12 | Does each fitted curve reproduce the data over the stated range with the stated formula? (benchmark: unverified judgement) | ad hoc, fitting | Fig. 5 |
| P-13 | Is the quantum metric evaluated consistently with the band splitting at the same field? (benchmark: algebra of the paper's SI Eqs. 62-63) | ad hoc, two-band theory | Eq. 6 |
| P-14 | Do the crystal and film symmetries allow the assumed vector field? (benchmark: Luo et al., C-005) | ad hoc, two-band theory | Sec. 3.2, 6.2 |

No core card was dropped.

## Part B: reference triage

Records checked with verify_citations.py on all references that have a DOI: all 37 looked up match (author and year; three titles need a hand comparison only because of markup); no correction or retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [28] Qiu 2020 | small g factor; device type; density | pp.6, 9, 11 | matches | high |
| [24] Fontana 2025 | sole support for polarization field | pp.4, 8, 11, 19 | matches | high |
| [22],[23] Paalanen; Li | interaction magnetoresistance (alternative) | p.4 | matches | high |
| [13] Ali 2014 | comparison value for negative MR | p.3 | matches | medium |
| [11] He 2011 | comparison value | p.3 | matches | medium |
| [9] Xu 2025 | comparison value | p.2 | matches | medium |
| [8] Cui 2015 | comparison value | p.2 | matches | medium |
| [10] Li 2017 | comparison value | p.3 | matches | medium |
| [27] Niu 2021 | p-type bilayer behaviour | pp.6, 15 | matches | medium |
| [3] Ramirez 1997 | colossal MR | p.2 | matches | medium |
| [40] Blinowski 1977 | λz/λ⊥ ≈ 1.6 | p.16 | matches | medium |
| [34],[36] Porlles; Liang | quantum-geometric superfluid weight | p.11 | matches | low |

Background, low priority, records match: [1], [2], [4]-[7], [12], [15]-[21], [25], [26], [29], [32], [33], [35], [39], [41], [42]. No identifier, not checked: [14], [30], [31], [37], [38].

Incomplete citations: twisted bilayer graphene −30% (p.3) has no reference. "Eq. (89)" (SI p.41) does not exist.

Relevant work not cited: Zhang et al., "Magnetotransport signatures of Weyl physics and discrete scale invariance in the elemental semiconductor tellurium" (doi:10.1073/pnas.2002913117; read as preprint arXiv:1906.06071), which reports negative longitudinal MR in Te and attributes it to the chiral anomaly [C-004].
