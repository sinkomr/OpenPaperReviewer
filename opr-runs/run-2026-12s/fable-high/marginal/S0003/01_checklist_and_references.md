# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: micro-photoluminescence with an absolute quantum-yield calibration; photoluminescence excitation; time-resolved PL (TCSPC); femtosecond transient absorption; temperature-dependent linewidth analysis with a one-mode Huang–Rhys model; density-functional band structure of a heterostructure supercell; excited-state (ROKS) configuration-coordinate calculation.

Ad hoc items were written for the four that carry the headline: the absolute quantum yield (P-22, P-23), the identification of self-trapped excitons (P-24, P-25), the Huang–Rhys analysis and its comparison with the calculation (P-26, P-27), and transient absorption with a sub-gap pump (P-28). None was written for PLE, TCSPC or the ground-state DFT, which are used routinely here.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | Data availability statement, p. 11 |
| P-2 | Is the analysis (PLQY calculation, efficiency-ratio model, fits, calculations) described well enough to repeat? | C-AVAILABILITY 2 | pp. 4–6; Methods p. 8 |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | PLQYs (Fig. 2c, 2f, 4b); ratio (Fig. 2e); S and ħω (Fig. 3e); lifetimes (Fig. 1e, 1g) |
| P-4 | Are uncertainties carried through to derived quantities, including calibration and model assumptions? | C-UNCERTAINTY 2 | PLQY (absorption, collection, spectral response); efficiency ratio |
| P-5 | Is the calibration of the PL system described? | C-UNCERTAINTY 3 | pp. 4–5; Methods p. 8 |
| P-6 | Is there a control in which the effect should be absent, and is it shown absent? | C-CONTROLS 1 | PEA alone under 633 nm (PL and TA); reference WSe2/MoSe2 devices |
| P-7 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | Interlayer assignment; self-trapping; hole transfer; dipolar blueshift |
| P-8 | Is every step between raw counts and the plotted quantity described? | C-PROCESSING 1 | PLQY; Voigt fits; efficiency ratio |
| P-9 | Are unprocessed data shown beside processed ones for the headline results? | C-PROCESSING 2 | Fig. 2a, 2d, 4a (spectra) against Fig. 2c, 2e, 2f, 4b |
| P-10 | Do the results survive reasonable changes to processing or fitting choices? | C-PROCESSING 3 | Linewidth fit (Fig. 3e); efficiency-ratio model |
| P-11 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | PLQY of 35 %; two-orders ratio; self-trapping mechanism |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-13 | Does each conclusion in the abstract and discussion match a result, with the same scope and conditions? | C-EVIDENCE 3 | Abstract; Discussion p. 7 |
| P-14 | Does any value lie far beyond the best reported elsewhere, and is that addressed? | C-EVIDENCE 4 | PLQY of an interlayer exciton |
| P-15 | Are samples, values and conditions the same wherever they appear? | C-CONSISTENCY 1 | Excitation wavelength in Fig. 4; linewidths in Fig. 2d and 3e; S in Fig. 3d and 3e |
| P-16 | Can quoted statistics and ratios be recomputed from the values given? | C-CONSISTENCY 2 | Means, counts and ratios of Fig. 2f; "50 times"; "two orders" |
| P-17 | Does each figure show what the text says, readably? | C-CONSISTENCY 3 | Fig. 1b, 1c, 1f, 2d, 3c, 4a |
| P-18 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Spectra of Fig. 1d, 2a, 2d, 4a |
| P-19 | Is the number of independent samples stated for each result, and how samples were chosen or excluded? | C-STATISTICS 1 and 3 | Fig. 2f (34, 27 and unstated n); Fig. 4 (one each) |
| P-20 | Are exclusions and the choice of data shown disclosed? | C-STATISTICS 3 | Nine of 27 WSe2/MoSe2 devices; "typical" fits |
| P-21 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Device-to-device spread in Fig. 2f; smoothness of Fig. 2c, 2e |
| P-22 | Is the absorbed (not incident) power determined for each optical stack, given that thin-film interference changes absorption and out-coupling of a monolayer by large factors? Benchmark: Lien et al. 2015 [C-015]; index of (PEA)2PbI4 from Steger et al. 2022 [C-016]. | ad hoc (quantum yield) | MoSe2 on SiO2/Si against MoSe2 on a ~65 nm perovskite flake; Fig. 2, Fig. 4 |
| P-23 | Is the absolute yield traced to a calibrated reference, and stated with the temperature and pump level at which it holds? Benchmark: de Mello et al. 1997 [C-013]; Amani et al. 2015 [C-007]. | ad hoc (quantum yield) | Abstract; Fig. 2c, 2f, 4b |
| P-24 | Is broad sub-gap emission distinguished from emission through in-gap (extrinsic) states by a test that separates them? Benchmark: Kahmann et al. 2020 [C-001]. | ad hoc (self-trapping) | pp. 3, 5–7 |
| P-25 | Is the dependence of intensity and lifetime on excitation power used to separate excitonic emission from saturable states? Benchmark: Smith and Karunadasa 2018 [C-017]. | ad hoc (self-trapping) | Fig. 2c; Fig. S3, S8 |
| P-26 | Are the calculated and fitted Huang–Rhys factors compared together with the relaxation energy and effective phonon energy that define them (S = ΔE/ħΩ)? Benchmark: Alkauskas et al. 2012 [C-004]. | ad hoc (Huang–Rhys analysis) | Fig. 3d, 3e; p. 6 |
| P-27 | Is the linewidth fit made over a temperature range and with a model (inhomogeneous term, parameter correlation) that fixes S and ħω separately? Benchmark: Luo et al. 2018 [C-009], reached only in part; otherwise unverified judgement. | ad hoc (Huang–Rhys analysis) | Fig. 3e |
| P-28 | For a femtosecond pump below the perovskite exciton, are coherent effects (optical Stark shift, two-photon absorption) excluded by showing the signal beyond pump–probe overlap and on the perovskite alone? Benchmark: Giovanni et al. 2016 [C-014]. | ad hoc (transient absorption) | Fig. 1f; p. 3 |

Dropped from the core cards: C-CONTROLS 2 (randomisation and blinding) and C-STATISTICS 2 (effect sizes against significance thresholds). The paper makes no significance tests, and allocation or blinding has no clear meaning for these device measurements; how devices were selected is covered by P-19 and P-20.

## Part B: Reference triage

Record check: all 42 references were looked up by DOI with `verify_citations.py`; all 42 records match (first author, year and title or venue). DOIs were found through Crossref from the reference text, since the paper gives none.

Notices: one. Reference [11] (Jin et al., Nature 2019) carries a publisher correction (doi:10.1038/s41586-019-1206-3). It is cited as background for material choice and encapsulation, and no claim leans on it.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Chen et al., ACS Nano 2020 | Sole outside support for assigning the 1.45 eV band to an interlayer exciton; source of "regardless of the twist-angle" | pp. 2, 3 | matches | none | high |
| [29] Luo et al., Nature 2018 | Basis of the method: the linewidth equation used to extract S | p. 6 | matches | none | high |
| [36] Soubelet et al., Nat. Commun. 2025 | Comparison: "previously reported values" of S for WSe2/MoSe2 | p. 6 | matches | none | high |
| [35] Lin et al., Nat. Nanotechnol. 2024 | Comparison: same sentence as [36] | p. 6 | matches | none | high |
| [37] Li et al., Chin. Opt. Lett. 2021 | Sole support for assigning 91 cm⁻¹ to a Pb–I stretching mode | p. 6 | matches | none | high |
| [21] Amani et al., Science 2015 | Benchmark for the monolayer yield | p. 4 | matches | none | medium |
| [22] Mohamed et al., Appl. Phys. Express 2018 | Benchmark for the monolayer yield | p. 4 | matches (online 2017, volume year 2018) | none | medium |
| [25] Barré et al., Science 2022 | Support for assigning the 1.38 eV peak to a momentum-direct interlayer exciton | p. 4 | matches | none | medium |
| [24] Seyler et al., Nature 2019 | Same assignment | pp. 4 | matches | none | medium |
| [34] Li et al., J. Phys. Chem. Lett. 2019 | Sole support for "this Huang–Rhys factor is favorable" | p. 6 | matches | none | medium |
| [28] Roux et al., Phys. Rev. X 2025 | Sole support for efficient self-trapped emission where transitions are forbidden | p. 5 | matches | none | medium |
| [26] Toyozawa 1981; [27] Williams and Song 1990 | Theoretical basis of exciton self-trapping | p. 5 | match | none | medium |
| [32] Kowalczyk et al., J. Chem. Phys. 2013 | Basis of the excited-state method (ROKS) | p. 6 | matches | none | medium |
| [8] Ross et al., Nano Lett. 2017; [9] Yu et al., 2D Mater. 2018 | Source of "two orders of magnitude" lower oscillator strength | p. 2 | match | none | medium |
| [7] Jiang et al., Nat. Commun. 2018 | "Typical" interlayer lifetimes | pp. 2, 3 | matches | none | low |
| [15] Yao et al., Nano Lett. 2022; [16] Yang et al., Adv. Opt. Mater. 2023 | Earlier work on the same heterostructures | p. 2 | match | none | low |
| [18] Blancon et al., Nat. Nanotechnol. 2020 | Soft lattice of 2D perovskites | pp. 3, 5, 6 | matches | none | low |
| [19] Sun et al., Nature 2022; [23] Tan et al., Phys. Rev. Lett. 2022 | Dipolar repulsion; exciton–exciton annihilation | pp. 3, 4 | match | none | low |
| [20] Soni et al., ACS Appl. Mater. Interfaces 2024 | Hole transfer in a TMD/perovskite heterostructure | p. 4 | matches | none | low |

Background, low priority, records match and no notices except as stated: [1]–[6], [10]–[13] (correction on [11], above), [17], [30], [31], [33], [38]–[42].

Incomplete or placeholder citations: none. One misplaced citation: reference [42], the DFT-D3 paper, is attached to the sentence on the vacuum layer ("to prevent interlayer interactions42", p. 8), while the DFT-D3 sentence carries no reference.

Relevant work the paper does not cite:

- Kahmann et al., "Extrinsic nature of the broad photoluminescence in lead iodide-based Ruddlesden–Popper perovskites", Nat. Commun. 11, 2344 (2020) [C-001]. It studies (PEA)2PbI4 itself and concludes that its broad sub-gap band comes from in-gap states and not from self-trapped excitons. A reader would expect it where the paper infers self-trapping in a (PEA)2PbI4 heterostructure from a broad band.
- Giovanni et al., "Tunable room-temperature spin-selective optical Stark effect in solution-processed layered halide perovskites", Sci. Adv. 2, e1600477 (2016) [C-014]. It shows that a femtosecond pump below the exciton of (PEA)2PbI4 gives a transient signal at the exciton without carrier transfer, which bears on the reading of Fig. 1f.

## Outside sources used by this review

Citation ids are those of the citations table (`citations.json`). Access is the level reached in this run.

| Id | Source | Paper's ref | Access |
|---|---|---|---|
| C-001 | Kahmann et al., Nat. Commun. 11, 2344 (2020) | not cited | full text |
| C-002 | Soubelet et al., Nat. Commun. 16, 8735 (2025) | [36] | full text |
| C-003 | Lin et al., Nat. Nanotechnol. 19, 196 (2024) | [35] | abstract and Extended Data captions |
| C-004 | Alkauskas et al., Phys. Rev. Lett. 109, 267401 (2012), arXiv:1303.3043 | not cited | full text |
| C-005 | Chen et al., ACS Nano 14, 10258 (2020) | [14] | abstract |
| C-006 | Li et al., Chin. Opt. Lett. 19, 103001 (2021) | [37] | abstract |
| C-007 | Amani et al., Science 350, 1065 (2015) | [21] | abstract |
| C-008 | Mohamed et al., Appl. Phys. Express 11, 015201 (2018) | [22] | abstract |
| C-009 | Luo et al., Nature 563, 541 (2018) | [29] | abstract and Extended Data captions |
| C-010 | Li et al., J. Phys. Chem. Lett. 10, 1999 (2019) | [34] | abstract |
| C-011 | Roux et al., Phys. Rev. X 15, 021067 (2025) | [28] | abstract |
| C-012 | Jiang et al., Nat. Commun. 9, 753 (2018) | [7] | abstract |
| C-013 | de Mello et al., Adv. Mater. 9, 230 (1997) | not cited | abstract |
| C-014 | Giovanni et al., Sci. Adv. 2, e1600477 (2016) | not cited | full text |
| C-015 | Lien et al., Nano Lett. 15, 1356 (2015) | not cited | abstract |
| C-016 | Steger et al., Nanoscale 14, 752 (2022) | not cited | full text (accepted manuscript) |
| C-017 | Smith and Karunadasa, Acc. Chem. Res. 51, 619 (2018) | not cited | full text |
| C-018 | Yang et al., Adv. Opt. Mater. 11, 2300398 (2023) | [16] | abstract |
| C-019 | Ross et al., Nano Lett. 17, 638 (2017) | [8] | abstract |
| C-020 | Barré et al., Science 376, 406 (2022) | [25] | abstract |
