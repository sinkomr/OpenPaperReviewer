# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: powder XRD with Rietveld refinement; SEM, XPS and Raman (supplementary, characterisation only); SQUID magnetometry (χ(T) and Curie-Weiss analysis, isothermal M(H), M vs H/T); magnetocaloric analysis from isothermal magnetization (Maxwell relation, relative cooling power, universal-curve scaling, Arrott plots, field exponents n and c). Ad hoc items were written for the last two groups, because they carry the headline: magnetometry-based magnetocaloric analysis (P-20 to P-23) and the Curie-Weiss/CEF analysis of rare-earth moments (P-24, P-25). No ad hoc items for XRD, SEM, XPS or Raman (supporting characterisation, not the headline).

Core cards: all seven apply (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS). Items dropped as plainly not applicable: C-CONTROLS item 2 (randomisation and blinding: a physical-property study of two synthesised powders), C-STATISTICS item 1 as written (no replicate units are described; kept in a reduced form as P-17).

| Id | Question | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the raw data (M(T), M(H) isotherms, XRD) available, and is a repository or reason stated? | C-AVAILABILITY 1 | Whole paper; no statement |
| P-2 | Is the analysis described precisely enough to redo it (numerical derivative, step sizes, integral limits, definition of T_peak, T_r1, T_r2, T_cold, T_hot)? | C-AVAILABILITY 2 | Sec. III.D, Eqs. (2)-(7) |
| P-3 | Does every headline quantity (ΔSm^max, RCP, θ_CW, μ_eff, c, n) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Abstract; Secs. III.B-D; Fig. 6 |
| P-4 | Are uncertainties (sample mass, molar mass, temperature stability, field, background) carried into ΔSm and RCP? | C-UNCERTAINTY 2 | Sec. III.D |
| P-5 | Is the calibration of the magnetometer, temperature and field, and the sample-mass determination described? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a control or comparison in which the claimed effect (competing interaction, correlated state) should be absent, and is it absent there? | C-CONTROLS 1 | Title; Secs. III.B-C |
| P-7 | Is each ordinary alternative to a headline interpretation tested by measurement, not argued? | C-CONTROLS 3 | Title; Sec. III.C (CEF vs correlations); Sec. III.D (second order) |
| P-8 | Is every processing step from M(H) to ΔSm, t, RCP, n described, with parameters? | C-PROCESSING 1 | Sec. III.D |
| P-9 | Is unprocessed data shown next to processed data for the key results? | C-PROCESSING 2 | Figs. 4-6; Figs. S4, S6 |
| P-10 | Do the features claimed (collapse in Fig. 5, exponents, non-monotonic ΔSm(H)) survive reasonable changes in the processing choices? | C-PROCESSING 3 | Figs. 4-6 |
| P-11 | Is the strength of evidence for each tier-3 or exceptional claim in proportion? (One tier-3 headline: the causal "competing interaction driven".) | C-EVIDENCE 1 | Title |
| P-12 | Does more than one independent kind of measurement support each headline claim (susceptibility, M(H), heat capacity, neutron, μSR)? | C-EVIDENCE 2 | Whole paper |
| P-13 | Does each conclusion in the abstract and Sec. IV correspond to a specific result, stated no more strongly than the result? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-14 | Does any quoted value lie beyond an established limit (e.g. ΔSm vs R ln 2 per mole; M vs g_J J; μ_eff vs free-ion value)? | C-EVIDENCE 4 | Secs. III.B-D |
| P-15 | Are the same samples, numbers, space group and temperature ranges stated identically in abstract, text, tables, captions, conclusion and SI? | C-CONSISTENCY 1 | Abstract; Table I; Secs. III-IV |
| P-16 | Can the quoted numbers (RCP from ΔSm^max and δT_FWHM; μ_eff from C; R ln 2 per kg; lattice-derived spacings) be recomputed? | C-CONSISTENCY 2 | Secs. III.A-D |
| P-17 | Is the sample count and unit of replication stated (one batch per compound? repeats?), and is scatter between measurements given? | C-STATISTICS 1 (reduced) | Sec. II |
| P-18 | Are effect sizes given with uncertainties, and conclusions worded to match (fit exponents with ranges)? | C-STATISTICS 2 | Fig. 6 |
| P-19 | Is scatter in the data consistent with the measurement (e.g. smoothness of ΔSm curves from differentiated isotherms; scatter of ΔSm^max vs H in Fig. 6a)? Do any two panels show the same data? | C-STATISTICS 4; C-CONSISTENCY 3-4 | Figs. 3-6; S4-S6 |
| P-20 | Is ΔSm from Maxwell integration thermodynamically consistent with the isotherms (sign of ∂M/∂T sets sign of d ΔSm/dH), and does a high-field return of |ΔSm| toward zero have a physical explanation? (ad hoc; benchmark: Pecharsky & Gschneidner 1999, C-009) | ad hoc | Fig. 4; Fig. S4; Fig. S6 |
| P-21 | Is RCP computed with T_cold/T_hot inside the measured window, with the FWHM bounded by the data? (ad hoc; benchmark: Wood & Potter 1985 [35], metadata only; Franco et al. 2018, C-010) | ad hoc | Sec. III.D; Fig. S6; Table II |
| P-22 | Are the second-order criteria (Banerjee Arrott-plot slope; Franco universal curve with reference temperatures at half height; n(T) minimum at T_C) applied to a system that actually has a magnetic transition, and do they discriminate a transition from a polarising paramagnet? (ad hoc; benchmarks: Banerjee 1964, C-008; Bonilla 2010, C-003) | ad hoc | Abstract; Secs. III.C-D; Figs. 5, 6, S5 |
| P-23 | Are comparisons with other materials (Table II) made at the same field change, with the same definition (RCP vs RC), on the same basis (per kg vs per volume)? (ad hoc; benchmark: Franco et al. 2018, C-010) | ad hoc | Table II; Sec. III.D |
| P-24 | Is the Curie-Weiss fit window chosen so that CEF thermal population does not bias θ_CW and μ_eff, and are the results compared with the free-ion value and with a low-T fit? (ad hoc; benchmark: Ennis et al. 2024, C-001, which does both) | ad hoc | Sec. III.B; Fig. 2 |
| P-25 | Is the CEF ground state (doublet vs singlet) and the first excited level established by a measurement (heat capacity, INS) before it is used to explain ΔSm and M(H)? (ad hoc; benchmarks: Ennis et al. 2024, C-001; Kelly et al. 2025, C-002) | ad hoc | Secs. III.C-D |
| P-26 | Is the impurity content stated with its basis and its effect on per-mass quantities estimated? | ad hoc (from C-CONTROLS 3, C-CONSISTENCY 2) | Sec. III.A |

## Part B: Reference triage

Record check was done by identifier lookup (`verify_citations.py`, Crossref) on 46 of the 49 main-text references (DOIs found by a bibliographic search on Crossref, sending only the reference text); result: 44 match, one mismatch (ref. 14: the paper gives 2026, the record gives 2025 for vol. 16, art. 290, a trivial difference), one without identifier. [18] has no DOI or arXiv id in the reference list and was not checked; [20] (FullProf, Phys. B 192, 55 (1993)), [22] (VESTA, J. Appl. Cryst. 41, 653 (2008)) and [25] (Blundell, textbook) were not looked up (not checked). No notice, correction or retraction was reported for any looked-up record. Ref. [11] is given without a journal ("lini0.5mn1.5o4 (2020)"): incomplete citation; its record was found by title (PRB 102, 134433).

### References leaning on a claim

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Ennis et al., Commun. Phys. 7, 37 (2024) | sole support for the "competing two-sublattice exchange" statement; context for Ba3RE(BO3)3 | Sec. I | matches | none found | high (the title's "competing interaction" is motivated by it) |
| [13] Kelly et al., PRB 111, 054427 (2025) | sole support for "absence of LRO down to 75 mK ... f ≳ 95" and "frustration consistent with sister compounds" | Sec. I, III.B | matches (title not compared by the script, first author and year agree) | none found | high |
| [34] Bonilla et al., PRB 81, 224424 (2010) | basis of the universal-curve criterion for "second order" | Sec. III.D | matches | none found | high (a headline claim leans on it) |
| [33] Franco & Conde, Int. J. Refrig. 33, 465 (2010) | source of the reduced-temperature definition (Eqs. 3-4) | Sec. III.D | matches | none found | high (Eqs. 3-4 and Fig. 5) |
| [38] Moreno-Ramírez et al., Results Phys. 22, 103933 (2021) | benchmark for n(T) behaviour "similar to other compounds showing a second-order phase transition" | Sec. III.D | matches | none found | high |
| [11] Islam et al., PRB 102, 134433 (2020) | basis of RCP ∝ H^c analysis; support for correlated state | Secs. III.C, III.D | matches (title only partly) | none found | medium; incomplete citation |
| [10] Rooney et al., JPCM 38, 045802 (2026) | support for the doublet limit ΔSm ≈ R ln 2 and for correlations without LRO | Secs. III.C, III.D | matches | none found | medium |
| [16] Gao et al., J. Alloys Compd. 745, 396 (2018) | prior magnetic study of the same compounds; "consistent with the previous report" | Secs. I, III.A, III.B | matches | none found | high (sole prior report on the same compounds, used to claim consistency) |
| [17] Cox et al. (1994); [21] Khamaganova et al. (1999) | structure of Ba3Ln(BO3)3; lattice parameters "similar to reported" | Secs. I, III.A | match | none found | medium |
| [31] Zeng et al., PRB 109, 104412 (2024) | sole support for Ho3+ "frequently exhibits a singlet ground state ... quadratic Van Vleck mixing" | Sec. III.D | matches | none found | medium |
| [35] Wood & Potter (1985), [36] Murtaza et al. | basis of RCP definition | Sec. III.D | match | none found | medium |
| [39]-[49] | numbers in Table II | Table II | match (44, 45, 48, 40 titles not compared by script) | none found | medium (source of comparison numbers; values not read here) |
| [27] Kumar & Mukherjee, JACS 147, 14442 (2025) | support for "correlated state" from non-collapsing M vs H/T | Sec. III.C | matches | none found | medium |
| [24] Hutchison et al.; [25] Blundell | free-ion moments | Sec. III.B | [24] matches; [25] not checked | none found | low |

Background references, low priority: [1]-[9], [12], [14], [18]-[20], [22], [23], [26], [28]-[30], [32], [37]. Record mismatch only for [14] (year); [18] has no identifier (not checked); [20], [22] not looked up.

Incomplete or placeholder citations in the text: [11] without journal; the text calls the Arrott plot "M² vs. M/H" while Fig. S5 plots M² vs H/M (labelling, not a citation). No placeholder "[ref]".

Relevant work not cited, where a specific source can be named: Banerjee, Phys. Lett. 12, 16 (1964), the source of the Arrott-plot slope criterion the abstract invokes (C-008; record confirmed only); Pecharsky and Gschneidner, J. Appl. Phys. 86, 565 (1999), on obtaining ΔSm from magnetization and the need to check against heat capacity (C-009; abstract read in Phase 7). A reader would expect the first for the "positive slopes of Arrott plots" criterion and the second for ΔS from the Maxwell relation.

## Reading list for Phase 4 (fixed after Phase 2)

[15], [13], [34], [33], [38], [16], [10], [31]. Reached: [15] and [13] full text (arXiv preprints, read in Phase 7); [10], [34], [38] abstract; [31] abstract (it does not address the statement it is cited for); [33], [16] could not be opened (publisher pages refused automated access or are paywalled): recorded as metadata only.
