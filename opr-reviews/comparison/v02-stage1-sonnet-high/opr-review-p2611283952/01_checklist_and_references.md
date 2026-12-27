# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) resonant X-ray diffraction (RXD) with rocking-curve decomposition and critical-scaling fits of integrated intensity and width; (2) high-energy X-ray powder diffraction with Rietveld refinement (called "total scattering"); (3) power-law fits to refined structural quantities (octahedral rotation, c-axis strain); (4) X-ray photon correlation spectroscopy (XPCS) at a resonant magnetic Bragg peak; (5) a perturbative linear-response argument (Eq. 4). Ad hoc items were written for techniques 1 to 4. Technique 5 is a derivation whose details are in the supplement; it is covered by the core consistency and evidence items. Core items dropped: none. C-PROCESSING applies because integrated intensities, FWHM and refined parameters are processed data. The questions in C-CONTROLS 2 (randomisation, blinding) apply only in a limited way to a physical measurement; they stay on the list and are answered accordingly.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to rewrite (fit methods, ROIs, baselines)? | C-AVAILABILITY 2 | Eq. 3, Fig. 3, Fig. 4 |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Tables I, II; Fig. 3a, b; Fig. 4i, j |
| P-4 | Are uncertainties carried into derived quantities (rotation angle, bond length, strain, tau, gamma)? | C-UNCERTAINTY 2 | Figs. 3, 4 |
| P-5 | Is calibration of each instrument and the temperature scale described? | C-UNCERTAINTY 3 | Sec. II; Fig. 2 to 4 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent? | C-CONTROLS 1 | XPCS dynamics; structural anomalies |
| P-7 | Were expectation-protection steps stated (analysis fixed in advance, fitting ranges)? | C-CONTROLS 2 | fits |
| P-8 | For each headline interpretation, is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | 2D versus 3D assignment; gamma > 1; mechanism |
| P-9 | Is every processing step between raw and plotted data described (baselines, background subtraction, ISF normalisation)? | C-PROCESSING 1 | Fig. 2a, Fig. 3c, Fig. 4 |
| P-10 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | Figs. 2, 3, 4 |
| P-11 | Do the features survive reasonable changes to processing choices (fit range, baseline, ROI)? | C-PROCESSING 3 | Eq. 3, Fig. 3c, Fig. 4 |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | claims on 2D XY inheritance, dynamics, mechanism |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headlines |
| P-14 | Does each concluding statement correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. VI |
| P-15 | Does any quoted or plotted value lie beyond established limits or others' best values, with the difference acknowledged? | C-EVIDENCE 4 | rotation angle, bond length, exponents |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | T_N, T3D, T2D-3D |
| P-17 | Can quoted numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | exponents, correlation lengths |
| P-18 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Fig. 3c, Fig. 2b |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2a/inset, Fig. 4e-g |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | one crystal; one temperature series |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only on threshold agreement? | C-STATISTICS 2 | exponent comparisons |
| P-22 | Are analysis choices that affect the result disclosed (fit windows, which temperatures shown, representative curves)? | C-STATISTICS 3 | Eq. 3, Fig. 4 |
| P-23 | Is the scatter in keeping with the stated uncertainties and the noise of the method? | C-STATISTICS 4 | Table I, Fig. 2a inset, Fig. 3 |

### Ad hoc items

Technique 1 and 3: critical-scaling analysis of order parameters (benchmark: Vale et al. [25] and Ye et al. [18], both opened in this run, C-001 and C-005).

- P-24 (ad hoc). Is each power-law fit restricted to a window near the transition, and is the fit range varied to test the exponent? Applies to Eq. 3, Fig. 3a, Fig. 3c. Benchmark: C-001 (fit to the power-law form with T_N free and exponent from the whole order-parameter curve, uncertainty reported).
- P-25 (ad hoc). Are exponents compared with the correct reference values for each universality class (2D XY 0.231 in finite size; the 2D XY h4 window from 0.231 to 1/8; 3D values near 0.33 to 0.37), and do the stated uncertainties discriminate between the candidates? Applies to Table I, Table II. Benchmark: C-001.
- P-26 (ad hoc). Is the structural and the magnetic order parameter measured on the same sample, and is the structural quantity plotted directly against the measured magnetic intensity (I proportional to M squared) to test a quadratic relation? Applies to the headline quadratic-scaling claim. Benchmark: judgement from the Landau argument in the paper itself (unverified judgement).
- P-27 (ad hoc). Is the splitting of a Bragg peak into "2D" and "3D" parts independently supported, and are extrinsic (defect or mosaic) origins of a narrow component excluded? Applies to Fig. 1g, Fig. 2a, b. Benchmark: C-001 (a sharp central component is described as likely extrinsic).
- P-28 (ad hoc). Is the sample's own T_N and transition character established independently (magnetometry or a full-order-parameter curve), so that "T_N" and "T3D" are not fit artefacts? Applies to Table I. Benchmark: C-005 (order parameter and T_N of a reference crystal).

Technique 2: Rietveld refinement of oxygen positions from X-ray powder data.

- P-29 (ad hoc). Are refinement quality factors and parameter uncertainties given, and are changes of the quoted size larger than them? Applies to Fig. 3a, b. Benchmark: judgement (unverified).
- P-30 (ad hoc). Do the absolute values (rotation angle, Ir-O bond lengths) agree with neutron results on the same compound, or is the difference discussed? Applies to Fig. 3a, b. Benchmark: C-005 (11.8 degrees, in-plane Ir-O 1.981 Angstrom at 4 K).
- P-31 (ad hoc). Is the model (one global average structure) adequate if local distortions are present? Applies to Sec. IV B. Benchmark: C-007 (total-scattering study reporting local distortions in the same compound).

Technique 4: XPCS at a magnetic Bragg peak (benchmark: Shpyrko et al. [48], C-003; Bouchaud and Pitard [61], C-006).

- P-32 (ad hoc). Are speckle contrast, photon counts per pixel per frame, ISF normalisation, and the baseline treatment stated, and are the fitted parameters stable against them? Applies to Fig. 4e-j. Benchmark: C-003 (details of the ISF model and fits).
- P-33 (ad hoc). Is the longest delay used for fitting a small fraction of the record, so that relaxation times and exponents come from decays that complete within the window? Applies to Fig. 4e-g, i. Benchmark: judgement (unverified).
- P-34 (ad hoc). Were instrument and sample stability tests made (static reference ISF, drift, beam heating, dose dependence) to show that decorrelation is intrinsic? Applies to all XPCS results. Benchmark: C-003 (dynamics shown to depend on temperature over a range, with arguments for intrinsic origin).
- P-35 (ad hoc). Is the interpretation of gamma matched to what the cited models predict (regime of validity, expected exponent) and are non-intrinsic origins of compressed shapes considered? Applies to Sec. IV C, V. Benchmark: C-006 (exponent 3/2 only in an early-time regime of a model for elastic gels with force dipoles).
- P-36 (ad hoc). Does the Q-resolved analysis separate overlapping components, and is the temperature dependence of each shown for each reflection used in the argument? Applies to Fig. 4c-g, i, j. Benchmark: judgement (unverified).

## Part B: Reference triage

Record checks use Crossref (DOI records) on 2026-12-16 and the arXiv listing; the verification script was run once on the DOI list. "matches" means the record exists with the first author, year, venue, volume and page as cited. Results of the script are in `07_verification.md`.

### Priority references (Phase 4 reading list)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Vale et al., PRB 92, 020406(R) (2015) | one of the main supports for 2D XY h4 behaviour and for XY anisotropy; exponent comparison | Intro p. 1; p. 4, 5, 6 | matches | none found | high |
| [24] Fujiyama et al., PRL 108, 247212 (2012) | cited for persistent quasi-2D critical fluctuations "driven by strong XY anisotropy", the 2D XY exponent, T_N/3D crossover | p. 1, 4, 6, 9 | matches | none found | high |
| [48] Shpyrko et al., Nature 447, 68 (2007) | basis of the XPCS ISF model and compressed exponent in an antiferromagnet | p. 7, 8, 9 | matches | none found | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | comparison for fast (2D) versus slow (3D) timescales | p. 8, 9 | matches | none found | high |
| [38] Zafar et al., PRR 8, L032024 (2026) | cited for c-axis anomaly at T_N and for the corner-sharing collective response | p. 5, 10 | matches | none found | high |
| [49] Kukreja et al., PRL 121, 177601 (2018) and [63] El Shawish et al., PRL 121, 177601 (2018) | support for compressed exponential as collective relaxation; [63] for gamma around 1.5 | p. 8, 9 | [49] matches (magnetite orbital domain dynamics); [63] not found: same journal, volume and page as [49] | none found | high (record problem) |
| [59] Cipelletti et al., PRL 84, 2275 (2000) and [61] Bouchaud and Pitard, EPJE 6, 231 (2001) | theoretical basis for the claim that the compressed exponent has gamma = 1.5 | p. 9 | match | none found | high |
| [18] Ye et al., PRB 87, 140406(R) (2013) | sensitivity of the (1 2 0) reflection; used in this review as a benchmark | p. 3 | matches | none found | medium |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | source of the high-temperature baseline method for c-axis strain | p. 5, 6 | matches (a study of a different material, a nickelate) | none found | medium |
| [21] Boseggia et al., PRL 110, 117207 (2013) | cited for locking of spin to lattice and 2D absence of interlayer coupling | p. 1, 9 | the DOI resolves to a paper on robustness of basal-plane AFM order; the "locking of moments to octahedral rotation" paper is J. Phys.: Condens. Matter 25, 422202 | none found | medium |
| [47] Chen et al., PRL 110, 217201 (2013); [51] Bandyopadhyay et al., PRL 93, 228302 (2004) | support for jamming interpretation of gamma > 1 | p. 8 | match | none found | medium |
| [13], [40] Liu et al., PRB 92, 054428 (2015) | phase diagram (Fig. 1e) and rotation-canting locking | p. 2, 6 | match; [13] and [40] are the same paper listed twice | none found | medium |
| [20] Porras et al.; [14] Jackeli and Khaliullin | locking of canting to rotation (basis of "structural indicator" of the magnetic state) | p. 6 | match | none found | medium |
| [28] Landau and Lifshitz; [29] Sharma et al.; [41] Wilson et al.; [42] Sharma et al. | Landau free energy and magnetoelastic coupling theory | p. 3, 6 | [29] matches (a different material); [41] matches (BaFe2As2); [28] not checked (book) | none found | medium |
| [62] Falcao et al., PRE 66, 011405 (2002) | cited for compressed exponent in gels (listed with [59-61]) | p. 9 | mismatch: the DOI for PRE 66, 011405 resolves to a different paper (Goetze, "Logarithmic relaxation in glass-forming systems"); the cited paper could not be found | none found | low (record problem) |

### Background references (low priority)

[1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [15], [16], [17], [19], [22], [23], [26], [27], [31], [32], [33], [34], [35], [36], [39], [43], [44], [45], [46], [52], [53], [54], [55], [58], [60], [64]: records exist as cited for those checked by DOI; exceptions: [43] has a Publisher Correction record (not opened); [39] (Crawford et al., PRB 49, 9198) matches its Crossref record (looked up separately after a rate-limited first attempt); [34] (Stanley, RMP 71, S358) matches (looked up separately after the script's lookup failed); [28], [30], [56], [57] are books or old non-DOI items and are not checked. [31] Zhou et al., PRX 7, 041018 matches. Several background references are cited for statements they do not obviously contain (for example [35], on quantum critical metals, and [19], on universal fluctuations, for the collapse of the 3D interlayer stacking order; [4], on Jahn-Teller spin-orbit entanglement, for topological phases); these are used for context, not for a claim, and are not read.

### Incomplete or placeholder citations in the text

- Statements that point to material that was not supplied: "See Sec. II in Supplementary Materials", "Sec. III of Supplementary Materials", "SM Fig. 4", "Fig. 5 in SM", "SM Fig. S6", "Supplementary Fig. 6" (the last two refer to the same item with different numbering).
- [13] and [40] are the same reference; [49] and [63] have the same locator.
- No placeholders such as "[ref]" were found; every number cited in the text has an entry.

### Relevant uncited work

No specific uncited source that bears on the claims was identified in this run. Two sources that are in the list ([25] and [18]) report the order-parameter exponent for the whole magnetic Bragg intensity (beta = 0.195(4) and 0.18(1)); the text does not compare these with the (3 2 -4) exponent of 0.334 +/- 0.007 measured here.
