# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: GIXRD with Scherrer analysis, XRR (Kiessig-fringe thickness), HRTEM/SAED, XPS (surface Co 2p and Ar⁺ depth profile), VSM magnetometry (M–H loops; ZFC/FCW M(T)), a magnetic dead-layer analysis of MS(tCo), and an exchange-bias (loop-shift) analysis. Ad hoc items below cover the five that carry a headline: XPS overlayer thickness and chemical state, dead-layer analysis, thermomagnetic (ZFC/FCW) interpretation, exchange bias, and grain-size/coercivity analysis. None was written for GIXRD, XRR or TEM, because no headline rests on them beyond the structural facts "nanocrystalline" and "no secondary phase resolved", which the core cards cover.

No core-card item was dropped; C-PROCESSING 2 and C-STATISTICS 2 apply in adapted form (no thresholds or significance tests are used, so "effect sizes" is read as "values with uncertainties").

### Core cards

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where and in what form? | C-AVAILABILITY 1 | Data statement, p. 11 |
| P-2 | Is the analysis described well enough to be repeated (MS normalisation volume, Eq. 2 fits, XPS fitting, Tsw extraction)? | C-AVAILABILITY 2 | Sec. 2, 3.1.3, 3.2.1 |
| P-3 | Does each reported quantity (D, thicknesses, MS, δ, HC, ΔHEB, Tsw, tox) carry an uncertainty with a stated origin? | C-UNCERTAINTY 1 | Table 1, Figs. 2, 3, 7, 8, 10, 11 |
| P-4 | Are uncertainties propagated into derived quantities (δ, ttop, tbot, tin, predicted shifts)? | C-UNCERTAINTY 2 | Sec. 3.2.1, 3.2.3, Table 1 |
| P-5 | Is the calibration of each instrument described (magnetometer field offset and moment scale, XPS energy scale and sensitivity factors, XRR/GIXRD alignment)? | C-UNCERTAINTY 3 | Sec. 2, 3.2.3 |
| P-6 | Is there a comparison in which the claimed effect should be absent (capped or oxide-free stack, single Co layers), and is the effect shown to be absent? | C-CONTROLS 1 | H1, H5, H6, H7 |
| P-7 | Were expectation-protecting steps taken (ordering of measurements, repeated depositions)? | C-CONTROLS 2 | Sec. 3.2 |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | H1, H4–H8 |
| P-9 | Is each step from raw data to plotted or quoted result described (background subtraction, XPS component fits, Scherrer width, derivative in Eq. 3)? | C-PROCESSING 1 | Figs. 3, 5, 6, 9 |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Figs. 6, 9 |
| P-11 | Do the features the claims rest on survive reasonable changes to the processing (e.g. XPS fit model, derivative smoothing, dead-layer fit weighting)? | C-PROCESSING 3 | Figs. 5, 7, 9 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | No tier-3 claims; answered "not applicable" |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1–H8 |
| P-14 | Does each conclusion in the abstract and the final section correspond to a specific result in the body, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; Sec. 4 |
| P-15 | Does any quoted or plotted value lie beyond an established limit or far beyond others' values (δ of 0.75 nm per Co/Ir interface, HC of 1.1 kOe, M0)? | C-EVIDENCE 4 | Sec. 3.2 |
| P-16 | Wherever they appear, are the same samples and values given consistently (abstract, text, tables, figures, captions)? | C-CONSISTENCY 1 | Table 1 vs Figs. 6, 7; text vs tables |
| P-17 | Can the quoted derived numbers be reproduced from the values given (tin, ttop, tbot, ratios 3.5 and 7, HC = 200 Oe temperatures, tox)? | C-CONSISTENCY 2 | Sec. 3.1.3, 3.2.1–3.2.3 |
| P-18 | Does each figure show what the text says it shows, with scales that allow the reader to check (Fig. 9 has no ordinate scale; Fig. 7b axis range)? | C-CONSISTENCY 3 | Figs. 7, 9 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 6, 9 |
| P-20 | Is the number of independent samples stated, with what counts as one sample? | C-STATISTICS 1 | Sec. 2 |
| P-21 | Are conclusions based on values with their uncertainties (e.g. a 0.01 nm change in δ, a 48 Oe shift against a 20 Oe offset)? | C-STATISTICS 2 | Fig. 7b, Fig. 11 |
| P-22 | Were choices that affect the result (which loops to show, the ZFC/FC protocol, which steps are assigned to Tsw) fixed in advance or disclosed? | C-STATISTICS 3 | Sec. 3.2.2–3.2.3 |
| P-23 | Is the scatter what the stated measurement should give (noise in Fig. 9, 4 points per HC(T) curve)? | C-STATISTICS 4 | Figs. 8, 9, 11 |

### Ad hoc items

| # | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Is the oxide thickness obtained from an overlayer model with stated emission geometry, escape depth, density ratio and component fits, with an uncertainty, and is it measured on each stack whose tox enters the analysis (not only one)? | XPS overlayer | C-004 (Strohmeier 1990 [46]); C-005 (Tanuma et al. 2011 [47]) | Sec. 3.1.3 |
| P-25 | Are the Co²⁺ phases (CoO, Co(OH)2, Co3O4) distinguished, for example with O 1s and satellite/multiplet structure, before the oxide is taken to be antiferromagnetic CoO? | XPS chemical state | C-006 (Biesinger et al. 2011 [48]) | Sec. 3.1.3, 3.2.3 |
| P-26 | Does the dead-layer analysis use measured thicknesses, enough thicknesses to test linearity of MS·t against t, fit uncertainties, and a way to separate the intercept into its separate contributions (interfaces and oxide)? | Dead layer | C-007 (El Khiraoui et al. 2008 [54]); the Eq. (2) model cited as [14] | Sec. 3.2.1 |
| P-27 | Is the ZFC/FCW step attributed to coercivity crossing the measuring field by showing a dependence on the measuring field, with the magnet's remanent field characterised and the ZFC state's net moment known? | Thermomagnetic M(T) | C-009 (Mamiya et al. 2005 [65]) | Sec. 3.2.2 |
| P-28 | Is exchange bias shown by field-cooled loops (with the cooling field and its sign controlled), a loop shift above the instrument offset, its temperature dependence and its reproducibility? | Exchange bias | C-010 (Nogués and Schuller 1999 [59]) | Sec. 3.2.3 |
| P-29 | Is the grain-size origin of the coercivity examined with a model and exponent appropriate to the dimensionality (film thickness against grain size) and the exchange length? | Coercivity vs grain size | C-003 (Bachleitner-Hofmann et al., arXiv:1610.03630); C-011 (Herzer 1990 [45]) | Sec. 3.2.2 |

Benchmarks whose source could not be opened in this run (record checked only) stay on the list as unverified judgement: C-004, C-005, C-006, C-007, C-009, C-010, C-011 (see Phase 4). C-003 was opened in full.

## Part B: Reference triage

Record check for all 77 references used a Crossref/arXiv lookup of the journal, volume, first page and year given in the paper's list, plus `verify_citations.py` on 30 references for which a DOI was found (first author and year agree for all 30; the reference list gives no titles, so titles could not be compared). No notices (correction, concern, retraction) were returned for any record found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [33] Parkin, PRL 67, 3598 (1991) | Sole support for "Interlayer exchange coupling through Ir ... significant only for Ir layers thinner than about 1 nm", on which the decoupling of the two Co layers rests | Sec. 1, p. 1; Sec. 3.2, p. 4 | matches | none found | high |
| [75] Ambrose and Chien, PRL 76, 1743 (1996) | Sole support for placing the oxide blocking temperature below the bulk Néel temperature for a ~2 nm oxide | Sec. 3.2.3, p. 9 | matches | none found | high |
| [45] Herzer, IEEE Trans. Magn. 26, 1397 (1990) | Theoretical basis of L0 ≈ 6 nm and of the grain-size argument (H8) | Sec. 3.1.2, 3.2.2, 3.2.3 | matches | none found | high |
| [47] Tanuma, Powell, Penn, Surf. Interface Anal. 43, 689 (2011) | Source of the key number λ ≈ 1.2 nm behind tox | Sec. 3.1.3, p. 4 | matches | none found | high |
| [46] Strohmeier, Surf. Interface Anal. 15, 51 (1990) | Basis of the overlayer method (the record is on oxide thickness on aluminium alloys) | Sec. 3.1.3, p. 4 | matches | none found | medium |
| [48] Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011) | Basis of the Co 2p assignment (CoO) | Sec. 3.1.3, p. 4 | matches | none found | medium |
| [14] Singh and Kumar, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) | Source of the dead-layer model, Eq. (2) | Sec. 1, 3.2.1 | matches | none found | medium |
| [20] Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) | Co–Si intermixing at the bottom interface; Co reflections in Si/Co multilayers | Sec. 1, 3.1 | matches | none found | medium |
| [59] Nogués and Schuller, JMMM 192, 203 (1999); [60] Meiklejohn and Bean, Phys. Rev. 105, 904 (1957); [67] Phys. Rev. 102, 1413 (1956) | Basis of the exchange-bias interpretation | Sec. 3.2.2, 3.2.3 | matches | none found | medium |
| [76] Demirci et al., JSNM 25, 2591 (2011) | Support for inverse-thickness scaling of pinning | Sec. 3.2.3 | matches | none found | medium |
| [64] Knobel et al., [65] Mamiya et al., [66] Bruvera et al. | Basis of ZFC/FCW protocol and the definition of Tsw | Sec. 3.2.2 | [65] matches (doi:10.1109/TMAG.2005.855205); [64], [66] not checked (registry rate limit) | none found for [65] | medium |
| [52] Zhang and Willis, PRL 86, 2665 (2001) | Support for reduced Curie temperature of very thin Co | Sec. 3.2.1 | matches | none found | low |
| [53], [54], [55], [56] | Bulk MS values; dead-layer examples; Hf/Co/Hf non-monotonic HC | Sec. 3.2.1, 3.2.2 | [53], [54], [55] match; [56] bare DOI not checked | none found | low |
| [58] Camarero et al., JPCM 12, 7713 (2000) | "Reversal does not depend only on the magnetic volume" (Co/Cu(111)) | Sec. 3.2.2 | matches | none found | low |
| [72]–[74], [77] | EB mechanism, oxide spins, clusters biased by CoO | Sec. 3.2.3 | [72], [77] match; [73], [74] see below | none found | low |

Background references, low priority (cited for context in the Introduction or for general methods): [1]–[13], [15]–[19], [21]–[32], [34]–[44], [49]–[51], [57], [61]–[63], [68]–[71]. Records were checked by lookup where the details given allowed it; results are in the verification table for the run (`crossref_bg` summary appended below). Not checked (no DOI and no usable details, or lookup not completed): [17] (bare DOI form), [36] and [37] (ICDD cards, with an empty year field "()"), [51] (Néel, 1962, a French journal), [56] (bare DOI form). Whether a background source supports the sentence it is attached to was not examined.

Background record lookups (Crossref query by journal, volume, page and year) were rate-limited by the registry and finished for only part of the list. Records that were found with volume, first page and year agreeing with the paper's list: [10], [16], [22], [23], [28]; further results are in the background-check log appended in the verification phase if the lookup completed. Every other background reference is marked not checked.

### Incomplete or placeholder citations

- Refs. [36] and [37] end in empty parentheses "()" where a year or URL belongs (p. 12).
- Refs. [17], [56] and [72] are given as bare DOIs with no volume or page (p. 11–13).
- Fig. 1 caption: "coplanar geometry, incidence angle" with no value (p. 2).
- Sec. 3.2.3, p. 10: "the top layers of the 6 and 10 nm stacks are 3.5 and 7 times thicker than that of the 3 nm stack": the series has no 3 nm stack.
- The Fig. 3 caption refers to "(ii)" panels and Fig. 9 text to "Fig. 9(ii)", but panels are labelled (a)–(h).

### Relevant work not cited

- No work on magnetic dead layers or exchange bias of native-oxide/Co in uncapped Co thin films was cited that I could name from a source opened in this run. No uncited source is proposed.
