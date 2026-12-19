# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: 71Ga NMR (spectra, Knight shift, quadrupolar broadening, T1), zero- and longitudinal-field muon spin relaxation, bulk susceptibility (used only for K-chi). Ad hoc items were written for 71Ga NMR and for muSR, the two techniques behind every headline claim. No concern was given (standard review), so there are no `user` items.

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement (p. 8) |
| P-2 | Is the analysis described well enough to write it again (or code available)? | C-AVAILABILITY 2 | NMR fits (Sec. II), muSR fits (Sec. III), Supplement |
| P-3 | Does each headline quantity carry an uncertainty and a stated way it was obtained? | C-UNCERTAINTY 1 | x, A_hf, nuQ, wQ, E_A, exponents, lambda, beta, Delta, nu, x1 |
| P-4 | Are uncertainties carried into derived quantities and model assumptions? | C-UNCERTAINTY 2 | x (composition), Delta and nu estimates, A_hf after demagnetisation correction |
| P-5 | Is the calibration of each instrument and reference described? | C-UNCERTAINTY 3 | NMR reference frequency, temperature sensors, susceptibility, muon spin geometry and background |
| P-6 | Is there a control or comparison where the claimed effect should be absent? | C-CONTROLS 1 | Site-mixing inference (ideal-structure expectation), muSR background, spin freezing |
| P-7 | Protection against expectation (randomisation, blinding). | C-CONTROLS 2 | Dropped: instrument measurements on a single crystal with no allocation or ordering; not applicable. |
| P-8 | Is each ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | Site mixing, CEF randomness, persistent dynamics, absence of freezing, disorder origin of distributed dynamics |
| P-9 | Is each step from raw data to figure/number described? | C-PROCESSING 1 | Line fits, T1 recovery fits, ZF and LF asymmetry fits |
| P-10 | Are unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 1a-b (spectra), Fig. 2a, d (asymmetry), Fig. S3 |
| P-11 | Do the features survive reasonable changes in the processing? | C-PROCESSING 3 | Gaussian line decomposition, power-law fit range, A_b fixed, LF model choice |
| P-12 | Is the evidence stronger for tier-3 claims than for routine ones? | C-EVIDENCE 1 | Claim of surviving QSL-like excitations despite disorder |
| P-13 | Does more than one independent method support each headline claim? | C-EVIDENCE 2 | Site mixing (NMR, Ref. 19 neutron); dynamics (NMR vs muSR); absence of freezing |
| P-14 | Does each conclusion in abstract and final section match a result, no more strongly? | C-EVIDENCE 3 | Abstract last sentence; Sec. IV; Sec. I last paragraph |
| P-15 | Does any value lie beyond established limits or far beyond other reports? | C-EVIDENCE 4 | Delta (0.32 T), nu2, hyperfine couplings, nuQ |
| P-16 | Same samples and values everywhere (abstract, text, figures, supplement)? | C-CONSISTENCY 1 | x, beta, lambda, E_A, field values, sample list |
| P-17 | Can quoted numbers be recomputed from the inputs? | C-CONSISTENCY 2 | A_hf from K and chi; nu from J1; Delta from lambda; Redfield plateaus |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Fig. 1c, 1f, 2b-f, S4 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 1a vs 1b (same 80 K data?); Fig. 2a vs S5a; Fig. 1d vs S2 |
| P-20 | Number of independent samples and what counts as a replicate? | C-STATISTICS 1 | One NMR crystal (+2 for one check), two muSR crystals |
| P-21 | Effect sizes with uncertainties rather than thresholds? | C-STATISTICS 2 | Exponents and fit parameters; chi2_red |
| P-22 | Analysis choices (fit ranges, fixed parameters, which data shown) disclosed? | C-STATISTICS 3 | A_b fixed, tau1 fixed, f fixed, m fixed, power-law range, 1/3-tail judgement by eye |
| P-23 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 1c, 1f at low T (field-to-field spread), 2e |

### Ad hoc items, 71Ga NMR

| Id | Question | Benchmark | Applies to |
|---|---|---|---|
| P-24 | Is the assignment of two NMR lines to two crystallographic sites tested by a second observable (calculated hyperfine coupling or EFG for each site, or the independent site occupancy)? Are line weights shown to be unbiased by T1 and T2 differences? | Standard NMR practice (Slichter, Principles of Magnetic Resonance); the neutron refinement of Ref. 19 as an independent occupancy (opened: C-003). The textbook was not opened: unverified judgement for the T1/T2 part. | Sec. II, Fig. 1b-d |
| P-25 | Is the quadrupolar distribution fitted with a model appropriate to a distribution of EFG magnitude and orientation, with uncertainties, and is the point-charge EFG of the ideal structure given for comparison? | Unverified judgement (standard practice); no source named. | Fig. 1e, p. 3 |
| P-26 | Is the T1 recovery model suited to a central line of an I = 3/2 nucleus with a large quadrupolar background, and are low-T recoveries fitted consistently with high-T? | Ref. 22 (Suter et al.), the paper's own source; not opened: unverified judgement. | Eq. (2), Fig. S3 |
| P-27 | Is the field at which T1 is measured small compared with the exchange and saturation fields, so that 1/T1 reflects the zero-field spin dynamics? | Saturation near 15 T and J1 = 0.5 meV in Refs. 18 and 16 (opened: C-002, C-001). | Sec. II, Fig. 1f |

### Ad hoc items, muSR

| Id | Question | Benchmark | Applies to |
|---|---|---|---|
| P-28 | Is the exclusion of spin freezing based on a characterised baseline (sample-holder background measured or bounded) and on the long-time level of the ZF asymmetry, not only on the absence of an 1/3 tail by eye? | Unverified judgement (standard practice for ZF muSR; Amato and Morenzoni, Ref. 24 of the paper, not opened). | Sec. III, Fig. 2a |
| P-29 | Are LF data analysed with a power-law-times-exponential correlation function as in Keren et al., and is the time-field scaling exponent consistent with the fitted power-law exponent (gamma = 1 - x)? | Keren et al., PRB 64, 054403 (opened: C-004). | Eqs. (7)-(9), Fig. 2e-f |
| P-30 | When two multi-parameter LF models are compared, are numbers of data points, free and fixed parameters and chi2 given, and is "the only consistent way" supported? | Wu et al. 2D+0D analysis (opened: C-002); Suppl. Sec. II B. | Sec. III, Fig. S6 |
| P-31 | Are the field widths and fluctuation rates extracted at different temperatures and models mutually consistent (same coupling, same Delta)? | None needed: a matter of logic. | Sec. III |

Not written as items: bulk susceptibility (used only as an input to K-chi; the susceptibility itself is a reference-16 quantity).

## Part B: Reference triage

Record check by `verify_citations.py` (run this review) using identifiers I assembled from the reference text: 22 of 26 lookups matched. Of the four mismatches, three are only the preprint year, because I looked up the arXiv record of a journal paper ([16], [19], [38]); the fourth, [22], was a DOI I guessed that belongs to another paper, so [22] was not checked. No notices (correction, concern, retraction) were reported on any record looked up.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Bag et al., PRL 133, 266703 (2024) | Theoretical and experimental basis: "ideal" structure, J1, theta_CW, specific heat, INS, same crystal batch | Sec. I, II, III, IV | matches (arXiv:2305.20040, journal ref PRL 133, 266703) | none found | high |
| [18] Wu et al., PRL 135, 046704 (2025) | Comparison: muSR, E_A, 2D+0D model, QFI; basis of method | Sec. II, III, IV, Suppl. | matches (arXiv:2502.00130; journal ref PRL 135, 046704 given there) | none found | high |
| [19] Zhao et al., PRB 113, 014437 (2026) | Independent evidence for site mixing and CEF broadening | Sec. I, II | matches (arXiv:2507.12592 and DOI 10.1103/xn2m-1jb5, PRB 113, 2026); article number 014437 not confirmed | none found | high |
| [32] Keren et al., PRB 64, 054403 (2001) | Basis of the power-law correlation analysis | Sec. III | matches (arXiv:cond-mat/0107301) | none found | medium |
| [28] Li et al., PRL 117, 097201 (2016) | Basis of method, tau1 cutoff, YbMgGaO4 muSR | Sec. III | matches (DOI 10.1103/PhysRevLett.117.097201) | none found | medium |
| [22] Suter et al., JPCM 10, 5977 (1998) | Basis of T1 recovery function | Sec. II | not checked (identifier not found by me) | not checked | medium |
| [12] Ma et al., PRL 120, 087201 (2018) | Spin-glass ground state of YbZnGaO4, comparison | Sec. I, IV | matches | none found | medium |
| [37] Shimokawa et al., arXiv:2505.11874 | QFI to distinguish QSL from random singlet | Sec. IV | matches | none found | medium |
| [25] Mendels et al., PRL 98, 077204 (2007); [26] Uemura et al., PRB 31, 546 (1985) | Criteria for spin freezing from ZF muSR (1/3 tail) | Sec. III | [25] matches; [26] not checked | none found for [25] | medium |
| [9] Li et al., PRL 118, 107202 (2017) | CEF randomness in YbMgGaO4 (analogy) | Sec. I, II | matches | none found | low |
| [41] Wysin, Demagnetization fields (2012), unpublished notes | Basis of the demagnetisation factor distribution | Suppl. | not checked (URL only) | not checked | low |

Background, low priority: [1]-[8], [10], [11], [13]-[15], [17], [20], [21], [23], [24], [27], [29]-[31], [33]-[36], [38]-[40]. Of these, the following were looked up and match: [3]-[7], [9]-[11], [13], [15], [17], [23], [36], [38], [39], [40]. Not looked up (no identifier assembled): [1], [2], [8], [14], [20] (supplement link), [21] (textbook), [24] (book), [27], [29] (book chapter), [30], [31], [33]-[35]. None is known to be mismatched or carry a notice.

Incomplete or placeholder citations: none found. Ref. [20] (Supplemental Material) is a link to the APS site; the supplement was supplied inside the arXiv PDF.

Relevant work not cited: none named. I can name no specific earlier 71Ga NMR study of YbZn2GaO5 or of its Ga/Zn mixing, so none is listed.

## Reading list for Phase 4

[16], [18], [19], [32], [37]. [28] (Li et al. 2016) was not opened: the tau cutoff of 1e-12 s is attributed to it and the paper itself says the result does not depend on it (Suppl. p. 16), so it is not on the list.
