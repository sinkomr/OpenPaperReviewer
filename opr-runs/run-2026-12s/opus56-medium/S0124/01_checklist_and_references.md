# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns were given. Core cards used: all seven.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY 1 | p. 11 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Eq. 2, Eq. 3, XPS estimate |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | sample list, "3 nm stack", M_S of the 4 nm stack |
| P-4 | Can the derived numbers be recomputed? | C-CONSISTENCY 2 | dead layer, oxide thickness, dilution estimate |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 1, 4, 9, 12 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 6, 9 |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | capped or oxide-free stack |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | grain tracing in Fig. 4 |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | two-step switching, coercivity peak |
| P-10 | Is the evidence in proportion to the claim? | C-EVIDENCE 1 | headline claims |
| P-11 | Is there more than one line of evidence? | C-EVIDENCE 2 | layer asymmetry, exchange bias |
| P-12 | Do abstract and conclusion match the results? | C-EVIDENCE 3 | "tentatively" on p. 8 against the abstract |
| P-13 | Does any value exceed an established limit? | C-EVIDENCE 4 | M_0, blocking temperature |
| P-14 | Is every processing step described? | C-PROCESSING 1 | background subtraction, derivatives |
| P-15 | Are unprocessed data available? | C-PROCESSING 2 | loops, M(T) |
| P-16 | Do the features survive other processing choices? | C-PROCESSING 3 | M = 0 crossings, derivative peaks |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | all magnetic results |
| P-18 | Are conclusions based on effect sizes with uncertainty? | C-STATISTICS 2 | δ(T), loop shifts |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | which stacks are compared with 2.6 nm |
| P-20 | Does the scatter fit the measurement? | C-STATISTICS 4 | dead-layer fit |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | M_S, H_C, shift, T_sw, t_ox |
| P-22 | Are uncertainties carried through? | C-UNCERTAINTY 2 | t_top, t_bot |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | field offset, moment, etch rate |
| P-24 | Exchange bias: does the shift appear below, and vanish above, a blocking temperature traced by several temperatures, and is it consistent with field cooling? | ad hoc; benchmark C-007, C-008 | Sec. 3.2.3 |
| P-25 | Exchange bias: does the shift scale as 1/t of the biased layer, using this paper's thicknesses? | ad hoc; benchmark C-007 | p. 9-10 |
| P-26 | Two-layer loop: is the M = 0 crossing assigned to the layer that sets it? | ad hoc; unverified judgement (follows from adding two moments) | Secs. 3.2.2, 3.2.3 |
| P-27 | Dead layer: is each interface's contribution measured, and not only the sum? | ad hoc; benchmark C-010 | Sec. 3.2.1 |
| P-28 | XPS overlayer thickness: uniform overlayer, valid range and inputs stated? | ad hoc; benchmark C-002 | Sec. 3.1.3 |

Techniques used: GIXRD, XRR, HRTEM/SAED, XPS depth profiling, VSM loops, ZFC/FCW magnetometry. Ad hoc items were written for exchange-bias magnetometry, dead-layer analysis and XPS.

Dropped core items: none.

## Part B: Reference triage

Records were looked up on Crossref (one batch run of the lookup script, 20 references); all 20 match. The entries give no titles, so titles were compared by hand with the use made of them. No notice was found on any of them.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [59] Nogués and Schuller 1999 | theoretical basis for exchange bias, 1/t scaling, coercivity | pp. 8-10 | matches | none | high |
| [70] Wang 2011 | support for bias set by remanence after zero-field cooling | p. 9 | matches | none | high |
| [71] Bufaiçal 2024 | same | p. 9 | matches | none | high |
| [75] Ambrose and Chien 1996 | support for reduced ordering temperature of thin CoO | p. 9 | matches | none | high |
| [76] Demirci 2011 | 1/t scaling | p. 9 | matches | none | medium |
| [60], [67] Meiklejohn and Bean | origin of exchange anisotropy | pp. 8, 9 | match | none | medium |
| [33] Parkin 1991 | decoupling by 5 nm Ir | pp. 1, 4 | matches | none | medium |
| [48] Biesinger 2011 | Co 2p assignment | p. 4 | matches | none | medium |
| [46] Strohmeier 1990 | overlayer formula | p. 4 | matches | none | medium |
| [47] Tanuma 2011 | mean free path of 1.2 nm | p. 4 | matches | none | medium |
| [14] Singh and Kumar 2022 | dead-layer equation; the work is on Si/Ni | p. 7 | matches | none | medium |
| [20] Roy 2023 | Co-Si intermixing | pp. 1, 2 | matches | none | medium |
| [77] Skumryev 2003 | Co clusters biased by CoO | p. 10 | matches | none | medium |
| [55] Jafri 2022 | non-monotonic coercivity in Hf/Co/Hf | p. 7 | matches | none | low |
| [68], [69] Ciprian 2011, 2010 | loop shifts; the works are on Fe/Mn and Fe/Cr | p. 9 | match | none | low |
| [45] Herzer 1990, [52] Zhang 2001, [58] Camarero 2000 | background on coercivity and Curie temperature | pp. 3-7 | match | none | low |

Background, low priority, not checked: [1]-[13], [15]-[19], [21]-[32], [34]-[44], [49]-[51], [53], [54], [56], [57], [61]-[66], [72]-[74]. [36] and [37] are diffraction cards with no year.

Incomplete citations: the caption of Fig. 1 gives "incidence angle" without the value. No placeholder citation was found.

Relevant work not cited:

- W.-T. Lee et al., arXiv:cond-mat/0105040 (C-008): a Co film sputtered on silicon and oxidized in air to about 3 nm of CoO, with exchange bias below about 130 K. It is the closest precedent for the native-oxide effect claimed.
- F. Radu et al., arXiv:cond-mat/0204607 (C-007): bias against Co thickness for 2.5 nm of CoO, blocking temperature 186 K.
- J. S. Tsay et al., J. Appl. Phys. 85, 4967 (1999) (C-010): a ferromagnetic dead layer at the Co/Si(111) interface at 300 K.
