# Phase 1: Checklist and reference triage

## Part A: Checklist

Paper locations use PDF pages (see `00_extraction.md`). Sources for the `ad hoc` items are listed after the checklist and carry citation ids; they are checked in Phase 7.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY-1 | whole paper; no availability statement |
| P-2 | Is the analysis described precisely enough to repeat it, or the code given (fitting method, bounds, fitted values)? | C-AVAILABILITY-2 | Eqs. 1–18; Figs. 1d, 2, S2, S3 |
| P-3 | Does each headline quantity (Tc, T_BKT, T_BKT^α, ℓφ, τφ, τ, α′, α) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY-1 | pp. 3–6; Tables S3 |
| P-4 | Are uncertainties and the model assumptions carried into derived quantities (ℓφ from D and τφ; D from Bc2(0); T_BKT from the fit window)? | C-UNCERTAINTY-2 | Eqs. 13, 18 |
| P-5 | Is the calibration described (thermometry at the sample, field calibration, current source and voltmeter settings, thickness by AFM)? | C-UNCERTAINTY-3 | p. 7; Fig. S1a |
| P-6 | Is there a control in which the claimed effect should be absent, and is it shown to be absent there, under the same conditions? | C-CONTROLS-1 | Fig. S5, abstract; Hall data |
| P-7 | For each headline interpretation (SF dominance, WAL-like cusp, BKT, Hall sign change), is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS-3 | pp. 4–7 |
| P-8 | Is each processing step between raw data and plotted result described (normal-state subtraction, normalisation of R(B), symmetrization, anti-symmetrization, field window, fit weights)? | C-PROCESSING-1 | Figs. 1–3, S2–S6 |
| P-9 | Are unprocessed data shown or available next to the processed version for the results that carry the headline (raw R(B), raw Hall traces)? | C-PROCESSING-2 | Figs. 2, 3 |
| P-10 | Do the features survive reasonable changes in fit window, field window, temperature window and normal-state model? | C-PROCESSING-3 | Figs. 1d, 2, S3 |
| P-11 | For the tier-3 claims (H-4, H-6), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE-1 | abstract; Conclusion |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE-2 | pp. 3–7 |
| P-13 | Does each conclusion in the abstract and the Conclusion correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE-3 | abstract; p. 7 |
| P-14 | Does any plotted or quoted value lie beyond an established limit or the usual range (τφ above 1e-9 s; D versus Bc2(0); ΔG of tens of mS; α′ above 1; ℓφ trend)? | C-EVIDENCE-4 | pp. 3–6 |
| P-15 | Are the same samples, thicknesses, deposition conditions and values (Tc, T_BKT, τ, τφ) the same wherever they appear, and does every sample named have data shown? | C-CONSISTENCY-1 | text, Fig. 1, Tables S1–S3 |
| P-16 | Can the numbers be recomputed from the values given (ℓφ = sqrt(Dτφ); D from Eq. 13; ΔG scale; T/Tc)? | C-CONSISTENCY-2 | Eqs. 13, 18; Fig. 2 |
| P-17 | Does each figure show what the text says (arrow marking T_BKT; fit ranges drawn; R(B) against ΔG)? | C-CONSISTENCY-3 | Figs. 1d, 2, S4, S6 |
| P-18 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY-4 | Figs. 2b–g, S2, S4 |
| P-19 | Is the number of independent samples behind each result stated, and what counts as one? | C-STATISTICS-1 | whole paper; Table S3 |
| P-20 | Are the analysis choices that affect the result (fit windows, temperatures shown, field window, which sample is the example) fixed in advance or disclosed? | C-STATISTICS-3 | pp. 3–6; Fig. 2 |
| P-21 | Is the scatter in the data and the quality of the fits what the measurement should give (residual structure, error bars)? | C-STATISTICS-4 | Figs. 2, S2, S6 |

Core items dropped: C-CONTROLS-2 (randomization and blinding do not apply to measuring a few named physical samples; analysis-choice disclosure is covered by P-20) and C-STATISTICS-2 (the paper tests no significance thresholds; the corresponding concern, fit quality and uncertainties, is P-3, P-4 and P-21).

### Techniques the paper uses, and ad hoc items

Techniques: (a) fluctuation-conductivity fit of R(T) (AL, MT, DOS terms); (b) magnetoconductance analysis with AL+MT fluctuation terms and the HLN weak-antilocalization form; (c) BKT analysis by a Halperin–Nelson fit of R(T) and by the I–V exponent; (d) Hall effect near the transition; (e) structural characterization by XRD, TEM and AFM; (f) four-probe delta-mode transport in a Hall bar. Items written for (a)–(d), which carry the headline claims. None written for (e) and (f): they are routine here and are covered by P-5, P-15 and P-17.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-22 | Do the R(T) fit functions have the standard 2D Gaussian forms, and can each of τ, τφ, A_MT and A_DOS be determined separately from R(T) (is any of them degenerate with another parameter)? Benchmark: C-001. | ad hoc | Eqs. 1–6; Figs. 1d, S3b |
| P-23 | Is the R(T) fit window inside the Gaussian regime (small ε = ln(T/Tc), ΔG much less than G_N), and is the fitted Tc compared with the resistive onset, midpoint and zero-resistance temperatures, with an uncertainty? Benchmark: C-001. | ad hoc | Fig. 1d; Fig. 2h; S3b |
| P-24 | Are the SF and WAL terms of Eq. 8 fitted jointly, with a temperature-independent D tied to Bc2(0) and a physical τφ(T), and are all fitted values (Tc, C, D, τφ, α′, ℓφ) tabulated with uncertainties? Benchmarks: C-001, C-002. | ad hoc | Eqs. 8–18; Figs. 2, S2 |
| P-25 | Does the HLN fit satisfy the usual conditions: α′ of the expected sign and magnitude (about 1/2 per coherent channel), ℓφ that does not rise with temperature, and a field window over which the HLN form and not a −B² law is the better model? Benchmarks: C-002, C-003. | ad hoc | Eq. 9; Figs. 2e–g, S6 |
| P-26 | Are fluctuation contributions at T/Tc between 1.2 and 1.5 excluded by measurement, given that fluctuation signatures in cuprates are reported out to that range? Benchmarks: C-006, C-008. | ad hoc | Figs. 2e–h, S2 |
| P-27 | Is the 2D criterion appropriate to each mechanism (ℓφ against thickness for interference corrections; the Ginzburg–Landau length and layer coupling against thickness for fluctuations)? Benchmarks: C-003, C-001. | ad hoc | p. 4 ("quasi two-dimensional") |
| P-28 | Is the Halperin–Nelson fit limited to the range where R is much less than R_N, with T_BKT inside or just below the fitted range, and are T_BKT, A, b and the goodness of fit given with uncertainties? Benchmark: C-004. | ad hoc | Eq. 7; Figs. 1d, S3c, S4a |
| P-29 | Does the I–V analysis use the low-current power law, rule out Joule heating, and separate BKT physics from inhomogeneity (which produces similar nonlinear I–V)? Benchmark: C-005. | ad hoc | Fig. 1e–f |
| P-30 | Before a carrier-type conclusion, is the Hall sign change compared with the known vortex and fluctuation Hall anomalies, shown on more than one sample, and checked against current and field dependence, with a carrier density computed? Benchmarks: C-007, C-001. | ad hoc | Fig. 3 |

Ad hoc sources (citation ids; all are checked in Phase 7):

- C-001: A. Varlamov, A. Galda, A. Glatz, Rev. Mod. Phys. 90, 015009 (2018), doi:10.1103/RevModPhys.90.015009.
- C-002: S. Hikami, A. I. Larkin, Y. Nagaoka, Prog. Theor. Phys. 63, 707 (1980), doi:10.1143/PTP.63.707.
- C-003: P. A. Lee, T. V. Ramakrishnan, Rev. Mod. Phys. 57, 287 (1985), doi:10.1103/RevModPhys.57.287.
- C-004: B. I. Halperin, D. R. Nelson, J. Low Temp. Phys. 36, 599 (1979), doi:10.1007/BF00116988.
- C-005: G. Venditti et al., Phys. Rev. B 100, 064506 (2019), doi:10.1103/PhysRevB.100.064506.
- C-006: Y. Wang, L. Li, N. P. Ong, Phys. Rev. B 73, 024510 (2006), doi:10.1103/PhysRevB.73.024510.
- C-007: S. J. Hagen et al., Phys. Rev. B 41, 11630 (1990), doi:10.1103/PhysRevB.41.11630.
- C-008: L. Li et al., Phys. Rev. B 81, 054510 (2010), doi:10.1103/PhysRevB.81.054510.

The record of each was confirmed with `verify_citations.py` (first author, year and title agree; repeated in Phase 7). Whether each supports the statement the review attaches to it is judged in Phase 3 and Phase 7; until then each is unverified for content.

## Part B: Reference triage

Record checks: records were looked up through Crossref by DOI. The paper's reference list gives no identifiers; the DOIs were found by searching Crossref with each reference's own text, and then checked with `verify_citations.py` (first author, year and title). Results: 45 of 49 records matched on the first pass. One search hit was the wrong item (the first hit for [19] was a later Viewpoint on the paper; the correct record, doi:10.1093/nsr/nwad249, matches). Three lookups were refused for rate and passed on retry ([14], [21], [31]). Reference [29] (JETP Letters 31, 219 (1980)) was not found in Crossref and is `not checked`. Books ([3], [17], [37], [50]) are `not checked`. DOIs used: Phase 1 working file only; they are not part of the paper.

### Detailed entries (every reference a claim, number, method or theoretical argument leans on)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] and [43] (the same paper listed twice) | theoretical basis of the WAL analysis (Eq. 9) | p. 1 ("[8]"); p. 4 ("[43]"); Eq. 18 source | matches (doi:10.1143/PTP.63.707) | none found | high |
| [47] Harris et al., Phys. Rev. Mater. 2, 041801 (2018) | source of the AL and MT magnetoconductance expressions (Eqs. 10, 14–16) and the C coefficient | p. 5 ("[1, 2, 47, 5, 6]"); p. 6 ("[2, 47]") | matches | none found | high |
| [5] Yadav et al., Nanoscale 16, 20319 (2024) | source of the use of the extra coefficient C and of the SF–WL fitting approach | p. 1; p. 5; p. 6 ("[5]") | matches | none found | high |
| [39] Halperin–Nelson | theoretical basis of Eq. 7 and of T_BKT from R(T) | p. 3 | matches | none found | high |
| [41] Venditti et al., Phys. Rev. B 100, 064506 (2019) | basis of the I–V method and of its interpretation near T_BKT | p. 4 ("[41, 24]") | matches | none found | high |
| [52] Zhao et al., Phys. Rev. Lett. 122, 247001 (2019) | sole support that Hall sign reversal in BSCCO has been attributed to vortex dynamics | p. 6 | matches | none found | high |
| [53] Pelc et al., Phys. Rev. B 102, 075114 (2020) | sole support for "superconducting fluctuations and vortex-like excitations ... giving rise to anomalous Hall responses" | pp. 6–7 | matches | none found | high |
| [48] Wang et al., Science 299, 86 (2003), and [49] Zavaritsky et al., Physica B 294–295, 363 (2001) | source of Bc2(0) = 50–150 T, which sets the allowed range of D | p. 6 | match | none found | high |
| [34] Truccato et al., J. Phys.: Condens. Matter 18, 8295 (2006); with [4], [35], [36] | source of the ranges for τ and τφ used to constrain the fit | p. 3 | match | none found | high |
| [1], [2], [6] | AL/MT/WL fluctuation analysis precedents in other materials | pp. 1, 5 | match; [6] and [7] are the same paper | none found | medium |
| [4] Lee–Ramakrishnan; [44] Aleiner et al.; [45] Brunthaler et al. | background for τφ ≫ τ as a condition for interference | p. 4 | match | none found | medium |
| [24] Weitzel et al., Phys. Rev. Lett. 131, 186002 (2023) | cited for a WAL-to-SF crossover in NbN (p. 2) and for the I–V behavior (p. 4) | pp. 2, 4 | matches | none found | medium |
| [20] Kötzler–Kaufmann; [19] Wang et al., Natl. Sci. Rev. (2023); [21]–[23] | precedents for BKT behavior in BSCCO, YBCO and NbN | p. 1 | match ([19] after the correction above) | none found | medium |
| [33] Ioffe et al.; [32] Dorin et al.; [38] Maki–Thompson; [27], [28], [30], [31] | theory of AL, MT and DOS terms ([33] treats the c-axis resistance, per its abstract, C-021) | pp. 2–3 | match ([31] on retry) | none found | medium |
| [42] Koshelev et al.; [51] Sterpetti et al. | Fermi-surface reconstruction as a cause of MC cusps; Hall sign change as a sign of non-single-band transport ([51]: abstract read in Phase 7, C-024; it does not mention Hall transport) | pp. 4, 6 | match | none found | medium |
| [25] He et al., Phys. Rev. X 11, 031068 (2021) | support that SF in BSCCO were reported by spectroscopy, not transport (its abstract reports single-particle spectroscopic, thermodynamic and magnetic evidence, C-023) | p. 2 | matches | a publisher correction (dated 2021-10-26) is attached to the record; its content was not opened | low |

### Background, low priority

[3], [9]–[18], [26], [29], [35]–[37], [40], [46], [50], [54]–[56]. Record check: all match except [3], [17], [37], [50] (books, not checked) and [29] (not found in Crossref, not checked). Only [25] carries a notice (above). [7] repeats [6] and [43] repeats [8].

### Incomplete or placeholder citations in the text

- No placeholder such as "[ref]" and no citation without a list entry.
- Duplicate entries: [6] and [7] are the same paper; [8] and [43] are the same paper.
- Statements whose citations look off-scope and are to be checked: [24] (NbN BKT sharpness) is cited in the introduction for a WAL-to-SF crossover; [53] (resistivity phase diagram) is cited for anomalous Hall responses; [14], [15] (iron-based superconductors) and [18] (proximity effect in Bi2Se3/Bi2Te3) are cited for statements about BSCCO and the cuprates; [45] (Si inversion layers) is cited for τφ ≫ τ as a condition for interference. (Phase 7: [14], [15], [18] and [45] were judged from their titles in the paper's reference list and were not opened; no finding rests on them.)

### Relevant work the paper does not cite

- C-001 (Varlamov, Galda, Glatz, review of fluctuation conductivity and its magnetic-field dependence), the standard reference for the AL, MT and DOS terms the paper uses, in place of the 1960s–1980s originals only (Phase 7: only the abstract could be read, which describes a review of superconducting fluctuations; the statement stays unverified).
- C-006 and C-008 (Wang, Li and Ong; Li et al.), reporting fluctuation signatures (Nernst, diamagnetism) in cuprates up to about 1.2–1.5 Tc, which bears on the claim that SF are absent at 82–90 K (T/Tc = 1.23–1.35) in a Tc ≈ 66.5 K film.
- C-007 (Hagen et al.), on the Hall-sign anomaly near Tc in cuprate films; the paper cites a monolayer BSCCO study [52] but not this earlier work.

## Reading list for Phase 4 (high priority)

[8]/[43], [47], [5], [39], [41], [52], [53], [48], [49], [34]. Fixed again after Phase 2.
