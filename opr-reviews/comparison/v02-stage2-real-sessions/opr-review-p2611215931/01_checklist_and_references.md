# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven in `references/checklists/INDEX.md` apply to an empirical paper). Dropped as not applicable: C-CONTROLS item 2 (randomised allocation and blinding), because the paper is a physical measurement on fabricated devices with no allocation of subjects. C-STATISTICS item 1 is kept but read as "how many devices and how many repeated sweeps".

Techniques the paper uses: (i) a superconducting interferometer (asymmetric SQUID) for the current-phase offset φ0; (ii) switching-current measurement of a Josephson diode effect; (iii) self-consistent Schrödinger–Poisson plus BdG simulation of the cross-section, and a two-mode Rashba junction model; (iv) multiple-Andreev-reflection analysis for the gap; (v) epitaxial growth, shadow-free selective etching and gating of hybrid nanowires. Ad hoc items were written for (i), (ii), (iii) and (iv); (v) is routine fabrication that no headline claim leans on beyond what the core cards cover.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2, 3, 5, 6 available and is there a statement saying where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available, or is the phase extraction, cross-talk correction and simulation described well enough to repeat? | C-AVAILABILITY 2 | Fig. 2, Fig. 3, SM p. 1, Fig. 4, Fig. 7 |
| P-3 | Does each headline quantity carry an uncertainty and a stated way of obtaining it (φ0 in Fig. 2c, δφ0, Δ, η, simulated α)? | C-UNCERTAINTY 1 | Figs. 2c, 3, 6, S3 |
| P-4 | Are uncertainties carried through into derived quantities (δφ0 from two φ0 values, the cross-talk correction, the detection threshold)? | C-UNCERTAINTY 2 | Fig. 3 caption, p. 3 |
| P-5 | Is the calibration of the field axes (H∥ alignment, H⊥ scale, cross-talk) described? | C-UNCERTAINTY 3 | p. 3, SM p. 1 |
| P-6 | Is there a control in which the claimed phase shift should be absent (nonmagnetic target, depleted target, zero-EuS device) and is it shown to be absent? | C-CONTROLS 1 | Fig. 2, Fig. 3 |
| P-7 | Is each ordinary alternative to the Rashba interpretation tested by a measurement and not only argued (exchange field, Δ, hybridisation, subband occupation, transparency, flux offsets)? | C-CONTROLS 3 | pp. 3–4, SM p. 4 |
| P-8 | Is every processing step between the raw interference data and the plotted φ0 described (cross-talk correction, switching-current threshold, fit window, unwrapping)? | C-PROCESSING 1 | Fig. 2, Fig. 3, SM p. 1 |
| P-9 | Are unprocessed interference maps shown or available alongside the extracted phases? | C-PROCESSING 2 | Fig. 2a, 2b, Fig. 3 insets |
| P-10 | Do the phase trends survive reasonable changes of threshold, fit range and correction angle? | C-PROCESSING 3 | Fig. 2c, Fig. 3 |
| P-11 | Is the evidence for the tier-3 interpretation (central role of Rashba coupling) stronger than a routine correlation would be? | C-EVIDENCE 1 | pp. 3–4 |
| P-12 | Does more than one independent measurement support each headline claim (device count, gate dependence from independent scans, a second technique)? | C-EVIDENCE 2 | Fig. 2, Fig. 3, SM p. 2 |
| P-13 | Does each abstract and conclusion sentence correspond to a specific result stated no more strongly than that result? | C-EVIDENCE 3 | Abstract, p. 4 |
| P-14 | Does any quoted value lie beyond an established limit or far beyond others' values (δφ0 up to about 2.3π, a gap near half the bulk value, η = −21%)? | C-EVIDENCE 4 | Fig. 3, p. 2, Fig. 6 |
| P-15 | Does each quantity keep the same value across abstract, text, captions and SM (gate voltages, δφ0 at V_BG = 10 V, gap, fields)? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed (η from I⁺, I⁻; loop area from δH⊥; Δ from the MAR peaks)? | C-CONSISTENCY 2 | Fig. 6, p. 2, Fig. S3 |
| P-17 | Does each figure show what the text says, with labelled axes and units (Fig. 3b truncated axis, Fig. S2 axes)? | C-CONSISTENCY 3 | Figs. 3, S2, 4 |
| P-18 | Where panels are presented as separate measurements (device 1 vs device 2; Fig. 2a/b; Fig. 3a insets), do they show different data? | C-CONSISTENCY 4 | Figs. 2, 3, S2 |
| P-19 | Is the number of independent devices and repeated sweeps stated and adequate for the claims about gate dependence and reproducibility? | C-STATISTICS 1 | pp. 2–3, SM p. 2 |
| P-20 | Are effect sizes given with uncertainties, in particular the V_PG trend of δφ0 (about 0.2π across 10 V) against its error bars? | C-STATISTICS 2 | Fig. 3b |
| P-21 | Are analysis choices (which sweeps, which gate points, compensation of the target gate, exclusion of V_BG < −7 V) disclosed? | C-STATISTICS 3 | p. 3 |
| P-22 | Is the scatter of φ0 and of the histograms consistent with the stated uncertainties (no smoother than noise allows)? | C-STATISTICS 4 | Fig. 2c, Fig. 3, Fig. 6b |
| P-23 | ad hoc: Is the interferometer phase checked against a nonmagnetic control junction over the same H∥ range, so that a flux or field artefact would show up as a nonzero phase shift? Benchmark: Reinhardt et al. 2024 (gate-controlled interferometry of the anomalous phase) [C-002] and Mayer et al. 2020 [C-012]. | ad hoc | Fig. 2, SM p. 1 |
| P-24 | ad hoc: Is the geometric cross-talk between H∥ and the loop flux determined with an uncertainty small compared with the effect (about 19 rad of cross-talk over 80 mT at 1° misalignment against a 2π signal)? Benchmark: same two sources. | ad hoc | p. 3, SM p. 1 |
| P-25 | ad hoc: Is the extracted phase the φ0 of the current-phase relation when the relation is nonsinusoidal (which harmonic, which current polarity, I⁺ or I⁻)? Benchmark: Golubov et al. 2004 (current-phase relations) [C-011] and Reinhardt et al. 2024 [C-002]. | ad hoc | p. 2, Fig. 6 |
| P-26 | ad hoc: Is the asymmetry condition I_SW^R ≫ I_SW^T quantified, and is the reference junction's own phase held fixed while the target gate is varied? Benchmark: Mayer et al. 2020 [C-012] (who set the junction currents to I_c1 ≈ 4 I_c2). | ad hoc | pp. 2–3, Fig. 3 |
| P-27 | ad hoc: Is the flux from the magnetised EuS and from H∥ through the loop estimated and separated from φ0? Benchmark: Liu et al. 2020 (stray field and exchange field in InAs/EuS/Al). | ad hoc | p. 3 |
| P-28 | ad hoc: Is the diode efficiency measured with offset correction, repeated sweeps and a stated uncertainty method? Benchmark: Telkamp et al. (the paper's own Ref. [44]). | ad hoc | Fig. 6, p. 6 |
| P-29 | ad hoc: Is the diode effect shown to come from the target junction alone (reference junction fully pinched off, its supercurrent bounded)? Benchmark: Seoane Souto et al. 2022. | ad hoc | p. 3, p. 6 |
| P-30 | ad hoc: Is the link between the diode effect and φ0 shown by a measurement (current-phase relation, higher harmonics) and not only by citation? Benchmark: Reinhardt et al. 2024; Maiani et al. 2023. | ad hoc | pp. 3–4 |
| P-31 | ad hoc: Is the electrostatic simulation validated against a measurable quantity, and are simulated and measured gate scales mapped? Benchmark: Escribano et al. 2019 (the method) [C-131] and Antipov et al. 2018 [C-013]. | ad hoc | Fig. 4, SM pp. 3–5 |
| P-32 | ad hoc: Does the simulated quantity (α in the proximitized leads, exchange along x) correspond to what the mechanism requires (junction region, exchange component along the spin–orbit axis)? Benchmark: Yokoyama et al. 2014. | ad hoc | pp. 3–4, p. 7, SM Eq. (S1) |
| P-33 | ad hoc: Are the gate dependences of the other parameters in the mechanism (h_ex, Δ, subband count, lead–weak-link mismatch) shown to be unable to account for the measured trend? Benchmark: Yokoyama et al. 2014; Fig. 7 of the paper. | ad hoc | SM Fig. S5, p. 8 |
| P-34 | ad hoc: Is the MAR order assignment unambiguous, and is Δ cross-checked independently? Benchmark: Octavio, Tinkham, Blonder, Klapwijk, Phys. Rev. B 27, 6739 (1983) [C-014]. | ad hoc | Fig. S3, Fig. S4 |

Ad hoc benchmarks marked "the paper's own" or taken from its reference list are used as standard-practice anchors only; whether they are verified is settled in Phase 7. P-34's benchmark (Octavio et al.) was cited in Phase 1 from recollection of the standard reference; Phase 7 opened its abstract only [C-014], which describes subharmonic gap structure in constriction I–V characteristics, so the benchmark is confirmed as a record and as a topic but its full text was not read.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on all 47 references that have a journal reference or arXiv identifier, after finding each DOI through a Crossref bibliographic search (the paper prints no DOIs). All 47 records match on first author, year and title, with two exceptions noted below. A DOI found this way identifies the record only; it does not show that the source supports the statement it is cited for.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yokoyama, Eto, Nazarov, PRB 89, 195407 | theoretical basis of the mechanism (spin–orbit axis and exchange field give φ0) | p. 3, text before "Orbital effects"; claim on the mechanism | matches | none found | high |
| [21] Reinhardt et al., Nat. Commun. 15, 4413 | one of several supports for the diode–φ0 link; benchmark for the gate-controlled interferometer method | p. 1; p. 3 ("closely linked") | matches | none found | high |
| [46] Maiani et al., PRB 107, 245415 | support for "higher harmonics ... additional ingredient required for the diode effect" and for EuS nonsinusoidal CPR | p. 3 | matches | none found | high |
| [47] Seoane Souto, Leijnse, Schrade, PRL 129, 267702 | sole support for "cannot arise from interference between two individually reciprocal junctions" | p. 3 | matches | none found | high |
| [41] Razmadze et al., PRB 107, L081301 | sole comparison for "abrupt 0–π transitions ... discrete magnetic-domain reversals" (novelty claim) | p. 1; p. 2 | matches | none found | high |
| [44] Telkamp, Zhao, Vaitiekėnas, arXiv:2508.12056 | procedure for offset correction of the diode data; noncollinear EuS magnetisation source; field-free diode | p. 1; End Matter; p. 7 | matches on author and year; the record's current title ("Voltage-tunable Josephson diode at zero applied field") differs from the cited title ("Voltage-tunable field-free Josephson diode"), updated 2026-11-23, so presumably a later version | none found | high |
| [43] Nandi et al., arXiv:2601.22051 | source for "local noncollinearity of the EuS magnetization" that the effective model requires | p. 1 (magnetic texture); p. 7 | matches | none found | high |
| [35] Liu et al., Nano Lett. 20, 456 | stray field and exchange field in InAs/EuS/Al; "Orbital effects arising from stray magnetic fields may also contribute to the phase shift" | p. 1; p. 3 | matches (record year 2019 online / 2020 print) | none found | medium |
| [37] Escribano et al., PRB 104, L041404; [30] Escribano et al., PRB 100, 045301 | basis of the simulation method | p. 3 | match | none found | medium |
| [33] Escribano et al., PRR 2, 033264 | source of the Rashba formula Eq. (S3) (SM [5]) | SM p. 3 | matches | none found | medium |
| [20] Strambini et al., Nat. Nanotechnol. 15, 656 | "Josephson phase battery" concept | p. 1 | matches | none found | medium |
| [42] Zhao et al., PRL 136, 086302 | spin-split superconductivity in SOC hybrid nanowires with EuS barriers; 0–π switching | p. 1 | matches | none found | medium |
| [19] Mayer et al., Nat. Commun. 11, 212 | gate-controlled anomalous phase shift in Al/InAs junctions (precedent for method) | p. 1 | matches | none found | medium |
| [48] Davydova, Prembabu, Fu, Sci. Adv. 8, eabo0309 | orbital contributions to φ0 and diode | p. 3 | matches | a correction exists (doi:10.1126/sciadv.adk3281, 2023); its content was not read, and nothing the paper relies on is known to depend on it | low |
| Background (low priority): [1]–[13], [15], [16], [18], [22]–[29], [31], [32], [34], [36], [38]–[40] | background, benchmarks for materials and gating | introduction | all match | [17] Szombati has an erratum (doi:10.1038/nphys3898), background only | low |
| SM refs SM[1]–SM[22] | parameters and background for the simulation and MAR | SM | not checked individually (no identifiers printed; they are parameter sources and background) | not checked | low |

Incomplete or placeholder citations: none found. Supplementary Material is cited as [45].

Relevant work not cited that a reader would expect, only where I can name a specific source: Octavio, Tinkham, Blonder and Klapwijk, "Subharmonic energy-gap structure in superconducting constrictions", Phys. Rev. B 27, 6739 (1983), the standard analysis behind the MAR assignment in SM p. 2 (abstract opened in Phase 7 [C-014]). No other specific omission was identified.
