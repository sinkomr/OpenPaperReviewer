# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: PLD growth with post-annealing; out-of-plane XRD; Raman; SEM-EDS; XPS; resistivity and Hall effect (Hall bars, PPMS, 9 T); low-field magnetoconductance with HLN fitting (weak antilocalization); resistivity fit with a granular-metal form; Kohler and extended-Kohler magnetoresistance scaling. Ad hoc items were written for the five that carry a headline: the HLN analysis, the Kohler scaling, EDS composition, Raman and XRD phase and texture identification. No ad hoc items were written for XPS, the granular-metal fit or the PLD growth itself.

Core cards dropped or adapted: C-EVIDENCE item 1 (strength of evidence against the size of a tier-3 claim) is dropped, because the registry contains no tier-3 claim. All other core items apply. The user concerns list is empty (standard review).

### Core items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no availability statement |
| P-2 | Is the analysis code available or the analysis described well enough to rewrite it (HLN fit, L_e, n_T collapse)? | C-AVAILABILITY 2 | Sec. III, pp. 8 to 12 |
| P-3 | Does each headline quantity carry an uncertainty and a stated way of obtaining it (L_phi, 2 alpha, n, mu, L_e, L_so, composition)? | C-UNCERTAINTY 1 | Figs. 2 to 4, Table I |
| P-4 | Are uncertainties carried into derived quantities (n and rho from nominal thickness; L_e, B_tr, L_so)? | C-UNCERTAINTY 2 | pp. 6, 9, 10 |
| P-5 | Is the calibration of each quantitative measurement described (thickness, EDS, Hall geometry, field and temperature)? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a comparison in which the claimed effect should be absent (un-annealed film; buffer layer alone; film without buffer)? | C-CONTROLS 1 | title, abstract, Sec. III |
| P-7 | Were randomisation, blinding or a fixed analysis used, or stated not to have been? | C-CONTROLS 2 | whole paper |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (bulk vs surface WAL; parallel buffer; Te phases; granular vs other origin of the 125 K minimum)? | C-CONTROLS 3 | pp. 5, 7 to 10 |
| P-9 | Is each processing step described well enough to repeat (HLN fit range and weights, symmetrisation, n_T collapse, EDS quantification)? | C-PROCESSING 1 | pp. 8 to 13 |
| P-10 | Are unprocessed data shown or available next to the processed version (raw rho_xx(B), rho_xy(B), XRD, EDS spectra)? | C-PROCESSING 2 | Figs. 3, 5 |
| P-11 | Do the features survive changes in processing choices (HLN fit window, beta free or fixed, collapse window)? | C-PROCESSING 3 | Figs. 3, 4, 5 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | composition, WAL attribution |
| P-13 | Is each concluding statement traceable to a result, stated no more strongly than that result? | C-EVIDENCE 3 | abstract and conclusion |
| P-14 | Does any quoted value lie beyond an established limit or far beyond others' values (resistivity, mobility, 2 alpha, L_phi)? | C-EVIDENCE 4 | Figs. 2 to 4 |
| P-15 | Are the same samples and values given everywhere (text, figures, abstract, conclusion)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed from the reported values (RRR, mu from n and rho, mean free path, L_phi, 2 alpha, mismatch)? | C-CONSISTENCY 2 | pp. 3, 6, 9, 10 |
| P-17 | Does each figure show what the text says, with units and labels that allow checking? | C-CONSISTENCY 3 | Figs. 1 to 5 |
| P-18 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 5 |
| P-19 | Is the number of independent samples stated, with what counts as one sample? | C-STATISTICS 1 | whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties (differences in L_phi, 2 alpha, n_T between films)? | C-STATISTICS 2 | pp. 10 to 14 |
| P-21 | Are analysis choices (which data are shown, fit ranges, exclusions) fixed in advance or disclosed? | C-STATISTICS 3 | Figs. 3 to 5 |
| P-22 | Is the scatter of the data what the measurement should give (including fit curves plotted over data)? | C-STATISTICS 4 | Figs. 3, 4, 5 |

### Ad hoc items

| Id | Question | Technique | Benchmark | Where it applies |
|---|---|---|---|---|
| P-23 | Is the HLN fit range stated, are fit uncertainties on L_phi and alpha reported, and do the reported alpha and L_phi reproduce the plotted curve under Eq. (1)? | WAL / HLN | Assaf et al. (arXiv:1403.1810), which gives error bars from the fitting field range; Akiyama et al. (arXiv:1508.02926), which writes Eq. (1) with the same prefactor | Figs. 3, 4 |
| P-24 | Is 2D character shown (field-angle dependence or in-plane subtraction), and is L_phi larger than the film thickness over the fitted range? | WAL / HLN | Akiyama et al. (arXiv:1508.02926); Shen et al. (arXiv:1410.4244), where tilted-field data showed a bulk WAL | pp. 8 to 10 |
| P-25 | Is the conduction of the buffer layer and substrate interface measured or bounded, since the stack is analysed as one film? | WAL / Hall | Taskin et al. (arXiv:1305.2470), who report the n-type Bi2Te3 buffer on sapphire | pp. 3, 6, 9 |
| P-26 | Is the interpretation of 2 alpha as a number of Dirac valleys consistent with the cited work that relates 2 alpha to L_phi and valley coupling? | WAL / HLN | Assaf et al. (arXiv:1403.1810) | p. 10 |
| P-27 | Does the extended-Kohler analysis state what n_T means for this system, and does the temperature range of rho_0 give the test any leverage? | Kohler | Xu et al., Phys. Rev. X 11, 041029 (arXiv:2109.08089) | pp. 11 to 14 |
| P-28 | Does the EDS analysis account for sampling depth relative to a 50 nm film, the Bi2Te3 buffer and the substrate, and give an uncertainty? | EDS | no verified benchmark: unverified judgement (standard electron-range arguments; Kanaya-Okayama range computed in this review) | p. 5, Fig. S2 |
| P-29 | Does the Raman assignment discriminate SnTe from elemental Te and from the Bi2Te3 buffer? | Raman | Wang et al. (arXiv:1704.06202), who report Te modes at 92, 121 and 143 cm-1 | p. 5, Fig. 1c |
| P-30 | Does the evidence for "epitaxial alignment" include in-plane information (phi-scan, rocking curve, pole figure), and does the texture trend hold across all three films? | XRD | Assaf et al. (arXiv:1403.1810), who show a reciprocal-space map and a phi-scan | p. 5, Fig. 1b |

## Part B: Reference triage

All 67 listed references (the paper's numbering, [1] to [69], without [42] and [45], which are the supplement and the NIST database) were looked up by title in Crossref and then passed through `verify_citations.py` with the DOI found. All 67 matched the reference text on first author, year and title. Two records carry correction notices on their record: [5] (Nat. Commun. 3, 982; correction doi:10.1038/ncomms2844) and [33] (Nat. Commun. 3, 1192; correction doi:10.1038/ncomms12505). Crossref also lists an erratum for [8] (Phys. Rev. B 86, 039909). Two references print a year one off from the record: [46] (printed 1976, record 1977) and [55] (printed 1985, record 1986); this is not a mismatch of the work. Reference [45] is the NIST XPS database (doi:10.18434/T4T88K, not looked up) and [42] is the missing supplement. Access to publisher sites other than arXiv was blocked in this run, so only records (and the arXiv full texts named below) were read.

### Table of references that carry weight

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] Assaf et al., APL 105, 102108 (2014) | comparison / benchmark for n, mu (60 to 720 cm2/Vs) and 2 alpha; theoretical basis for reading 2 alpha as valley number | pp. 6, 10 | matches (arXiv:1403.1810v3) | none found | high |
| [18] Akiyama et al., Nano Res. 9, 490 (2016) | theoretical basis (alpha = 0.5 per channel, symplectic class); WAL attributed to surface states; dephasing exponents | pp. 6, 8, 10 | matches (arXiv:1508.02926) | none found | high |
| [22] Li et al., Crystals 12, 773 (2022) | comparison (n, mu, 2 alpha, p exponent) | pp. 6, 10 | matches; full text not reachable | none found | high |
| [69] Xu et al., PRX 11, 041029 (2021) | basis of the extended Kohler analysis | pp. 12, 13 | matches (arXiv:2109.08089) | none found | high |
| [67] Nakamichi et al., JPSJ 95, 063703 (2026) | basis for the condition L_phi >> L_so | p. 10 | matches (arXiv:2605.07085) | none found | high |
| [10] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | theoretical basis of Eq. (1) | pp. 8, 10 | matches | none found | high (not reachable: unverified) |
| [59] Assaf et al., APL 102, 012102 (2013) | basis of the quadratic term beta (Eq. 2) | p. 8, 9 | matches | none found | high (not reachable: unverified) |
| [65] Akiyama et al., J. Phys. Conf. Ser. 568, 052001 (2014) | comparison and "maximum 2 alpha of 8" | p. 10 | matches (arXiv:1408.4226) | none found | medium |
| [58] Shen et al., Nano Lett. 15, 3827 (2015) | support for a "three-dimensional bulk contribution to WAL" | p. 8 | matches (arXiv:1410.4244) | none found | medium |
| [57] Liu et al., npj Quantum Mater. 9, 57 (2024) | same statement, SnTe thin films | p. 8 | matches; full text not reachable | none found | medium |
| [38] Sugai et al., Solid State Commun. 23, 127 (1977); [39] Ahmed et al.; [40] Anita et al.; [41] Su et al. | basis of the Raman assignments | p. 5 | match; none reachable | none found | medium |
| [47] Wei et al., PRB 98, 161301 (2018) | support for p-type doping by native Sn vacancies | p. 6 | matches (arXiv:1805.01992) | none found | medium |
| [46] Shalvoy et al.; [43], [44]; [45] NIST | XPS reference energies | p. 5 | [46] matches (year off by one); [43], [44] match; [45] not looked up | none found | medium (supplement missing) |
| [61] Suzuura and Ando; [62] Altshuler et al.; [63] Chiu and Lin; [64] Lin and Bird | symplectic class; Nyquist dephasing; exponent p | pp. 8, 10 | match | none found | medium |
| [51] to [56] granular-metal and grain-boundary papers | basis of the interpretation of the 125 K minimum | p. 8 | match | none found | medium |
| [17] Taskin et al., PRB 89, 121302 (2014) | cited as an MBE growth report; brought in by this review for the Bi2Te3 buffer | p. 2 (list [16 to 20]) | matches (arXiv:1305.2470) | none found | high for this review (a Major finding rests on it) |
| [8] Garate and Glazman | background | p. 2 | matches | erratum on record (PRB 86, 039909) | low |
| [5], [33] | background | pp. 2, 4 | match | corrections on record (see above) | low |

Background, low priority (one line): [1] to [4], [6], [7], [9], [11] to [16], [20], [21], [23] to [37], [48] to [50], [60], [66], [68]. None has a record that fails to match. [20], [48], [50], [60], [66], [68] have no non-background role.

### Incomplete or placeholder citations

- [42] is the supplementary material, with the placeholder "[URL will be inserted by the publisher]".
- The text cites "[19]" for mobility of 60 to 720 cm2/Vs and for MBE densities "[18,19,49]"; these resolve.
- No citation in the text lacks an entry in the list.

### Relevant work not cited

- Shen et al. ([58] is cited for bulk WAL but the angle-dependent test it used is not applied here), and Taskin et al. ([17], cited only in a list of MBE reports, but reporting the n-type degenerate Bi2Te3 buffer on sapphire on which the present SnTe films are grown). Both are in the reference list; the point is the way they are used, which is taken up in Phase 3.
- No other uncited source is named.
