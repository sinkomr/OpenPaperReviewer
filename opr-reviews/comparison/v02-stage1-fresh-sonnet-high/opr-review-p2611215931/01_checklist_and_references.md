# Phase 1: Checklist and reference triage

## Part A: Checklist

Mode: standard review, so there are no `user` items. Core cards: all seven in `references/checklists/INDEX.md` were considered. Dropped as not applicable: the "Protection against expectation" item of C-CONTROLS (randomized allocation and blinding), because this is a single-device physical measurement with no allocation to groups; the point that matters here, the analyst choosing which data to show, is covered by P-21.

Techniques the paper uses: (1) phase-sensitive SQUID interferometry with a non-magnetic reference junction; (2) switching-current measurement of Josephson diode efficiency; (3) switching-current/magnetotransport of a ferromagnetic hybrid junction, with Andreev-reflection gap spectroscopy; (4) self-consistent Poisson-Thomas-Fermi plus Bogoliubov-de Gennes electrostatic simulation; (5) an effective two-subband Rashba strip model with Matsubara free-energy phase calculation. Ad hoc items were written for techniques 1, 2 and 4/5 (the techniques the headline depends on). None was written for technique 3, whose content (gap by multiple Andreev reflection) is routine and carries no headline claim.

### Core items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-3, 5, 6 and S2-S3 available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (phase fits, offset correction, free-energy code) available or described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2c, 3, 5; App. C |
| P-3 | Does each headline quantity (phi0, delta-phi0, eta, Delta, alpha) carry an uncertainty with its derivation? | C-UNCERTAINTY 1 | Figs. 2c, 3, 5, 6, S3 |
| P-4 | Are uncertainties carried through to derived quantities (delta-phi0, eta, trends vs gate)? | C-UNCERTAINTY 2 | Figs. 3, 5, 6 |
| P-5 | Are field calibration (flux quantum, alignment, cross-talk) and gate calibration described? | C-UNCERTAINTY 3 | p. 2; SM Measurements |
| P-6 | Is there a control in which the claimed effect should be absent (non-magnetic phase reference, EuS-free junction, flux control)? | C-CONTROLS 1 | Figs. 1-3 |
| P-7 | For each headline interpretation, is each ordinary alternative tested by measurement and not only argued? | C-CONTROLS 3 | phase shift origin; SOC role; diode origin |
| P-8 | Is every processing step described (fit, threshold detection of I_SW, cross-talk correction, offset correction)? | C-PROCESSING 1 | Figs. 2, 3, 5, 6 |
| P-9 | Are unprocessed data shown alongside processed data for the key results? | C-PROCESSING 2 | Figs. 2a-c, 3a insets |
| P-10 | Do the features survive reasonable changes in fit window, threshold and fit function? | C-PROCESSING 3 | Figs. 2c, 3 |
| P-11 | Is the evidence proportionate to each claim, especially the 2 pi excursions and the mechanism? | C-EVIDENCE 1 | Figs. 2-4 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | phase shift, gate dependence, SOC role |
| P-13 | Does each sentence of the abstract and conclusion trace to a result stated no more strongly? | C-EVIDENCE 3 | Abstract; conclusion |
| P-14 | Does any value lie beyond established limits or best values (phase excursion beyond 2 pi; diode efficiency; gap)? | C-EVIDENCE 4 | Figs. 2c, 3a, 6 |
| P-15 | Does each quantity have the same value in text, captions and SM? | C-CONSISTENCY 1 | gate settings, delta-phi0, Delta |
| P-16 | Can quoted and derived numbers be recomputed (period and flux quantum, eta, MAR gap)? | C-CONSISTENCY 2 | pp. 2, 6, S3 |
| P-17 | Do the figures show what the text says (axes, units, scales, legends)? | C-CONSISTENCY 3 | all figures |
| P-18 | Are separate panels or datasets separate measurements (no repeated traces)? | C-CONSISTENCY 4 | Figs. 2a/2b, 3a insets, 5a |
| P-19 | Is the number of independent samples (devices, cooldowns, magnetic cycles) stated per result? | C-STATISTICS 1 | Figs. 2-3 and S2 |
| P-20 | Are conclusions based on effect sizes with uncertainties, not just thresholds? | C-STATISTICS 2 | gate trends, Fig. 3b, Fig. 5b |
| P-21 | Are the choices that affect the result (which traces shown, which gate points, saturated states, compensation) disclosed? | C-STATISTICS 3 | Figs. 2, 3 |
| P-22 | Does the scatter match the stated measurement (points on smooth curves; error bars)? | C-STATISTICS 4 | Figs. 2c, 3, 5b |

### Ad hoc items

Technique 1: phase-sensitive interferometry for an anomalous phase phi0. Benchmark: C-005 (Reinhardt et al., an asymmetric SQUID with gate-controlled phi0 junction, full text opened).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-23 | Are inductive screening (kinetic and geometric loop inductance) and non-sinusoidal current-phase relation considered when a pattern shift is read as phi0? | ad hoc, C-005 | Figs. 2, 3; fit function |
| P-24 | Are the oscillations analysed for both current polarities, so that a trivial asymmetric-SQUID diode effect does not enter the phase? | ad hoc, C-005 | Fig. 2 (positive branch only shown) |
| P-25 | Is a contribution of flux (field components through the loop, including magnetization stray field) separated from the junction phase, for example by a field-orientation dependence or a magnetic-free control? | ad hoc, C-005 | Figs. 2c, 5 |
| P-26 | Is the reference junction characterised (critical current, its own phase behaviour under the same field protocol)? | ad hoc, C-005 | p. 2 |
| P-27 | Is the loop area, and a check of period against area, given? | ad hoc, C-005 | Fig. 2 |

Technique 2: Josephson diode efficiency. Benchmark: C-002 (Telkamp et al., same material system, offset correction and leakage controls, full text opened).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-28 | Are instrumental artefacts excluded (offset size relative to the effect, leakage, a non-magnetic control wire)? | ad hoc, C-002 | Fig. 6, App. B |
| P-29 | Is the magnetic state preceding the zero-field measurement stated, and does the efficiency follow the magnetization (field polarity, history)? | ad hoc, C-002 | Fig. 6, App. B |

Technique 4/5: electrostatic and effective-model simulation. Benchmark for P-31: C-007 (Yokoyama et al., theory of the anomalous Josephson effect in nanowires, full text opened). P-30 has no opened benchmark; it is marked as unverified judgement.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-30 | Is the simulated quantity compared with the measured quantity quantitatively (same gate scale, same trend magnitudes), or only by sign of trend? Unverified judgement (no benchmark source opened). | ad hoc, unverified judgement | Fig. 4, S5 |
| P-31 | Does the exchange-field direction required by the model match what the experiment has (axial applied field, EuS magnetization direction)? | ad hoc, C-007 | App. C |

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on all 47 main-text references that have a DOI or arXiv identifier (DOIs taken from the hyperlinks in the PDF; [43] needed a second run because the first timed out). 46 returned "matches" in the first run and [43] matched in the second. Where the script reported "title not found in the reference text", that is an artefact of my transcription of the titles (pi and phi symbols written out) and the first author, year and record agree. Supplement-only references S1-S22 were not individually checked (background / parameter sources) except those repeated from the main list.

Notices found: [17] has an erratum (doi:10.1038/nphys3898, "Erratum: Josephson phi0-junction in nanowire quantum dots"); [48] has an erratum (doi:10.1126/sciadv.adk3281, "Erratum for the Research Article: Universal Josephson diode effect"). The stated reasons were not read. [44] was cited as v1 ("Voltage-tunable field-free Josephson diode"); the current arXiv version v2 is titled "Voltage-tunable Josephson diode at zero applied field" (v1 abs page confirms the cited title). A separate arXiv item (2501.03986, "Matters Arising from S. Vaitiekenas et al., Zero-bias peaks at zero magnetic field in ferromagnetic hybrid nanowires") concerns the interpretation of the Majorana-type claim in [39]; the paper cites [39] only for spin-split superconducting states and no claim leans on the disputed part.

### Reading list candidates (priority high or medium, with role)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Yokoyama, Eto, Nazarov, PRB 89, 195407 | theoretical basis of the mechanism (exchange component along the SO axis) | p. 3 | matches | none found | high |
| [41] Razmadze et al., PRB 107, L081301 | comparison/benchmark: abrupt 0-pi switching that the paper "goes beyond" | pp. 1, 2 | matches | none found | high |
| [44] Telkamp, Zhao, Vaitiekenas, arXiv:2508.12056 | basis of method (offset correction) and prior field-free diode | pp. 1, 6, 7 | matches (v1 title) | none found | high |
| [21] Reinhardt et al., Nat. Commun. 15, 4413 | one of several supports: link diode and phi0 | pp. 1, 3 | matches | none found | medium |
| [46] Maiani et al., PRB 107, 245415 | one of several supports: harmonics and diode | p. 3 | matches | none found | medium |
| [47] Seoane Souto, Leijnse, Schrade, PRL 129, 267702 | support for the "cannot arise from interference" step | p. 3 | matches | none found | medium |
| [48] Davydova, Prembabu, Fu, Sci. Adv. 8, eabo0309 | support for orbital/stray-field contribution | p. 3 | matches | erratum found | medium |
| [35] Liu et al., Nano Lett. 20, 456 | support for stray-field/orbital contribution; EuS properties | pp. 1, 3 | matches | none found | medium |
| [42] Zhao et al., PRL 136, 086302; [43] Nandi et al., arXiv:2601.22051 | one of several supports for 0-pi switching and domain-dependent superconductivity; [43],[44] for noncollinearity | pp. 1, 8 | match | none found | medium |
| [30] Escribano et al. PRB 100, 045301; [37] PRB 104, L041404; [33] PRResearch 2, 033264 | basis of the simulation method (not opened in this run) | p. 3; SM | match | none found | medium |
| [20] Strambini et al., Nat. Nanotechnol. 15, 656 | background for "phase battery" and phi0 | p. 1 | matches | none found | low |

[41] (high) because the novelty claim is a comparison to it; [14] (high) because it supplies the theoretical basis of the argument; [44] (high) because it carries the offset-correction method and the prior diode result. Medium-priority references behind Phase 3 verdicts that turn on what they say ([21], [46], [47], [48], [35], [42], [43]) are read as needed; [30], [37], [33] are methods citations for the simulation and are not opened (marked unverified in the synthesis limits).

### Background references

Matches, low priority, no notices: [1]-[13], [15], [16], [18], [19], [22]-[29], [31], [32], [34], [36], [38], [39], [40]. Exception: [17] carries an erratum notice (see above). [45] is the Supplemental Material of the paper itself.

### Incomplete or placeholder citations

None found: every in-text citation number has an entry, and Ref. [45] points to the Supplemental Material that is present. Fig. 1's caption gate setting (VPG = -5 V) disagrees with the other figures; recorded as an open question (Q-1), not a citation issue.

### Relevant work not cited

None named. Searching was limited to the cited references and their abstracts; no specific uncited source is asserted. (A sentence on prior phase batteries: [20] is cited in the paper but only as an observation of phi0, not as a prior phase battery; see claim C-08.)
