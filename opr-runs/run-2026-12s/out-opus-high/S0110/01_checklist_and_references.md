# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. DC four-probe I–V switching measurements, read as "diode-like" critical-current asymmetry (headline) — ad hoc items written (P-24 to P-28).
2. Comparison of two cryostats to test self-heating (headline) — ad hoc items written (P-29 to P-32).
3. R(T) for Tc (headline H1, routine) — covered by core items; no ad hoc items.
4. GI-XRD, Raman and SEM for phase and morphology (supports the weak-link hypothesis, not a headline) — ad hoc items written (P-33, P-34), marked unverified judgement.
5. Energy2D finite-difference heat-transfer simulation (headline H10) — ad hoc items written (P-35, P-36).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the I–V, R(T), XRD and Raman data behind the figures available anywhere? | C-AVAILABILITY 1 | whole paper; no statement |
| P-2 | Is the η extraction and the simulation set-up described precisely enough to reproduce? | C-AVAILABILITY 2 | Eq. 1, p. 8; §3.2.5, p. 9 |
| P-3 | Do Tc, the switching currents and η carry uncertainties? | C-UNCERTAINTY 1 | Fig. 1a; Eq. 1 values, p. 8 |
| P-4 | Is the 1 mA current step (and any reading error) propagated into η and into the "77.5%" reduction? | C-UNCERTAINTY 2 | p. 8 |
| P-5 | Is the sample-temperature calibration in each cryostat described, so that "T = 4.5 K" means the same in both? | C-UNCERTAINTY 3 | Fig. 4a,b; Methods p. 4 |
| P-6 | Is there a measurement in which the claimed effect (thermally induced asymmetry) should be absent, and is it absent there? | C-CONTROLS 1 | Fig. 4b, 4d |
| P-7 | Were steps taken against expectation bias (e.g. choice of "representative" curves)? | C-CONTROLS 2 | Figs. 1, 4 |
| P-8 | For the electrothermal interpretation, are the ordinary alternatives (thermometry offset, sample change between runs, remanent field, different contacts, different temperature) tested by measurement? | C-CONTROLS 3 | §3.2.4, pp. 7–8 |
| P-9 | Is each step from raw I–V to the switching currents used in η stated (which point is taken as the switch)? | C-PROCESSING 1 | Eq. 1, p. 8 |
| P-10 | Are unprocessed I–V data shown for the headline values? | C-PROCESSING 2 | Fig. 4 |
| P-11 | Does η depend on the reading choice (last zero-voltage point vs first resistive point)? | C-PROCESSING 3 | Eq. 1, Fig. 4 |
| P-12 | Is the evidence proportionate to each claim (no tier-3 claims expected)? | C-EVIDENCE 1 | all headlines |
| P-13 | Does more than one independent kind of measurement support the electrothermal attribution (e.g. sweep-rate dependence, pulsed I–V, thermometry on the chip)? | C-EVIDENCE 2 | pp. 8–10 |
| P-14 | Is each statement in the abstract and conclusion traceable to a result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Conclusion |
| P-15 | Does any value lie beyond established limits (e.g. Tc of Mo)? | C-EVIDENCE 4 | Fig. 1a |
| P-16 | Are the same samples (number, thickness) named everywhere, with data for each sample named? | C-CONSISTENCY 1 | Abstract, Intro, Methods, Results, Conclusion |
| P-17 | Can η values, the "77.5%" and "4.4-fold" be recomputed from the plotted I–V curves? | C-CONSISTENCY 2 | p. 8 |
| P-18 | Does each figure show what the text and caption say (e.g. "distinct I+ and I- branches"; "current-direction asymmetry"; peak assignments)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-19 | Are panels labelled as separate measurements actually different data (Fig. 1b vs Fig. 4a vs Fig. 2b)? | C-CONSISTENCY 4 | Figs. 1b, 2b, 4a |
| P-20 | How many independent films and sweeps underlie each result? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 (kept only for effect size; no significance tests are used) | p. 8 |
| P-22 | How were the "representative" curves chosen; were other curves measured and not shown? | C-STATISTICS 3 | Figs. 1b, 2b, 4 |
| P-23 | Is the scatter in the data consistent with the measurement (curves that look piecewise-linear point-to-point at 1 mA steps)? | C-STATISTICS 4 | Figs. 1, 4 |
| P-24 | Is the diode figure of merit defined from the two switching (critical) currents of opposite polarity, η = (Ic+ − \|Ic−\|)/(Ic+ + \|Ic−\|), each measured as the superconducting-to-resistive transition, rather than from a switching and a retrapping current? | ad hoc; benchmark: Nadeem, Fuhrer & Wang review ([3], arXiv:2301.13564, Eq. 7 and Fig. 1); Hou et al., PRL 131, 027001 (2023) | Eq. 1, p. 8 |
| P-25 | Are Ic+ and Ic− each measured starting from the superconducting state (e.g. separate sweeps from zero, or both switching events of a closed loop), so that hysteresis cannot masquerade as polarity asymmetry? | ad hoc; benchmark: Hou et al. PRL 131, 027001 (2023); [3] | Methods p. 4; Figs. 1, 4 |
| P-26 | Is the field-odd signature of an SDE (sign change of ΔIc under B → −B) tested when a field-dependent nonreciprocity is claimed? | ad hoc; benchmark: [3]; Hou et al. (2023); paper's own description of [13], p. 2 | Fig. 1c, p. 4 |
| P-27 | Are switching-current statistics (several sweeps per condition) reported, given that switching is stochastic? | ad hoc; benchmark: unverified judgement (standard practice in switching-current measurements) | Figs. 1, 4 |
| P-28 | Are instrument offsets and polarity-dependent circuit effects (thermoelectric EMFs, source offsets) excluded, since the paper invokes "polarity-dependent electrical or thermal asymmetry of the measurement circuit"? | ad hoc; benchmark: unverified judgement | p. 8 |
| P-29 | Is the retrapping (resistive → superconducting) current used as the heating-sensitive quantity, as in the standard self-heating picture of hysteresis? | ad hoc; benchmark: Courtois et al., PRL 101, 067002 (2008); Gurevich & Mints [32] | pp. 8, 10 |
| P-30 | Is the dependence on cooling tested within one cryostat (sweep rate, dwell time, pulsed current, exchange-gas pressure) rather than only across two cryostats that differ in many ways? | ad hoc; benchmark: Courtois et al. (2008); unverified judgement for the specific tests | §3.2.4 |
| P-31 | Is the sample temperature in each cryostat verified (e.g. by R(T) or Ic(T) on the same sample in both)? | ad hoc; benchmark: unverified judgement (standard cryogenic practice) | Fig. 4a,b |
| P-32 | Is the dissipated power at switching and retrapping estimated and compared with an estimated heat-escape conductance for each mount? | ad hoc; benchmark: Gurevich & Mints [32] (metadata only); Courtois et al. (2008) | pp. 8–9 |
| P-33 | Is the XRD wavelength stated and are the reflections indexed against reference patterns, with relative phase fractions? | ad hoc; benchmark: unverified judgement | Fig. 3a, p. 6 |
| P-34 | Is the Raman assignment to MoO₃ supported by more than one of its characteristic modes, with a source that reports MoO₃ modes? | ad hoc; benchmark: unverified judgement; [31] as cited | Fig. 3b, p. 6 |
| P-35 | Are cryogenic (4–12 K) material properties used, given that heat capacities and conductivities differ by orders of magnitude from room-temperature values? | ad hoc; benchmark: unverified judgement (standard low-temperature physics) | §3.2.5, p. 9 |
| P-36 | Does the simulation include the heat source (Joule power), the boundary conditions and the convective coefficient, so that its time scales can be compared with the current sweep? | ad hoc; benchmark: unverified judgement | §3.2.5, Fig. 6 |

Dropped from the core cards: none dropped entirely. C-CONTROLS 2 (blinding/randomisation) is kept but expected to be a note only. C-STATISTICS 2 is kept only for effect sizes, since the paper uses no significance tests.

## Part B: Reference triage

Record checks were made with `verify_citations.py` on DOIs found by Crossref bibliographic search (the paper prints no DOIs). The DOIs for [10], [11], [18], [33] were supplied by hand after the Crossref top hit was a different paper; the script then confirmed each against the reference text.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Nadeem, Fuhrer, Wang, Nat. Rev. Phys. 5, 558 (2023) | background; also defines the SDE figure of merit that Eq. 1 is meant to quantify | p. 1 | matches (doi:10.1038/s42254-023-00632-w) | none | high (benchmark for η definition, P-24) |
| [13] Ando et al., Nature 584, 373 (2020) | comparison/benchmark: the SDE signature (B-odd ΔIc) | pp. 1, 2 | matches (doi:10.1038/s41586-020-2590-4) | none | medium |
| [32] Gurevich & Mints, Rev. Mod. Phys. 59, 941 (1987) | theoretical basis of the electrothermal argument (one of two) | p. 8 | matches (doi:10.1103/revmodphys.59.941) | none | high |
| [33] Viña et al., Phys. Rev. B 68, 224506 (2003) | theoretical/experimental basis of electrothermal argument (one of two) | p. 8 | matches (doi:10.1103/PhysRevB.68.224506) | none | medium |
| [31] Wu et al., Small 14, 1802276 (2018) | sole support for the Raman assignment of 821 cm⁻¹ to MoO₃ | p. 6 | matches (doi:10.1002/smll.201802276); by its title the paper is about MoO₂, not MoO₃ | none | medium |
| [34] Xie, Phys. Teach. 50, 237 (2012) | basis of the simulation method (Energy2D) | p. 9 | matches (doi:10.1119/1.3694080) | none | medium |
| [35] Shanks et al., Phys. Rev. 130, 1743 (1963) | source of a number (Si thermal conductivity, 300–1400 K) | p. 9 | matches (doi:10.1103/physrev.130.1743) | none | medium |
| [36] Zhu, Phys. Rev. B 50, 6053 (1994) | source of a number (SiO₂ thermal conductivity) | p. 9 | matches (doi:10.1103/physrevb.50.6053) | none | medium |
| [37] Firoz et al., Meas. Sci. Technol. 22, 024012 (2011) | source of a number (thin-film thermal properties; which value is not stated) | p. 9 | matches (doi:10.1088/0957-0233/22/2/024012) | none | low |
| [16] Carapella et al., Phys. Rev. B 81, 054503 (2010) | background (vortex diode in F/S bilayer) | p. 2 | matches; text says the observation was "in 2009", record year 2010 | none | low |
| [15] G. Hu et al., Nano Res. 18, 94907068 (2025) | background; cited in the text for "In 2007, Hu et al. theoretically proposed…" | pp. 2, 3 | matches as a record; but the text's description fits [27] (J. Hu, C. Wu, X. Dai, PRL 99, 067004, 2007), not [15] | none | low |

**Background, low priority:** [1], [2], [4]–[12], [14], [17]–[30]. Records match for all except: [2] (doi:10.1126/sciadv.1602390) and [7] (doi:10.1126/sciadv.ado1502), whose reference entries give no year (the records are 2017 and 2024), reported by the script as year mismatches. Notices: [23] (doi:10.1038/s41563-022-01300-7) carries a correction (doi:10.1038/s41563-022-01340-z); [25] (doi:10.1038/s42005-023-01409-4) carries a correction (doi:10.1038/s42005-023-01448-x). No claim of this paper's argument leans on [23] or [25].

### Incomplete or mismatched citations in the text

- p. 2: "In 2007, Hu et al. theoretically proposed an asymmetric Josephson supercurrent … [15]" — [15] is a 2025 experimental paper; the 2007 proposal is [27].
- p. 2: "Nonreciprocal transport has been observed in the superconducting fluctuation regime … [13, 14]" — [13] is the Ando et al. SDE paper; [2] (Wakatsuki et al.) is the fluctuation-regime paper in the list. Not checked further (background).
- p. 3: "Zero-field and B even [7] responses" and "[15, 27]" for zero-field and B-even SDEs — numbering appears shifted, background only.
- p. 2: "the Py/Nb vortex-diode observation … [16, 17]" — [17] (2023) is a direct-imaging study; whether it concerns Py/Nb was not checked (background).
- [2], [7]: year missing.
- p. 8: the nominal cooling capacities "approximately 1-1.5 W at 4.2 K" (CCR) and "0.2-0.5 W" (14 T system) have no source.

### Relevant work not cited

- Y. Hou et al., "Ubiquitous Superconducting Diode Effect in Superconductor Thin Films", Phys. Rev. Lett. 131, 027001 (2023), doi:10.1103/PhysRevLett.131.027001 (record checked; full text opened as arXiv:2205.09276). A reader would expect it because it reports SDEs in plain superconducting thin films without engineered junctions, explicitly separates the switching current Ic± from the retrapping current Ir± and attributes the low Ir to self-heating.
- H. Courtois et al., "Origin of Hysteresis in a Proximity Josephson Junction", Phys. Rev. Lett. 101, 067002 (2008), doi:10.1103/PhysRevLett.101.067002 (record checked; full text opened as arXiv:0805.4524). It demonstrates directly that switching/retrapping hysteresis comes from electron overheating in the resistive state, the mechanism the paper invokes.
- The classic self-heating hotspot treatment of switching/retrapping in thin-film microbridges (Skocpol, Beasley and Tinkham, J. Appl. Phys., 1974) would also be expected, but the DOI I tried did not resolve to it, so it is not cited in this review.
