# Phase 1: Checklist and reference triage

Paper: arXiv:2611.20170v1 (main text p. 1–15, SI S1–S25). Open questions Q-n are in `00_extraction.md`; headline claims HL-n are listed there.

## Part A: Checklist

There are no user concerns (standard review, automated run). Items come from the seven core cards and from technique-specific ad hoc items.

### Core cards

**C-AVAILABILITY** (applies throughout)

- P-1 (C-AVAILABILITY 1). Are the data behind the headline results (R(T) curves of S1–S3, V–I curves, XRD patterns, RF traces) deposited, or only "available from the corresponding author upon reasonable request"? Applies to: Data availability, p. 12.
- P-2 (C-AVAILABILITY 2). Is the analysis described well enough to repeat it: Jc(T) fit (Eq. S1–S4), Bloch–Grüneisen fit, Le Bail refinements, onset-Tc criteria, RF background subtraction? Applies to: p. 5–7, S3–S4, Fig. 4, S22.

**C-UNCERTAINTY**

- P-3 (C-UNCERTAINTY 1). Does each headline quantity carry an uncertainty and its origin: Tc(onset) = 232 K, Tc(offset) = 175 ± 2 K, Δ(0) = 37 ± 4.5 meV, 2Δ(0)/kTc = 4.9 ± 0.6, λL(0) ≤ 220 ± 20 nm, Bc2(0) = 100–120 T, pressures (±3 GPa)? Applies to: abstract, p. 5–7, Fig. 5.
- P-4 (C-UNCERTAINTY 2). Are uncertainties carried into derived quantities: ξ(0) from Bc2(0), vF from Δ and ξ, Bc1 from λL and ξ, κ, λ from the Bloch–Grüneisen/Allen–Dynes steps, Bp from ΔT? Applies to: p. 5–8, S19.
- P-5 (C-UNCERTAINTY 3). Is the calibration described: pressure scale, thermometer, current source and voltmeter offset, cross-section of the bridge? Applies to: S2–S3, Table S1.

**C-CONTROLS**

- P-6 (C-CONTROLS 1). Is there a control in which the effect should be absent: pure La (or LaH10) made in the same way, an RF run with an empty or non-superconducting cell, a resistive run above Tc with the same current history? Applies to: HL-1, HL-3, HL-6, Fig. 4, S26–S28.
- P-7 (C-CONTROLS 2). Protection against expectation: how were the sample, the Tc criterion and the "best" curve chosen from all DACs and runs? Applies to: Fig. 5a, Table S1.
- P-8 (C-CONTROLS 3). For each headline interpretation, are ordinary alternatives tested by measurement: phase separation into LaH10 + ThHx; granular weak links versus intrinsic Jc; instrumental artefact for the 83 K and 253 K RF features; Ga contamination in DAC SM; heating in the pulsed measurements? Applies to: HL-1, HL-4, HL-7, HL-8.

**C-PROCESSING** (applies: polynomial background subtraction, smoothing, derivative plots, Le Bail fits)

- P-9 (C-PROCESSING 1). Is each processing step described: background polynomials in Fig. 4e, S27a; Savitzky–Golay smoothing in Fig. 4g; offset subtraction of V–I curves; dR/dT; the 2 µV criterion? Applies to: Fig. 4, S3, S22, S24.
- P-10 (C-PROCESSING 2). Are raw data shown next to processed data for the 83 K, 203 K and 253 K features? Applies to: Fig. 4d–g, S27b.
- P-11 (C-PROCESSING 3). Do the claimed features survive other choices of background, smoothing and fit window (Jc(T) range, BG-fit range)? Applies to: Fig. 3d, 4e–g, S22.

**C-EVIDENCE**

- P-12 (C-EVIDENCE 1). For tier-3 claims (the Tc ≈ 2P bound) is the evidence stronger than for a routine claim? Applies to: HL-10, p. 10–11.
- P-13 (C-EVIDENCE 2). Does more than one independent kind of measurement support each headline claim, and are the measurements on the same sample and phase? Applies to: HL-2, HL-3, HL-7, HL-8.
- P-14 (C-EVIDENCE 3). Does each conclusion in the abstract and conclusions trace to a result, with the same scope (for example "stabilizes", "minimally suppressing", "record-high", "in accordance with theoretical calculations")? Applies to: Abstract, p. 11.
- P-15 (C-EVIDENCE 4). Is any value beyond established limits or far beyond other results stated, and accounted for? Here: Tc = 232 K at 134 GPa against the LaH10 values; 2Δ/kTc = 4.9 against H3S; Bc2(0) = 100–120 T; λL(0) and κ from granular Jc. Applies to: Fig. 5c, p. 6–7, S19.

**C-CONSISTENCY**

- P-16 (C-CONSISTENCY 1). Are the same samples and values given everywhere: DAC list, pressures (126/173 vs 128/176 GPa; 70/81 GPa), Tc values (225/228/≈230 K at 173 GPa), cross-section (2×7 vs 1.5×7 µm2), Ga content, Tc used in 2Δ/kTc? Applies to: Table S1, abstract, p. 2–7, S3, S19–S20.
- P-17 (C-CONSISTENCY 2). Can derived numbers be recomputed: ξ from Bc2, vF = πΔξ/ħ, Bc1 (Eq. 2), Carbotte ratio (Eq. 1), Bp, Allen–Dynes inversion, Jc = Ic/area, 2Δ/kTc? Applies to: p. 5–8, S19. (Done in `calc/checks.py` in the work folder; see Phase 3.)
- P-18 (C-CONSISTENCY 3). Do figures show what the text says (for example Fig. 5c "red squares" at 83 K; Fig. 5b mixing 123 and 173 GPa; Fig. 3a at 123 GPa and the "216 K" onset)? Applies to: Figs. 3–5.
- P-19 (C-CONSISTENCY 4). Do separate measurements show different data (Fig. 3c and Fig. S24c show the same V–I data; Fig. 5a and Fig. S21b show overlapping R(T) curves)? Applies to: Figs. 3c/S24c, 5a/S21b. Fig. S24c is introduced as "the same for the range from 90 K to 10 K", i.e. a replot, and the paper does not say that Fig. 3c repeats it.

**C-STATISTICS**

- P-20 (C-STATISTICS 1). Number of independent samples behind each result and the unit of replication (one DAC per pressure? the same DAC at several pressures?). Applies to: Table S1, Fig. 5a, c.
- P-21 (C-STATISTICS 2). Effect sizes with uncertainty, not thresholds: the "20–40 K" gain over (La,Ce)H9–10 and the "minimal" suppression relative to LaH10. Applies to: p. 7, abstract.
- P-22 (C-STATISTICS 3). Are the analysis choices disclosed: which DACs were included, which curves were shown, the selection of "onset" kinks, and the number of failed runs? Applies to: Fig. 5, Table S1.
- P-23 (C-STATISTICS 4). Does scatter fit the measurement: residual-resistance scatter of ±60–100 µΩ against the quoted 15 µΩ; noise in Fig. 4g; the smoothness of Jc(T)? Applies to: Figs. 3a, S21a, 4g.

No core-card item was dropped.

### Techniques the paper uses and ad hoc items

Techniques: (1) laser-heated DAC synthesis with ammonia borane; (2) synchrotron powder XRD with Le Bail refinement; (3) four-probe resistance for Tc, with field dependence; (4) pulsed-current V–I curves and self-field Jc(T) analysis for the gap; (5) contactless RF transmission/reflection and harmonic detection; (6) DFT equations of state and electron–phonon estimates; (7) empirical Tc–P scaling.

Ad hoc items were written for techniques (2)–(5) and (7), where the headline claims depend on them. None was written for (1) or (6).

- P-24 (ad hoc, XRD). A Le Bail fit gives lattice parameters and not composition: is the La:Th content of the cubic and hexagonal phases measured, or only inferred from nominal alloy composition and Vegard-type volumes, and could the volumes distinguish (La,Th)H10 from LaH10 + ThH10 with an uncertain H content? Benchmark: the Le Bail method (A. Le Bail, H. Duroy, J. L. Fourquet, Mater. Res. Bull. 23, 447 (1988), doi:10.1016/0025-5408(88)90019-0) and Vegard's law (L. Denton and N. W. Ashcroft, Phys. Rev. A 43, 3161 (1991), doi:10.1103/PhysRevA.43.3161). Unverified judgement unless the records are opened in Phase 7. Applies to: HL-1, Fig. 1, 5d.
- P-25 (ad hoc, resistive Tc in DACs). Do the transport data meet the usual standard of evidence for hydride superconductivity: zero resistance within the noise floor, field dependence, and the dependence of the claimed Tc on a stated criterion (onset, midpoint, offset), reproduced across samples? Benchmark: M. I. Eremets, V. S. Minkov, A. P. Drozdov, P. P. Kong, V. Ksenofontov, S. I. Shylin, S. L. Bud'ko, R. Prozorov, F. F. Balakirev, D. Sun, S. Mozaffari, L. Balicas, J. Supercond. Nov. Magn. 35, 965 (2022), doi:10.1007/s10948-022-06148-1 (listed in Crossref under "High-Temperature Superconductivity in Hydrides: Experimental Evidence and Details"; the record was found, the content not yet opened). Applies to: HL-2, Fig. 3a–b, 5a.
- P-26 (ad hoc, self-field Jc). The Talantsev–Tallon analysis assumes a homogeneous superconductor with a known cross-section and an intragrain depairing-limited current: are these assumptions satisfied for a granular, multiphase bridge whose geometry is not measured, and is Ic the depairing current and not a thermal or granular limit? Benchmark: E. F. Talantsev and J. L. Tallon, Nat. Commun. 6, 7820 (2015), doi:10.1038/ncomms8820 (ref. [32] of the paper). Applies to: HL-4, Fig. 3c–d, S3.
- P-27 (ad hoc, self-field Jc). Is a single-gap value determined when a two-gap fit is better, and what fixes the uncertainty on Δ(0) given the free parameters (Tc, 2Δ/kTc, a) and the stated degradation of the sample? Benchmark: Talantsev et al., Ann. Phys. 529, 1700197 (2017), doi:10.1002/andp.201700197 (SI ref. [2]). Applies to: HL-4, p. 7, S20.
- P-28 (ad hoc, RF/AC detection). Does the RF method show a superconducting response and not a background artefact: is the signal tied to a Meissner/shielding change, shown with a control run, with sample-specific amplitude and field dependence, and with a signal-to-noise ratio? Benchmark: Y. A. Timofeev, V. V. Struzhkin, R. J. Hemley, H.-k. Mao, E. A. Gregoryanz, Rev. Sci. Instrum. 73, 371 (2002) (ref. [44] of the paper; the paper's own source for the AC method). Unverified judgement unless opened in Phase 7. Applies to: HL-3, HL-7, HL-8, Fig. 4, S26–S28.
- P-29 (ad hoc, Tc–P rule). Is the "Tc ≤ 2P" bound a derived limit or an empirical observation over the data in Fig. 5c, and what data (LaH10, H3S, CaH6, YH6, LaSc2H24) bound it? Benchmark: the paper's own refs. [2, 7, 63] and Fig. 5c. Applies to: HL-10, Eq. 3–4.

## Part B: Reference triage

The paper has 71 references in the main list and 23 in the SI. The record check used `verify_citations.py` on the 27 references that have a DOI or arXiv identifier that could be found (DOIs from Crossref bibliographic search where the paper gives none; the paper's reference entries give no titles), run on 2026-12-19. All 27 records match on first author and year; the titles could not be compared against the reference text because the paper does not print titles. Two further references have no usable bibliographic data (below).

### Triage table

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Drozdov et al., Nature 2019, 569, 528 | benchmark: LaH10 Tc and its pressure dependence | p. 1, 10; Fig. 5c | matches (doi:10.1038/s41586-019-1201-8) | none | high |
| [3] Somayazulu et al., PRL 2019, 122, 027001 | benchmark: LaH10 | p. 1, 3 | matches | none | high |
| [7] Sun et al., Nat. Commun. 2021, 12, 6863 | benchmark: LaH10 Tc(P) data in Fig. 5c | p. 1; Fig. 5c | matches (doi:10.1038/s41467-021-26706-w) | none | high |
| [5] Semenok et al., Mater. Today 2020, 33, 36 | source of numbers: ThH9/ThH10 Tc, ThH10 stabilization pressure | p. 1, 3 | matches | none | high |
| [8] Bi et al., Nat. Commun. 2022, 13, 5952 | comparison: (La,Ce)H9–10 Tc and stabilization | p. 1–2, 7 | matches (title: "(La,Ce)H9") | none | high |
| [9] Chen et al., Nat. Commun. 2023, 14, 2660 | comparison: (La,Ce)H9–10 | p. 1–2, 7 | matches | none | high |
| [14] Song et al., J. Phys. Chem. C 2024, 128, 2656 | basis of the expectation of +20–30 K | p. 2; Fig. S29 discussion | matches (title carries "242 K") | none | high |
| [34] Du et al., Nature 2025, 641, 619 | comparison: H3S gap "≈30 meV" | p. 6, 7 | matches | none | high |
| [32] Talantsev & Tallon, Nat. Commun. 2015, 6, 7820 | basis of a method: self-field Jc(T) analysis | p. 6; Fig. 3d | matches | none | high |
| [26] Wang et al., JACS 2026 | comparison: (La,Ce)4H23 Tc at 67 GPa | p. 5, 9 | matches (doi:10.1021/jacs.6c04117) | none | high |
| [35] Carbotte, Rev. Mod. Phys. 1990 | theoretical basis (Eq. 1) | p. 7 | matches | none | medium |
| [37] Hu, Phys. Rev. B 1972 | theoretical basis (Eq. 2) | p. 7 | matches | none | medium |
| [31] Allen & Dynes, Phys. Rev. B 1975 | basis of a method (λ inversion) | p. 5 | matches | none | medium |
| [39] Minkov et al., Nat. Commun. 2022, 13, 3194 | comparison: large Bc1 | p. 7 | matches | correction (doi:10.1038/s41467-023-40837-2), a further correction (doi:10.1038/s41467-026-73704-x) and an addendum (doi:10.1038/s41467-026-73705-w); reasons not yet read | medium |
| [10] Chen et al., PRL 2021, 127, 117001 | source of a number: CeH9–10 Tc ≈ 115 K | p. 2 | matches | none | medium |
| [66] Gao et al., Nat. Commun. 2025, 16, 8253 | source of a claim: DFT Tc ~ 100 K below 50 GPa | p. 11 | matches | none | medium |
| [48]–[52] RF method (Adv. Sci. 2026; High Press. Res. 2026; Nat. Commun. 2026; Adv. Funct. Mater. 2025; preprint 2025) | basis of a method: RF detection | p. 7–8 | not checked (no DOI in the list; [52] and SI [22] have no venue) | not checked | medium (cannot be deep-dived) |
| [63] Song et al. (2025), no venue | source: LaSc2H24 Tc 270–300 K | p. 10 | not found (no identifier) | — | medium (cannot be deep-dived) |
| [15] Chinese J. High Press. Phys. 2026, 40, 040104 | source of a number: Y-Th-H Tc = 184 K | p. 2; SI [23] | not checked (author names garbled in the list) | — | medium |
| [20, 21] Aslandukova et al. PRB 2023; Sci. Adv. 2024 | basis for assignment of X3H11, hP13, cF80 | p. 4, 8 | [21] matches; [20] not checked | none | medium |
| [24, 25] Talantsev & Chistyakov; Guo et al. (A15 La4H23) | basis: grain size, La4H23 | p. 4 | matches | none | low |
| [36] Talantsev & Chistyakov, SST 2024 | source of a claim: grains < 20–30 nm | p. 7 | not found: no volume or page in the list; the nearest Crossref hit does not match | — | medium (cannot be deep-dived) |
| [40]–[43] demagnetization, Hirsch, Kulić | background/argument | p. 7 | [43] no venue | — | low |
| SI [1] Du et al., PRL 2024, 133, 036002 | background (tunnel spectroscopy of S) | S3 | matches | none | low |
| SI [2], [3] Talantsev et al. | basis of method | S3 | SI [2] matches; SI [3] = main [32] | none | medium |

Background references with matching records and no notices (low priority): [1], [4], [13], [16], [17], [18], [19], [22], [23], [27]–[30], [33], [38], [44]–[47], [53]–[56], [58]–[62], [64], [65], [67]–[71]; of these, [1], [4], [13], [57], [58], [65] were checked by script and match; the rest were not checked because the list gives no DOI. No background reference was found to have a mismatching or missing record.

### Incomplete or placeholder citations

- [43] "M. L. Kulić. (2023)": no venue or identifier.
- [52] "D. V. Semenok, D. Zhou, J. Zhang, T. Helm, Y. Ding, H.-k. Mao, V. V. Struzhkin. (2025)" and the same entry as SI [22] (the RF method reference): no venue.
- [63] "Y. Song, C. Ma, H. Wang, M. Zhou, Y. Qi, W. Cao, S. Li, H. Liu, G. Liu, Y. Ma. (2025)": no venue.
- [11] "S. Chen … J. Am. Chem. Soc. 2024": no volume or page.
- [15], SI [23]: author names given as "S. Xiaoxu, H. A. O. Xiaokuan, N. I. U. Jingyu, G. A. O. Guoying, T. Yongjun" (family and given names run together).
- [36] "E. F. Talantsev, V. Chistyakov, Superconductor Science and Technology 2024": no volume or page.
- Cross-references that do not match: "(Supporting Figure S18)" for the 214 K RF signal (S18 shows XRD); "film of La2Th sample (Figure 5a)" (the film is in Fig. 4a); "Figure 29d" (= Fig. S29d).

### Relevant work not cited

None that could be named with a specific source and reason.

### Reference-based observations to carry into later phases (from the record check and abstracts read in this phase; to be confirmed in Phase 4)

- [14]: the arXiv version (2210.06371) abstract predicts a maximum Tc of 210 K for I4/mmm-La3ThH40 at 200 GPa, and the published record's title carries "242 K". The paper's sentence says the prediction is "above 210 K in the same pressure range of around 1 Mbar".
- [34]: the abstract gives gap values 2Δ ≈ 60 meV (H3S) and 44 meV (D3S), i.e. Δ ≈ 30 meV for H3S, which matches the paper's "≈30 meV".
- [8], [9]: the abstract of [8] gives Tc = 148–178 K for (La,Ce)H9 at 97–172 GPa; the abstract of [9] gives 176 K at 100 GPa for hcp-(La,Ce)H9–10 synthesised at 113 GPa. The paper's "maximum Tc of 180–190 K at 95–130 GPa" is not in either abstract.
- [26]: the abstract gives Tc = 78 K at 89 GPa and a minimum synthesis pressure of 67 GPa; the paper's comparison value of "68 K at 67 GPa" is not in the abstract.
- [5]: the arXiv abstract gives 146 K for ThH9, 159–161 K for ThH10 at 170–175 GPa, and a stabilization pressure of 85 GPa for fcc-ThH10; the paper says ThH9 is 143 K.
