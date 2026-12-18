# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (T1) magnetic neutron powder diffraction on base-minus-reference difference patterns (HRPT, DMC); (T2) Rietveld/Le Bail refinement of crystal structure and lattice parameters; (T3) magnetic-superspace symmetry analysis and model refinement (ISODISTORT, FullProf, simulated annealing); (T4) a continuum-field and topological-charge calculation (Sec. V). I wrote ad hoc items for T1, T2 and T3. T4 is a calculation inside the paper and is covered by the consistency card and by my own numerical check, so it has none.

Core-card items that plainly do not apply, and are dropped: C-CONTROLS P-9 (randomization and blinding: a single diffraction experiment on one sample, with no allocation) is kept only as "not applicable" in the close-out. C-STATISTICS P-18 (sample size and unit of replication) is kept, read as the number of independent samples and datasets.

### Core cards

**C-AVAILABILITY**
- P-1: Are the data behind the main results available, and does the paper say where? (all; Data statement, SM)
- P-2: Is the analysis code available, or the analysis described precisely enough to repeat? (Secs. II, IV; SM S4, S7)

**C-UNCERTAINTY**
- P-3: Does each headline quantity carry an uncertainty, and is its origin stated? (0.535(3) μB, 0.874(5) μB, a, k)
- P-4: Are the uncertainties carried through into derived quantities, including calibration and model assumptions? (moment, lattice parameter)
- P-5: Is the calibration of each quantitative measurement described (wavelength, angular zero, nuclear scale)? (Secs. II, III, S3)

**C-CONTROLS**
- P-6: Is there a comparison in which the effect should be absent, and is it absent there? (the 54 K reference; the {100} extinction; the extra feature)
- P-7: Are there protections against expectation (blind or fixed-in-advance analysis; choices made after seeing data)? (Secs. IV, S4, S7)
- P-8: For each headline interpretation, is each ordinary alternative tested by measurement and not only argued against? (single-arm vs four-arm, domain populations, impurity phase, vacancies)

**C-PROCESSING**
- P-9: Is every processing step from raw data to plotted or quoted result described to be repeatable? (subtraction, normalisation, fitting windows)
- P-10: Is unprocessed data shown or available next to the processed version for the headline results? (Figs. 3–5, S3)
- P-11: Do the features claims rest on survive reasonable changes in the processing choices? (fit range 11° vs 20°, background form, reference pattern)

**C-EVIDENCE**
- P-12: For each tier-3 claim is the evidence strong enough to exclude ordinary explanations? (no tier-3 claim was identified; the check is recorded as not applicable)
- P-13: Does more than one independent kind of measurement support each headline claim? (neutron only; muSR and SANS are cited)
- P-14: Does each conclusion in the abstract and the final section match a result in the body, with the same scope? (Abstract, Sec. VIII)
- P-15: Does any quoted value lie beyond an established limit or far beyond values reported by others? (the 0.535 μB moment against ≈ 0.4 μB; lattice-parameter offset)

**C-CONSISTENCY**
- P-16: Are the same samples and values stated identically wherever they appear? (Abstract, Table II, SM; k, m1k, moments)
- P-17: Can the numbers the paper quotes be recomputed from its inputs? (moment averages, rms, χ², counting hours)
- P-18: Does each figure show what the text says? (Figs. 2, 3, 5, 8)
- P-19: Where panels are presented as separate measurements, do they show different data? (H1, H2, H3 in Figs. 5, S4; DMC runs in Fig. S3)

**C-STATISTICS**
- P-20: Is the number of independent samples/datasets stated, with the unit of replication? (one sample, three HRPT datasets, one DMC)
- P-21: Are conclusions based on effect sizes with uncertainties and not only on thresholds? (ideal vs free fits)
- P-22: Are analysis choices that affect the result disclosed? (fit windows, group definitions, fixed k)
- P-23: Does the scatter in the data fit the stated measurement? (χ² near 1.03–1.14 against counting errors; Fig. 2 scatter)

### Ad hoc items

**T1 (magnetic powder diffraction on difference patterns)**
- P-24 (ad hoc): Is the refined ordered moment compared with moments from independent probes of the same compound (bulk magnetization, μSR, polarized neutrons), with the magnetic form factor stated? Benchmark: ref. [11] (μSR determination; opened in this run). Applies to Sec. IV C, SM S6B.
- P-25 (ad hoc): Does the quoted uncertainty on the refined moment include the spread between datasets and instruments and the normalisation (nuclear scale, form factor, extinction), not only counting statistics? Benchmark: JCGM 100:2008 (card C-UNCERTAINTY). Applies to Table II, S6B.
- P-26 (ad hoc): Are nuclear-subtraction residuals from lattice-parameter shifts, Debye–Waller and thermal-diffuse differences between base and reference temperature estimated against the magnetic signal (here 1–2 % of nuclear areas)? Benchmark: unverified judgement (standard practice in magnetic difference-pattern analysis; ref. [17] is the FullProf reference and was not opened). Applies to Secs. IV, S2.
- P-27 (ad hoc): Is the sample's microstructure (grain size, texture) and impurity content stated, since magnetic-to-nuclear ratios assume a common nuclear scale and a powder average? Benchmark: unverified judgement. Applies to Secs. II, VI.

**T2 (Rietveld lattice parameters)**
- P-28 (ad hoc): Are absolute lattice-parameter accuracy (wavelength, zero shift) and refinement precision distinguished, and do different modes or wavelengths agree within that accuracy? Benchmark: unverified judgement (Rietveld refinement guidelines: McCusker et al., J. Appl. Cryst. 32, 36 (1999), doi:10.1107/S0021889898009856; the full text was not reachable from this session).
- P-29 (ad hoc): Is a temperature-dependent lattice parameter shown to be independent of wavelength drift, thermometry and scan order before an anomaly is interpreted? Benchmark: unverified judgement. Applies to Fig. 2.

**T3 (symmetry-constrained magnetic model refinement)**
- P-30 (ad hoc): Are competing symmetry-allowed models (mixed irreps or helicities, higher harmonics, domain populations) tested, with parameter counts compared to the number of independent observables? Benchmark: ref. [21] (Pérez-Mato et al., Annu. Rev. Mater. Res. 45, 217 (2015); record checked, text not opened). Marked unverified judgement.
- P-31 (ad hoc): Is a model preference decided by a stated statistical criterion (for example a Hamilton R-factor-ratio test), with the systematic residuals accounted for, and not by χ² values "approaching" each other? Benchmark: W. C. Hamilton, Acta Cryst. 18, 502 (1965), doi:10.1107/S0365110X65001081 (record to be checked in Phase 7; text not opened). Marked unverified judgement.
- P-32 (ad hoc): Are the constraints that define the model family (for example the eight-parameter Eq. 3) shown to be derived from symmetry and not an additional assumption, and does the extinction argument hold outside that family? Benchmark: ref. [18] and ref. [21] (records checked, text not opened). Marked unverified judgement.

## Part B: Reference triage

Records were checked with `verify_citations.py` (Crossref) on every reference with an identifier, with my own lookups for those it flagged. Result: 27 of the 29 identifiers I supplied matched at the first run. The two reported as mismatch or not found were DOIs that I had entered wrongly, not errors in the paper: [22] (the correct record, doi:10.1107/S0021889806009319, matches Gozzo et al., J. Appl. Cryst. 39, 347 (2006)) and [37] (the correct record, doi:10.1038/s41586-021-03543-x, matches Wilde et al., Nature 594, 374 (2021)). The title for [39] that I typed was also wrong; the record found (Kindervater et al., Phys. Rev. X 9, 041059 (2019), "Weak crystallization of fluctuating skyrmion textures in MnSi") matches the authors, venue, volume, article number and year that the paper gives. No correction or retraction notice was reported on any record. Records of [6], [14], [16], [19], [20], [23], [24], [29] and [30] were not checked: they have no DOI or arXiv identifier, are web pages, are the SM, or are a private communication or a book.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] Ishikawa et al. 1976 | Sole support for the historical statements on zero-field diffraction, the ≈ 180 Å period, the plane inferred from magnetization, the ≈ 0.4 μB moment, and the SANS map shown in the discussion | pp. 1, 2, 5, 15 | matches (Crossref via lookup of doi:10.1016/0038-1098(76)90057-0) | none found | high |
| [8] Ishida et al. 1985 | Sole support for "polarized small-angle neutron diffraction … 16 K in a 60 Oe guide field" and the chirality–helicity relation | p. 1 | matches | none found | high |
| [9] Grigoriev et al. 2006 | With [7], the support for excluding mLD1 (small-angle satellites require a perpendicular component) | pp. 2, 5, 15, S5 | matches | none found | high |
| [11], [12] Dalmas de Réotier et al. 2016, 2018 | Source of the proposed small phase shift between Mn orbits, which the paper says its diffraction cannot exclude | pp. 2, 12 | matches | none found | high ([11]); medium ([12]) |
| [13] Pomjakushin et al. 2023 (MnGe) | Basis of the method (3+3D construction, common-field and topology formalism) and of the comparison of strain | pp. 2–4, 13–14 | matches | none found | high |
| [27] Matsunaga et al. 1982 | Comparison for the lattice-parameter curve | p. 4 | matches | none found | medium |
| [28] Petrova and Stishov 2016; [2] Stishov et al. 2007 | Dilatometry comparison, TN and the first-order character | pp. 1, 4 | matches | none found | medium |
| [25] Reiner et al. 2016; [26] Ou-Yang et al. 2016 | Support for the statement that Mn vacancies and antisite disorder change the transition | p. 4 | matches | none found | medium |
| [36] Plumer and Walker 1982 | Theoretical basis for the magnetoelastic argument | pp. 3, 16 | matches | none found | medium |
| [33] Chizhikov and Dmitrienko 2012 | Source of the microscopic-model statements | p. 16 | matches | none found | medium |
| [29] B. J. Campbell, private communication (2026) | Basis of a key step of the 3+4D construction ("Following a suggestion by B. J. Campbell [29]") | p. 6 | not checkable (private communication) | n/a | high (cannot be read; the paper gives the operators explicitly, so they are checked directly) |
| [17] FullProf; [18]–[21] ISODISTORT, ISOTROPY, Bilbao, Pérez-Mato 2015 | Basis of the refinement and symmetry methods | pp. 2–3 | matches ([17], [18], [21]); [19], [20] software pages not checked | none found | medium |

Background, low priority: [1], [3], [4], [5], [6], [10], [14], [15], [16], [22], [23], [24], [30]–[32], [34], [35], [37]–[39]. All records that have an identifier match. [14], [16], [23] are a web page, the SM and a web page. [6] is a conference proceeding without an identifier (not checked).

**Incomplete or placeholder citations in the text.** None found. Reference [16] is the SM, which is appended to the PDF. [29] is a private communication.

**Relevant work not cited.** I name none that I have opened and can show a reader would expect.

## Reading list for Phase 4 (fixed here, extended in Phase 2)

Read in this run if reachable: [11], [13], [28], [25]. Attempted but not reachable beyond the bibliographic record: [7], [8], [9], [27], [36] (publisher hosts blocked from this session); they are recorded as "Could not access". [29] cannot be read.
