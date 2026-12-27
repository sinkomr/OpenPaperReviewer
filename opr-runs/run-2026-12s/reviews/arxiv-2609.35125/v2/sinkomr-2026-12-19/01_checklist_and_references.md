# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) gate-based RF reflectometry with a lumped-element LC resonator (fixed-frequency readout, S11-to-impedance inversion); (2) four-terminal DC transport and DC-bias spectroscopy; (3) capacitance modelling with the Young-Levitov network; (4) quantum Hall fans for lever arms and moiré angle; (5) circuit simulation of a double-resonator scheme. Ad hoc items were written for techniques 1, 2 and 3. Techniques 4 and 5 have no ad hoc items (their results are checked by recomputation in Phase 3).

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available, or the analysis described well enough to rewrite it? | C-AVAILABILITY 2 | Sec. V, SM S7-S13 |
| P-3 | Does each reported quantity carry an uncertainty and a stated origin? | C-UNCERTAINTY 1 | L, Cc, Cp, ΔC, δf0, RΣ, Egap, ϑm |
| P-4 | Are uncertainties propagated into derived quantities (incl. from the circuit model)? | C-UNCERTAINTY 2 | ΔC, CdT, Π |
| P-5 | Is the calibration of each instrument described (reference, date, how it enters)? | C-UNCERTAINTY 3 | S11 reference plane, L, Cc, lever arms |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown absent? | C-CONTROLS 1 | gap vs metallic; D = 0 vs finite D (Fig. 3g,h) |
| P-7 | Is every ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | RF vs DC (Sec. IV); 1 MHz vs 6 fF (Sec. V); moiré (Sec. III) |
| P-8 | Is each step from raw data to plotted/quoted result described so it can be repeated? | C-PROCESSING 1 | Eq. 3, S12-S13, Cp subtraction, D and n conversion |
| P-9 | Is unprocessed data shown alongside processed for headline results? | C-PROCESSING 2 | Fig. 2b,c raw sweeps vs Fig. 4 inversion |
| P-10 | Do the features survive reasonable changes to processing parameters? | C-PROCESSING 3 | choice of Cp, L, Cc, fRO in the inversion |
| P-11 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | no tier-3 claim; applied to the headline claims at tier 2 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-13 | Does each conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract and Conclusion |
| P-14 | Does any value lie beyond established limits? | C-EVIDENCE 4 | Egap, ΔC, Q factors |
| P-15 | Are the same samples and values given, with the same numbers, wherever they appear? | C-CONSISTENCY 1 | device stack, Cp, RΣ, ΔC, D values |
| P-16 | Can the quoted numbers be recomputed from the values given? | C-CONSISTENCY 2 | Qi, Qc, δf0, Cpen, CT0, ϑm, D at set-points |
| P-17 | Does each figure show what the text says, with axes allowing a check? | C-CONSISTENCY 3 | Figs. 2-5, S6, S7 |
| P-18 | Where two panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 3c-f vs 3g-j; Fig. 4a vs S6a |
| P-19 | Is the number of independent samples and the unit of replication stated? | C-STATISTICS 1 | one device |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | ΔC, Egap comparisons |
| P-21 | Are analysis choices (which data shown, which region) disclosed? | C-STATISTICS 3 | choice of linecuts, D values, diamond overlay |
| P-22 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Fig. 4b, 3d,f |

Dropped: C-CONTROLS 2 (randomization, blinding), which does not apply to a single-device physical measurement. All other core items apply.

### Ad hoc items

| Id | Question | Technique, benchmark source | Applies to |
|---|---|---|---|
| P-23 | Is S11 referenced to the resonator plane (gain, attenuation, line delay) and are L, Cc, Cp known with uncertainties, since the conversion of S11 at one frequency to C depends on them? | RF gate sensing; Ahmed et al. [66] (arXiv:1801.09759) | Eq. 3, S12-S13, Fig. 4 |
| P-24 | Is the readout frequency low compared with the inverse charging time of the device through its access resistance (ωRC), so that the signal reflects compressibility and not lateral resistance? | RF capacitance; Young et al. [55] (arXiv:1004.5556), who note a spurious resistive contribution added to the capacitance; Ahmed et al. [66] | Fig. 3c-f, 3i-j, Fig. 4 |
| P-25 | Is the gap size from a bias diamond defined with a stated convention and checked against the temperature dependence of the maximum resistance, to separate bulk subgap states from edge or parallel conduction? | Transport spectroscopy; Icking et al. [13] (arXiv:2206.02057) | Fig. 3i, S4, "15 meV" |
| P-26 | Does the comparison with the network model test the compressibility-dependent features (transition width, electron-hole asymmetry) and not only geometric end values? | Capacitance model; Young and Levitov [54] (arXiv:1105.1801) | Fig. 4b, S9 |
| P-27 | Are the extracted loss and capacitance consistent with the sign and size expected from the independently known DC resistance? | RF gate sensing; Ahmed et al. [66] | Fig. S6b, RΣ |

### Reading-list pointers (for Phase 4)

[54], [56], [13], [68], [57], [55], [66] and [S1] (see Part B).

## Part B: Reference triage

Phase 7 note: [2], [47], [58], [59], [61], [62], [67], [69] and [S3] were opened later, in Phase 7 (citations C-009 to C-017; see 07_verification.md); the "not opened" marks in the table below are those of Phase 1.

Record checks come from `verify_citations.py` on the references that carry a DOI or arXiv identifier or that could be matched to one (run 2026-12-19): 9 match, 1 differs only in year ([55]: arXiv posting 2010, journal 2012).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [54] Young and Levitov, PRB 84, 085441 (2011) | theoretical basis of the capacitance network, compressibility matrix and Π; basis of Fig. 4b, 5 | Sec. V, VI; SM | matches (arXiv:1105.1801; arXiv title "...as a Which-Layer Probe") | none found | high |
| [56] Maji et al., Nano Lett. 24, 4369 (2024) | sole outside support for "gate reflectometry"; same screening/penetration picture; novelty benchmark | Intro, Sec. II | matches (arXiv:2403.05867) | none found | high |
| [13] Icking et al., Adv. Electron. Mater. 8 (2022) | theory model for Egap and subgap/tail states; benchmark for gap sizes | Sec. IV | matches (doi:10.1002/aelm.202200510) | none found | high |
| [68] Rossi and Das Sarma, PRL 107, 155502 (2011) | basis for percolation by disorder reducing the apparent gap | Sec. IV | matches (arXiv:1103.3012) | none found | high |
| [57] An et al. (2026) | source-drain reflectometry of BLG; cited with [S5] for gate-dependent RF loss | Intro; SM | matches (arXiv:2606.14431) | none found | medium |
| [55] Young et al., PRB 85, 235458 (2012) | quantity analogous to Π; layer-resolved compressibility | Sec. I, VI | year differs (arXiv 2010 vs journal 2012); record otherwise matches | none found | medium |
| [66] Ahmed et al., Phys. Rev. Appl. 10, 14018 (2018) | basis of the resonator model, Qi/Qc | Sec. II; SM | matches (arXiv:1801.09759) | none found | medium |
| [2] McCann and Koshino, Rep. Prog. Phys. 76, 056503 (2013) | model for Egap ≈ 70 meV | Sec. IV | not checked (no identifier in the list) | not checked | medium (not opened) |
| [67] Yankowitz et al., Nat. Phys. 8, 382 (2012); [S4] same | moiré identification and angle formula (S4) | Sec. III; SM | not checked | not checked | medium (not opened) |
| [S1] Kim et al., PRL 116, 097201 (2016) | cited for "the dry-transfer technique" | SM p. 10 | matches as a record (doi:10.1103/PhysRevLett.116.097201) but its topic is spin Hall magnetoresistance in metallic bilayers | none found | low, content mismatch |
| [47] Zhu et al., Nat. Commun. 8, 14552 (2017) | edge currents shunt the insulating bulk in gapped bilayer graphene | Intro only | not checked | not checked | low (an alternative the paper does not apply) |

Background, low priority (record checked where an identifier exists; none has a mismatch or notice except as listed above): [1], [3]-[12], [14]-[53], [58]-[65], [69] (Yan and Ting, cited for the compressibility tensor), [S2], [S3], [S5] (= [57]), [S6] (= [54]). [9], [22], [63] match by DOI. The others have no identifier and are marked not checked.

### Incomplete or placeholder citations

- [24], [40], [45], [57] are given with a year only (2026, 2024, 2024, 2026): no arXiv number, journal or DOI, so they cannot be traced from the list.
- [33] contains LaTeX residue ("MoS$ {2}$"); [29] and [62] contain duplicated volume/issue text ("Nature Nanotechnology 2010 5:10 5", "Nature Communications 2017 8:1 8"). Cosmetic.
- [S1] is attached to a statement it does not support (see above).

### Relevant uncited work

None that I can name and open in this run.
