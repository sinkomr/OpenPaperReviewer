# Phase 1: Checklist and reference triage

## Part A: Checklist

Mode: standard review, so no `user` items. Techniques the paper uses: (i) superconducting-interferometer (asymmetric SQUID) measurement of the Josephson phase; (ii) switching-current measurement of a Josephson diode efficiency; (iii) multiple-Andreev-reflection and tunnelling spectroscopy for the gap; (iv) electrostatic (Poisson/Thomas-Fermi plus BdG) simulation of gated hybrid nanowire cross sections; (v) an effective two-mode Rashba-strip Josephson model. Ad hoc items were written for (i), (ii), (iv) and (v). None for (iii): the gap enters only as context and the core cards cover its uncertainty.

Core cards dropped as not applying: C-CONTROLS 2 (randomisation and blinding: no subjects or allocation in a transport experiment; undisclosed analysis flexibility is covered by P-20), C-EVIDENCE 1 (no tier-3 claim in the registry; to be revisited if a claim is graded tier 3 in Phase 2).

### Core items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2, 3, 5 and 6 available, and where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis (cross-talk correction, phase extraction, unwrapping, simulations) reproducible from the description or code? | C-AVAILABILITY 2 | Fig. 2c, 3; SM pp. 9, 12-14 |
| P-3 | Does each headline quantity carry an uncertainty with its method (phi_0 in Fig. 2c, delta phi_0, eta, Delta)? | C-UNCERTAINTY 1 | Figs. 2c, 3, 5b, 6; SM S3 |
| P-4 | Are uncertainties from the field-axis correction and fit choices carried into delta phi_0 and the remanent difference? | C-UNCERTAINTY 2 | Fig. 2c, 3, 5b |
| P-5 | Are the field axes, flux period and out-of-plane misalignment calibrated and described? | C-UNCERTAINTY 3 | p. 2; SM p. 9 |
| P-6 | Is there a control in which the effect should be absent (nonmagnetic loop, reference-only response, nonmagnetic diode)? | C-CONTROLS 1 | Figs. 2, 5, 6 |
| P-7 | For each interpretation (phase of the target junction; Rashba origin of gate dependence; intrinsic diode), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 2-4; End Matter |
| P-8 | Is every step from raw patterns to phi_0 and delta phi_0 described well enough to repeat (threshold, fit window, unwrapping, correction)? | C-PROCESSING 1 | pp. 2-3; SM p. 9 |
| P-9 | Are unprocessed interference maps shown for the saturated states and for the gate extremes? | C-PROCESSING 2 | Figs. 2a,b; 3 insets |
| P-10 | Do the phase excursions survive reasonable changes in the processing (cross-talk angle, threshold, fit)? | C-PROCESSING 3 | Figs. 2c, 3 |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | claims on phi_0, gating, mechanism |
| P-12 | Does each statement in the abstract and conclusion correspond to a result stated no more strongly than that result? | C-EVIDENCE 3 | abstract; conclusion |
| P-13 | Do quoted values (phase excursions of 2-2.7 pi; eta = -21%; Delta) lie beyond any established limit or comparable work, and are they accounted for? | C-EVIDENCE 4 | Figs. 2c, 3, 6 |
| P-14 | Does each quantity have the same value in text, figures and SM (delta phi_0 at V_BG = 10 V; remanent phase difference; Delta; shell dimensions)? | C-CONSISTENCY 1 | Figs. 2c, 3, 5b; SM |
| P-15 | Can the quoted numbers be recomputed (eta from I+ and I-; flux period vs loop area; MAR sequence)? | C-CONSISTENCY 2 | Figs. 2, 6; SM S3 |
| P-16 | Does each figure show what the text says (axes, units, panels, captions)? | C-CONSISTENCY 3 | all figures |
| P-17 | Where panels are presented as separate measurements, do they show separate data? | C-CONSISTENCY 4 | Figs. 1b,c; 2a,b; 3 insets; 5a |
| P-18 | Is the number of independent samples stated, and is a unit of replication shown (devices, cooldowns, repeated sweeps)? | C-STATISTICS 1 | main device; SM device 2 |
| P-19 | Are conclusions based on effect sizes with uncertainties (0.21 pi plunger-gate effect; 1.6 pi back-gate effect)? | C-STATISTICS 2 | Fig. 3 |
| P-20 | Are choices disclosed (which sweep direction, +-40 mT definition, gate-compensation settings, which data are "representative")? | C-STATISTICS 3 | pp. 2-3 |
| P-21 | Is scatter consistent with the measurement (smoothness of Fig. 2c, Fig. 5b non-monotonic point scatter, histogram widths)? | C-STATISTICS 4 | Figs. 2c, 5b, 6b |

### Ad hoc items

Technique (i), SQUID phase measurement (benchmark sources: Strambini et al., Nat. Nanotechnol. 15, 656 (2020), doi:10.1038/s41565-020-0712-7, cited as [20] in the paper; Razmadze et al., Phys. Rev. B 107, L081301 (2023), doi:10.1103/PhysRevB.107.L081301, [41]; Liu et al., Nano Lett. 20, 456 (2020), doi:10.1021/acs.nanolett.9b04187, [35]; Reinhardt et al., Nat. Commun. 15, 4413 (2024), doi:10.1038/s41467-024-48741-z, [21]):

| Id | Question | Source | Where |
|---|---|---|---|
| P-22 | Are hysteretic phase shifts from trapped flux or Abrikosov vortices in the loop excluded (screening parameter, perpendicular-field limits during the +-200 mT polarisation)? | ad hoc; benchmark [20] SM section VI | Figs. 2c, 5 |
| P-23 | Is the zero-flux offset and the field-axis cross-coupling calibrated with a nonmagnetic loop, so that a shift can be attributed to the magnetic junction? | ad hoc; benchmark [41] | p. 2; SM p. 9 |
| P-24 | Is the reference junction's own phase response to the axial field and to the global back gate excluded or measured? | ad hoc; benchmark [19] and [20] | Fig. 3 |
| P-25 | Is the flux of the EuS stray field through the interferometer loop estimated or excluded? | ad hoc; benchmark [35] | pp. 2, 4 |
| P-26 | Is the sinusoidal-fit phase a valid measure of phi_0 when the current-phase relation has higher harmonics (stated for the diode effect)? | ad hoc; benchmark [21] | Fig. 2a,b |

Technique (ii), Josephson diode:

| Id | Question | Source | Where |
|---|---|---|---|
| P-27 | Are instrumental current offsets determined and corrected, and is eta defined from repeated sweeps with stated uncertainty? | ad hoc; benchmark [44] (Telkamp et al., arXiv:2508.12056, Appendix C) | Fig. 6; End Matter B |
| P-28 | Is the diode polarity tested against magnetisation reversal and against a nonmagnetic control junction, and is the zero-field preparation stated? | ad hoc; benchmark [44] | Fig. 6; p. 3 |
| P-29 | Is the stated link between phi_0 and eta (phi_0 necessary; higher harmonics needed) consistent with what was measured? | ad hoc; benchmark [21], [46] | p. 3 |

Technique (iv), electrostatic simulation, and (v), effective model (benchmark sources: Escribano et al., Phys. Rev. B 104, L041404 (2021), doi:10.1103/PhysRevB.104.L041404, [37]; Yokoyama, Eto, Nazarov, Phys. Rev. B 89, 195407 (2014), doi:10.1103/PhysRevB.89.195407, [14]; Escribano, Levy Yeyati, Prada, Phys. Rev. Res. 2, 033264 (2020), doi:10.1103/PhysRevResearch.2.033264, [33]):

| Id | Question | Source | Where |
|---|---|---|---|
| P-30 | Are all gate-dependent quantities that enter phi_0 (alpha, h_ex, Delta, carrier density, subband occupation) compared with the measured trend, and not one selected parameter? | ad hoc; benchmark [37], [21] | Fig. 4, S5 |
| P-31 | Does the model reproduce the size of the measured phase excursion, or is the comparison only of sign? | ad hoc; benchmark [14] | Fig. 7c; Fig. 3 |
| P-32 | Is the simulated cross section the junction region (Al removed) or the leads, and is the geometry scaled? | ad hoc; benchmark [37] | Fig. 4; SM Table I |
| P-33 | Does the symmetry of the model (exchange component along the spin-orbit axis; axial exchange field) allow the measured axial-field response? | ad hoc; benchmark [14] | End Matter C; p. 4 |
| P-34 | Does the SM method description (Thomas-Fermi/Poisson, BdG) match the main-text description (Schrodinger-Poisson), and is the benchmark method [33] used as validated? | ad hoc; benchmark [33], [37] | p. 3; SM p. 11 |

## Part B: Reference triage

Record checks come from `scripts/verify_citations.py` run on the 46 references with a DOI or arXiv identifier (46 matched, one lookup rate-limited and re-checked by Crossref search, see below), results kept in the work folder. A notice found by the script was not opened beyond the record.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yokoyama, Eto, Nazarov, PRB 89, 195407 (2014) | theoretical basis of the mechanism (exchange component along the spin-orbit axis; spin-dependent Fermi velocity) | p. 3 | matches | none found | high |
| [41] Razmadze et al., PRB 107, L081301 (2023) | sole support for "abrupt 0-pi transitions ... associated with discrete magnetic-domain reversals"; method analogue; basis of the novelty contrast | pp. 1, 2 | matches (script lookup rate-limited; Crossref search returned the same DOI, title, journal, volume, article number and year) | none found | high |
| [44] Telkamp, Zhao, Vaitiekenas, arXiv:2508.12056 | source of the offset-correction procedure for the diode measurement; support for the local noncollinearity of EuS magnetisation | p. 1, p. 3, p. 8 | matches by first author, year; cited title "Voltage-tunable field-free Josephson diode" is the arXiv v1 title (v2 is retitled "Voltage-tunable Josephson diode at zero applied field"; checked in Phase 7) | none found | high |
| [21] Reinhardt et al., Nat. Commun. 15, 4413 (2024) | support for "nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics ... [21, 46]" | p. 3 | matches | none found | high (supports a headline claim's independent-evidence argument) |
| [46] Maiani et al., PRB 107, 245415 (2023) | same sentence as [21]; theory of noncollinear/spin-orbit diode | p. 3 | matches | none found | medium |
| [47] Seoane Souto, Leijnse, Schrade, PRL 129, 267702 (2022) | used to say the isolated-junction diode cannot be interferometric | p. 3 | matches | none found | medium |
| [30] Escribano et al., PRB 100, 045301 (2019) | basis of the electrostatic method | p. 3; SM | matches | none found | medium |
| [37] Escribano et al., PRB 104, L041404 (2021) | basis of the method; shows gate-tunable proximity effects in InAs/EuS/Al | p. 3; p. 1 | matches | none found | medium |
| [33] Escribano, Levy Yeyati, Prada, PRResearch 2, 033264 (2020) | source of the effective Rashba formula used (SM Eq. S3) | p. 1; SM | matches | none found | medium |
| [35] Liu et al., Nano Lett. 20, 456 (2020) | cited for stray-field orbital effects | p. 3 | matches | none found | medium (an alternative explanation rests on it) |
| [43] Nandi et al., arXiv:2601.22051 | noncollinear/multidomain texture of EuS; 0-pi in multidomain | p. 1; p. 8 | matches | none found | medium |
| [20] Strambini et al., Nat. Nanotechnol. 15, 656 (2020) | cited among observations of phi_0; also the prior continuous, hysteretic phase-battery experiment and a source of trapped-flux controls | p. 1 | matches | none found | medium |
| [19] Mayer et al., Nat. Commun. 11, 212 (2020) | gate-controlled phi_0 in InAs/Al, comparison | p. 1 | matches | none found | low |
| [39],[40],[42] Vaitiekenas et al. | zero-field spin-split states; domain-dependent superconductivity | p. 1 | match | none found | low |
| [36],[38] | background on EuS hybrid wires | p. 1 | match | none found | low |

### Background references (low priority)

[1]-[13], [15]-[18], [22]-[29], [31], [32], [34], [45] (the SM, not a record), [48]: records match as cited. Notices found by the script: [17] Szombati et al. has an erratum (doi:10.1038/nphys3898); [48] Davydova et al. has a correction (doi:10.1126/sciadv.adk3281). Both are background citations for statements that no claim depends on; the notices were not opened. Supplemental Material references: SM [1], [2], [11], [16], [19]-[22] records checked and match as cited; SM [3], [7], [8], [10], [15] lookup rate-limited (not checked); SM [4], [5], [14], [17] duplicate main references [30], [33], [23], [36]; SM [6] is a Zenodo software record (not checked); SM [9], [12], [13], [18] are books or old journals (not checked). The record for SM [19] (Alphenaar et al., a paper on carbon nanotubes) matches as cited, but its relevance to the EuS parameters it is cited for in Table I was not checked.

### Incomplete or placeholder citations

None found: every in-text number has an entry. The SM cites "[1-3]" in its own list for the MAR text. Reference [43] and [44] are preprints.

### Relevant work not cited, nameable sources

- Strambini et al. [20] is cited only as one of several observations of phi_0; it also reports a continuous, hysteretic, history-dependent phase bias with a remanent part (phi_int, total phase drop about pi) in an InAs nanowire SQUID, and a section on excluding trapped-flux phase shifts. The paper's novelty contrast ("beyond discrete 0-pi switching", "enabling operation as a Josephson phase battery") does not mention it. (Verified in this run in Phase 4.)
