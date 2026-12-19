# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: sputtered-film growth and XRD/TEM/AFM; four-probe R(T); Halperin–Nelson (HN) fit of R(T); I–V power-law analysis for the BKT transition; fluctuation-conductivity (AL, MT, DOS) fit of R(T); magnetoconductance (MC) fits with HLN (weak antilocalization) and with AL+MT fluctuation formulas; Hall effect. Ad hoc items were written for the four that carry the headline: the HLN/WAL analysis, the SF analysis of R(T) and MC, the BKT analysis (R(T) and I–V) and the Hall analysis. No user concerns (standard review). No core-card item was dropped: every card applies to this experimental paper.

Source ids for benchmarks (C-ids refer to the citations table, Appendix B of the synthesis): C-001 Yadav et al., Nanoscale 16, 20319 (2024), arXiv:2410.05950; C-002 Harris et al., Phys. Rev. Mater. 2, 041801 (2018), arXiv:1801.03864; C-003 Venditti et al., Phys. Rev. B 100, 064506 (2019), arXiv:1905.01221; C-004 Weitzel et al., Phys. Rev. Lett. 131, 186002 (2023), arXiv:2303.10639; C-005 Zhao et al., Phys. Rev. Lett. 122, 247001 (2019), arXiv:1809.06944; C-012 Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) (record only).

### Core items

| Item | Question (short form) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; p. 7 |
| P-2 | Is the analysis described well enough to redo (fit procedures, parameter values, bounds)? | C-AVAILABILITY 2 | Eqs. 1–18; pp. 3–6 |
| P-3 | Does each headline quantity (Tc, TBKT, ℓφ, τφ, α′, α) carry an uncertainty, and how was it obtained? | C-UNCERTAINTY 1 | pp. 3–6; Figs. 1–2 |
| P-4 | Are uncertainties carried into derived quantities (ℓφ = √(Dτφ), TBKT, D from Bc2(0))? | C-UNCERTAINTY 2 | pp. 4–6 |
| P-5 | Is calibration described (thermometry, current source, field, sample temperature at high current)? | C-UNCERTAINTY 3 | p. 7; Fig. 1e |
| P-6 | Is there a control in which the effect should be absent, and is it shown to be absent there, under comparable conditions? | C-CONTROLS 1 | abstract; Fig. S5 |
| P-7 | Were fit ranges and regime boundaries fixed independently of the result? | C-CONTROLS 2 | pp. 3, 4, 6; Fig. 2h |
| P-8 | For each headline interpretation (SF vs WAL; BKT vs inhomogeneity; Hall sign) is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | whole paper |
| P-9 | Is each processing step (baseline subtraction, normal-state line, fit windows, anti-symmetrisation, field ranges) described? | C-PROCESSING 1 | pp. 3, 7; Figs. S3, S6 |
| P-10 | Is unprocessed data shown alongside processed for the key results? | C-PROCESSING 2 | Figs. 2, 3; S2 |
| P-11 | Do the features the claims rest on survive reasonable changes of the fit window or the field range? | C-PROCESSING 3 | HLN ±0.8 T; SF 68–80 K |
| P-12 | For tier-2/3 claims is the evidence stronger than for a routine result? | C-EVIDENCE 1 | headline claims 1–7 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Is each statement in the abstract and conclusion traceable to a result, at the same strength? | C-EVIDENCE 3 | abstract; p. 7 |
| P-15 | Does any value lie beyond established limits (fitted τφ, ℓφ, D, α′ and the AL bound)? | C-EVIDENCE 4 | pp. 3–6 |
| P-16 | Are the same samples and values given everywhere (abstract, text, SI tables, figures)? | C-CONSISTENCY 1 | Tables S1–S3; Figs. 1–3 |
| P-17 | Can quoted numbers be recomputed from the paper's own inputs? | C-CONSISTENCY 2 | ℓφ, D, TBKT, Tc |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1d, 2, 3b; S2 |
| P-19 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 2, S2, S4, S6 |
| P-20 | Is the number of independent samples stated and what is replicated? | C-STATISTICS 1 | B18, B08D, B06C, B59g |
| P-21 | Are conclusions based on sizes of effects with uncertainties, not only on fit "agreement"? | C-STATISTICS 2 | Figs. 2, S2, S6 |
| P-22 | Are analysis choices (data shown, fit windows, excluded temperatures) disclosed? | C-STATISTICS 3 | Fig. 2; S2 |
| P-23 | Is scatter consistent with the measurement (fits residuals, noise)? | C-STATISTICS 4 | Figs. 2, S6 |

### Ad hoc items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-24 | HLN/WAL: is the HLN form distinguishable, over the fitted field range, from the Maki–Thompson fluctuation magnetoconductance that the paper itself uses (same functional form, different amplitude and crossover field)? Benchmark: C-002 (states that MT, DOS and WL magnetoresistance share one functional form); HLN original C-012 (not opened; unverified judgement for the HLN form itself). | ad hoc | Eqs. 9, 14; Fig. 2e–g |
| P-25 | HLN/WAL: is the prefactor α′ near the value expected for the number of channels and temperature-independent, is ℓφ shorter than the film thickness only if 3D is allowed, and does ℓφ decrease with T? Benchmark: unverified judgement (standard weak-localization theory; Lee and Ramakrishnan, not opened). | ad hoc | Fig. 2e–g; p. 5 |
| P-26 | SF analysis: are the SF formulas used within their stated validity (ε ≪ 1, B < kBT/4eD), are all amplitude parameters, including the free MT coefficient C, reported, and is the zero-field excess conductivity of the fit consistent with R(T)? Benchmark: C-001 (states the ε ≪ 1 limit and that C is a free parameter), C-002. | ad hoc | Eqs. 10, 14–16; Figs. 1d, 2b–d |
| P-27 | SF analysis: is the temperature above which SF is absent established by comparing R(T) with a normal-state baseline, with an extent compared with what is known for SF above Tc? Benchmark: C-002 (finds SF magnetotransport extending to about 2.5 times Tc in thick films). | ad hoc | Fig. 2h; S3a |
| P-28 | BKT, I–V: are heating, current window, finite size and inhomogeneity excluded; is a jump or sharp α(T) shown; is the Pearl length compared with sample size? Benchmark: C-003, C-004. | ad hoc | Fig. 1e, 1f |
| P-29 | BKT, R(T): is the HN fit confined to TBKT < T < Tc0, are its parameters (A, b) reported, and is b consistent with Tc0 and TBKT? Benchmark: C-004 (HN fit with b reported). | ad hoc | Eq. 7; Figs. 1d, S3c |
| P-30 | Hall: is the Hall sign reversal compared with earlier BSCCO Hall data and with the vortex/SF explanations, and is a carrier-type interpretation justified? Benchmark: C-005. | ad hoc | Fig. 3; p. 6–7 |

## Part B: Reference triage

The reference list has 56 entries. Record checks: 49 entries with a DOI were run through `verify_citations.py` (Crossref): all 49 records match the first author, year and venue as cited. The first pass recorded that none carried a correction, expression of concern or retraction; Phase 7 found one exception: the Crossref record of [25] (He et al., Phys. Rev. X 11, 031068) lists a publisher correction dated 2021-10-26, whose content was not read (C-017). Entries not checked by DOI: [3], [17], [37], [50] (book chapters and books; Phase 7 found a Crossref book record for [37], C-022), [29] (JETP Lett. 31, 219 (1980), no DOI; the Crossref search returned no match for it), and [7], [43] (duplicates of [6], [8]). Related items attached to cited records: the cited Zhao et al. [52] has a published Comment (Ao, Phys. Rev. Lett. 124, 249701 (2020)) and a Reply (249702) in the Crossref index; these are not correction notices.

### Priority table (references the argument leans on)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [5] Yadav et al. 2024 | basis of method (SF MC fit with free MT coefficient C; WL–SF crossover precedent) | pp. 1, 5, 6 | matches | none | high |
| [47] Harris et al. 2018 | basis of method (AL/MT MC expressions; τφ, BSF) | pp. 5, 6 | matches | none | high |
| [8] = [43] Hikami, Larkin, Nagaoka 1980 | theoretical basis (HLN) | pp. 1, 4, 6 | matches (record only) | none | high |
| [41] Venditti et al. 2019 | basis of method (I–V BKT analysis) | p. 4 | matches | none | high |
| [24] Weitzel et al. 2023 | basis of method (I–V, HN), and precedent for crossover | pp. 1, 4 | matches | none | high |
| [34] Truccato et al. 2006 | source of numbers (τ, τφ ranges); also bears on the novelty statement | pp. 3, 2 (via [25, 26]) | matches | none | high |
| [52] Zhao et al. 2019 | one of several supports (Hall sign reversal and vortex dynamics) | p. 6 | matches | Comment and Reply exist | high |
| [39] Halperin, Nelson 1979 | theoretical basis (HN formula) | p. 3 | matches | none | high (publisher not reachable; deep-dive limited to record) |
| [6] = [7] Wang et al. 2022 | one of several supports (precedent for SF/WL crossover; MC formulas) | pp. 1, 5 | matches | none | medium |
| [48] Wang et al. 2003; [49] Zavaritsky et al. 2001 | source of a number (Bc2(0) = 50–150 T, used to bound D) | p. 6 | match | none | medium |
| [53] Pelc et al. 2020 | sole support for the statement that SF and vortex-like excitations modify transverse transport | p. 6–7 | matches | none | medium |
| [25] He et al. 2021, [26] Chen et al. 2019 | support for the statement that SF in BSCCO were reported by spectroscopic methods | p. 2 | match | [25]: a publisher correction is listed in Crossref (found in Phase 7); [26]: none | medium |
| [51] Sterpetti et al. 2017 | sole support for "breakdown of simple single-band transport" | p. 6 | matches | none | medium |
| [2] Giannouri 1997; [1] Bergmann 1984; [37] Larkin, Varlamov 2005; [27], [28] AL; [29], [30], [31] MT; [32] Dorin; [33] Ioffe; [38] Maki, Thompson | theoretical basis of AL, MT and DOS terms | pp. 2–6 | match (not [37], [29]) | none | medium (not reached; classic results, not tested in this review) |
| [4] Lee, Ramakrishnan; [44] Aleiner; [45] Brunthaler; [35], [36] | justification of τφ ≫ τ and parameter ranges | pp. 3, 4, 6 | match | none | medium |
| [46] Shyaga et al. 2025 (self-citation) | support for "multiple quantum-coherent transport channels" (α′ > 1) | p. 5 | matches | none | medium |
| [19], [20], [21]–[23] | support for the BKT mechanism in BSCCO and quasi-2D behaviour | pp. 2, 4 | match | none | medium |
| [54]–[56] | support for device relevance | p. 7 | match | none | low |

Background, low priority, record checked: [9], [10], [11], [12], [13], [14], [15], [16], [18], [40], [42] all match. [3], [17], [50] are books or chapters (not checked). [14] and [15] concern iron-based superconductors and [18] topological-insulator proximity effect; they are cited in sentences about BSCCO and cuprates (pp. 2).

### Incomplete or duplicate citations

- [6] and [7] are the same article (Wang et al., Nano Lett. 22, 792 (2022)); [8] and [43] are the same article (Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980)).
- The paper cites "[27, 28]" for AL and "[29, 30, 31]" for MT and "[32, 33]" for DOS as a group; the specific formulas used (Eqs. 3–5) are phenomenological and trace to none of them individually.
- In Table S1 (SI) works are given only as first author, journal, year (no volume or page), so they cannot be checked from the list.
- Table S1 row 13 dates this work "2025" and gives a thickness "≈ 30 nm".

### Relevant work not cited that a reader would expect

- P. Ao, Comment on "Sign-Reversing Hall Effect in Atomically Thin High-Temperature Bi2.1Sr1.9CaCu2.0O8+δ Superconductors", Phys. Rev. Lett. 124, 249701 (2020), arXiv:1907.09263 (C-011): a published comment on ref. [52], which the paper uses for the Hall sign reversal. The reader expects the contested interpretation of this sign reversal to be mentioned. Opened in this run.
