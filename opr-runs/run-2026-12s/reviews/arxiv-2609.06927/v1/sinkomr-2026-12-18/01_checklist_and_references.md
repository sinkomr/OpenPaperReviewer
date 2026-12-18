# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper's headline rests on: (1) absolute photoluminescence quantum yield of interlayer emission, with a monolayer reference; (2) assignment of a broad 1.45 eV band to interlayer excitons (PL, PLE, power dependence, TRPL, transient absorption); (3) an "effective radiative efficiency ratio" between two interlayer excitons in a trilayer; (4) a temperature-dependent linewidth model for the Huang–Rhys factor; (5) density-functional and restricted open-shell Kohn–Sham (ROKS) calculations of band alignment and of an excitonic polaron. Ad hoc items were written for techniques 1, 2, 4 and 5 (technique 3 is covered by the PLQY items and by C-UNCERTAINTY).

No user concerns (standard review, run not interactive).

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available with an identifier, or is a reason for not sharing given? | C-AVAILABILITY 1 | Data availability statement, p. 11; Figs. 2f, 3e, 4b |
| P-2 | Is the analysis described precisely enough to repeat (PLQY, efficiency ratio, linewidth fit, ROKS)? | C-AVAILABILITY 2 | Supp. Notes 2 to 4 (not supplied); Methods p. 8 |
| P-3 | Does each headline quantity (PLQY, ratio ≈ 300, S, E_st, E_d, ħω, lifetimes) carry an uncertainty with its source stated? | C-UNCERTAINTY 1 | Figs. 2c, e, f, 3d, e, 4b |
| P-4 | Are uncertainties propagated into derived quantities (PLQY from counts, absorption and collection; the ratio; S from the fit)? | C-UNCERTAINTY 2 | Pp. 4 to 6 |
| P-5 | Is the calibration of the PL measurement (collection efficiency, power at the sample, wavelength response) described? | C-UNCERTAINTY 3 | Author contributions p. 11; Supp. Note 2 |
| P-6 | Is there a control in which each claimed effect should be absent (PEA alone under 633 nm in TA; monolayer in the same optical environment for PLQY; WSe2/MoSe2 reference prepared in the same way)? | C-CONTROLS 1 | Figs. 1f, 2a, 2d |
| P-7 | Were randomization, blinding or a fixed analysis protocol used, or is that stated? (Selection of "representative" devices and spectra.) | C-CONTROLS 2 | Figs. 2a, 2d, 4a |
| P-8 | For the interpretation (self-trapping), is each ordinary alternative tested by a measurement, not only argued against? | C-CONTROLS 3 | Pp. 5 to 6 |
| P-9 | Is each step of processing described (Voigt fits, background, PLQY conversion, linewidth extraction) and are raw and processed spectra shown? | C-PROCESSING 1, 2 | Figs. 2, 3e, 4; Fig. S9 |
| P-10 | Do the key features survive reasonable changes to fits and corrections (single-peak fit of the IX band, fit window 80 to 180 K)? | C-PROCESSING 3 | Figs. 2d, e; 3e |
| P-11 | Is the strength of the evidence for the tier-3 claims (PLQY of 35%, 60%, two orders of magnitude, self-trapping) larger than for routine results? | C-EVIDENCE 1 | Abstract |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Self-trapping; momentum relaxation |
| P-13 | Does each conclusion in the abstract and discussion correspond to a specific result, stated no more strongly than it? | C-EVIDENCE 3 | Abstract; pp. 7 |
| P-14 | Does any value lie beyond established limits or far beyond the best values reported by others, and is it discussed? (IX PLQY of 35 to 65%; S = 18.) | C-EVIDENCE 4 | Figs. 2f, 3d, e |
| P-15 | Are the same samples and the same values given everywhere (abstract, text, captions, figures)? | C-CONSISTENCY 1 | Throughout |
| P-16 | Can the quoted numbers be recomputed from the values given (ratios, S·ħω, PLQY ratios, powers)? | C-CONSISTENCY 2 | Pp. 4 to 6 |
| P-17 | Does each figure show what the text says, with axes, units and legends that allow checking? | C-CONSISTENCY 3 | Figs. 1f, 3d, 4a |
| P-18 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 2a, 2d, 4a |
| P-19 | Is the number of independent samples behind each result stated, and what counts as one? | C-STATISTICS 1 | Figs. 2f, 3e, 4b |
| P-20 | Are effect sizes given with uncertainties, not only means? | C-STATISTICS 2 | Fig. 2f |
| P-21 | Are selection and exclusion rules for devices and spectra disclosed? | C-STATISTICS 3 | Fig. 2f (9 of 27 WSe2/MoSe2) |
| P-22 | Is the scatter in the data what the measurement allows? | C-STATISTICS 4 | Figs. 2f, 3e |

Dropped core items: none; every card applies.

### Ad hoc items

| Id | Technique | Question | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Absolute PLQY of a layered sample | Is the PLQY the ratio of emitted to absorbed photons, with absorption and outcoupling computed for the actual layer stack (substrate, 65 nm perovskite) and the same procedure applied to the monolayer reference? | C-006 (Amani 2015), C-010 (Lien 2019) | Fig. 2c, f; Note 2 |
| P-24 | Absolute PLQY | Is the PLQY quoted at a stated, low and comparable excitation density for IX and for the reference, and does the reference's doping state (trion fraction) match? | C-010 | Fig. 2c; Fig. 2a (X− peak) |
| P-25 | IX assignment | Is the band tied to an interlayer origin by more than one tool (PLE with both layers, gate or field tuning of the energy, dipole blueshift, long lifetime) and are defect or donor–acceptor emission excluded? | C-009 (Rivera 2015), C-004 (Chen 2020) | Fig. 1d, e; Fig. S2, S3 |
| P-26 | Linewidth analysis of S | Does the temperature-dependent linewidth fit include an inhomogeneous term, span temperatures well below ħω/k_B, report uncertainty on both S and ħω, and agree with an independent S (phonon replicas, Stokes shift)? | C-011 (Rudin 1990, unverified judgement) | Fig. 3e |
| P-27 | Self-trapping | Is the calculated emission energy from the relaxed configuration compared with the measured peak, and is the localization tested for supercell size? | C-012 (Kowalczyk 2013), C-007 (Luo 2018) | Fig. 3c, d; p. 8 |
| P-28 | Transient absorption | Is the PEA bleach under sub-gap pump shown with amplitude and noise, with PEA alone as control and the pump fluence stated? | C-008 (Soni 2024) | Fig. 1f, g |

Items P-23 to P-28 are marked benchmark-verified where the benchmark was opened (access in `citations.json`); P-26 rests on an unverified judgement (the Rudin record was confirmed, its content was not opened).

## Part B: Reference triage

Record check: lookups of all 42 references through `verify_citations.py` (Crossref) on 2026-12-18, run on identifiers found by title search; a first-author, year and title comparison was made. The DOIs themselves are not in the paper's list; they were found by a Crossref title query and confirmed to return the cited work. One notice was found (ref. 11).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 Chen 2020 | Sole support for the IX assignment of the band ("according to previous reports") and for twist-angle independence | p. 2, p. 3 | matches (doi:10.1021/acsnano.0c03624) | none found | high |
| 36 Soubelet 2025 | Benchmark for S of IX in MoSe2/WSe2 ("S = 0.4 ... consistent with previously reported values") | p. 6 | matches (doi:10.1038/s41467-025-64176-6) | none found | high |
| 35 Lin 2024 | Same | p. 6 | matches (doi:10.1038/s41565-023-01544-7) | none found | high |
| 28 Roux 2025 | Support that self-trapped excitons give efficient broadband emission "even in systems where conventional excitonic transitions are optically forbidden" | p. 5 | matches (doi:10.1103/PhysRevX.15.021067) | none found | high |
| 29 Luo 2018 | Source of the linewidth equation; STE brightening | pp. 5, 6 | matches (doi:10.1038/s41586-018-0691-0) | none found | high |
| 31 Holonyak 1973 | Sole support for "strong delocalization of the wavefunction in momentum-space" on real-space localization | p. 6 | matches (doi:10.1063/1.1662189) | none found | high |
| 21 Amani 2015, 22 Mohamed 2018 | Support for monolayer MoSe2 PLQY below 1% | p. 4 | match | none found | high (monolayer PLQY is the denominator of a headline ratio) |
| 37 Li 2021 | Assignment of 91 cm⁻¹ to the out-of-plane Pb–I stretching mode | p. 6 | matches (doi:10.3788/col202119.103001) | none found | high |
| 32 Kowalczyk 2013 | Basis of the ROKS calculation | p. 6 | matches (doi:10.1063/1.4801790) | none found | high |
| 15 Yao 2022 | IX in TMD/2D perovskite; tuning; diffusion | p. 2 | matches | none found | medium |
| 20 Soni 2024 | Hole transfer in perovskite/TMD (TA) | p. 4 | matches | none found | medium |
| 6 Rivera 2015 | IX signatures (resonances in both layers) | p. 3 | matches | none found | medium |
| 19 Sun 2022 | Dipole blueshift | p. 3 | matches | none found | medium |
| 17 Xu 2019 | Huang–Rhys factor | pp. 3, 6 | matches | none found | medium |
| 18 Blancon 2020 | Soft lattice of 2D perovskites | pp. 3, 5, 6 | matches | none found | medium |
| 30 Stroyuk 2024, 34 Li 2019, 33 Huang & Rhys 1950, 26 Toyozawa 1981, 27 Williams & Song 1990 | Self-trapping background | p. 5, p. 6 | match | none found | medium |
| 16 Yang 2023, 7 Jiang 2018, 8 Ross 2017, 9 Yu 2018, 10 Tebyetekerwa 2021, 12 Nayak 2017, 24 Seyler 2019, 25 Barré 2022, 23 Tan 2022, 39 Li 2020 | Supports for intro statements, IX in TMD/TMD, device-making | pp. 2 to 4, p. 8 | match | none found | low |

Background (low priority), all records match except as noted: refs. 1 to 5, 11, 13, 38, 40 to 42. Ref. 11 (Jin 2019, Nature) carries a publisher correction (doi:10.1038/s41586-019-1206-3), cited only as background for hBN encapsulation; it affects no claim. Ref. 1 and ref. 12/13/21 returned "title not found in the reference text" because the paper gives no full title in the form compared; checked by hand: matches. Refs. 2, 3, 4 and 38: not used for any claim.

Incomplete citations: none. Every in-text number has an entry.

Work not cited that a reader would expect:
- A source on how emission angle and substrate affect PLQY of dipole emitters in layered stacks (the PLQY is an absolute quantity at an out-of-plane-dipole transition); C-010 (Lien 2019) is a methodological benchmark, not a specific rebuttal. No specific uncited result is claimed.
- The paper does not cite or compare with the IX lifetimes and PLQYs reported for hBN-encapsulated, annealed MoSe2/WSe2 devices. No specific source was opened for this; it is noted as a gap, not as a finding.

## Reading list for Phase 4 (fixed after Phase 2)

14, 36, 35, 28, 29, 31, 21, 22, 37, 32, and 15 (added by the registry: its reported diffusion coefficient bears on the self-trapping claim). Access reached in this run is recorded in the deep-dive files; refs. 22 and 37 could only be reached at the record level (publisher pages return 403 through the proxy and no abstract is available), and are recorded as unverified; ref. 31 was later reached at abstract level through its Crossref record (Phase 7).
