# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Current-sourced I-V measurement of a four-layer lateral device (snapback, gate, slew rate, pulsed gate): **ad hoc items written** (P-25 to P-27).
2. Avalanche-multiplication analysis by the empirical ln(1-1/M) against ln(V) fit: **ad hoc items written** (P-28).
3. Kelvin probe force microscopy used for a depletion width and a critical field: **ad hoc item written** (P-29).
4. Temperature- and sweep-rate-dependent transport in air: **ad hoc item written** (P-30).
5. Scanning photocurrent mapping and optical triggering: covered by the core cards (controls, uncertainty); no ad hoc item.
6. HAADF-STEM and electron diffraction: covered by the core cards; no ad hoc item, since no headline claim rests on the atomic structure.
7. Water-assisted CVD edge epitaxy: taken from reference 33; no ad hoc item.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; p. 13 |
| P-2 | Is the analysis (extraction of VBO, VH, ΔV, IL, IH, M and n) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 1f, 2d to 2h, 3d, 3e, 4c |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | 183 V, 175 V, n = 32, 70 mV, 1 µm, 1 MV/cm, 70% |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | ECritical = VBO/W; n from the fit |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | KPFM, laser power at the sample, stage temperature, SMU in current-source mode |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | snapback in single-domain, single-junction and three-layer devices; light away from J2 |
| P-7 | Were steps taken to stop expectation shaping the data (ordering, selection of the device shown)? | C-CONTROLS 2 | choice of the 183 V device; order of temperatures, powers and sweep rates |
| P-8 | Is every ordinary alternative to each headline interpretation tested by a measurement? | C-CONTROLS 3 | avalanche; regenerative four-layer action; depletion lag; photomultiplication |
| P-9 | Is each processing step between raw data and figure described? | C-PROCESSING 1 | pulsed measurements (Fig. 2a, 2c), M in Fig. 1f, box plots |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | time traces behind Fig. 2c and 2h; I-V behind Fig. 1f |
| P-11 | Do the features survive reasonable changes of processing choices? | C-PROCESSING 3 | fit range and baseline current in Fig. 1f |
| P-12 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | the device is a thyristor (title) |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | avalanche; latching; bistability |
| P-14 | Does each conclusion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract and conclusion: ESD protection, stability, fast switching, standby power |
| P-15 | Does any value lie beyond an established limit or far beyond earlier values, and is that addressed? | C-EVIDENCE 4 | n = 32; 183 V on a bilayer; on-state voltage of tens of volts |
| P-16 | Are the same samples and values given everywhere, including the preprint listing? | C-CONSISTENCY 1 | 183 V against the distribution; spot size; thickness; open gate against CG = 0 V |
| P-17 | Can the derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | 183 V / 1 µm; 183 - 175 V; 70% |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Fig. 1f against 1d; Fig. 2c, 2h, 2i; Fig. 3c against 3a |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2a, 2f, 3a; Fig. 4b against 4d |
| P-20 | Is the number of independent samples stated, with the unit of replication? | C-STATISTICS 1 | all box plots; "Several ... devices" |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | gate, temperature, power and slew-rate trends |
| P-22 | Are the choices that affect the result disclosed (which device is shown, exclusions)? | C-STATISTICS 3 | Fig. 1d as "maximum"; representative curves |
| P-23 | Is the scatter what the stated measurement should give? | C-STATISTICS 4 | box plots; Fig. 3d error bars against Fig. 3a |
| P-24 | (none from the user: standard review) | user | not applicable |
| P-25 | Is switching between two states shown at a fixed bias (voltage source and load, gate pulse, state persisting after the pulse), and not only as an S-shaped curve traced under current control? Benchmark: C-004 describes thyristors as devices that "can be switched between two different conductance states"; the paper's own definition of latching (p. 7) is the test. | ad hoc | Fig. 2c, 2h, 2i; abstract |
| P-26 | Is the snapback shown to need the four-layer structure, by measuring single-domain, single-junction and three-layer devices the same way? Benchmark: C-004 reports thyristor-like voltage-current characteristics "as a bulk phenomenon" in a material with no junctions; C-005 reports current-controlled negative differential resistance from Joule heating. | ad hoc | abstract 3; p. 3 |
| P-27 | Is the on-state voltage consistent with conduction through forward-biased junctions, whose drop cannot exceed about the band gap per junction? Benchmark: band-gap emission energies of the two materials in C-002 (1.53 and 1.6 eV for monolayers). | ad hoc | p. 5; Fig. 1d, 2a, 2d, 4b |
| P-28 | For the multiplication fit: is M defined against a stated saturation current, is the fit range stated, and does the fitted range belong to the device and breakdown voltage it is quoted for? Benchmark: C-001 defines "M = IDS/Isat" and fits the same linear form. | ad hoc | Fig. 1f; abstract 5 |
| P-29 | Is the field computed with the depletion width at the operating bias? Benchmark: C-003, in which the depletion width of a two-dimensional junction grows linearly with the potential across it. | ad hoc | p. 5; abstract 4 |
| P-30 | For sweeps over seconds in air: is drift from traps and adsorbates checked (repeat sweeps, return to the starting condition, order of conditions)? Benchmark: C-001 reports slew-rate-dependent breakdown and threshold shifts from defect states in TMD transistors at comparable sweep rates. | ad hoc | Fig. 1g, 2f, 2g, 3 |

Dropped core-card items: none. P-7 applies in a reduced form (ordering and selection; blinding is not customary for device measurements).

Benchmarks: C-001 to C-005 were opened in this run (access levels in Part B and in the Phase 4 files). No ad hoc item rests on an unverified benchmark.

## Part B: Reference triage

Record check: the nineteen references with an identifier (printed in the paper, or found for the references the argument leans on) were looked up with `verify_citations.py`; all nineteen matched. No correction, retraction or expression of concern was found on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [33] Sahoo et al., Nature 553, 63 (2018) | Basis of the growth method; "one-pot edge-epitaxy" | p. 2 | matches | none | high |
| [36] Verma et al., npj 2D Mater. Appl. 9 (2025) | Basis of the multiplication fit and of reading a large n as efficient avalanche; one of two supports for the attribution to screening and confinement | p. 5 (twice) | matches (article number 23; the paper prints "1-9") | none | high |
| [38] Baliga, IEEE Trans. Electron Devices 28, 257 (1981) | Sole support for "linear relationship ... due to space charge-limited conduction" | p. 8 | matches | none | medium |
| [37] Rosati et al., Nano Lett. 25, 11319 (2025) | Second support for "quantum confinement at the 1D interface" as a cause of efficient avalanche | p. 5 | matches | none | medium |
| [34] Vandoolaeghe et al., arXiv:2509.24465 (2025) | Sole support for built-in potentials and carrier injection being "critical for achieving thyristor functionality" | p. 3 | matches on author, year and identifier; the title on the record is now "Dipolar excitonic quantum wires at atomically sharp lateral interfaces" | none | medium |
| [35] Ramshaw, Power Electronics (1973) | Support for J2 as the controlling junction | p. 3 | matches | none | low |
| [22] Sawano et al., Nature 437, 522 (2005) | Cited with [28] and [29] for "conventional thyristors based on Si, GaAs, and SiC", and in [17] to [22] for surge tolerance | p. 2 | matches | none | medium (the source is about an organic salt, not Si, GaAs or SiC, and bears on the alternatives) |
| [39] to [45] (Miller 1957; Sze and Gibbons; Miller 1955; Logan et al.; van Opdorp and Vrakking; Li et al.; Kim et al.) | Not cited in the main text; apparently for the comparison "which outperforms that of conventional semiconductors" and the comparison of thyristor metrics | reference list only | [39], [40], [41], [45] match; [42], [43], [44] not checked (no identifier printed) | none found | medium as a group; not readable in this run beyond records and one abstract |

Background, low priority: [1] to [16] (2D electronics and integration), [17] to [21] and [23] to [29] (thyristor applications), [30] to [32] (2D transistors, logic, computing). Records checked and matching: [4], [20], [21], [23], [27], [28], [29], [30]. Not checked (no identifier printed): [1] to [3], [5] to [19], [24] to [26], [31], [32]. None was found not to match and none carries a notice. Two notes on use: [23] is a paper on spin-based logic and is cited for thyristor-based "reconfigurable logic"; [17] has no publisher or year.

### Incomplete or placeholder citations

- References [39] to [45] have entries in the list but no citation in the main text.
- Reference [17] (Amerasekera and Duvvury, ESD in Silicon Integrated Circuits) has no publisher, edition or year.
- Reference [36] is printed with pages "1-9"; the record gives article number 23.
- Reference [40] is printed with the record's own misprints ("Unearly Graded", "Gc").
- The text on p. 5 cites "Fig. 2c" for avalanche breakdown at J2, where the band diagram of Fig. 2b seems to be meant.
- The KPFM, FET, layer-number and comparison results are stated with no figure, table or supplementary item named.

### Relevant work the paper does not cite

- Ilatikhameneh et al., "Dramatic Impact of Dimensionality on the Electrostatics of PN Junctions", arXiv:1704.05488, published as IEEE Trans. Nanotechnol. 17, 293 (2018) [C-003]. A reader would expect a treatment of how the depletion width of a two-dimensional lateral junction grows with bias, because the paper derives its critical field from a depletion width.

Two web searches and one further query for earlier four-layer thyristors made from two-dimensional semiconductors returned no specific earlier report. No uncited prior device is therefore named here; the search was not exhaustive.
