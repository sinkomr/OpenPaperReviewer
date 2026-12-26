# Phase 1: Checklist and reference triage

## Part A: Checklist

Intake: standard review, so no `user` items. Technique and claim cards: no technique cards installed (ablation). All seven core cards apply and were read (checklists/core/*.md). The techniques used in the paper, all without a card, are: resonant X-ray magnetic diffraction (RXD) with critical-scaling fits of an order parameter; high-energy powder X-ray diffraction with Rietveld refinement; Landau magnetoelastic analysis; XPCS with intermediate-scattering-function fitting; and linear-response/fluctuation-dissipation theory.

### Core cards

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and does the paper say where? | all; paper has no availability statement |
| P-2 | C-AVAILABILITY 2 | Is the analysis code available, or the analysis described precisely enough to repeat? | Eq. 3 fits, Rietveld, XPCS workflow |
| P-3 | C-UNCERTAINTY 1 | Does each reported quantity have an uncertainty, and is its origin stated? | Tables I-II, Figs. 2-4 |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (bond length, rotation, xi, tau)? | Fig. 2b insets, Fig. 3, Fig. 4i-j |
| P-5 | C-UNCERTAINTY 3 | Is the calibration of each instrument and the temperature scale described? | RXD energy and angle, cryostat temperature, XPCS detector, XPD |
| P-6 | C-CONTROLS 1 | Is there a comparison where the effect should be absent? | XPCS dynamics; structural anomalies |
| P-7 | C-CONTROLS 2 | Protection against expectation (blind or pre-set analysis) | fit ranges, choice of ISF curves, Q regions |
| P-8 | C-CONTROLS 3 | Is each ordinary alternative for each headline interpretation tested by a measurement? | 2D/3D assignment; collective dynamics; spin-lattice mechanism |
| P-9 | C-PROCESSING 1 | Is every step from raw data to the plotted result described? | background subtraction in Fig. 2a; ROI selection and baseline in XPCS; Rietveld |
| P-10 | C-PROCESSING 2 | Is unprocessed data shown or available? | speckle series, rocking curves |
| P-11 | C-PROCESSING 3 | Do the features survive reasonable changes in processing parameters? | fit ranges, g_inf, ROI choice, Q1-Q3 boundaries |
| P-12 | C-EVIDENCE 1 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | critical slowing down; 2D XY channel; collective dynamics; mechanism |
| P-13 | C-EVIDENCE 2 | Does more than one independent line of evidence support each headline claim? | quadratic scaling; collective dynamics |
| P-14 | C-EVIDENCE 3 | Is each abstract and conclusion statement traceable to a result, stated no more strongly? | Abstract, Conclusions |
| P-15 | C-EVIDENCE 4 | Is any value beyond an established limit or best prior value? | rotation angle 8-9 degrees vs literature; beta values |
| P-16 | C-CONSISTENCY 1 | Same quantity, same value everywhere? | TN, T3D, T2D-3D; L3 energy; fitting model for ISF |
| P-17 | C-CONSISTENCY 2 | Can the quoted numbers be recomputed? | exponents vs uncertainties; Landau exponent; units of Fig. 3c |
| P-18 | C-CONSISTENCY 3 | Do figures show what the text says, with labelled axes and units? | Fig. 3c, Fig. 2b, Fig. 4 |
| P-19 | C-CONSISTENCY 4 | Are separate measurements really different data? | Pk1/Pk2 and (1 2 0)/(3 2 -4) panels; Fig. 4h vs SM Fig. 11 |
| P-20 | C-STATISTICS 1 | Number of independent samples stated, and its basis? | one crystal? one powder? no repeat |
| P-21 | C-STATISTICS 2 | Effect sizes with uncertainties, conclusions worded to match? | exponent discrimination |
| P-22 | C-STATISTICS 3 | Analysis choices disclosed? | fit ranges, free parameters, ROI percentiles, representative curves |
| P-23 | C-STATISTICS 4 | Does scatter fit the stated measurement? | Fig. 3b-c, Fig. 4e-g, SM Fig. 7 |

No core items were dropped.

### Ad hoc items for techniques with no card

Each names a benchmark source. Sources that I opened in this run carry a citation id from the verification stage; an item marked "unverified judgement" has no benchmark I opened.

| Item | Tag | Question | Benchmark |
|---|---|---|---|
| P-24 | ad hoc (critical scaling) | Does the fitted exponent for Sr2IrO4 agree with the prior order-parameter exponent measured on this material, and is the discrepancy discussed? | Vale 2015 [C-001] |
| P-25 | ad hoc (critical scaling) | Is the fit confined to the critical region (small reduced temperature), and is its stability to range and to the free TN shown? | unverified judgement |
| P-26 | ad hoc (critical scaling) | Do the uncertainties allow the exponent to discriminate the universality classes it is compared with? | unverified judgement |
| P-27 | ad hoc (Rietveld) | Are refined oxygen positions, bond lengths and angles given with uncertainties and checked against an established structure? | Boseggia 2013 [C-005] |
| P-28 | ad hoc (Rietveld) | Is the refinement good enough (GOF, Rwp, physically sensible thermal parameters) to support sub-0.01 Angstrom changes? | unverified judgement |
| P-29 | ad hoc (XPCS) | Are speckle contrast, baseline g_inf and acquisition time shown to be compatible with the slowest time constant fitted? | unverified judgement |
| P-30 | ad hoc (XPCS) | Are non-dynamical causes of decay (drift, temperature or intensity instability, beam effects) excluded, given that compressed decays near gamma = 2 can arise from ballistic or drift motion? | Frey 2025 [C-009] (stress-driven ballistic-like decay), Cipelletti 2000 [C-007] |
| P-31 | ad hoc (XPCS) | Is the temperature dependence of each dynamical channel shown before it is called critical? | Chen 2013 [C-008] (relaxation time vs T fitted with a stated law) |
| P-32 | ad hoc (Landau) | Is epsilon proportional to M^2 tested directly (structural quantity against the measured intensity) and is the mean-field relation applied outside its regime? | unverified judgement |
| P-33 | ad hoc (theory) | Does the linear-response framework yield the specific decay shape claimed, or only a generic cross-correlation? | unverified judgement |

## Part B: Reference triage

The paper has 64 references, none with a DOI or a title in the list. Records were looked up by author, journal, volume, page and year, 21 of them with `verify_citations.py` (Crossref DOIs found by search) and [61] and [58] by hand in Crossref. All of these matched as cited, apart from the points listed under "Record problems and anomalies". The remaining references were not checked.

### Reference table (high and medium priority)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Fujiyama 2012 | one of several supports (XY anisotropy; 2D critical fluctuations; crossover) | Intro; IV.A.1 (beta = 0.26 class) | matches | none | high |
| [25] Vale 2015 | basis for decomposition and benchmark; XY h4 | IV.A.1, IV.B.2, Discussion | matches | none | high |
| [33] Kosterlitz 1974 | source of "2D XY beta ~ 0.26" | IV.A.1 | matches | none | high |
| [30] Goldenfeld book | source of 3D exponent values, scaling | IV.A.1, IV.A.1 | not checked (book) | not checked | medium |
| [32] Vale 2019 | source of 3D XY/Heisenberg limits | IV.A.1 | matches (this is a Sr3Ir2O7 paper) | none | medium |
| [38] Zafar 2026 | support for c-axis anomaly at TN and "coupled response" | IV.B.1; Conclusions | matches | none | high |
| [37] Abeykoon 2013 | basis of baseline-subtraction method | IV.B.2, Fig. 3 | matches (a nickelate paper) | none | medium |
| [47] Chen 2013 | basis for compressed exponent interpretation | IV.C | matches | none | high |
| [48] Shpyrko 2007 | basis of fit form; domain-wall dynamics | IV.C | matches | none | medium |
| [49] Kukreja 2018 | cited for compressed exponent meaning | IV.C | matches PRL 121, 177601 | none | high |
| [63] El Shawish et al. | cited for collective relaxation, gamma = 1.5 picture | Discussion | not found; also given as PRL 121, 177601, the same volume and page as [49] | not checked | high |
| [59] Cipelletti 2000 | "canonical" gamma = 1.5 model | Discussion | matches | none | high |
| [61] Bouchaud-Pitard 2001 | same | Discussion | matches (EPJE 6, 231) | none | medium |
| [50] Dean 2016 | support for 2D vs 3D recovery times | IV.C.1 | matches | none | high |
| [51] Bandyopadhyay 2004 | jamming gamma = 1.5 | IV.C.1 | matches | none | medium |
| [13]/[40] Liu 2015 | phase diagram, locking | Fig. 1e, IV.B.2 | matches; [13] and [40] are the same paper listed twice | none | medium |
| [56] Kubo 1966 | FDT framework | Discussion | matches | none | medium |
| [54] Frey 2025, [55] Song 2019 | examples of gamma > 1 | IV.C.2 | matches | none | medium |
| [14] Jackeli, [20] Porras, [21] Boseggia | locking of canting to rotation, 2D/3D picture | Intro, IV.B.2 | not checked in detail | none known | medium |

### Record problems and anomalies

- [63]: could not be found in Crossref, arXiv or OpenAlex under the authors and journal given, and the volume and page equal those of [49]. Record check: not found.
- [13] and [40] are one paper listed twice.
- [36] (Singh et al., Nat. Commun. 10, 1988) has a Publisher Correction (doi:10.1038/s41467-019-10314-w); it is a background citation for power-law scaling of domain cascades and is not relied on.

### Background references

[1]-[12], [15]-[19], [22], [23], [26]-[29], [31], [34], [35], [39], [41]-[46], [52], [53], [57], [58], [60], [62], [64]: background or general theory, low priority. Records checked where an identifier was available ([1], [11], [19], [27], [36], [56]); none mismatched. [28], [30], [57] are books (not checked).

### Incomplete citations and uncited work

- The text cites "SM Fig. S6" and "Supplementary Fig. 6" for different content; the SM has no Fig. S6 labelled so.
- Fig. 9 of the SM has a broken cross-reference ("Fig. ??").
- Uncited work a reader would expect: the paper does not cite or compare with the prior order-parameter exponent beta = 0.195(4) from Vale et al. [25] although it cites that paper, and does not cite the literature value of ~11.8 degrees for the octahedral rotation (Boseggia 2013, JPCM 25, 422202 [C-005]).
