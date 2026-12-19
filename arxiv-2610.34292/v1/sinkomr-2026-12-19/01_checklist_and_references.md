# Phase 1: Checklist and reference triage

## Part A: Checklist

No concerns were given (standard review), so there are no `user` items.

### Core cards (every card in `checklists/INDEX.md`)

| Item | Card | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY 1 | Are the data behind the main results available, and does the paper say where? | Whole paper; no availability statement (Phase 0 §6) |
| P-2 | C-AVAILABILITY 2 | Is the analysis described well enough to write it again? | Fig. 3 extraction; FS model (S.I. 3) |
| P-3 | C-UNCERTAINTY 1 | Does each reported quantity carry an uncertainty, and is its origin stated? | Figs. 2, 3, S1; resistivities; current fractions |
| P-4 | C-UNCERTAINTY 2 | Are uncertainties carried into derived quantities (including model assumptions)? | Current fractions 82 %/94 %; Fig. 3 normalisation |
| P-5 | C-UNCERTAINTY 3 | Is the calibration of each instrument described? | Transport set-up (S.I. 1); thickness calibration; EELS/XRR |
| P-6 | C-CONTROLS 1 | Is there a comparison in which the claimed effect should be absent, shown to be absent? | CoO/Pt reference; 0 nm sample; absence of Cu–O at interface |
| P-7 | C-CONTROLS 2 | Were steps taken to stop expectations shaping the data (order, blinding, fixed analysis)? | Fig. 3 extraction; choice of samples shown |
| P-8 | C-CONTROLS 3 | For each headline interpretation, is each ordinary alternative tested by a measurement? | H1, H7, H8, H9 |
| P-9 | C-PROCESSING 1 | Is each step from raw data to plotted result described? | Fig. 3 ("A × sin²", hysteretic amplitude); GPA; EELS profiles |
| P-10 | C-PROCESSING 2 | For the headline results, are unprocessed data shown alongside? | Fig. 2 and S1 show raw angle scans; Fig. 3 is processed |
| P-11 | C-PROCESSING 3 | Do the features the claims rest on survive reasonable changes to the processing? | Fig. 3 amplitudes; sin² fit; hysteresis shift |
| P-12 | C-EVIDENCE 1 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | H1, H5, H6, H8, H9 |
| P-13 | C-EVIDENCE 2 | Does more than one independent kind of measurement support each headline claim? | H1, H4, H7, H8, H9 |
| P-14 | C-EVIDENCE 3 | Does each conclusion correspond to a specific result, stated no more strongly? | Abstract, p. 10 conclusion |
| P-15 | C-EVIDENCE 4 | Does any value lie beyond established limits or far beyond others' best values? | Fig. 3 amplitudes vs Ref. [21]; "colossal"/"giant" |
| P-16 | C-CONSISTENCY 1 | Are the same samples and values named consistently everywhere? | Abstract vs figures; S.I. 2 vs Fig. 3 (sample count); samples with structural data |
| P-17 | C-CONSISTENCY 2 | Can the quoted statistics and derived numbers be reproduced? | S.I. 3 resistivities, sheet resistances and current fractions; Fig. 3 vs Figs. 2, S1 |
| P-18 | C-CONSISTENCY 3 | Does each figure show what the text says it shows? | Figs. 1–3, S1, S2 |
| P-19 | C-CONSISTENCY 4 | Where two panels are presented as separate measurements, do they show different data? | Fig. 2 b–d vs Fig. S1 a, d, g; Fig. 2d vs Fig. S1(g) |
| P-20 | C-STATISTICS 1 | Is the number of independent samples stated, and what counts as one? | One sample per thickness? |
| P-21 | C-STATISTICS 2 | Are conclusions based on effect sizes with uncertainties? | Fig. 3; comparison with [21] |
| P-22 | C-STATISTICS 3 | Were analysis choices disclosed (exclusions, representative data)? | Omitted 5 nm point; samples shown in Fig. 2 |
| P-23 | C-STATISTICS 4 | Does the scatter match what the measurement should give? | Fig. 2/S1 branches; Fig. 3 error bars |

Items dropped: none. P-21 and P-22 apply only in a loose sense (no significance tests are used); they stay on the list and are answered in Phase 5.

### Techniques the paper uses, and ad hoc items

Techniques that matter for the headline: (T1) angular-dependent transverse magnetoresistance of an antiferromagnetic insulator/metal Hall bar (SMR/OMR analysis); (T2) interface structure and chemistry by XRR and STEM-HAADF/EELS; (T3) current division between layers from a Fuchs–Sondheimer thin-film resistivity model. Ad hoc items were written for all three; no other technique (GPA, sputter growth) carries a headline.

| Item | Tag | Question | Applies to | Benchmark source |
|---|---|---|---|---|
| P-24 | ad hoc T1 | Is the Néel-vector-related (hysteretic, spin-flop) part of the signal separated from field-linear, non-magnetic MR of the metal layers, by a stated procedure, and is only the magnetic part used as evidence for the orbital or spin mechanism? | Fig. 3; text pp. 6–9 | Ref. [21] arXiv:2603.06425, Supplementary Text S5 (opened, full text); Vélez et al., Phys. Rev. Lett. 116, 016603 (2016) (not opened: unverified judgement) |
| P-25 | ad hoc T1 | Does the Cu-thickness dependence of the MR amplitude agree with a stated model of the proposed mechanism (not only with the fraction of current in Cu)? | pp. 8–9, Fig. 3, S.I. 3 | Nakayama et al., Phys. Rev. Lett. 110, 206601 (2013) and Kim et al., Phys. Rev. Lett. 116, 097201 (2016), the SMR thickness models (not opened: unverified judgement) |
| P-26 | ad hoc T1 | Is there a control in which the claimed source is removed or replaced (different cap; a quenched-orbital oxide) so that other sources of the same sign and size are excluded? | H1, H7, H8, H9 | Ref. [21] Supplementary Text S3 (α-Fe₂O₃/Cu* control, opened) |
| P-27 | ad hoc T1 | Are reproducibility and robustness shown: replicate devices, a second temperature, field dependence? | H4, Figs. 2–3 | Ref. [21] Fig. 2c and Fig. 3 (temperature and field dependence, opened) |
| P-28 | ad hoc T2 | Is the depth resolution of the EELS profile sufficient to test the interface feature the mechanism needs (about one monolayer), and is there a probe of bonding (near-edge structure, XPS)? | S.I. 4, Fig. S2; H1, E-group claims | Ref. [36] Nat. Commun. 16, 9239 (XPS of oxygen binding at the Cu/CoO interface, opened) |
| P-29 | ad hoc T2 | Are structural data shown for the samples that carry the transport data (the 0, 3 and 6 nm samples)? | Fig. 1; Fig. 2 | Judgement (unverified) |
| P-30 | ad hoc T3 | Is the thin-film resistivity model checked against the sheet resistance of the actual trilayers, which the experiment measures? | S.I. 3; Fig. 3 normalisation | Fuchs (1938) [34], Sondheimer (2001) [35] (records verified, texts not opened: unverified judgement) |
| P-31 | ad hoc T3 | Are model parameters taken at the temperature of the measurement (200 K), and is the sensitivity of the current fractions to them shown? | S.I. 3 | Judgement (unverified); sensitivity computed in Phase 3 |

## Part B: Reference triage

Record check: the paper's references were looked up by DOI/arXiv identifier with `verify_citations.py` (file `refs_phase1.json` in the work folder; the DOIs were found by Crossref bibliographic search from the printed references, not given in the paper). Result: 38 of 38 records looked up match the printed reference (first author, year, title); [37] (CRC Handbook) has no identifier: not checked. Notices: the only notice is a Crossref "correction" relation on [29] (Baldrati et al., PRL 125, 077201, correction recorded 2021-03-10; reason not read). Ref. [12] (Tanaka 2008) was looked up by direct DOI; [8] separately by DOI; both match.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [21] Schmitt et al., Science 393, 76 (2026) | Comparison/benchmark; source of the earlier result and of the analysis; basis of the OMR concept | pp. 3–4, 7–9 | matches | none found | **high** |
| [22] Go et al., PRB 103, L121113 (2021) | Theoretical basis of the proposed mechanism | pp. 4, 9–10 | matches | none found | **high** |
| [17] Ding et al., PRL 125, 177201 (2020) | Support for "large orbital current not expected in pure Cu" | p. 9 | matches | none found | **high** (sole support for that statement) |
| [36] Ding et al., Nat. Commun. 16, 9239 (2025) | Support for "no significant CuO layer" | p. 10 | matches | none found | medium (opened because it bears on the interface mechanism) |
| [29] Baldrati et al., PRL 125, 077201 (2020) | Spin-flop field of CoO; CoO/Pt SMR | p. 6 | matches | correction notice (Crossref); reason not read | medium |
| [33] Grzybowski et al., PRB 107, L060403 (2023) | Hysteresis above the spin-flop field | p. 6 | matches | none found | medium |
| [16] Ding et al., PRL 128, 067201 (2022) | OREE MR concept (Py/Cu*) | p. 3 | matches | none found | medium |
| [34] Fuchs (1938); [35] Sondheimer (2001) | Basis of the resistivity model | p. 8, S.I. 3 | match | none found | medium |
| [38] Gall, JAP 119 (2016) (ℓ_Cu); [39] Dushenko et al., Nat. Commun. 9, 3118 (2018) (ℓ_Pt); [37] CRC Handbook (bulk ρ) | Sources of numbers | S.I. 3 | [38], [39] match; [37] not checked | none found | medium (numbers tested for sensitivity in Phase 3; texts not opened) |
| [18], [19], [23], [24] | Background on quenched orbital moments / OREE torques | pp. 3–4 | match | none found | low |
| [1]–[15], [20], [25]–[28], [30]–[32] | Background: spintronics, orbital Hall and Edelstein effects, SMR interface quality and SMR in AFMs | pp. 3–6 | all match | none found | low (background; no record mismatches, no notices) |

Incomplete or placeholder citations: none found in the text. Reference [37] lacks a DOI and gives "8 (2004)" in place of a page for the CRC Handbook edition; nothing else is incomplete.

Relevant work the paper does not use, which a reader would expect: Ref. [21]'s own thickness series (Supplementary Text S4, opened) is cited for the claim of origin but its stated conclusion is not reported (see Phase 3, claim G-05); Ref. [36] contains XPS evidence on where oxygen sits at a Cu/CoO interface (opened in Phase 4). No other source can be named with an opened full text.

Reading list for Phase 4 (fixed at the end of Phase 2): [21], [22], [17], [36].
