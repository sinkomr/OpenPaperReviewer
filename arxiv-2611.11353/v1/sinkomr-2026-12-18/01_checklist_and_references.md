# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses that matter for its headline: (T1) neutron powder diffraction with magnetic satellites extracted from base-minus-reference temperature differences and refined with FullProf; (T2) magnetic-superspace-group and irreducible-representation analysis (ISODISTORT, FINDSSG) with an explicitly constructed non-tabulated 3+4D group; (T3) Rietveld refinement of lattice parameters and site occupancies, with a claimed relative precision of 10⁻⁵. Ad hoc items were written for all three (five in all). Items for general crystal-structure refinement beyond T3, for muon spin rotation, SANS and thermal-expansion dilatometry were not written, because the paper's headline does not rest on measurements of those kinds that were made in this work.

No core-card item was dropped. P-7 (protection against expectation) applies only in part: randomization and blinding have no meaning for a diffraction study of one powder sample, so it is read as "was the analysis fixed before the data were seen, and are the changes of procedure across the datasets disclosed".

Benchmark sources for the ad hoc items are listed in Part A's last table; none of them was opened beyond its bibliographic record, so those items stay on the list as unverified judgement.

### Core items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the location stated? | C-AVAILABILITY 1 | whole paper; no availability statement found |
| P-2 | Is the analysis code available or the analysis detailed enough to redo? | C-AVAILABILITY 2 | Secs. IV A, IV D, S4, S7 |
| P-3 | Does each reported quantity carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | m1k, 0.535(3), 0.874(5), k, a, x_Mn, I100/I110 |
| P-4 | Are uncertainties carried through into derived quantities (calibration, corrections, model assumptions)? | C-UNCERTAINTY 2 | abstract moment values; S6B |
| P-5 | Is the calibration of each instrument described (wavelength, angular zero, resolution)? | C-UNCERTAINTY 3 | Figs. 1–2, Table S3, Sec. III |
| P-6 | Is there a comparison where the claimed effect should be absent, and is it shown absent? | C-CONTROLS 1 | 54 K reference; {100} satellites; H4 vs H1–H3 |
| P-7 | Was the analysis fixed before the data were seen; are changes of procedure disclosed? | C-CONTROLS 2 | H0–H4, DMC campaigns; Secs. IV D, S2, S4 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | single-arm vs four-arm; ideal vs general model; extra feature |
| P-9 | Is each step between raw data and result described well enough to repeat? | C-PROCESSING 1 | subtraction, normalisation, grouping, background (Sec. IV, S4) |
| P-10 | For the headline results, are unprocessed data shown or available? | C-PROCESSING 2 | Figs. 3–5, S4 |
| P-11 | Do the features the claims rest on survive reasonable processing changes? | C-PROCESSING 3 | k fixed; fit range (11°/20°–96°); reference choice |
| P-12 | For each tier-3 claim is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claim; applies to tier-2 headline claims |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | HRPT and DMC; muSR [11] |
| P-14 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, Sec. VIII |
| P-15 | Does any quoted value lie beyond an established limit or best other value? | C-EVIDENCE 4 | moment 0.535 vs ≈ 0.4 μB (p. 1); a(T) scale |
| P-16 | Are the same samples and values given everywhere, and do all samples with data appear in every list? | C-CONSISTENCY 1 | abstract, text, SM, tables |
| P-17 | Can the quoted statistics and derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | χ², m averages, ratios, ε_sens, Λ |
| P-18 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 2–5, 8, S2 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3, 4, 5 and S4 (H1–H3) |
| P-20 | Is the number of independent samples/units stated for each result? | C-STATISTICS 1 | one powder sample; H1–H3 "independent" |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | ideal vs free fits; I100 vs 0; departure amplitudes |
| P-22 | Were analysis choices (exclusions, fit range, selection of shown examples) fixed in advance or disclosed? | C-STATISTICS 3 | H3 restricted to 20–96°; DMC exclusions; "earlier H2" |
| P-23 | Is the scatter what the stated measurement should give? | C-STATISTICS 4 | χ² of 1.03–1.39; Fig. 2 bin scatter; Fig. 8 |

### Ad hoc items

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-24 | Do the quoted standard uncertainties of refined magnetic amplitudes include serial correlation and the systematic contributions (nuclear scale, magnetic form factor, subtraction), or only the formal least-squares errors? | T1 | B-2 (Bérar & Lelann 1991), B-3 (McCusker et al. 1999) — unverified judgement | 0.535(3), 0.874(5), Table II, S6B |
| P-25 | Is the ideal-helix model compared with a more general model by a test that accounts for the number of added parameters, not by reduced χ² alone? | T1 | B-1 (Hamilton 1965) — unverified judgement | Table II, Table S5, Figs. 3–4 |
| P-26 | Is the magnetic form factor of Mn named, and is the effect of its choice on the refined moment examined? | T1 | B-5 (Rietveld 1969) — unverified judgement | moment values, Sec. IV C |
| P-27 | Are alternative irreps and the full set of symmetry-allowed parameters considered when the model is fixed, and does the claimed parameter count agree with the group tables? | T2 | B-4 (Pérez-Mato et al. 2012) — unverified judgement | Secs. IV B, S5, S9, Table I, Table S10 |
| P-28 | Is a precision claim for lattice parameters accompanied by the wavelength or zero-point calibration and a test of its stability, with statistical precision kept apart from accuracy? | T3 | B-3 (McCusker et al. 1999) — unverified judgement | Fig. 2, Table S3, abstract |

Benchmark sources: B-1 W. C. Hamilton, Acta Cryst. 18, 502 (1965), doi:10.1107/S0365110X65001081. B-2 J.-F. Bérar and P. Lelann, J. Appl. Cryst. 24, 1 (1991), doi:10.1107/S0021889890008391. B-3 L. B. McCusker et al., J. Appl. Cryst. 32, 36 (1999), doi:10.1107/S0021889898009856. B-4 J. M. Pérez-Mato et al., J. Phys.: Condens. Matter 24, 163201 (2012), doi:10.1088/0953-8984/24/16/163201. B-5 H. M. Rietveld, J. Appl. Cryst. 2, 65 (1969), doi:10.1107/S0021889869006558. Their records were looked up (all five match; first author, year and title agree); no full text was opened.

## Part B: Reference triage

Record check: the paper gives DOIs or links for only a few references, so the records were looked up by DOI (where found by a bibliographic search in Crossref for [7], [22] and [36], and by identifier for the others) with `verify_citations.py` and Crossref searches on 2026-12-18. "matches" = first author, year, venue and title agree with the reference text. No correction or retraction notice was reported for any record found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Ishikawa et al., Solid State Commun. 19, 525 (1976) | sole support for the early satellite observations, k along ⟨111⟩, period ≈ 180 Å, and the basis for excluding the pure mLD1 model (with [9]); the baseline for the priority claim | Sec. I; IV B; VII | matches (doi:10.1016/0038-1098(76)90057-0, found by search) | high |
| [11] Dalmas de Réotier et al., PRB 93, 144419 (2016) | the competing zero-field structure determination (muSR): supports "small relative phase shift between inequivalent Mn orbits"; also gives a moment | Sec. I; IV D | matches | high |
| [13] Pomjakushin et al., PRB 107, 024410 (2023) | basis of the method (single- vs multi-arm comparison, continuous-field construction); source of the MnGe distortion comparison (c−a)/ā ≃ 1.6×10⁻³ | Sec. I, III, V | matches | high |
| [36] Plumer and Walker, J. Phys. C 15, 7181 (1982) | theoretical basis for "magnetoelastic coupling ... expected to induce a rhombohedral distortion" and for the magnetoelastic argument behind the "structural motivation" claim | Sec. VII | matches (doi:10.1088/0022-3719/15/35/015, found by search; title "Magnetoelastic effects in the spin-density wave phase of MnSi") | high |
| [27] Matsunaga, Ishikawa, Nakajima, JPSJ 51, 1153 (1982) | comparison for the a(T) result ("qualitatively consistent") | Sec. III | matches | medium |
| [28] Petrova and Stishov, PRB 94, 020410 (2016) | one of two supports for "small discontinuity near 29 K superposed on a broader anomaly" | Sec. III | matches | medium |
| [2] Stishov et al., PRB 76, 052405 (2007) | weakly first-order transition at T_N ≃ 29 K; dilatometry | Sec. I, III | matches | medium |
| [9] Grigoriev et al., PRB 74, 214414 (2006) | small-angle satellites used in the mLD1 exclusion; polarised SANS | Sec. I, IV B | matches | medium |
| [8] Ishida et al., JPSJ 54, 2975 (1985) | helicity and chirality; 16 K, 60 Oe measurements | Sec. I | matches | medium |
| [12] Dalmas de Réotier et al., Quantum Beam Sci. 2, 19 (2018) | muSR phase shift (robustness) | Sec. I, IV D | matches | medium |
| [25] Reiner et al., Sci. Rep. 6, 29109 (2016); [26] Ou-Yang et al., JPCM 28, 026004 (2016) | Mn vacancies and antisite disorder in MnSi; qualify stoichiometry | Sec. III | match | medium |
| [22] Gozzo et al., J. Appl. Cryst. 39, 347 (2006); [23] PSI web page | NAC resolution standard for the claim that peaks are as narrow as the standard | Sec. III | [22] matches (doi:10.1107/s0021889806009319, found by search); [23] not checked (web page) | medium |
| [18] Campbell et al., J. Appl. Cryst. 39, 607 (2006); [19] ISOTROPY suite; [20] Aroyo et al., Bilbao; [21] Pérez-Mato et al., Annu. Rev. Mater. Res. 45, 217 (2015); [30] Stokes and Hatch (1988) | basis of the symmetry analysis (software and tables) | Sec. II, IV B | [18] matches; [19], [20], [21], [30] not checked | medium |
| [17] Rodríguez-Carvajal, Physica B 192, 55 (1993); [15] Fischer et al., Physica B 276–278, 146 (2000) | refinement program and instrument description | Sec. II | not checked (no identifier given) | low |
| [31] Kirkpatrick et al., Science 220, 671 (1983) | simulated annealing | Sec. IV D | matches | low |
| [33] Chizhikov and Dmitrienko, PRB 85, 014421 (2012); [34] PRB 88, 214402 (2013); [35] Hall and Curnoe, PRB 104, 094408 (2021) | microscopic models predicting intracell canting | Sec. VII | match | low |
| [32] Shimizu et al., PRB 105, 224405 (2022); [37] Wilde et al., Nature 594, 374 (2021); [38] Adams et al., PRL 107, 217206 (2011); [39] Kindervater et al., PRX 9, 041059 (2019) | context for topology and higher-order scattering | Sec. V, VII | match | low |

Background, low priority (one line): [1] Bak and Jensen, J. Phys. C 13, L881 (1980); [3] Mühlbauer et al., Science 323, 915 (2009); [4] Neubauer et al., PRL 102, 186602 (2009); [5] Kanazawa et al., PRL 106, 156603 (2011); [10] Dmitriev et al., JPCM 24, 366005 (2012): all five match; [6] Levinson et al., AIP Conf. Proc. 10, 1138 (1973), [14] arc-melter product page, [16] SM, [24] Hewat, Nucl. Instrum. Methods 127, 361 (1975): not checked (no identifier; [16] is the SM itself). None has a record that does not match, cannot be found or carries a notice.

### Incomplete or placeholder citations

- [29] is a private communication ("B. J. Campbell (2026), private communication") cited for the key step that the order parameter direction (a, b; a, b; a, b; a, b) is invariant under the threefold rotation only with a superspace phase translation, which underlies the 3+4D construction. It cannot be checked by a reader. The paper then derives the construction explicitly (Table I, S11), so the claim does not rest on [29].
- [23] is a web page with an access date ("accessed 2 November 2026").
- No citation in the text lacks an entry in the reference list; the list [1]–[39] is complete.

### Relevant uncited work

None that could be named and verified in this run. The review's search of arXiv (three queries on MnSi neutron powder diffraction, magnetic form factor, ordered moment) returned no earlier wide-angle refinement of the MnSi zero-field structure and no source that bears on the priority claim; this is a limited search, not a literature survey.
