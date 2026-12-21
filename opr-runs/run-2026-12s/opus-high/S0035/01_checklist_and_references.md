# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) water-assisted CVD growth of lateral heterostructures with HAADF-STEM/SAED and optical microscopy; (2) DC current-source I–V of a three-terminal PNPN device (blocking, snapback, holding, latching), including pulsed-gate timing and slew-rate variation; (3) empirical Miller multiplication fit, ln(1−1/M) vs ln V; (4) temperature-dependent I–V (Linkam stage); (5) scanning photocurrent mapping and laser-triggered I–V; (6) KPFM (data not shown); (7) FET transfer/output characterisation of single domains (data not shown). Ad hoc items were written for techniques 2, 3, 4 and 5, which carry the headline. None were written for CVD/STEM (supporting, tier 2, routine), KPFM and FET characterisation (data absent, so nothing to check beyond availability).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (I–V curves, box plots) available, with a location? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis (extraction of VBO, VH, ΔV, IL, IH, M and n) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 1f, 2d–h, 3d,e, 4c |
| P-3 | Does each reported quantity (VBO, ΔV, E_critical, n, IL, IH, % reduction) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | abstract; Figs. 1d,f; p. 5 |
| P-4 | Are uncertainties carried into derived quantities (E_critical from VBO and W; n from a fit)? | C-UNCERTAINTY 2 | p. 5; Fig. 1f |
| P-5 | Are instrument calibrations described (temperature stage, laser power at the sample, SMU ranges)? | C-UNCERTAINTY 3 | Methods p. 12; Figs. 3, 4 |
| P-6 | Is there a control in which thyristor action should be absent (single-junction diode, two-junction device, single-domain channel) measured the same way to the same voltage? | C-CONTROLS 1 | abstract "Unlike single-junction 2D diodes"; Fig. 1d |
| P-7 | Are randomisation/blinding or a rule for choosing representative curves stated? | C-CONTROLS 2 | all single-device panels |
| P-8 | For each headline interpretation (PNPN regenerative switching, avalanche at J2, latching, optical triggering), are ordinary alternatives tested by a measurement? | C-CONTROLS 3 | Figs. 1d–g, 2, 3, 4 |
| P-9 | Is each processing step described (how M is defined, the fit range, how box-plot points were extracted)? | C-PROCESSING 1 | Fig. 1f; box plots |
| P-10 | Are unprocessed data for headline results shown or available? | C-PROCESSING 2 | Fig. 1d, 1f |
| P-11 | Do the features survive changes of processing choices (fit range for n)? | C-PROCESSING 3 | Fig. 1f |
| P-12 | Is the evidence for tier-3 claims ("first" 2D thyristor; n outperforming conventional semiconductors) proportionate? | C-EVIDENCE 1 | abstract; conclusion |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each abstract and conclusion statement match a specific result, no more strongly stated? | C-EVIDENCE 3 | abstract; conclusion |
| P-15 | Does any value lie beyond established limits (field across 1.2 nm, spot size below diffraction limit, temperature coefficient of breakdown) without comment? | C-EVIDENCE 4 | abstract; Fig. 4a; Fig. 1g |
| P-16 | Are samples and values the same everywhere (abstract vs listing vs text vs figures; 183 V vs device statistics; spot size; sweep step)? | C-CONSISTENCY 1 | throughout |
| P-17 | Can derived numbers be recomputed (183 V/1 µm; 70% reduction; n from slope)? | C-CONSISTENCY 2 | abstract; p. 5; Fig. 1f; Fig. 4 |
| P-18 | Do figures show what the text says (Fig. 1f "for Fig. d"; Fig. 1e corroborating avalanche; Fig. 2i hysteresis; Fig. 1g inset axis)? | C-CONSISTENCY 3 | Figs. 1, 2 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2a, 2f, 3a |
| P-20 | Is the number of independent devices behind each result stated, with the unit of replication? | C-STATISTICS 1 | Figs. 2d,e,g, 3d,e, 4c |
| P-21 | Are effects reported as sizes with uncertainties? | C-STATISTICS 2 | box plots; trends |
| P-22 | Are choices of representative curves and exclusions disclosed (why 183 V device is shown)? | C-STATISTICS 3 | Fig. 1d vs Fig. 2d |
| P-23 | Is scatter consistent with the measurement (device-to-device spread, sweep noise)? | C-STATISTICS 4 | box plots; overlaid curves |
| P-24 | Is latching demonstrated under conditions where the ON state is not simply forced by the bias source (voltage bias with a load line, gate removed below VBO(CG=0))? | ad hoc, technique 2; benchmark: thyristor latching definition, ref. 18 (Mueller & Hilibrand 1958) and ref. 19 (Blicher) — not opened, unverified judgement | Fig. 2c, 2h, 2i |
| P-25 | Are blocking, holding and breakover quantities extracted by a stated criterion and reported with the bias mode (current vs voltage source), and is bistability shown as two stable states at one bias? | ad hoc, technique 2; benchmark: unverified judgement (standard thyristor characterisation practice, refs. 18, 19, not opened) | Figs. 1d, 2 |
| P-26 | For the Miller fit, is M defined from a stated unmultiplied current, is the fit made on the same data and range as the breakdown quoted, and is n interpreted as a fitting exponent? | ad hoc, technique 3; benchmark: C-001 (Verma et al. 2025, M = IDS/Isat, n = 6–16 in MoS2 FETs) | Fig. 1f; abstract; conclusion |
| P-27 | Is the size of the temperature coefficient of the breakdown consistent with avalanche (Si ≈ +0.1 %/K), and are competing temperature-dependent mechanisms (thermionic emission, traps, contacts) considered? | ad hoc, technique 4; benchmarks: C-002 (Crowell & Sze 1966), C-003 (Avgitas et al., SiPM Vbd ≈ 31 V, 31.2 mV/°C) | Fig. 1g; Fig. 3 |
| P-28 | For optical triggering, are photothermal heating, spot size and power at the sample, and illumination off-junction (control spot) addressed? | ad hoc, technique 5; benchmark: unverified judgement | Fig. 4; Fig. 1e |
| P-29 | For high-voltage lateral devices on SiO2/Si, are substrate potential, substrate leakage and surface/air breakdown excluded as current paths? | ad hoc, technique 2; benchmark: unverified judgement | Fig. 1d; Methods |

No core-card item was dropped; P-7 (blinding) applies only weakly to device physics and is kept as a note-level item.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [33] Sahoo et al., Nature 553, 63 (2018) | basis of a method (one-pot edge-epitaxy growth) | p. 2; Methods implicitly | matches (doi:10.1038/nature25155, looked up in this run) | none found | medium |
| [36] Verma et al., npj 2D Mater Appl 9 (2025) | basis of a method (empirical multiplication model) and theoretical basis of high n | p. 5 (twice) | matches (doi:10.1038/s41699-024-00521-5, found and opened in this run) | none found | high (supplies the method behind the headline n = 32) |
| [37] Rosati et al., Nano Lett. 25, 11319 (2025) | one of two supports for attributing high n to "reduced dielectric screening ... quantum confinement at the 1D interface" | p. 5 | matches (doi:10.1021/acs.nanolett.5c02447, pages 11319–11324) | none found | medium |
| [34] Vandoolaeghe et al., arXiv:2509.24465 | sole support for "built-in potentials ... enabling gate-tunable carrier modulation and selective carrier injection ... critical for achieving thyristor functionality" | p. 3 | record exists; script lookup failed (HTTP 429); arXiv API in this run: current title "Dipolar excitonic quantum wires at atomically sharp lateral interfaces" (v3, 2 Feb 2026), differing from the title cited, journal DOI 10.1021/acs.nanolett.6c02624 | none found | medium |
| [35] Ramshaw, Power Electronics (1973) | background/theoretical basis for J2 as controlling junction | p. 3 | matches (doi:10.1007/978-94-011-6916-5) | none | low |
| [38] Baliga, IEEE TED 28, 257 (1981) | sole support for "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction" | p. 8 | identifier not given in the paper; Crossref in this run: doi:10.1109/T-ED.1981.20324, volume 28, pages 257–264 — matches | none found | medium |
| [22] Sawano et al., Nature 437, 522 (2005) | cited with [28], [29] for "conventional thyristors based on Si, GaAs, and SiC"; also for thyristor applications | p. 1–2 | matches (doi:10.1038/nature04087) | none found | medium (possible misuse) |
| [23] Dery et al., Nature 447, 573 (2007) | cited for thyristor application "reconfigurable logic" | p. 2 | not checked (no identifier given) | — | low |
| [45] Kim et al., ACS Nano 16, 5376 (2022) | listed but not cited in text; relevant prior avalanche work in WSe2 | reference list only | matches (doi:10.1021/acsnano.1c08104) | none found | low |
| [39]–[44] Miller (Si, Ge), Sze & Gibbons, Logan et al. (GaAs), van Opdorp (SiC), Li et al. (GaN) | presumably comparison benchmarks for n (no in-text citation) | reference list only | [39], [40], [41], [42] match (DOIs looked up; [40] record title reads "...Unearly graded..." as in the paper); [43], [44] not checked | none found | low |

Background, low priority: [1]–[3], [5]–[17], [19], [24]–[29], [31], [32] (no identifiers given; not checked); [4], [20], [21], [30] match their DOIs. A DOI I tried for [18] from memory did not match (the record is a different 1958 article), so [18] is marked not checked rather than mismatched: the paper gives no identifier for it.

### Incomplete or placeholder citations

- Refs [39]–[45] appear in the list but are not cited anywhere in the main text; they presumably belong to a comparison in the missing supplementary material (the text on p. 9 mentions "A comparison of different material-based thyristor's performance metrics" without a figure or table).
- [17] (Amerasekera & Duvvury, ESD in Silicon Integrated Circuits) has no publisher or year.
- [40] title as printed: "Avalanche Breakdown Voltages of Abrupt and Unearly Graded P-N Junctions in Gc, Si, GaAs, AND GaP" (garbled "Linearly", "Ge"), matching the garbled Crossref record.
- "Supplementary files available online" (p. 12) with no location.

### Relevant work not cited

- Work establishing avalanche breakdown temperature coefficients (C-002, Crowell & Sze 1966) would be expected where the paper uses the sign of the coefficient as its test for avalanche (Fig. 1g); a reader would want the expected magnitude, which C-003 gives for Si (≈ 0.1 %/K at Vbd ≈ 31 V).
- Ref [45] (avalanche in WSe2 FETs) and [36] are in the list; no further uncited work is named here, because a search in this run (one standard web search) found no earlier report of a 2D-material PNPN thyristor and could not establish that none exists.

## Reading list for Phase 4

High priority: [36]. Medium priority with a claim leaning on them: [33], [34], [37], [38], [22]. Plus sources the review itself brings in: C-002 (Crowell & Sze), C-003 (Avgitas et al. SiPM).
