# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) weak-(anti)localization magnetotransport fitting for αR; (ii) back-gated Hall transport on oxide 2DEGs; (iii) 4D-STEM centre-of-mass mapping; (iv) dielectric response of Sr1-xCaxTiO3 (assumed, not measured). Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fit range, parameters) described well enough to redo? | C-AVAILABILITY 2, C-PROCESSING 1 | App. B |
| P-3 | Are uncertainties stated on n, µ, αR and the STEM shifts, and how obtained? | C-UNCERTAINTY 1 | Figs. 1, 3, 4 |
| P-4 | Are model assumptions (mass, DP, single band) carried into the uncertainty of αR? | C-UNCERTAINTY 2 | Fig. 3 |
| P-5 | Are the gate and capacitance calibrations described? | C-UNCERTAINTY 3 | p. 2, p. 6 |
| P-6 | Is there a control that differs from the Ca samples in Ca content only? | C-CONTROLS 1 | p. 6 |
| P-7 | Are alternatives to the dielectric explanation (density, disorder, remanent polarization, preparation) tested by measurement? | C-CONTROLS 3 | pp. 3–5 |
| P-8 | Do the conclusions depend on which points or ranges are chosen for comparison? | C-PROCESSING 3, C-STATISTICS 3 | Fig. 3c |
| P-9 | Is unprocessed magnetoresistance shown? | C-PROCESSING 2 | Fig. 2 |
| P-10 | Is the evidence proportional to a tier-3 claim of a new design principle? | C-EVIDENCE 1, 2 | abstract |
| P-11 | Does each conclusion match a result? | C-EVIDENCE 3 | p. 5 |
| P-12 | Do samples, values and captions agree across sections, and can quoted percentages be recomputed? | C-CONSISTENCY 1, 2 | Figs. 1–3 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1c, 3 |
| P-14 | How many devices per composition? | C-STATISTICS 1 | p. 6 |
| P-15 | Is each effect compared with its uncertainty? | C-STATISTICS 2 | Fig. 3 |
| P-16 | Does the scatter match the error bars? | C-STATISTICS 4 | Fig. 3 |
| P-17 | Is weak-localization theory in its range of validity (kF·l >> 1, B below the elastic field)? | ad hoc (WAL); benchmark Hurand et al., arXiv:1503.00967 (diffusive Maekawa-Fukuyama fit) plus the definition of the diffusive regime (unverified judgement) | Fig. 2, App. B |
| P-18 | Are Bφ, BSO and AK reported and separately constrained? | ad hoc (WAL); benchmark Hurand et al. (reports all three versus gate) | App. B |
| P-19 | Is the fitted formula correct as printed? | ad hoc (WAL); benchmark B→0 limit and Hurand et al. Eq. (1) | Eq. (B1) |
| P-20 | Are α values compared with stated effective mass conventions? | ad hoc (WAL); benchmark Caviglia et al., arXiv:0912.3731 | App. B |
| P-21 | Is the gate response consistent with the claimed permittivity trend? | ad hoc (gated 2DEG); parallel-plate relation (textbook, unverified judgement) | Fig. 1d |
| P-22 | Is the low-temperature permittivity of the substrates measured or sourced at the measurement temperature? | ad hoc (Ca-STO); benchmark Rischau et al., arXiv:1703.01495 | p. 1 |
| P-23 | Is the ferroelectric state (remanence, gate history) controlled? | ad hoc (Ca-STO); benchmark Bréhin et al., arXiv:2007.03344 | p. 6 |
| P-24 | Are 4D-STEM shifts compared with an unsubstituted reference and quantified with uncertainty, with thickness and tilt controlled? | ad hoc (4D-STEM); unverified judgement | Fig. 4 |

No user concerns. No core card was dropped.

## Part B: Reference triage

Record check: `verify_citations.py` on all 34 references with identifiers: 33 DOI/arXiv records match; [29] has no identifier (not checked); [25] is a placeholder. Notice: [6] carries an erratum (doi:10.1038/nature04773); no claim here leans on the corrected content. No retractions reported. By hand: [18] is printed as "Sci. Rep. 5, 2045 (2015)", but the DOI record is article 12751 of volume 5.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [10] Khalsa 2013 | theoretical basis (polarizability → SOC) | pp. 1, 4 | matches | high |
| [19] Rischau 2017 | Ca-STO ferroelectric anomaly; dielectric premise | p. 2 | matches | high |
| [20] Bréhin 2020 | minimum as ferroelectric signature in Ca-STO 2DEG | p. 2 | matches | high |
| [4] Caviglia 2010 | method (DP, αR); comparison | pp. 1–3 | matches | high |
| [18] Hurand 2015 | fit formula; gate dependence | pp. 2, 3, 6 | matches (article number wrong) | medium |
| [9] Omar 2022 | interface-engineering comparison | pp. 1, 4 | matches | medium |
| [15] Bednorz & Müller 1984 | Ca-induced ferroelectricity | p. 1 | matches | medium |
| [21] Bréhin 2023 | minimum as ferroelectric signature | p. 2 | matches | medium |
| [27], [28] | magnetoconductance theory | p. 2, App. B | matches | low |
| [29] Dyakonov & Perel | spin relaxation mechanism | p. 2 | not checked | low |

Background, low priority, records match: [1]–[3], [5]–[8], [11]–[14], [16], [17], [22]–[24], [26], [30]–[35].

Incomplete citations: [25] "Supplemental Material available at [url]".

Relevant work not cited: J. Varignon, "Unexpected antagonism between ferroelectricity and Rashba effects in epitaxially strained SrTiO3", arXiv:2306.12267 (first-principles result that αR in SrTiO3 need not grow with polar distortion; bears directly on the mechanism discussion).
