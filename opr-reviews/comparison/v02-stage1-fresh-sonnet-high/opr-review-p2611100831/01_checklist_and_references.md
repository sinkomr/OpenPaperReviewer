# Phase 1: Checklist and reference triage

## Part A: Checklist

Review mode: standard, no user concerns. Items from every core card (INDEX.md), then ad hoc items.

Techniques the paper uses: powder XRD with Rietveld refinement; SEM/BSE; EDX; Raman; four-probe resistivity (Tc, transition width, RRR); magnetoresistance (Hc2, Hirr); Arrhenius (TAFF) analysis; ZFC/FC magnetization; M-H loops with Bean-model Jc; geometric bulk density. Ad hoc items written for the techniques the headline depends on: XRD/Rietveld lattice trends, EDX fluorine content, resistive transition parameters, Bean Jc, TAFF analysis, bulk density. Raman and SEM got no ad hoc items (the paper treats them as qualitative and the core items cover them).

### Core items

| Id | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, or is a reason given? | C-AVAILABILITY 1 | Data availability statement, p. 30 |
| P-2 | Is the analysis described precisely enough to repeat (Rietveld, EDX quantification, Arrhenius fits, Bean Jc)? | C-AVAILABILITY 2 | Methods pp. 7-9; Supplement |
| P-3 | Does each reported quantity carry an uncertainty and a stated origin (Tc, Delta T, RRR, density, x_act, a, V, Jc, U0, eta, slopes)? | C-UNCERTAINTY 1 | Figs. 1, 2, 5-9 |
| P-4 | Are uncertainties carried into derived quantities (relative density, Jc, slopes, trends)? | C-UNCERTAINTY 2 | Fig. 1, Fig. 8b, p. 19 |
| P-5 | Is the calibration described (EDX standards, temperature and field scales, XRD alignment)? | C-UNCERTAINTY 3 | Methods pp. 7-9 |
| P-6 | Is there a control comparison for the claimed pressure effect (a reference sample, a baseline from the same recipe, replicates)? | C-CONTROLS 1 | Whole paper; Ref. [6] |
| P-7 | Were steps taken against expectation effects (order of handling, blinding, fixed analysis choices)? | C-CONTROLS 2 | Methods |
| P-8 | For the headline interpretation (pressure changes F incorporation and density, hence Tc), is each ordinary alternative tested by a measurement (F loss through porosity and geometry, impurity content, batch scatter, oxygen content, thermal-run differences)? | C-CONTROLS 3 | pp. 11, 16, 26-28 |
| P-9 | Is each processing step described (M-H background subtraction, Rietveld, Lorentzian fits, onset and offset definitions)? | C-PROCESSING 1 | pp. 7-9; Fig. Z7 not supplied |
| P-10 | Are unprocessed data shown or available beside the processed ones (M-H loops, raw diffraction fits)? | C-PROCESSING 2 | Fig. Z12, Z2 not supplied |
| P-11 | Do the features claimed survive reasonable changes in processing choices (onset criterion, TAFF window, Hc2 criterion)? | C-PROCESSING 3 | Figs. 5-7 |
| P-12 | Tier-3 claims: is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claim in this paper. Dropped, not applicable. |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1-H11 |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any value lie beyond established limits or far beyond others' values (Tc, Jc, Hc2 slope, density)? | C-EVIDENCE 4 | Tc 44.2 K; slopes -14.9 T/K; Jc |
| P-16 | Does each quantity have the same value everywhere (abstract, text, figures)? | C-CONSISTENCY 1 | Tc 44.2/44-45 K; 5/5-6 K; ~900/870/1044 MPa |
| P-17 | Can derived numbers be recomputed from the inputs (RRR, slopes, ratios, enhancement)? | C-CONSISTENCY 2 | Figs. 5, 6, 8, 9 |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2, 5, 6, 8 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 5a (S3 vs S6); Fig. 8 |
| P-20 | Is the number of independent samples per result stated, and the unit of replication? | C-STATISTICS 1 | Whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | S5 versus neighbours |
| P-22 | Are analysis choices disclosed (why S5 and S6 only for magnetotransport; which SEM images are shown)? | C-STATISTICS 3 | pp. 12, 18 |
| P-23 | Does scatter fit the measurement (S3-S4 non-monotonic points, error bars)? | C-STATISTICS 4 | Figs. 2, 5, 9 |

### Ad hoc items

| Id | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-24 | Are the changes in a (about 0.002 A) and V (about 0.2 A^3) larger than the refinement and displacement uncertainty of porous pellet XRD, and of the size the F-content change should produce in Pr1111? | XRD / Rietveld | C-001 (lattice and doping scale of Pr1111); C-002 | Fig. 2c-e; pp. 9-11 |
| P-25 | Do secondary-phase fractions with uncertainties support the stated PrOF and FeAs trends, and can the F balance between main and PrOF phases be quantified? | XRD / Rietveld | C-002 (impurity evolution in the same system); unverified judgement for the F balance | Fig. Z1 (not supplied); pp. 9, 11 |
| P-26 | Is the F content measured by a method suited to F in porous polycrystals (WDS, depth-resolved XPS), and how does it compare with nominal? | EDX | C-001 (WDS: nominal 0.35 gives actual 0.225); C-008 (depth distribution of F in SmFeAsO(F), abstract) | Fig. 2f; pp. 10, 26 |
| P-27 | Are Tc onset, offset and Delta T defined numerically, and is the best sample compared with the same group's earlier samples of the same nominal composition? | Resistive transition | C-002 | Figs. 5, Z7; p. 3 |
| P-28 | Is Bean Jc reported with sample dimensions and field range, and compared with literature at the same field; is intergranular versus intragranular response distinguished? | M-H / Bean | C-003 (Jc of PrFeAsO0.8F0.2 up to 7 kOe); C-011 (Bean model; metadata only, unverified judgement) | Fig. 8b, p. 24 |
| P-29 | Is the Arrhenius fit window inside the thermally activated regime, with fit uncertainties on U0 and eta? | TAFF | C-012 (Palstra et al.; metadata only, unverified judgement) | Fig. 7 |
| P-30 | Are Hc2 and Hirr criteria stated identically to the reference they are compared with? | Magnetotransport | C-002 | Fig. 6, p. 18-19 |
| P-31 | Is the uncertainty of geometric bulk density of porous bars given, and does the maximum density at S5 exceed it? | Bulk density | None found that was opened; unverified judgement | Fig. 1, p. 7 |

## Part B: Reference triage

Record checks used Crossref (all DOIs and bibliographic searches), the arXiv API and, for Ref. [13], the publisher page. The paper's own landing page and its Crossref record were opened in Phase 0. "Matches" below means the title, first author, venue, volume and year agree; page numbers given as truncated article numbers (e.g. [8], [15], [26], [34]) are noted only where they matter. `scripts/verify_citations.py` is run on the review's own sources in Phase 7; the paper's references have no DOIs in the list (except [14]), so they were checked by bibliographic search.

### References that carry the argument

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] P. Singh et al., J. Alloys Compd. 1072, 188942 (2026) | Source of numbers and comparison: optimal region and Tc (~45 K), Hc2 slope 6.3 T/K, Hirr slope -1.3 T/K; basis of the two-step recipe; reference for the F-lattice trend | pp. 3, 6, 11, 19, 20, 23 | matches (DOI 10.1016/j.jallcom.2026.188942; open copy arXiv:2602.07481) | none found | high |
| [7] C. R. Rotundu et al., Phys. Rev. B 80, 144517 (2009) | Comparison and benchmark for the F-lattice-Tc relation (Fig. Z14) | pp. 8, 11, 26-27 | matches (arXiv:0907.1308) | none found | high |
| [8] J. Zhao et al., Phys. Rev. B 78, 132504 (2008) | One of two cited supports for "density and intergrain connectivity may contribute" | p. 12 | mismatch: the author list as printed differs from the record (printed list adds S. Li and a second P. Dai, J. Dong for X. Dong, omits M. D. Lumsden and Z. A. Ren); title, venue, volume, year match | none found | medium |
| [31] D. Bhoi, P. Mandal, P. Choudhury, Physica C 468, 2275 (2008) | The other cited support for the same statement | p. 12 | matches (arXiv:0807.3833) | none found | medium |
| [41] R. S. Meena et al., J. Supercond. Nov. Magn. 27, 687 (2014) | Comparison for effective Jc ("comparable to previously reported values") | p. 24 | matches (arXiv:1308.3557) | none found | medium |
| [9] K. Iida, J. Hanisch, A. Yamamoto, Supercond. Sci. Technol. 33, 043001 (2020) | Weak-link and grain-connectivity background for the density interpretation | pp. 13, 21, 26 | matches (DOI 10.1088/1361-6668/ab73ef; arXiv:2003.09146) | none found | medium |
| [30] Mezzi et al., Surf. Interface Anal. 42, 692 (2010) | Support for use of EDX on F-doped 1111 compounds | p. 10 | mismatch (first author): record lists Kaciulis first, then Mezzi; title, venue, volume, year match | none found | medium |
| [13] S. Arumugam et al., Sci. Rep. 7, 11731 (2017) | Support for "pressure dependence of Tc varies with F concentration" | pp. 2-3 | matches | none found | low |
| [21] Dong, Xu, Ma, Natl. Sci. Rev. 11, nwae122 (2024) | Support for room-temperature-pelletization-only approach | p. 4 | matches (DOI 10.1093/nsr/nwae122); a review of iron-based wires and tapes | none found | medium |
| [22] D. Marconi et al., J. Alloys Compd. 579, 355 (2013) | Same | p. 4 | matches (DOI 10.1016/j.jallcom.2013.06.068); a (Bi,Pb)-2223 study | none found | low |
| [27] C. P. Bean, Rev. Mod. Phys. 36, 31 (1964) | Basis of the Jc method | pp. 8, 23 | matches | none found | medium |
| [28] T. T. M. Palstra et al., Phys. Rev. Lett. 61, 1662 (1988) | Basis of the Arrhenius analysis | pp. 9, 20 | mismatch (title): the list gives "Critical currents and thermally activated flux motion in high-temperature superconductors"; the record at PRL 61, 1662 is "Thermally activated dissipation in Bi2.2Sr2Ca0.8Cu2O8+delta"; authors, journal, volume, pages and year match | none found | medium |
| [38] K. Maki, Phys. Rev. 148, 362 (1966) | Cited for "microstructural heterogeneity may also disrupt current paths through a porous polycrystalline network" | p. 21 | matches (title: Effect of Pauli Paramagnetism on Magnetic Properties of High-Field Superconductors); the cited use does not match the title | none found | medium |

### Background references (low priority)

[1], [2], [3], [4], [5], [10], [11], [12], [14], [15], [16], [17], [18], [19], [20], [23], [24], [25], [26], [29], [32], [33], [34], [35], [36], [37], [39], [40], [42]: records located and matching by bibliographic search, no notices found. Notes: [15] is correct (PRB 86, 214509; the list prints "p. 214"); [26] and [34] print truncated page numbers; [29] (Bhoi et al., Physica C 471, 258 (2011)) matches but is cited for hysteresis and EDX statements that were not opened (record only).

### Incomplete or placeholder citations in the text

None found: every bracketed number has an entry. Reference [14] is the only entry with a DOI. Reference numbers [31, 8] at p. 12 and [38] at p. 21 are in the reading list as likely misplaced.

### Relevant work not cited

None named. A search of Crossref for pelletization-pressure or compaction-pressure studies on iron-based superconductors found no specific study the paper should have cited.

## Reference reading list (fixed in Phase 2)

Phase 4 reads: [6], [7], [8], [31], [41], [9], [30], [13], and records the unreachable ones ([21], [22], [27], [28], [38]) as not read.
