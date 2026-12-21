# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Fluctuation-magnetoconductance analysis: AL + MT fits and HLN fits to ΔG(B) (headline) — ad hoc items written.
2. BKT analysis: Halperin–Nelson fit to R(T) and power-law exponent from I–V curves (headline) — ad hoc items written.
3. Paraconductivity fit to R(T) with AL, MT and DOS terms — covered by the core items on processing and uncertainty and by P-26.
4. Hall effect, antisymmetrized in field — ad hoc item written.
5. Structural characterization (XRD, TEM/SAED, AFM) — no ad hoc items: nothing in the headline turns on it beyond phase identity, which the core items cover.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available, or the analysis described well enough to redo (fit ranges, starting values, bounds, fitted values)? | C-AVAILABILITY 2 | Eqs. 1–18; Figs. 1d, 2, S2, S3 |
| P-3 | Does each reported quantity (Tc, T_BKT, τ, τφ, lφ, α′, α) carry an uncertainty, with how it was obtained? | C-UNCERTAINTY 1 | pp. 3–6; Figs. 1, 2, S2, S3; Table S3 |
| P-4 | Are uncertainties carried into derived quantities (lφ from D and τφ; regime boundaries from fitted Tc and T_BKT)? | C-UNCERTAINTY 2 | p. 6; Fig. 2h |
| P-5 | Is the calibration described: thermometry, geometry factor that turns R into a sheet quantity, current used? | C-UNCERTAINTY 3 | p. 7 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it shown absent there, under matched conditions? | C-CONTROLS 1 | control sample B59g, Fig. S5 |
| P-7 | Were steps taken against expectation shaping the analysis (fit windows and regime boundaries fixed before fitting, or all choices disclosed)? | C-CONTROLS 2 | Fig. 2h; fit ranges |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | WAL attribution; BKT attribution; Hall |
| P-9 | Is each processing step between raw data and the plotted ΔG, α and R_xy described (symmetrization, normalization, conversion of R to G, fit windows)? | C-PROCESSING 1 | Figs. 1e–f, 2, 3, S6 |
| P-10 | Are unprocessed data shown or available for the headline results (R_xx(B) behind ΔG; raw R_xy)? | C-PROCESSING 2 | Figs. 2, 3 |
| P-11 | Do the features survive reasonable changes of fit window and model (field range of HLN fit; temperature range of SF, HN and linear fits; current range of power-law fits)? | C-PROCESSING 3 | Figs. 1d–f, 2, S3 |
| P-12 | For the tier-3 claim (WAL at 82–110 K), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | p. 5–6; Fig. 2f,g; Fig. S2a |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and Conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any quoted value lie beyond an established limit or scale (τφ and lφ at 68–110 K; ΔG against the zero-field G), and is that acknowledged? | C-EVIDENCE 4 | pp. 3–6; Fig. S2f |
| P-16 | Are the same samples, thicknesses, growth conditions and values (Tc, T_BKT, τ, τφ) given everywhere? | C-CONSISTENCY 1 | Abstract; pp. 3–7; SI text; Tables S2, S3 |
| P-17 | Can the derived numbers be recomputed (D range from Hc2 range; D from lφ and τφ; T/Tc labels; "≈ 0.8 K" difference)? | C-CONSISTENCY 2 | pp. 4, 6; Fig. 2 labels |
| P-18 | Does each figure show what the text says (regime boundaries, arrows, colour bars, units)? | C-CONSISTENCY 3 | Figs. 1d–e, 2h, 3, S2 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2 and S6; Fig. S2 panels |
| P-20 | How many independent samples carry each result, and how were the ones shown chosen? | C-STATISTICS 1 | Table S3 |
| P-21 | Are conclusions based on sizes with uncertainties (fit quality compared between models with different numbers of free parameters)? | C-STATISTICS 2 | HLN vs −B² vs SF, Fig. 2e–g |
| P-22 | Are analysis choices disclosed: which temperatures are shown, which fit window, which regime each curve is assigned to? | C-STATISTICS 3 | Figs. 2, S2 |
| P-23 | Is the scatter what the measurement should give (residuals, symmetry of plotted data)? | C-STATISTICS 4 | Figs. 2, S6 |
| P-24 | Fluctuation MC: since the Maki–Thompson term has the HLN field dependence, is the WAL attribution supported by something other than the shape of ΔG(B) — a prefactor at the theoretical value and independent of temperature, a dephasing length that falls with temperature, a spin–orbit field? | ad hoc; benchmark [C-001], [C-002] | Fig. 2e–g; Fig. S2a |
| P-25 | Fluctuation MC: are HLN and AL/MT formulas applied to a sheet conductance, in their range of validity (2D: lφ larger than thickness; MT form for ε ≪ 1 and its field limit), with fitted parameters physically constrained? | ad hoc; benchmark [C-002], [C-001] | Eqs. 9–18; Fig. 2 |
| P-26 | Fluctuation R(T) fit: are the fitted quantities separately identifiable from the data, and is the normal state fixed independently? | ad hoc; unverified judgement (no single benchmark source; follows from the algebra of Eqs. 3–6) | Eq. 6; Fig. 1d; Fig. S3 |
| P-27 | BKT from I–V: is α taken from the low-current power-law regime, with heating excluded, and cross-checked against an independent probe; is the α(T) curve compared with the sharp jump expected at T_BKT? | ad hoc; benchmark [C-003] | Fig. 1e–f |
| P-28 | BKT vs inhomogeneity: is a transition broadened by a spread of local Tc excluded as the origin of the nonlinear I–V and of the resistive tail fitted with the HN form; is the T_BKT/Tc separation of the size the sheet resistance allows? | ad hoc; benchmark [C-004], [C-003] | Fig. 1d–f; Fig. S3c; Table S3 |
| P-29 | Hall: is the sign reversal near Tc compared with the known vortex-state sign anomaly of cuprates before being read as a change of carrier type; are raw and antisymmetrized data and the longitudinal pick-up shown? | ad hoc; benchmark [C-005] | Fig. 3; pp. 6–7 |

Core items dropped: none. C-CONTROLS 2 (blinding, randomization) applies only in the weak form written in P-7.

Benchmark sources for the ad hoc items (all opened in this run; they enter the citations table):

- [C-001] J. Wang et al., "Observation of coexisting weak localization and superconducting fluctuations in strained Sn1-xInxTe thin films", Nano Lett. 22, 792 (2022); read as arXiv:2112.01569. The paper's refs. [6] and [7].
- [C-002] S. Yadav et al., "Interplay between superconducting fluctuations and weak localization in disordered TiN thin films", Nanoscale 16, 20319 (2024); read as arXiv:2410.05950. The paper's ref. [5].
- [C-003] A. Weitzel et al., "Sharpness of the Berezinskii-Kosterlitz-Thouless transition in disordered NbN films", Phys. Rev. Lett. 131, 186002 (2023); read as arXiv:2303.10639. The paper's ref. [24].
- [C-004] G. Venditti et al., "Nonlinear I–V characteristics of two-dimensional superconductors: Berezinskii-Kosterlitz-Thouless physics versus inhomogeneity", Phys. Rev. B 100, 064506 (2019); read as arXiv:1905.01221. The paper's ref. [41].
- [C-005] S. Y. F. Zhao et al., "Sign-reversing Hall effect in atomically thin high-temperature Bi2.1Sr1.9CaCu2O8+δ superconductors", Phys. Rev. Lett. 122, 247001 (2019); read as arXiv:1809.06944. The paper's ref. [52].

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on 37 references for which a DOI could be formed. 34 records match the reference as cited. For refs. [34] and [49] the DOI this review tried was wrong (a guess of the reviewer's, not an identifier printed in the paper), so their records are **not checked**. Refs. [5], [6]/[7], [24], [41], [47], [52] were in addition opened as arXiv preprints.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Yadav et al., Nanoscale 2024 (TiN) | Basis of the method: source of the MT form with the extra coefficient C, and of the "SF vs WL" regime map; cited as a reported WAL/WL-to-SF crossover | pp. 1, 2, 4, 5, 6 | matches (arXiv:2410.05950 lists the journal reference) | none found | high |
| [6], [7] Wang et al., Nano Lett. 2022 (Sn1−xInxTe) | Same role: reported coexistence of localization and SF; AL/MT formulas | pp. 1, 2, 5 | matches (arXiv:2112.01569); listed twice, as [6] and as [7] | none found | high |
| [8], [43] Hikami, Larkin, Nagaoka 1980 | Theoretical basis of the HLN fit; listed twice | pp. 1, 4, 6 | matches | none found | medium (standard formula; checked through [C-001], [C-002]) |
| [24] Weitzel et al., PRL 2023 (NbN) | Cited for a WAL/WL-to-SF crossover in NbN; for "α ≈ 1 for T > 77 K"; for I–V at T_BKT | pp. 2, 4 | matches | none found | high |
| [41] Venditti et al., PRB 2019 | Cited for I–V near T_BKT giving "critical insights" | p. 4 | matches | none found | high |
| [39] Halperin, Nelson 1979 | Basis of the HN fit | p. 3 | matches | none found | medium |
| [40] Kosterlitz, Thouless 1973 | Sole citation for "An excellent fit … implies … vortex-antivortex pairing" | p. 4 | matches | none found | medium |
| [2] Giannouri et al. 1997; [47] Harris et al. 2018 | Source of the MT pair-breaking form (β_LdS, δ) | pp. 4, 5, 6 | match | none found | medium ([47] opened) |
| [1] Bergmann 1984; [3] Altshuler, Aronov 1985 | Theory background for fluctuation and interference corrections | pp. 1, 2, 5 | [1] matches; [3] not checked (book chapter) | none found | low |
| [27]–[33] AL, MT, DOS originals | Theory of the terms in Eqs. 3–5, 10, 14 | pp. 2, 4 | [27], [28], [30]–[33] match; [29] not checked (no DOI) | none found | low |
| [34], [4], [35], [36] | Source of a number: the "physically reasonable ranges" of τ (10⁻¹⁵–10⁻¹⁴ s) and τφ (10⁻¹¹–10⁻⁹ s) | p. 3 | [4], [35], [36] match; [34] not checked | none found | medium |
| [37], [27], [38] | Comparison: "AL, MT, and DOS contributions are found to be of comparable magnitude" | p. 3 | [27], [38] match; [37] not checked (book) | none found | medium |
| [48], [49] | Source of a number: Hc2(0) "in the range of 50 and 150 T" | p. 6 | [48] matches; [49] not checked | none found | medium |
| [52] Zhao et al., PRL 2019 | Hall sign reversal in cuprates "attributed to vortex dynamics" | p. 6 | matches | none found | high (bears on headline H7) |
| [51] Sterpetti et al. 2017; [53] Pelc et al. 2020 | Support for reading the Hall sign change as extra channels or anomalous Hall response | pp. 6–7 | match | none found | medium |
| [25], [26] | Significance: SF in BSCCO said to be known from spectroscopy only | p. 2 | match | [25]: Crossref lists a correction on the record (doi:10.1103/PhysRevX.11.031068); not opened | medium |
| [19]–[23] | Background: the transition in such systems is BKT | p. 2 | [20]–[23] match; [19] not checked | none found | low |
| [42] Koshelev et al. 2024 | Fermi-surface reconstruction as a cause of an MC cusp | p. 4 | matches | none found | low |
| [44], [45] | Condition τφ ≫ τ for interference | p. 4 | match | none found | low |
| [46] Shyaga et al. 2025 | Multi-channel reading of α′ > 1 | p. 5 | not checked | — | low |

Background, low priority: [9]–[18], [50], [54]–[56]. Records checked for [12], [13], [16], [18] (match); the others not checked. None carries a notice that was found.

### Incomplete or duplicated citations

- Refs. [6] and [7] are the same article entered twice; refs. [8] and [43] are the same article entered twice.
- Ref. [19] is dated 2023 with volume 11, no. 5 and no page or article number.
- The supplementary Table S1 cites thirteen works by first author, journal and year only, with no volume or page.

### Relevant work the paper does not cite

None that this review can name with a source opened in this run beyond the paper's own list. The paper's own references [24] and [41] contain the standard cautions about BKT analysis that the text does not take up; they are treated in Phase 4.

## Reading list for Phase 4 (provisional; fixed at the end of Phase 2)

[5], [6]/[7], [24], [41], [52]; [47] as the second source of the MT form.
