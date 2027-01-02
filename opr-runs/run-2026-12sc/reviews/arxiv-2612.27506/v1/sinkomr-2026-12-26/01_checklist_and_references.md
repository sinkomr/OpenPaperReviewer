# Phase 1: Checklist and reference triage

## A. Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis and model code available or reproducible from the text? | C-AVAILABILITY 2 | Secs. IV, V |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | Figs. 1, 3, 6; Sec. V |
| P-4 | Are uncertainties of model assumptions carried into σ? | C-UNCERTAINTY 2 | Fig. 6 |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | flux bias, spectrum |
| P-6 | Is there a comparison where TLS loss should be absent, or other loss measured? | C-CONTROLS 1 | τD |
| P-7 | Were wafer assignment and analysis protected against expectation? | C-CONTROLS 2 | splits |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | Secs. IV, V |
| P-9 | Are processing steps (fits, exclusions) described? | C-PROCESSING 1 | τD, ζ |
| P-10 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 2b |
| P-11 | Do results survive changes of processing and model choices? | C-PROCESSING 3 | d, thickness |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | all |
| P-13 | Is there an independent second line of evidence? | C-EVIDENCE 2 | σ |
| P-14 | Do abstract and conclusions match results? | C-EVIDENCE 3 | abstract, Sec. VI |
| P-15 | Do values lie far from others reported, and is it said? | C-EVIDENCE 4 | σ |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 33%, 85%, ρ |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1, 4b, 5 |
| P-19 | Is the unit of replication stated (qubit, chip, wafer)? | C-STATISTICS 1 | splits |
| P-20 | Are effect sizes with intervals given, not only thresholds? | C-STATISTICS 2 | App. B |
| P-21 | Are exclusions and all comparisons disclosed, with correction for multiplicity? | C-STATISTICS 3 | App. B |
| P-22 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 3, 5 |
| P-23 | Is the coupling scaled with capacitance and frequency as for a capacitively loaded junction? | ad hoc (C-008) | Sec. V, ζ |
| P-24 | Is flux-qubit relaxation separated from strongly coupled TLS loss? | ad hoc (C-007) | τD |
| P-25 | Is a fabrication effect on strongly coupled defect density shown with replicate devices and compared with published cleaning studies? | ad hoc (C-006) | EBL, BOE |
| P-26 | Is the electrode-thickness comparison made under the conditions of the cited study? | ad hoc (C-011) | TBE |
| P-27 | Are the Landau-Zener assumptions (ramp range, environment coupling) stated? | ad hoc (C-014) | Eqs. 3, 4 |

Techniques: swap/vacuum-Rabi TLS spectroscopy, flux-sweep Landau-Zener loss, FEM plus Monte Carlo modelling, junction fabrication splits. Ad hoc items cover the last three. No core item was dropped (C-AVAILABILITY's supplementary part has nothing to apply to).

## B. Reference triage

Records were checked with `scripts/verify_citations.py` against arXiv and Crossref.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] | coherence > 1 ms | Sec. I | matches | none | low |
| [2] | coherence > 1 ms | Sec. I | matches | none | low |
| [3] | coherence > 1 ms | Sec. I | matches | none | low |
| [6] | strong coupling distance; previous σ | Sec. I | matches | none | medium |
| [7] | strong coupling distance | Sec. I | arXiv year 2025, cited 2026 | none | low |
| [8] | large-junction degradation | Sec. I | matches | none | medium (bears on area and cleaning claims) |
| [10] | device, readout, preparation | Secs. I, III, App. C | the arXiv record lists individual authors; the paper cites the team name | none | high |
| [11] | previous σ; STM splitting distribution | Sec. I, II | matches | none | high |
| [12] | previous σ | Sec. I | matches | none | low |
| [13] | previous σ; τD step | Sec. I, IV | matches | erratum, doi:10.1063/1.4947558 (not read) | medium |
| [15] | thick bottom electrode | Secs. I, V | matches | none | high |
| [16] | Landau-Zener rate | Sec. IV | matches | none | medium |

Background, record matches, low priority: [4], [9], [14]. [5] matches and carries an author correction (doi:10.1038/s41586-026-10559-8), not read; it supports only a background sentence.

Incomplete citations: none found. Uncited work that a reader would expect: none named beyond the content of [8] and [10], which the paper cites but not for their differing results.

## Citations table (working; Phase 7 writes citations.json)

| Id | Source | URL read | Access | Status | Quote | Used for |
|---|---|---|---|---|---|---|
| C-001 | Gingras et al., arXiv:2507.08089 (2025) | https://arxiv.org/pdf/2507.08089 | full_text | confirmed | "median T1 = 334 µs" | A-01 |
| C-002 | Bland et al., arXiv:2503.14798 (2025) | https://arxiv.org/pdf/2503.14798 | full_text | confirmed | "corresponding to a lifetime (T1) of up to 1.68 ms" | A-01 |
| C-003 | Bal et al., npj Quantum Information (2024), doi:10.1038/s41534-024-00840-x; read as arXiv:2304.13257 | https://arxiv.org/pdf/2304.13257 | full_text (preprint version) | confirmed | "maximum values up to 600 microseconds" | A-01 |
| C-004 | Weeden et al., arXiv:2506.00193 (2025) | https://arxiv.org/pdf/2506.00193 | full_text | confirmed | "we are able to localize the dominant defects to within 500 nm of the qubit junctions" | A-02, B-05 |
| C-005 | Lisenfeld et al., arXiv:2511.05365 (2025) | https://arxiv.org/pdf/2511.05365 | full_text | confirmed | "detectable surface-TLS was residing on the leads of the qubit's Josephson junction" | A-02 |
| C-006 | Colao Zanuz et al., Phys. Rev. Applied 23, 044054 (2025), doi:10.1103/physrevapplied.23.044054; read as arXiv:2407.18746 | https://arxiv.org/pdf/2407.18746 | full_text (preprint version) | confirmed | "the spectral defect mode density was not significantly changed for the treatments we explored, while the quality factors of the samples were improved by about a factor three" | E-06, E-08, F-05, methods |
| C-007 | Northrop Grumman Quantum Computing Team, arXiv:2609.01334 (2026) | https://arxiv.org/pdf/2609.01334 | full_text | confirmed | "Studies of our junctions have estimated the material constant to be σ = 0.22 ± 0.02 GHz−1 µm−2" | B-05, D-02, D-04, methods |
| C-008 | Martinis et al., Phys. Rev. Lett. 95, 210503 (2005), doi:10.1103/physrevlett.95.210503; read as arXiv:cond-mat/0507622 | https://arxiv.org/pdf/cond-mat/0507622 | full_text (preprint version) | confirmed | "parameters σh = 0.5/µm2 GHz and Smax /h = 0.074 GHz"; Eq. (5): Smax = 2 (d/x) √(e²E10/2C) | A-03, B-05, D-06, F-09 |
| C-009 | Sun et al., Phys. Rev. B 86, 064502 (2012), doi:10.1103/physrevb.86.064502; read as arXiv:1111.3016 | https://arxiv.org/pdf/1111.3016 | full_text (preprint version) | confirmed | "by a 4.8 µm2 Josephson junction of capacitance C ≈ 240 fF" | A-03 |
| C-010 | Tan et al., Appl. Phys. Lett. 107, 102601 (2015), doi:10.1063/1.4930201 | https://api.openalex.org/works/doi:10.1063/1.4930201 | abstract | confirmed | "By monitoring the population leak after sweeping the qubit bias flux, we are able to measure the two-level systems that are coupled with the qubit." | C-07, F-09 |
| C-011 | Wolff et al., arXiv:2602.11469 (2026) | https://arxiv.org/pdf/2602.11469 | full_text | confirmed | "thicker Al layers (treatment D: bottom electrode 100 nm, top electrode 150 nm)" | E-04, B-05 |
| C-012 | Erratum to C-010, Appl. Phys. Lett. 108, 179901 (2016), doi:10.1063/1.4947558 | https://api.openalex.org/works/doi:10.1063/1.4947558 | metadata | unverified | — | references |
| C-014 | Dai et al., Nat. Commun. 16, 329 (2025), doi:10.1038/s41467-024-55588-x | https://api.openalex.org/works/doi:10.1038/s41467-024-55588-x | abstract | confirmed | "Realistic quantum systems are affected by dissipation due to coupling to their environments." | checklist |
