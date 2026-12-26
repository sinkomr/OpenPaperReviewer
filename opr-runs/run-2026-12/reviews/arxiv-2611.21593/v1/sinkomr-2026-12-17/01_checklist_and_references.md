# Phase 1: Checklist and reference triage

## Part A: Checklist

Standard review: there are no `user` items. Core cards (all seven in `references/checklists/INDEX.md` apply; no core item was dropped). Where a card item has no tier-3 claim to act on it is applied to the tier-2 headline claims instead, and said so.

### Core items

| Id | Question (short) | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a stated location or reason? | C-AVAILABILITY 1 | whole paper; no statement (Q-16) |
| P-2 | Is the analysis code available, or the analysis described precisely enough to rewrite? | C-AVAILABILITY 2 | phase extraction, p. 2; SM p. 2; End Matter C; SM pp. 3-5 |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | dphi_0 (Fig. 3), Delta (SM Fig. S3), eta (Fig. 6), simulated alpha (Fig. 4) |
| P-4 | Are uncertainties carried into derived quantities (corrections, model assumptions)? | C-UNCERTAINTY 2 | tilt correction into dphi_0; phi_0 from the sinusoidal fit |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | perpendicular-field axis and tilt (SM p. 2); current offsets (EM p. 6) |
| P-6 | Is there a comparison in which the effect should be absent, shown to be absent? | C-CONTROLS 1 | phase shift versus H_par (Fig. 2); diode effect (Fig. 6); gate trends |
| P-7 | Were steps taken against expectation effects (ordering, blinding, pre-set analysis)? | C-CONTROLS 2 | fit windows, threshold choice, gate-point selection |
| P-8 | For each headline interpretation, is every ordinary alternative tested by measurement? | C-CONTROLS 3 | interpretation of the phase shift; attribution to alpha |
| P-9 | Is every processing step between raw data and plotted result described? | C-PROCESSING 1 | switching-current boundary detection and sinusoidal fit; H_perp correction; MAR averaging (SM p. 2) |
| P-10 | Is unprocessed data shown or available next to the processed version? | C-PROCESSING 2 | R(I, H_perp) maps vs extracted phi_0 |
| P-11 | Do the features survive reasonable changes to processing parameters? | C-PROCESSING 3 | threshold, fit range, tilt value |
| P-12 | For tier-3 claims is evidence strong enough to exclude ordinary explanations? (no tier-3 claim; applied to tier-2 headline claims) | C-EVIDENCE 1 | headline claims 1-9 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | phase shift (interferometer, diode); alpha role (simulation only) |
| P-14 | Does each conclusion in the abstract and conclusion match a specific result, no more strongly stated? | C-EVIDENCE 3 | Abstract; p. 4 conclusion |
| P-15 | Does any quoted value lie beyond an established limit or far beyond others' values? | C-EVIDENCE 4 | Delta about 110 ueV against bulk Al; eta -21%; dphi_0 above 2 pi |
| P-16 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | dphi_0 text/Fig. 3/Fig. 2c; V_PG in Fig. 1; remanent offsets Fig. 2c vs 5b |
| P-17 | Can quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | eta; flux-quantum period and loop area; Delta from MAR |
| P-18 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 2-5; Fig. S2 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2(a,b) vs Fig. 3 insets; Fig. 1(b,c) |
| P-20 | Is the number of independent samples stated, with unit of replication? | C-STATISTICS 1 | two devices; single sweeps per gate point |
| P-21 | Are conclusions based on effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | gate trends (Fig. 3b weak trend; Fig. S2) |
| P-22 | Are analysis choices (data shown, exclusions, comparisons) disclosed? | C-STATISTICS 3 | choice of V_BG, V_PG points; representative device |
| P-23 | Does scatter fit the measurement noise (neither too large nor too small)? | C-STATISTICS 4 | smoothness of phi_0(H) in Fig. 2c; error bars in Fig. 3 |

### Ad hoc items

Techniques the paper uses: (1) phase-sensitive SQUID interferometry with a reference junction and sinusoidal fit of the switching current; (2) Josephson diode (switching-current nonreciprocity) measurement; (3) multiple-Andreev-reflection (MAR) spectroscopy for the gap; (4) self-consistent Schrodinger-Poisson/BdG electrostatic simulation; (5) a two-mode Rashba nanowire Josephson model; (6) magnetic-field sweeps and history protocols on an EuS shell; (7) dilution-refrigerator transport. Items written for (1), (2), (3), (4) and (5); none for (6) or (7), which are covered by the core cards. Benchmarks named below are works opened in this run unless marked.

| Id | Question | Source | Benchmark | Applies at |
|---|---|---|---|---|
| P-24 | Was the zero-flux (perpendicular-field) offset and the tilt of the in-plane field calibrated with a nonmagnetic interferometer or equivalent, and is its residual uncertainty stated, given that dphi_0 of 2 pi across 80 mT is a 0.46 mT shift? | ad hoc (interferometry) | Razmadze et al., Phys. Rev. B 107, L081301 (2023), arXiv:2204.03202: zero-flux offset "calibrated using the CPR of the loop with two non-magnetic junctions" and a chip-tilt drift noted | Fig. 2; SM p. 2 |
| P-25 | Is the first-harmonic fit offset a faithful measure of the junction's ground-state phase when the target junction has a nonsinusoidal CPR (it shows a 21% diode effect) and I_SW^R/I_SW^T is only about 2? Are A, I_0 and the ratio reported along the sweep? | ad hoc (interferometry) | Reinhardt et al., Nat. Commun. 15, 4413 (2024), arXiv:2308.01061; Maiani et al., Phys. Rev. B 107, 245415 (2023), arXiv:2302.04267 | Fig. 2; p. 2 |
| P-26 | Is the sign of the first-harmonic amplitude tracked so that 0-pi crossings are not absorbed into a "continuous" phase? | ad hoc (interferometry) | Razmadze et al. (as P-24): pi-shifted CPR identified from the sign of the modulation | Fig. 2c; Fig. 5 |
| P-27 | Are non-junction sources of hysteretic flux offset (remanent perpendicular field of the magnet, EuS stray field through the loop, trapped flux in the Al leads) excluded by measurement or by estimate? | ad hoc (interferometry) | Liu et al., Nano Lett. 20, 456 (2020), arXiv:1910.03364 (abstract: stray field lines are ejected along the nanowires); Razmadze et al. | Fig. 2c; Fig. 5 |
| P-28 | For the diode measurement, are instrumental current offsets quantified and the magnetic history and magnetisation sign recorded? | ad hoc (diode) | Telkamp, Zhao, Vaitiekenas, arXiv:2508.12056 (offset of 175 pA identified and subtracted; polarity does not follow the sign of axial magnetisation) | Fig. 6; EM p. 6 |
| P-29 | Does the single-junction nonreciprocity exclude the interferometer route to a diode effect and other extrinsic routes (asymmetric SQUID-like geometry, self-field)? | ad hoc (diode) | Seoane Souto, Leijnse, Schrade, Phys. Rev. Lett. 129, 267702 (2022), arXiv:2205.04469 | p. 3; EM p. 6 |
| P-30 | Is the gap from MAR peaks assigned unambiguously (orders, presence of n = 1, linear scaling over a useful range) and cross-checked by tunnelling? | ad hoc (MAR) | Abay et al., Phys. Rev. B 89, 214508 (2014), SM ref. [1] (C-015; not opened in Phase 1, opened in Phase 7: InAs-wire junctions show subgap steps that are not MAR; the item itself remains my judgement) | SM Figs. S3, S4 |
| P-31 | Does the model give an anomalous phase of the size observed, with parameters of the device, and which exchange-field direction does it need? | ad hoc (model) | Yokoyama, Eto, Nazarov, Phys. Rev. B 89, 195407 (2014), arXiv:1402.0305 (phi_0 requires a Zeeman component along the spin-orbit axis and more than one channel) | Fig. 7; EM pp. 7-8 |
| P-32 | Is the simulated alpha trend robust to the model's assumptions (shell orientation, EuS exchange value, scaling of geometry, surface charge) and compared with measured gate scales? | ad hoc (simulation) | no benchmark for the sensitivity analysis itself (my judgement); method source is Escribano et al., Phys. Rev. B 100, 045301 (2019) (ref. [30], C-016; opened in Phase 7) | Fig. 4; SM pp. 3-5 |

## Part B: Reference triage

Method of the record check. The paper's reference list carries no DOIs. For references 1 to 42 and 46 to 48 I searched Crossref by the printed reference text to obtain a DOI, then ran `scripts/verify_citations.py` on first author, year and title against the Crossref record. References 43 and 44 are arXiv preprints. A "matches" below therefore means that a record with the same first author, year and title exists; it does not mean the work was read. Results (cached pace, `OPR_RECORD_CACHE` set): 46 of 47 match; the lookup for [44] failed with HTTP 429, so I opened its arXiv listing instead (see [44] below). Supplementary-material references [1]-[22] (SM) were not looked up one by one: [4], [5], [14], [17] of the SM duplicate main-text [30], [33], [23], [36] (matched); the others are background sources of simulation parameters and are marked not checked, except that SM [19] was found in Crossref (record exists: Alphenaar et al., Proc. SPIE 7396, 739607, an EuS-coated nanotube paper).

### Detail for references with a role beyond background

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yokoyama, Eto, Nazarov, PRB 89, 195407 | theoretical basis of the SOC + exchange argument for phi_0 | p. 3 (mechanism paragraph) | matches (doi:10.1103/physrevb.89.195407) | none found | high |
| [41] Razmadze et al., PRB 107, L081301 | sole support for "abrupt 0-pi transitions ... discrete magnetic-domain reversals"; comparison benchmark | pp. 1, 2 | matches | none found | high |
| [44] Telkamp, Zhao, Vaitiekenas, arXiv:2508.12056 | source of the offset-correction procedure for the diode data; support for field-free diode behaviour and for noncollinear texture | pp. 1, EM 6, 8 | script lookup failed (HTTP 429); arXiv listing opened: v1 title "Voltage-tunable field-free Josephson diode" = cited title; v2 (23 Nov 2026) retitled "Voltage-tunable Josephson diode at zero applied field" | none seen on the listing | high |
| [47] Seoane Souto, Leijnse, Schrade, PRL 129, 267702 | sole support for the claim that a single-junction diode effect cannot arise from interference of reciprocal junctions | p. 3 | matches | none found | high |
| [21] Reinhardt et al., Nat. Commun. 15, 4413 | support for diode-phi_0 link and for harmonics; interferometer method precedent | pp. 1, 3 | matches | none found | high |
| [46] Maiani et al., PRB 107, 245415 | support (with [21]) for the harmonics requirement | p. 3 | matches | none found | medium |
| [43] Nandi et al., arXiv:2601.22051 | support for the assumed noncollinear EuS texture (needed by the model); 0-pi/domain-dependence | pp. 1, EM 7 | matches (arxiv:2601.22051) | none found | medium |
| [30] Escribano et al., PRB 100, 045301 | method basis of the simulation | p. 3 | matches | none found | medium |
| [37] Escribano et al., PRB 104, L041404 | method basis of the simulation | p. 3 | matches | none found | medium |
| [33] Escribano, Levy Yeyati, Prada, PRR 2, 033264 | basis of the Rashba coupling formula (SM Eq. S3, as SM ref. [5]) | p. 1, SM p. 4 | matches | none found | medium |
| [19] Mayer et al., Nat. Commun. 11, 212 | prior gate-controlled phi_0 through SOC; benchmark for the electrostatic claim | p. 1 | matches | none found | medium |
| [20] Strambini et al., Nat. Nanotechnol. 15, 656 | prior phase battery in a nanowire; benchmark for novelty and "programmable" claims | p. 1 | matches | none found | medium |
| [35] Liu et al., Nano Lett. 20, 456 | support for the statement that stray fields may contribute; EuS exchange | pp. 1, 3 | matches | none found | medium |
| [48] Davydova, Prembabu, Fu, Sci. Adv. 8, eabo0309 | support for orbital contribution (finite-momentum pairing) | p. 3 | matches | a correction is attached to the Crossref record (doi:10.1126/sciadv.adk3281); not opened | medium |
| [39] Vaitiekenas et al., Nat. Phys. 17, 43 | one of two supports for "spin-split superconducting states at zero applied field" | p. 1 | matches | none attached to the record; a Matters Arising on its topological interpretation exists (arXiv:2501.03986, abstract seen) | low |
| [40] Vaitiekenas et al., PRB 105, L041304 | one of two supports for the same | p. 1 | matches | none found | low |
| [42] Zhao et al., PRL 136, 086302 | cited for magnetic-domain-dependent superconductivity | p. 1 | matches | none found | low |

### Background references, low priority

[1] Josephson 1962, [2] Golubov RMP, [3] Buzdin RMP, [4] Bergeret RMP, [5] Linder, [6]-[9] 0-pi junctions, [10], [11] phase-sensitive pi-junction experiments, [12], [13], [15], [16] phi_0 theory, [17] (record carries an erratum, doi:10.1038/nphys3898, not opened), [18] Assouline, [22]-[26] epitaxial InAs/Al junctions, [27]-[29] gate-induced states and hybridisation, [31], [32] Rashba tuning, [34] g factor, [36], [38] EuS hybrid theory. All records match (first author, year, title); no other notices. None carries a mismatch.

### Incomplete or placeholder citations

None. Reference [45] points to the Supplemental Material, which is in the PDF. Refs. [43] and [44] are preprints, not peer-reviewed. The SM reference list has no DOIs and was not checked (see above).

### Relevant uncited work

None named. I do not name work I have not opened.
