# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected.** Core cards, all seven: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md. No technique cards installed (ablation). No user concerns (standard review, intake stated in the request).

**Techniques used in the paper (all count as techniques with no card):** resonant x-ray diffraction (RXD) at the Ir L3 edge with rocking-curve integration; critical-scaling (power-law) fitting of order-parameter data; powder x-ray diffraction with Rietveld refinement at 75 keV (named "total scattering", no PDF shown); x-ray photon correlation spectroscopy (XPCS) at a magnetic Bragg peak; Landau free-energy and linear-response (fluctuation-dissipation) modelling; flux crystal growth.

**Items dropped.** None dropped. P-7 (randomization or blinding) mostly does not apply to a single-sample physical measurement; it is kept for its second half (whether the analysis windows and fits were fixed in advance) and is answered in Phase 5.

### Core items

| Item | Question (short form) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis code available or the analysis described precisely enough to repeat? | C-AVAILABILITY 2 | Rietveld, XPCS, critical fits |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Table I, Table II, Figs. 3a-b, 4i-j |
| P-4 | Are uncertainties propagated into derived quantities (theta_oct, d(Ir-O1), tau, gamma, nu)? | C-UNCERTAINTY 2 | Sec. IV.B, IV.C, V |
| P-5 | Is calibration described (temperature, energy, detector, lattice refinement standard)? | C-UNCERTAINTY 3 | Sec. II; SM Figs. 2, 3 |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | XPCS (static or charge-peak control), structural anomaly (baseline) |
| P-7 | Were allocation, blinding or pre-fixed analysis used to protect against expectation? | C-CONTROLS 2 | fit windows, ROI choice, model choice |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | 2D/3D assignment, "collective" dynamics, lattice coupling |
| P-9 | Is every step from raw data to the plotted result described? | C-PROCESSING 1 | RXD background handling, Rietveld, XPCS background and ISF |
| P-10 | Is unprocessed data shown alongside processed data for key results? | C-PROCESSING 2 | Figs. 2a, 3, 4e-h; SM Figs. 4, 7-9 |
| P-11 | Do the features survive reasonable changes in the processing choices? | C-PROCESSING 3 | fit windows, ROI percentile, baseline g_inf |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claims registered; applied to tier-2 headline claims |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H1-H8 |
| P-14 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. V, Sec. VI |
| P-15 | Is any value beyond an established limit, and is it discussed? | C-EVIDENCE 4 | TN values, beta values, gamma up to 3.5 |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | TN, T3D, T2D-3D, beta, gamma |
| P-17 | Can quoted statistics and derived numbers be recomputed? | C-CONSISTENCY 2 | average gamma, beta from fits, tau values |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Fig. 2b vs text, Fig. 3c, Fig. 4i-j |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 4e-g, SM Figs. 6-8 |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | one crystal? XPD powder vs crystal |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | exponent discrimination |
| P-22 | Are exclusions, stopping rules, selection of shown examples and comparisons disclosed? | C-STATISTICS 3 | ROI selection, fit range, example ISFs |
| P-23 | Is scatter consistent with the measurement (not too large, not too small)? | C-STATISTICS 4 | Fig. 3a-c scatter; Fig. 4e-g scatter; Fig. 2a error bars |

### Ad hoc items (techniques with no card)

Benchmarks below are sources opened in this run (cited by the citation ids used in `citations.json`) or are marked as unverified judgement.

| Item | Technique | Question | Benchmark |
|---|---|---|---|
| P-24 | XPCS | Is a control shown that the speckle is stable when no dynamics is expected (a static charge peak, or the same peak at a temperature with no dynamics)? | C-003 (Shpyrko et al. report a lattice-Bragg speckle static over 5 h); (3 2 -4) at 170-190 K is a partial in-paper control |
| P-25 | XPCS | Is the measured dynamics shown to be stationary (two-time correlation or first-half vs second-half g2), with the temperature protocol stated? | unverified judgement (standard XPCS practice; not checked against a source) |
| P-26 | XPCS | Is the longest relaxation time constrained by the record length (record at least a few times the slowest time), and is the baseline g_inf measured rather than assumed? | unverified judgement |
| P-27 | XPCS | Is a one-channel against two-channel model comparison given, with fit uncertainties, before two timescales are asserted? | unverified judgement |
| P-28 | XPCS | Is beam heating or beam damage excluded (attenuation series, comparison of dose)? | unverified judgement |
| P-29 | Critical scaling | Is T_N determined with a stated uncertainty from a fit profile and is the exponent window limited to the reduced-temperature range where scaling is expected? | C-001 (Vale et al. show chi-squared against chosen T_N and the resulting beta, Fig. 1b) |
| P-30 | Critical scaling | Are exponent comparisons made against universality-class values with the quoted uncertainty, and with the correct class values? | C-001 (2D XY beta = 0.231, 2D XY h4 0.231 to 0.125); C-008 (3D XY 0.345, 3D Heisenberg 0.367) |
| P-31 | Critical scaling | Is it shown that the intensity used as the order parameter comes from one intrinsic population (and not a defect-related central peak)? | C-001 |
| P-32 | Rietveld refinement | Are refined bond lengths, angles and positions given with uncertainties, and is refinement quality adequate (physical displacement parameters, plausible goodness of fit)? | unverified judgement |
| P-33 | Rietveld refinement | Is a high-temperature baseline extrapolated only over a range where thermal expansion is well described by it, with a model for non-magnetic expansion? | unverified judgement |

## Part B: Reference triage

Record checks used the Crossref record of each cited work, found by journal, volume and page or by the DOI. `scripts/verify_citations.py` was run once on the 56 references for which an identifier could be set (DOIs found by Crossref bibliographic search or built from the paper's own journal locator): it reported 54 matches and 2 mismatches ([62], [63]), and one correction notice (on [43]). The reference list gives no titles, so title agreement was compared by hand for those that matter below. References not in the script run: [1] (no DOI found), [20] (the Crossref search returned [3]'s record, which is a different paper; not resolved), [28] and [57] (books), [30] (book), [38] and [39] (not found, see below), [40] (duplicate of [13]), and [64] was matched. [38] and [39] could not be resolved through Crossref (searches returned other works).

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Fujiyama et al., PRL 108, 247212 (2012) | basis for quasi-2D critical fluctuations and for the 2D XY exponent | Intro; Sec. IV.A ("2D XY (beta ~ 0.26) ... [24, 30, 33]"), Sec. IV.A.1 | matches (title: "Two-dimensional Heisenberg behavior of Jeff = 1/2 isospins ...") | none found | high |
| [25] Vale et al., PRB 92, 020406(R) (2015) | basis for composite 2D/3D fit, for narrow component, for 2D XY h4, for quadratic-coupling argument | Intro; Sec. IV.A; Sec. IV.B.2 | matches | none found | high |
| [37] Abeykoon et al., PRL 111, 096404 (2013) | method precedent for the high-temperature linear baseline of the c-axis | Sec. IV.B.2; Fig. 3 caption | matches (title: "Evidence for Short-Range-Ordered Charge Stripes Far above the Charge-Ordering Transition in La1.67Sr0.33NiO4", a nickelate, not an iridate) | none found | high (sole cited basis for the baseline method of C-04) |
| [38] Zafar et al., PRR 8, L032024 (2026) | support for c-axis anomaly at TN and for "collective response" mediated by the IrO6 network | Sec. IV.B.1; Sec. VI | not found (Crossref and OpenAlex searches returned other works) | not checked | high |
| [39] Crawford et al., PRB 49, 9198 (1994) | support for c-axis anomaly at TN | Sec. IV.B.1 | not found in Crossref under this locator (the search returned a different Physica C paper by Subramanian et al.) | not checked | medium |
| [48] Shpyrko et al., Nature 447, 68 (2007) | basis of the double-compressed-exponential model and the jamming interpretation | Sec. IV.C; Sec. IV.C.1; Sec. V | matches | none found | high |
| [50] Dean et al., Nat. Mater. 15, 601 (2016) | claimed consistency of 2D/3D recovery times | Sec. IV.C.1; Sec. V | matches | none found | medium |
| [61] Bouchaud and Pitard, EPJ E 6, 231 (2001) | one of the sources for the Cipelletti-Bouchaud gamma = 1.5 argument | Sec. V | matches | none found | high (theoretical basis of the "forced compressed exponential") |
| [18] Ye et al., PRB 87, 140406(R) (2013) | magnetic reflection sensitivity; structure | Sec. IV.A; Intro | matches | none found | medium (bears on the space-group claim) |
| [32] Vale et al., JPCM 31, 185803 (2019) | 3D universality-class exponent values | Sec. IV.A | matches (title concerns Sr3Ir2O7, not Sr2IrO4) | none found | medium |
| [19] Bramwell et al., PRL 84, 3744 (2000) | cited for FWHM scaling and for lattice-magnet constraint | Intro; Sec. IV.A | matches (title "Universal Fluctuations in Correlated Systems") | none found | medium (cited twice for statements about Sr2IrO4 that it does not address) |
| [13] Liu et al., PRB 92, 054428 (2015) | phase diagram in Fig. 1e | Fig. 1e caption; Sec. IV.B.2 | matches | none found | medium |
| [41] Wilson et al., PRB 79, 184519 (2009), [42] Sharma et al., JPCM 34, 435402 (2022), [29] Sharma et al., PRMaterials 5, 064409 (2021) | Landau theory of magnetoelastic coupling, in other materials | Sec. III; Sec. IV.B.2 | match | none found | medium |
| [59] Cipelletti et al., PRL 84, 2275 (2000); [51] Bandyopadhyay et al., PRL 93, 228302 (2004); [60] Ramos and Cipelletti, PRL 87, 245503 (2001) | gamma ~ 1.5 compressed exponentials in soft glassy systems | Sec. V | match | none found | medium |
| [62] Falcao et al., PRE 66, 011405 (2002) | cited among sources for the Cipelletti-Bouchaud argument | Sec. V | mismatch: the locator resolves to a paper by Gotze and Sperl ("Logarithmic relaxation in glass-forming systems"); the cited work was not found | none found | medium |
| [63] El Shawish et al., PRL 121, 177601 (2018) | same | Sec. V | mismatch: the locator PRL 121, 177601 resolves to Kukreja et al. (the paper cited as [49]); the cited work was not found | none found | medium |

### Other references (background, low priority)

[1]-[17], [20]-[23], [26]-[28], [30]-[31], [33]-[36], [40], [43]-[47], [49], [52]-[58], [64]: background or tangential support; record `matches` for all that were checked (the Crossref record was found and agrees with the cited first author and year). Exceptions: [10] resolves to a paper on nematic order in magnetic helices (Science Advances 11, eadt5680), cited with [6-9] for Sr2IrO4 as a model system; [26] matched; [43] carries a correction notice (doi:10.1038/s41535-022-00510-1) that was not read; [49] and [63] share one locator (see above); [28] and [30] and [57] are books (not checked); [1] and [20] not resolved (not checked). [33] Kosterlitz (1974) matched by DOI and was not opened.

### Incomplete or placeholder citations

- No "[ref]" placeholders found. [40] duplicates [13] (the same paper cited twice under two numbers).
- [49] and [63] carry the same journal locator; [62] and [63] do not resolve to the cited works.
- SM Fig. 9 caption contains an unresolved cross-reference ("Fig. ??"); the supplement cites reference "[3]" for Kubo and "[4]" for Coleman, consistent with its own list.
- Reference [28] has "statistical Physics" lower-cased in the title, a formatting point only.

### Relevant uncited work

- Fujiyama et al. [24] and Vale et al. [25] disagree about isotropic Heisenberg versus XY anisotropy; the paper cites both for the XY statement. Vale et al. is cited, and its report of a defect-related narrow component is mentioned in Sec. IV.A; its value beta = 0.195(4) for the 2D XY h4 class, which is directly comparable to the paper's 0.186, is not quoted.
- Robinson et al., "Spatiotemporal migration of antiferromagnetic domain walls in Sr2IrO4", Phys. Rev. B (2026), doi:10.1103/f939-clb5 (abstract read through OpenAlex in this run): time-resolved coherent magnetic diffraction at 100 K, reporting laser-driven domain-wall motion "without any role for coupling to the crystal lattice". It concerns non-equilibrium pump-probe motion, not equilibrium XPCS, and is relevant to the paper's novelty statement and to its lattice-mediated interpretation. Cited in the review as C-011.
