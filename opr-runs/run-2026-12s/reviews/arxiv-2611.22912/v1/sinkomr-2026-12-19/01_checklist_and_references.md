# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) spin–orbit-torque (SOT) switching of CoFeB nanomagnets by 10 ns current pulses in a Ta/W channel; (2) differential planar Hall resistance (DPHR) readout in a Hall bar; (3) magnetic force microscopy (MFM) of the arrays; (4) macrospin and micromagnetic modelling (CMTJ, MuMax3) and finite-element modelling (COMSOL). Ad hoc items are written for 1, 2, 3 and 4 (the finite-element part is covered by P-24 and P-8). Each ad hoc item names its benchmark; the citation ids refer to `citations.json` (C-001 Liu et al. 2021, C-002 Liu et al. 2020). An item whose benchmark is marked "unverified judgement" rests on the reviewer's reading of standard practice, not on an opened source.

Core cards dropped as plainly not applicable: C-CONTROLS item 2 (randomization and blinding: the measurements are on a single physical device with deterministic control, so there is no allocation to randomize; the risk of expectation bias is dealt with under P-26) and C-PROCESSING item 3 (robustness to processing parameters: the only processing is the difference of two readings, Eq. 1; there is no fit, smoothing or threshold).

### Core items

- P-1 (C-AVAILABILITY 1). Are the data behind the main figures available and is their location stated? Applies to: Data availability statement, p. 20 (Zenodo record, ref. 45).
- P-2 (C-AVAILABILITY 2). Are the analysis and simulation details sufficient to repeat them (macrospin pulse shape, definition of the critical current, MuMax3 and CMTJ inputs)? Applies to: SI Notes 2 and 3; p. 7.
- P-3 (C-UNCERTAINTY 1). Does each reported quantity (critical currents, ΔR amplitudes, Oersted field, coercive field) carry an uncertainty and a stated way of obtaining it? Applies to: Fig. 2d (error bars are ranges), Fig. 1d, SI p. 2.
- P-4 (C-UNCERTAINTY 2). Are uncertainties carried into derived numbers (current density from current, Oersted field, ratio of critical currents)? Applies to: SI Fig. 4 (mA converted to A/m²), p. 7 ("more than doubling").
- P-5 (C-UNCERTAINTY 3). Is the calibration of the current pulse amplitude, the applied field magnitude and angle, and the Hall readout described? Applies to: Methods, p. 18–19.
- P-6 (C-CONTROLS 1). Is there a comparison in which the effect should be absent (for example a channel without nanomagnets for the ΔR zero, or a state with all sublattices equal) and is it shown? Applies to: Figs. 1d–f, 4a; claim H-6.
- P-7 (C-CONTROLS 3). For each interpretation (SOT rather than Oersted field or heating; readout of the compensated order rather than of a weighted sum of sublattices), is each ordinary alternative tested by a measurement? Applies to: p. 7–8, 11; SI Note 1.
- P-8 (C-PROCESSING 1). Is each step from raw voltage to the plotted ΔR described, including any vertical offsets of the plotted curves? Applies to: Eq. 1, Methods p. 19; Figs. 1f, 3, 4a, SI Fig. 7.
- P-9 (C-PROCESSING 2). Are the unprocessed readings (R_H at +5 and −5 mT for each pulse) shown or available? Applies to: Fig. 1e shows R_H(H); no raw R_H(+5 mT), R_H(−5 mT) for the loops.
- P-10 (C-EVIDENCE 1). For the tier-3 claim H-6, is the evidence stronger than routine? Applies to: p. 11, Fig. 4a.
- P-11 (C-EVIDENCE 2). Does more than one independent kind of measurement support each headline claim (transport and imaging)? Applies to: Fig. 4a versus 4d.
- P-12 (C-EVIDENCE 3). Does each concluding statement in the abstract and Discussion correspond to a result stated no more strongly? Applies to: Abstract; p. 11–12.
- P-13 (C-EVIDENCE 4). Does any value lie beyond an established limit (current density about 10^12 A/m², spin Hall efficiency, switching fields)? Applies to: SI Note 3, SI Fig. 4.
- P-14 (C-CONSISTENCY 1). Are samples and values the same in the abstract, text, captions and supplement (θnm sign, critical currents, zero-crossing angles)? Applies to: p. 7–8, Fig. 2, SI p. 10–11.
- P-15 (C-CONSISTENCY 2). Can the quoted numbers be recomputed (22 → 50 mA; Oersted 3.5 mT at 48 mA; J from I; eight states)? Applies to: p. 7, SI p. 2.
- P-16 (C-CONSISTENCY 3). Does each figure show what the text says (axes, offsets, sweep arrows, state labels)? Applies to: Figs. 1f, 2d, 2e, 3, 4a.
- P-17 (C-CONSISTENCY 4). Where panels are presented as separate measurements (Fig. 4a top and middle panels, Fig. 3 panels), do they show different data? Applies to: Figs. 3, 4a.
- P-18 (C-STATISTICS 1). How many independent devices, arrays and nanomagnets stand behind each result? Applies to: whole paper.
- P-19 (C-STATISTICS 2). Are conclusions drawn from effect sizes with uncertainties (step heights, window separations)? Applies to: Fig. 2d, Fig. 4a.
- P-20 (C-STATISTICS 3). Is it disclosed how the shown loops were chosen, how many were measured and whether any were excluded? Applies to: Figs. 3, 4a, SI Fig. 7.
- P-21 (C-STATISTICS 4). Does the scatter fit the measurement (ΔR noise about 1 mΩ; error bars of switching currents)? Applies to: Fig. 2c, 4a.

### User concerns

None (standard review, run not interactive).

### Ad hoc items

- P-22 (ad hoc, SOT switching). Is the pulse current at the device determined (pulse shape and amplitude at the sample, device resistance, reflections), and is the Joule heating or temperature rise during a 10 ns pulse of 40 to 48 mA estimated or measured? Benchmark: unverified judgement (standard practice in pulsed SOT work; the reviewer's own estimate is in the scrutiny of B-04). Applies to: Methods p. 18; Figs. 2c, 4a.
- P-23 (ad hoc, SOT switching). Is the SOT origin of the switching (damping-like versus field-like torque and Oersted field) established by a measurement on this stack, and is the efficiency used in the model taken from a source on the same stack? Benchmark: Liu et al. 2020 [C-002], which determines |ξDL| ≈ 0.32 for W(3 nm)/CoFeB by AMR-loop shifts and switching measurements. Applies to: p. 8; SI Note 3.
- P-24 (ad hoc, SOT switching). Is the field assumed during the write pulse stated, and is the claimed "field-free" switching consistent with the sequence (field at −5 mT before each pulse)? Benchmark: Liu et al. 2021 [C-001], who simulate field-free switching at canting angles of the easy axis relative to the current and the role of field-like torque. Applies to: p. 4, 19.
- P-25 (ad hoc, SOT switching). Is the selectivity (non-overlapping switching windows) shown to be reproducible across repeated sweeps, devices and with the number of magnets in the array, given windows separated by about 1 to 2 mA? Benchmark: unverified judgement (extreme-value argument; no outside source opened). Applies to: Fig. 2d, 4a.
- P-26 (ad hoc, DPHR readout). Is the ΔR zero or state-independent background defined (for example a bare channel, or reference states) so that a small ΔR in a compensated state can be told from an offset? Benchmark: Mihajlović et al. 2016 [C-004] (record only, not opened; unverified judgement). Applies to: Fig. 4a; claim H-6.
- P-27 (ad hoc, DPHR readout). Is the sublattice weighting a_i(θH) of the readout measured on single-orientation arrays and used to predict the ΔR of every state of the triangular array (a quantitative superposition test)? Benchmark: logic (linear superposition). Applies to: Fig. 2e, 3, 4a.
- P-28 (ad hoc, MFM). Is the fraction of nanomagnets in the intended orientation counted for each imaged state, and is it stated that the imaged array is the one measured electrically and that the tip does not change the states? Benchmark: ref. 42 [C-007] (record only, not opened; unverified judgement). Applies to: Fig. 4d, p. 10–11.
- P-29 (ad hoc, modelling). Are the model comparisons quantitative (switching field, critical current versus angle) and are the disagreements stated? Benchmark: Liu et al. 2021 [C-001], who compare simulated and measured critical current versus canting angle and state the differences. Applies to: SI Notes 2 and 3; SI Figs. 2 and 4.

## Part B: Reference triage

Record check: the lookup script `verify_citations.py` was run on the 47 references with a DOI (46 match; the one flagged mismatch, ref. 11, is a difference in how I typed the first author's name in the lookup, not in the paper). Notices found on records are listed per reference.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [38] Liu et al., Anatomy of Type-x SOT Switching, Phys. Rev. Appl. 16, 024021 (2021) | theoretical basis of the mechanism claim (two regimes, Type X/Y); basis of the macrospin model | p. 7–8; SI Note 2, ref. SI-2 | matches (doi:10.1103/PhysRevApplied.16.024021; arXiv:2108.01272) | none found | high |
| SI-4 Liu et al., Determination of SOT efficiencies…, Phys. Rev. Appl. 13, 044032 (2020) | source of a key number (spin Hall angle 0.25) | SI Note 3 | matches (doi:10.1103/PhysRevApplied.13.044032; arXiv:2002.09104) | none found | high |
| [37] Takahashi et al., SOT-induced switching of in-plane magnetized elliptic nanodot arrays with various easy-axis directions measured by DPHR, Appl. Phys. Lett. 114, 012410 (2019) | basis of the readout method; also prior work on the orientation dependence of the SOT switching current | p. 6 | matches (doi:10.1063/1.5075542) | none found | high (closest prior work on the central mechanism, claims H-2, H-9) |
| [36] Mihajlović et al., Appl. Phys. Lett. 109, 192404 (2016) | basis of the DPHR method | p. 6 | matches (doi:10.1063/1.4967318) | none found | medium |
| [31] Hu et al., Nat. Commun. 14, 2562 (2023); [32] Kubota et al., APL Mater. 13, 091110 (2025) | comparison: prior electrical detection in ASI, against which "has not yet been realized" is claimed | p. 4 | both match | none found | medium |
| [20] Lehmann et al., Nat. Nanotechnol. 14, 141 (2019) | basis for the toroidal-order route in the Discussion | p. 12 | matches (published 2019; online 2018) | none found | medium |
| [10] Feng et al., Nat. Electron. 5, 735 (2022) | comparison ("reminiscent of … altermagnetic systems") | p. 4, 11 | matches (doi:10.1038/s41928-022-00866-z) | publisher correction exists (doi:10.1038/s41928-022-00907-7; content not opened) | medium |
| [42] Feng et al., J. Magn. Magn. Mater. 551, 169073 (2022) | justification of the thin-coating MFM probe | p. 19 | matches | none found | medium |
| [3] Wadley et al.; [4] Bodnar et al.; [5] Chen et al.; [6] Reimers et al.; [7] Wadley et al. | background and citation claims on AFM electrical switching | p. 3 | all match | none found | low |
| [1], [2], [8], [9], [11]–[19], [21]–[30], [33]–[35], [39], [40], [43]–[44] | background (reviews, ASI methods, reservoir computing, toroidal moment, MFM instrumentation) | p. 3–4, 12, 19 | all match | corrections or errata on the records of [11] (two corrections), [15] (a correction), [27] (an erratum), [43] (an erratum); none is cited for a number used in the paper | low |
| [41] Rougemaille et al., Phys. Rev. Lett. (2011) | background (kagome) | p. 12 | matches doi:10.1103/PhysRevLett.106.057209, but the printed reference lacks volume and page | none found | low |
| SI-1 MuMax3; SI-3 CMTJ; SI-5 Kiss and Bakonyi | software and demagnetizing factors | SI Notes 2, 3 | all match | none found | low |
| [45] Nilsson and Scagnoli, Zenodo (2026) | data record | p. 20 | not checked (zenodo.org not reachable from this session) | not checked | low |

References for the two-sentence claims in the Introduction (ref. 1–9) are background; no claim of the paper's own results leans on them.

**Incomplete or placeholder citations.** Ref. 41 gives no volume or page; the text citations of [14], [15], [18], [19], [21]–[30], [33], [34] have entries. No "[ref]" placeholders were found. Ref. 45 is the paper's own data record.

**Relevant work not cited.** None named: the paper does cite the closest prior work on orientation-dependent SOT switching with DPHR [37], but only for the readout method (p. 6) and without saying that it already shows the orientation dependence of the switching current of nanodots with different easy-axis directions (as reported in an opened source, Liu et al. 2021 [C-001]: "a similar trend between Jc and φEA has also been observed in the in-plane magnetized elliptic nanodot array with various easy axis directions through differential planar hall effect measurement [31]").

**Reading list for Phase 4 (high priority):** [38], SI-4, [37].
