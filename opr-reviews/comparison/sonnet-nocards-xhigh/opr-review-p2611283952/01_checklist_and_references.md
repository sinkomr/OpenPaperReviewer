# Phase 1: Checklist and reference triage

Paper: arXiv:2611.28395v2, "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4". Standard review; no user concerns (none were stated, so none are tagged `user`).

## Part A: Checklist

**Sources used.** All seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics): 23 items, P-1 to P-23. Technique and claim cards: no technique cards installed (ablation). No card items were dropped: each applies at least in part to a diffraction and scattering study with fitted quantities.

**Techniques used in the paper (none has a card).** Resonant X-ray diffraction (RXD) at the Ir L3 edge on a single crystal; X-ray photon correlation spectroscopy (XPCS) at a magnetic Bragg peak; high-energy powder X-ray diffraction and total scattering with Rietveld refinement on ground crystals; critical-scaling (power-law) fits of intensities and structural quantities; Landau free-energy and linear-response modelling. The headline claims rest on the critical-scaling fits, the Rietveld-derived structural quantities and the XPCS analysis, so each of these gets ad hoc items below.

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | availability, item 1 | whole paper; no data statement was found in the paper or SM |
| P-2 | Is the analysis code available, or is the analysis described well enough to repeat? | availability, item 2 | Eq. 3 fits, Rietveld refinement, XPCS correlation and ISF fits (Sec. II, IV.A.1, IV.C; SM Sec. I) |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | uncertainty, item 1 | Tables I and II; Figs. 3 and 4(i,j); structural parameters |
| P-4 | Are uncertainties carried into derived quantities (exponents, strains, bond lengths)? | uncertainty, item 2 | exponents from fits; Delta-c; alpha(Ir-O1); mean gamma |
| P-5 | Is the calibration of each instrument described (energy, angle, pixel scale, detector)? | uncertainty, item 3 | RXD energy and angle; XPCS pixel scale and detector; XPD |
| P-6 | Is there a control in which the claimed effect should be absent, shown to be absent? | controls, item 1 | static reference for XPCS; non-magnetic baseline for lattice parameter; second crystal |
| P-7 | Were steps taken against expectation shaping data (order of temperatures, fixed analysis plan)? | controls, item 2 | temperature order of XPCS and RXD; choice of fit range and baseline |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement? | controls, item 3 | 2D versus 3D assignment; quadratic coupling; origin of the dynamics |
| P-9 | Is every step from raw data to plotted result described? | processing, item 1 | background subtraction in Eq. 3 data; ROI selection, Savitzky-Golay filter, g2 normalisation |
| P-10 | Are the unprocessed data shown or available for the key results? | processing, item 2 | raw rocking curves, raw g2, raw diffraction patterns |
| P-11 | Do the features the claims rest on survive reasonable changes to processing choices? | processing, item 3 | fit range, TN, baseline of Delta-c, lag window, g2 baseline |
| P-12 | Is evidence for each tier-3 claim strong enough to exclude ordinary explanations? | evidence, item 1 | mechanism and dynamic-imprinting claims (F-02, F-03) |
| P-13 | Does more than one independent kind of measurement support each headline claim? | evidence, item 2 | coupling claims (RXD and powder); dynamics claims (XPCS only) |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? | evidence, item 3 | abstract and Sec. VI |
| P-15 | Does any quoted or plotted value lie beyond established limits or best previous values? | evidence, item 4 | beta against published order-parameter exponents; oxygen-derived structural values against neutron values |
| P-16 | Does each quantity have the same value wherever it appears? | consistency, item 1 | TN, T3D, T2D-3D; beta values; energies of the Ir L3 edge |
| P-17 | Can quoted statistics and derived numbers be recomputed? | consistency, item 2 | exponent comparisons, mean gamma, tau versus window |
| P-18 | Does each figure show what the text says, with labelled axes and units? | consistency, item 3 | Fig. 3(c) ordinate; Fig. 2(b) widths; SM figure references |
| P-19 | Where panels are presented as separate measurements, do they show different data? | consistency, item 4 | Fig. 4(e-g) ROI panels; SM Figs. 7 and 8 single-ROI traces |
| P-20 | Is the number of independent samples stated, with the unit of replication? | statistics, item 1 | one crystal; one powder batch; single temperature scans |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | statistics, item 2 | exponent comparisons with universality classes |
| P-22 | Are analysis choices (fit range, baseline, ROI, excluded data) fixed in advance or disclosed? | statistics, item 3 | Eq. 3 range 100-250 K; T > 340 K baseline; ROI percentile 85-98 |
| P-23 | Is the scatter consistent with the stated uncertainties and the measurement? | statistics, item 4 | Fig. 2(a) inset scatter against error bars; Fig. 3 scatter |

### Ad hoc items (benchmark sources go through verification in Phase 7)

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-24 | Is a static reference (for example a charge Bragg reflection or other time-independent speckle) measured under the same conditions, showing the set-up is stable over the full XPCS series? | ad hoc | O. G. Shpyrko et al., Nature 447, 68 (2007) (full text opened: static Bragg speckle stable over 5 h as control) | Fig. 4; SM Figs. 7-11 |
| P-25 | Are normalisation, baseline, lag window and any two-time (ageing) analysis specified, and is each fitted time shown to be independent of window and baseline? | ad hoc | A. Madsen et al., New J. Phys. 12, 055001 (2010) (abstract only; the full text returned an access block, so this item is partly an unverified judgement) | Fig. 4(h-j); SM Figs. 9 and 11 |
| P-26 | Is a critical exponent extracted over a stated critical window, with the sensitivity of the exponent to the chosen transition temperature and range shown? | ad hoc | J. G. Vale et al., Phys. Rev. B 92, 020406(R) (2015) (full text opened; Fig. 1(b) plots chi-squared and beta against the chosen TN) | Eq. 3, Tables I and II, Fig. 2(a) and 3 |
| P-27 | Are standard uncertainties and fit-quality indices given for refined structural quantities at each temperature, and are oxygen-derived values checked against an oxygen-sensitive probe? | ad hoc | L. B. McCusker et al., J. Appl. Cryst. 32, 36 (1999) and B. H. Toby, Powder Diffr. 21, 67 (2006) (abstracts only); F. Ye et al., Phys. Rev. B 87, 140406(R) (2013) (full text opened, neutron structure) | Figs. 2(c,d), 3; SM Table I, SM Fig. 5 |
| P-28 | Is it shown that the specimens used for different probes (crystal for RXD and XPCS, ground powder for XPD) are the same material with the same transitions? | ad hoc | P. Sharma et al., J. Phys.: Condens. Matter 34, 435402 (2022) (abstract only; reports preparation dependence of structure and properties in Sr2IrO4; partly an unverified judgement) | Sec. II; Tables I and II |

The items are questions for Phases 3 and 5. A paper that does not address one has not thereby failed; whether the gap matters is decided claim by claim.

## Part B: Reference triage

The paper lists 64 references. Record checks were made with the `verify_citations.py` script of the method on 61 references (journal locator turned into a DOI where the paper gives none; Crossref record compared on first author and year; the reference list gives no titles, so titles could not be compared). Result: 59 match and 2 mismatch. The three books ([28], [30], [57]) have no DOI and were not checked. Notices were read for the two records that carry them ([36], [43]).

### References that a claim, number, method or argument leans on

| # | Citation (as listed) | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [25] | Vale et al., PRB 92, 020406(R) (2015) | sole outside support for the Eq. 3 decoupling (B-03); theory and benchmark for 2D XY h4 exponents | Sec. I; IV.A.1 (pp. 4-5); IV.B.2 | matches | none found | high |
| [24] | Fujiyama et al., PRL 108, 247212 (2012) | one of two supports for persistent 2D correlations, crossover and XY anisotropy (B-01, B-06, B-07, B-10) | Sec. I; IV.A.1; IV.B.2; V | matches | none found | high |
| [14] | Jackeli and Khaliullin, PRL 102, 017205 (2009) | theoretical basis: canting locked to rotation, XY anisotropy | Sec. IV.A.1; IV.B.2 | matches | none found | high |
| [18] | Ye et al., PRB 87, 140406(R) (2013) | neutron structure and magnetic reference; support for the (1 2 0) assignment | Sec. I; IV.A | matches | none found | high |
| [13] and [40] | Liu et al., PRB 92, 054428 (2015) (listed twice) | source of the Fig. 1(e) phase diagram; locking of canting to rotation | Fig. 1(e); Sec. IV.B.2 | both match; [13] and [40] are the same article | none found | high |
| [33] | Kosterlitz, J. Phys. C 7, 1046 (1974) | theoretical basis of the 2D XY exponent | Sec. IV.A.1; IV.B.2 | matches | none found | high |
| [37] | Abeykoon et al., PRL 111, 096404 (2013) | source of the method for the c-axis baseline (C-10) | Fig. 3(c) caption; Sec. IV.B.1-2 | matches | none found | high |
| [38] | Zafar et al., PRR 8, L032024 (2026) | sole support for the corner-sharing collective response (F-04) and the c-axis anomaly | Sec. IV.B.1; VI | matches | none found | high |
| [41] | Wilson et al., PRB 79, 184519 (2009) | support for quadratic coupling (C-08, headline) | Sec. IV.B.2 | matches | none found | high |
| [42] | P. Sharma et al., JPCM 34, 435402 (2022) | support for quadratic coupling (C-08, headline) | Sec. IV.B.2 | matches | none found | high |
| [47] | Chen et al., PRL 110, 217201 (2013) | support for collective dynamics (D-07) | Sec. IV.C | matches | none found | high |
| [48] | Shpyrko et al., Nature 447, 68 (2007) | basis of the double-stretched-exponential model (D-01, E-07) | Sec. IV.C; V | matches | none found | high |
| [49] | Kukreja et al., PRL 121, 177601 (2018) | support for gamma > 1 as collective (D-04, D-07) | Sec. IV.C | matches | none found | high |
| [50] | Dean et al., Nat. Mater. 15, 601 (2016) | support for the 2D/3D timescale assignment (D-03, D-09) | Sec. IV.C.1; V.2 | matches | none found | high |
| [61] | Bouchaud and Pitard, EPJ E 6, 231 (2001) | theoretical basis of gamma = 3/2 (E-06, E-07) | Sec. V.1 | matches | none found | high |
| [20] | Porras et al., PRB 99, 085125 (2019) | locking of canting and rotation (C-06) | Sec. I; IV.B.2 | matches | none found | medium |
| [45] | Liu and Khaliullin, PRL 122, 057203 (2019) | cited for the overlap mechanism (C-11) | Sec. IV.B.2 | matches | none found | medium |
| [43] | Parschke et al., npj Quantum Mater. 7, 90 (2022) | cited for the overlap mechanism (C-11) | Sec. IV.B.2 | matches | correction notice (figure placement; doi:10.1038/s41535-022-00510-1); does not touch the use made here | medium |
| [32] | Vale et al., JPCM 31, 185803 (2019) | cited for 3D criticality (B-05) | Sec. IV.A.1 | matches | none found | medium |
| [23] | Li et al., JPCM 31, 255801 (2019) | comparison for dynamics (F-06) | Sec. I; V.2 | matches | none found | medium |
| [64] | Afanasiev et al., PRX 9, 021020 (2019) | comparison for dynamics (F-06) | Sec. V.2 | matches (first author and year) | none found | medium |
| [54] | Frey et al., Nat. Commun. 16, 4429 (2025) | one of several supports for gamma > 1 | Sec. IV.C | matches | none found | medium |
| [59] | Cipelletti et al., PRL 84, 2275 (2000) | model of compressed relaxation (E-07) | Sec. V.1 | matches | none found | medium |
| [51] | Bandyopadhyay et al., PRL 93, 228302 (2004) | support for jamming interpretation (D-07, E-07) | Sec. IV.C; V.1 | matches | none found | medium |
| [62] | Falcao et al., PRE 66, 011405 (2002) | one of the references for the Cipelletti-Bouchaud model (E-07) | Sec. V.1 | mismatch: the locator resolves to Gotze and Sperl, "Logarithmic relaxation in glass-forming systems" | none found | medium |
| [63] | El Shawish et al., PRL 121, 177601 (2018) | one of the references for the same model (E-07) | Sec. V.1 | mismatch: the locator is that of [49], Kukreja et al. | none found | medium |
| [27] | Chikara et al., J. Appl. Phys. 107, 09D910 (2010) | support for magnetostriction anisotropy (E-02), Ehrenfest argument (C-05) | Sec. III; IV.B.1 | matches | none found | medium |
| [29] | S. Sharma et al., Phys. Rev. Mater. 5, 064409 (2021) | cited for the Landau minimisation (E-01) | Sec. III | matches | none found | medium |
| [31] | Zhou et al., PRX 7, 041018 (2017) | cited for the (1 2 0) assignment (A-03) | Sec. IV.A | matches | none found | medium |
| [39] | Crawford et al., PRB 49, 9198 (1994) | cited for the c-axis anomaly (C-02) | Sec. IV.B.1 | matches | none found | medium |
| [44] | Cao and Schlottmann, Rep. Prog. Phys. 81, 042502 (2018) | cited for the overlap mechanism (C-11) | Sec. IV.B.2 | matches | none found | medium |
| [9] | Heo et al., Commun. Phys. 8, 470 (2025) | source of the crystal-growth method (A-01) | Sec. II | matches | none found | medium |
| [46] | Fluerasu et al., PRE 76, 010401(R) (2007) | source of the g2 and ISF relation (method basis) | Sec. IV.C | matches | none found | medium |
| [28], [30], [57] | Landau and Lifshitz; Goldenfeld; Coleman (books) | textbook basis of the Landau model, critical exponents, linear response | Sec. III; IV.A.1; V.1 | not checked (books, no DOI) | not checked | medium (not openable) |
| [36] | A. Singh et al., Nat. Commun. 10, 1988 (2019) | cited for critical disorder in the width analysis | Sec. IV.A.1 | matches | correction (Fig. 4d label "Order stripes" to "Disorder stripes", doi:10.1038/s41467-019-10314-w); does not bear on this use | low |
| [10] | Tumbleson et al., Sci. Adv. 11, eadt5680 (2025) | background; the abstract is about magnetic helices and nematic phases, not Sr2IrO4 | Sec. I | matches | none found | low |

### Background (low priority), one line

[1]-[8], [11], [12], [15]-[17], [19], [21], [22], [26], [34], [35], [52], [53], [55], [56], [58], [60]: background or context for the introduction, XPCS and critical-phenomena framing; records match (no notices found), except that [13] and [40] are the same article and [62] and [63] do not resolve (see above).

### Incomplete or placeholder citations in the text

- SM Fig. 9 caption: "as in Fig. ??" (broken cross-reference).
- Main text Sec. IV.C.1 cites "SM Fig. S6" for the static 100 K weights of Pk1 and Pk2, but SM Fig. 6 shows 200 K and 205 K data; labels also vary ("SM Fig. S6", "Supplementary Fig. 6", "Fig. 5 in SM", "SM Fig. 4").
- Fig. 3 caption names 210 K "T3D"; the text and Table I give T3D = 225-227 K and T2D-3D = 210 K.
- Table II labels the structural exponents "beta1", the label used in Table I for the 2D magnetic exponent.
- The reference list contains the same article twice ([13], [40]) and two entries that do not resolve ([62], [63]).

### Relevant work not cited

- Robinson et al., "Spatiotemporal migration of antiferromagnetic domain walls in Sr2IrO4", Phys. Rev. B (2026), doi:10.1103/f939-clb5. It reports laser pump-probe coherent magnetic diffraction of antiferromagnetic domain walls in the same compound at 100 K; a reader of a coherent-scattering study of domain-wall dynamics in Sr2IrO4 would expect it to be discussed. Opened at abstract level only (C-022).
