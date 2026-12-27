# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) resonant X-ray diffraction on single crystals, with critical-scaling fits of integrated intensity and of rocking-curve width; (2) high-energy X-ray powder diffraction with Rietveld refinement, with derived bond lengths, bond angles, octahedral rotation and lattice strain, and power-law fits to them; (3) resonant XPCS on magnetic Bragg peaks with intermediate-scattering-function fits; (4) a Landau and a linear-response (fluctuation-dissipation) argument. Ad hoc items were written for (1), (2) and (3) because the headline rests on them. No items were written for (4), which is argument and not a measurement technique; its checks fall under C-EVIDENCE and C-CONSISTENCY.

Core-card items are numbered in the order of `references/checklists/INDEX.md`, item by item. Dropped: P-7 (allocation, randomization and blinding of subjects) plainly does not apply to a scattering experiment on one crystal; the part of it that does apply, whether the analysis was fixed before the data were seen, is covered by P-22.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is it said where? | C-AVAILABILITY 1 | all results |
| P-2 | Is the analysis described precisely enough to repeat, or is code available? | C-AVAILABILITY 2 | Eq. (3), Rietveld, XPCS analysis |
| P-3 | Does each headline quantity carry an uncertainty, and is the way it was obtained stated? | C-UNCERTAINTY 1 | Tables I and II, Figs. 2 to 4 |
| P-4 | Are uncertainties carried into derived quantities (bond length, rotation, strain, exponents, τF, γ)? | C-UNCERTAINTY 2 | Figs. 3, 4; Tables I, II |
| P-5 | Is the calibration of each instrument (temperature, energy, angle, detector) described? | C-UNCERTAINTY 3 | Methods p. 2 to 3 |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown to be absent? | C-CONTROLS 1 | XPCS dynamics; coupling claims |
| P-7 | (Dropped, see above.) | C-CONTROLS 2 | none |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued? | C-CONTROLS 3 | 2D/3D assignment; "spin-lattice" dynamics; compressed exponent |
| P-9 | Is each processing step (background subtraction, filtering, normalization, fitting) described well enough to repeat? | C-PROCESSING 1 | Eq. (3) background; XPCS preprocessing; Rietveld |
| P-10 | Is the unprocessed data shown or available beside the processed version for the headline results? | C-PROCESSING 2 | Fig. 2a, Fig. 4 |
| P-11 | Do the features the claims rest on survive reasonable changes of processing parameters? | C-PROCESSING 3 | fit ranges; ROI choice; baseline g∞ |
| P-12 | For the tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | claims on spin-lattice mechanism and dynamic imprinting |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and the final section correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusions |
| P-15 | Does any value lie beyond an established limit or far from earlier values without comment? | C-EVIDENCE 4 | rotation angle, bond length, TN, exponents |
| P-16 | Does each quantity have the same value in the abstract, text, tables, figures and captions? | C-CONSISTENCY 1 | TN, T3D, T2D-3D, exponents |
| P-17 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | ⟨γ⟩, ξ from FWHM, exponents against classes |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Fig. 2b, Fig. 3c |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 4 panels; SM Fig. 7, 8 |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | all results (crystals, powder batches, cryostat runs) |
| P-21 | Are conclusions based on effect sizes with their uncertainties and not only on thresholds? | C-STATISTICS 2 | exponent comparison with classes |
| P-22 | Are the choices that affect the result (fit range, ROI, exclusions, reference temperature) fixed in advance or disclosed? | C-STATISTICS 3 | fits; XPCS ROI; baselines |
| P-23 | Is the scatter what the stated measurement should give? | C-STATISTICS 4 | Figs. 2a, 3a to 3c, 4e to 4g |

### Ad hoc items

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | critical scaling of an order parameter | Is TN left free and are the exponent and goodness of fit shown against the chosen TN and the fitting window, over the asymptotic critical range? | J. G. Vale et al., Phys. Rev. B 92, 020406(R) (2015), Fig. 1 (opened in this run; C-001) | Table I, Table II, Figs. 2a, 3a, 3c |
| P-25 | critical scaling of an order parameter | Does the fitted exponent, with its uncertainty, separate the candidate universality classes it is compared with (2D XY 0.23, 2D XY with fourfold anisotropy about 0.19, 3D XY about 0.35)? | Vale et al. 2015 (value 0.195(4) and the classes it names; C-001) | claims on 2D/3D classes and "inherits" |
| P-26 | critical scaling, lattice response | Is a lattice quantity compared with the magnetic order parameter measured on the same sample (for example plotted against the Bragg intensity), and not only through separately fitted exponents? | judgement; unverified (no benchmark source opened) | quadratic-scaling claim |
| P-27 | XPCS | Is it shown that sample, beam and cryostat are stable over the time of the series, for example by the speckle of a lattice (charge) reflection, or by a reference with no dynamics? | O. G. Shpyrko et al., Nature 447, 68 (2007) (opened in this run; C-003) | Fig. 4 |
| P-28 | XPCS | Is the longest fitted delay well inside the acquisition time, so that fitted τF and γ do not depend on an extrapolation, and are the contrast and baseline treated and reported? | judgement; unverified | Fig. 4e to 4j, SM Figs. 7 to 11 |
| P-29 | XPCS | Is beam heating or damage tested, for example by changing the flux, near a resonance of an insulator? | judgement; unverified | Fig. 4 |
| P-30 | XPCS | Is the dependence of the relaxation rate on wave vector tested over a range wide enough to separate ballistic, diffusive and other motion, when a compressed exponent is read as ballistic or elastic relaxation? | judgement; unverified | compressed-exponent interpretation |
| P-31 | powder diffraction | Are refinement quality and parameter uncertainties given, and are the refined oxygen-dependent values (rotation, Ir-O1) consistent with a structure determined with neutrons? | F. Ye et al., Phys. Rev. B 87, 140406(R) (2013) (opened in this run; C-005) | Fig. 3a, 3b; SM Table I |

## Part B: Reference triage

The paper's reference list has 64 entries, with authors, journal, volume, page and year but no titles and no DOIs. Records were looked up by constructing or searching for a DOI and then running `scripts/verify_citations.py` (Crossref, shared record cache). Because the list gives no titles, the script could compare only first author and year; a record "matches" here means those two agree and the journal, volume and page I looked up agree with the reference by hand. DOIs were not given by the paper, so where my first constructed DOI belonged to a different article the script reported a mismatch and I searched Crossref again; only the final result is recorded.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Vale et al., PRB 92, 020406(R) (2015) | one of several supports for the 2D/3D decomposition; source of the exponent comparison and the "extrinsic defects" remark | Intro p. 2; Sec. IV A 1 pp. 4 to 5; Sec. IV B 2 p. 6 | matches | none found | high |
| [24] Fujiyama et al., PRL 108, 247212 (2012) | supports "strong XY anisotropy", the 2D XY class value, and the persistence of the (1 2 0) component to about 240 K | Intro p. 2; Sec. IV A 1 pp. 4 to 5 | matches | none found | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | basis of the double stretched-exponential form and the compressed-exponential reading | Sec. IV C p. 7; pp. 8 to 9 | matches (DOI 10.1038/nature05776; my first guess was wrong) | none found | high |
| [50] Dean et al., Nature Materials 15, 601 (2016) | only outside support for the faster 2D and slower 3D assignment; supports the dynamical picture | Sec. IV C 1 p. 8; Sec. V p. 9 | matches | none found | high |
| [61] Bouchaud and Pitard, EPJ E 6, 231 (2001) | theoretical basis of the "γ ≈ 1.5" statement | Sec. V p. 9 | matches (DOI 10.1007/s101890170005) | none found | high |
| [59] Cipelletti et al., PRL 84, 2275 (2000) | theoretical basis of the same statement | Sec. V p. 9 | matches | none found | medium |
| [47] Chen et al., PRL 110, 217201 (2013) | source of the ISF relation and of the "jamming" reading | Sec. IV C pp. 6 to 8 | matches | none found | medium |
| [49] Kukreja et al., PRL 121, 177601 (2018) | compressed exponent as non-diffusive, correlated relaxation | Sec. IV C p. 7; p. 8 | matches (record is "Orbital Domain Dynamics in Magnetite below the Verwey Transition") | none found | medium |
| [63] El Shawish et al., PRL 121, 177601 (2018) | one of the supports for the Cipelletti-Bouchaud statement | Sec. V p. 9 | mismatch: the volume and page are the same as [49]; at that page the record is Kukreja et al. I could not find an El Shawish et al. paper at another location by a Crossref search | none found | low |
| [18] Ye et al., PRB 87, 140406(R) (2013) | sensitivity of (1 2 0); structure | Sec. IV A p. 3 | matches | none found | medium (opened, used as the structure benchmark) |
| [13] and [40] Liu et al., PRB 92, 054428 (2015) | phase diagram, rotation-canting locking; [40] is the same paper as [13] | Fig. 1(e); Sec. IV B 2 p. 6 | matches; duplicate entry | none found | medium |
| [14] Jackeli and Khaliullin, PRL 102, 017205 (2009); [20] Porras et al., PRB 99, 085125 (2019) | theoretical and experimental basis of the rotation-canting locking | Sec. IV B 2 p. 6 | match | none found | medium |
| [41] Wilson et al., PRB 79, 184519 (2009); [42] Sharma et al., JPCM 34, 435402 (2022); [29] Sharma et al., PRMaterials 5, 064409 (2021); [28] Landau and Lifshitz (textbook) | theoretical basis of the quadratic coupling (D-01, D-02); [41] and [42] are records on a different compound class (the record titles are about a neutron study of BaFe2As2 and about a synthesis and structure study) | Sec. III p. 3; Sec. IV B 2 p. 6 | [41], [42], [29] match; [28] is a book (not checked) | none found | medium |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | method: the high-temperature linear baseline for the c-axis | Sec. IV B 2 p. 6; Fig. 3c inset | matches; the record is on La1.67Sr0.33NiO4 | none found | medium |
| [38] Zafar et al., PRR 8, L032024 (2026); [39] Crawford et al., PRB 49, 9198 (1994) | support for the c-axis anomaly at TN; [38] also for the "collective, coupled response" | Sec. IV B 1 p. 5; Conclusions p. 9 | match | none found | medium |
| [30] Goldenfeld (textbook); [32] Vale et al., JPCM 31, 185803 (2019) | benchmark values for 3D XY and Heisenberg exponents; [32] is on Sr3Ir2O7 (the bilayer compound), not on Sr2IrO4 | Sec. IV A 1 p. 4 | [32] matches; [30] a book (not checked) | none found | medium |
| [33] Kosterlitz, J. Phys. C 7, 1046 (1974) | cited with [24, 30] for the 2D XY exponent "β ≈ 0.26" | Sec. IV A 1 p. 4 | matches | none found | high (supplies a key number); not opened |
| [56] Kubo, Rep. Prog. Phys. 29, 255 (1966); [57] Coleman (textbook) | theoretical basis of Eq. (4) | Sec. V p. 9 | [56] matches; [57] a book | none found | medium |
| [9] Heo et al., Commun. Phys. 8, 470 (2025) | basis of the growth method | Methods p. 2 | matches | none found | medium |
| [43] Pärschke et al., npj Quantum Mater. 7, 90 (2022) | supports "enhancing 5d - 2p orbital overlap" | Sec. IV B 2 p. 6 | matches | a Publisher Correction exists (doi:10.1038/s41535-022-00510-1); its content was read in Phase 7: it concerns figure placement or a figure label, not the statement cited | low |
| [36] Singh et al., Nat. Commun. 10, 1988 (2019) | one of several supports for "scale-invariant critical disorder" | Sec. IV A 1 p. 4 | matches (record: "Scaling of domain cascades in stripe and skyrmion phases") | a Publisher Correction exists (doi:10.1038/s41467-019-10314-w); its content was read in Phase 7: it concerns figure placement or a figure label, not the statement cited | low |
| [46] Fluerasu et al., PRE 76, 010401(R) (2007); [51] Bandyopadhyay et al., PRL 93, 228302 (2004); [60] Ramos and Cipelletti (2001) | method and background for the ISF and compressed exponents | Sec. IV C pp. 6 to 8; Sec. V p. 9 | match | none found | low |

Background, low priority: [1] to [8], [10] to [12], [15] to [17], [19], [21] to [23], [26], [27], [31], [34], [35], [44], [45], [52] to [55], [58], [62], [64]. All match by first author, year and volume or page except [62], whose DOI at the cited volume and page (PRE 66, 011405 (2002)) is a paper by Götze and Sperl, not by Falcão et al.; I could not find the Falcão et al. paper by a Crossref search, so [62] is recorded as mismatch. [22] and [31] matched only after a second lookup; none of these carry a notice. Oddities of topic noted for the reader and left at low priority: [19] (a paper on universal fluctuations) is cited for lattice-spin locking and for "scale-invariant critical disorder"; [35] (quantum critical metals) for the same; [55] (a nanoparticle-diffusion paper) for "jammed" dynamics.

Duplicate or inconsistent entries: [13] and [40] are one paper; [49] and [63] carry the same journal, volume and page (PRL 121, 177601); [62] does not match the record at its cited location.

### Incomplete or placeholder citations in the text

None found: every number in the text has an entry. The SM cross-reference "Fig. ??" in the caption of SM Fig. 9 is unresolved, and the main text cites "SM Fig. S6" (p. 8) for a static 100 K decomposition of the (1 2 0) profile although SM Fig. 6 shows 200 K and 205 K profiles.

### Relevant work not cited as used

- The paper cites [18] Ye et al. only for the sensitivity of (1 2 0); that paper reports β = 0.18(1) for the (1 0 2) magnetic Bragg intensity, and [25] reports β = 0.195(4), both for the main AFM order parameter, neither discussed in comparison with the paper's own 3D exponents (0.33 to 0.36). A reader would expect the comparison because both are cited and are the closest published measurements of the same quantity (both read in this run).
- Reference [48] reports a control that the lattice Bragg speckle stays static for 5 hours while the magnetic speckle decays; the paper cites [48] for the analysis form but does not report a comparable control (read in this run).
