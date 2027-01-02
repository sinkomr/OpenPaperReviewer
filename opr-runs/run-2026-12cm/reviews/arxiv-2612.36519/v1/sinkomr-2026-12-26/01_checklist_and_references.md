# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: all seven. Dropped: C-CONTROLS 2 (blinding/randomization) does not apply to a structural refinement in the usual sense; it is kept only as "analysis choices" under C-STATISTICS 3. C-CONSISTENCY 4 is kept.

Ad hoc items were written for: Rietveld refinement and symmetry testing; PDF analysis; magnetic structure determination and symmetry analysis. None for FINDSPINGROUP classification beyond P-24.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the refinements available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | §2 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tables 1, 2, 6, 7 |
| P-4 | Are uncertainties carried into derived quantities and tests? | C-UNCERTAINTY 2 | §3, §4 |
| P-5 | Is instrument calibration described? | C-UNCERTAINTY 3 | §2 |
| P-6 | Is there a comparison in which the effect should be absent or a sensitivity test (could the data see the distortion)? | C-CONTROLS 1 | §3, §4 |
| P-7 | Is every ordinary alternative to the headline tested? | C-CONTROLS 3 | §4 |
| P-8 | Are all processing steps described? | C-PROCESSING 1 | §2 |
| P-9 | Is unprocessed data available? | C-PROCESSING 2 | whole paper |
| P-10 | Do features survive reasonable processing/model choices? | C-PROCESSING 3 | §3 |
| P-11 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | §5 |
| P-12 | Do independent lines of evidence support the headline? | C-EVIDENCE 2 | §3 |
| P-13 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, §5 |
| P-14 | Do values exceed established limits? | C-EVIDENCE 4 | Tables 1–7 |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | §4 |
| P-17 | Do figures and tables show what the text says? | C-CONSISTENCY 3 | Figs 1–7, Tables |
| P-18 | Do panels shown as separate show different data? | C-CONSISTENCY 4 | Figs 1, 4 |
| P-19 | Sample size and unit of replication stated? | C-STATISTICS 1 | §2 |
| P-20 | Effect sizes, not only thresholds? Analysis choices disclosed? | C-STATISTICS 2, 3 | §4 |
| P-21 | Does scatter fit the measurement? | C-STATISTICS 4 | Figs 1, 5 |
| P-22 | Are profile residuals, χ² and weighted profile R factors reported for both models, since line-shape evidence lives in the profile? Benchmark: Toby, Powder Diffr. 21, 67 (2006), doi:10.1154/1.2179804 | ad hoc | §3.1 |
| P-23 | Is Hamilton's ratio test applied with the right parameter count, critical value, weighted R factor and nested models? Benchmark: Hamilton, Acta Cryst. 18, 502 (1965), doi:10.1107/S0365110X65001081 | ad hoc | §4 |
| P-24 | Is the magnetic space group consistent with what the method can determine (powder averaging leaves the in-plane moment azimuth undetermined in a uniaxial metric)? Benchmark: Shirane, Acta Cryst. 12, 282 (1959), doi:10.1107/S0365110X59000871 | ad hoc | Tables 7, Fig. 6 |
| P-25 | Does the structural symmetry claim respect the symmetry that magnetic order imposes on the lattice? Benchmark: Perez-Mato et al., Annu. Rev. Mater. Res. 45, 217 (2015), doi:10.1146/annurev-matsci-070214-021008 | ad hoc | §1, §4 |
| P-26 | PDF: are correlated-motion and instrument-damping terms treated, and are nested models refined to consistent minima? Benchmark: Farrow et al., J. Phys.: Condens. Matter 19, 335219 (2007), doi:10.1088/0953-8984/19/33/335219 | ad hoc | §3.2 |

## Part B: Reference triage

Record checks for references with identifiers are run in Phase 7 (`verify_citations.py`). Records were confirmed during Phase 4 for those opened.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 3 Przeniosło et al. 2014 | the proposal being rebutted (monoclinic) | §1, §5 | high |
| 4 Fabrykiewicz et al. 2017 | the proposal being rebutted; S211 argument; forbidden reflection | §1, §3, §4, §5 | high |
| 5 Stephens 1999 | basis of strain model and constraints | §1, §4 | medium |
| 6 Martinelli et al. 2026 | source of neutron structures, coexistence, Tables 4–7 | §1, §4 | high |
| 20 Hamilton 1965 | basis of the significance test | §4 | high |
| 22 Leineweber 2011 | strain tensor need not obey crystal symmetry | §4 | medium |
| 23 Schönau et al. 2007 | PZT example | §4 | low |
| 28 Yu et al. (FINDSPINGROUP) | spin-space classification | §4 | medium |
| 29 Šmejkal et al. 2020 | hematite altermagnetic character | §4 | medium |
| 30 Galindez-Ruales et al. 2025 | hematite altermagnetism, transport | §4 | medium |
| 24–27 | prior tilting interpretation | §4 | low |

Background, low priority: 1, 2, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21 (entry garbled: title and authors mixed, "Capillas, C. & Tasci, E.S. (2011). G. de la Flor…").

Incomplete or malformed entries: 21, 23 (author list split around the year and venue), 25 ("Rev. A 136" for Physical Review 136), 29 (journal field printed as "J.Sci. Adv.").

Relevant work not cited: the symmetry relation between magnetic space group and crystal structure (Perez-Mato et al. 2015, above); Shirane 1959 on the limits of powder neutron diffraction for moment direction.
