# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) STM topography and constant-height dI/dV and current mapping in a single-gate geometry; (2) quasiparticle-interference (QPI) imaging; (3) FFT-based extraction of crystal-lattice parameters and Bragg-peak amplitudes; (4) in situ tip-contact (Corbino) transport; (5) point spectroscopy against gate voltage, magnetic field and temperature; (6) comparison with transport on a different device (ref. 10). Ad hoc items were written for techniques 1, 2, 3 and 5, which carry the headline; technique 4 is covered by the core cards and Q-7; technique 6 by Part B.

No core-card item was dropped. Two items apply with a reduced meaning: P-7 (blinding and randomization) applies to how images and locations were chosen, not to allocation.

### Core cards

| Id | Question (short form) | Source | Where in the paper |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and is the place stated? | C-AVAILABILITY 1 | whole paper; no statement |
| P-2 | Is the analysis code available, or the analysis described to be repeatable (FFT peak-picking, Bragg amplitude, Ω neighbourhood, peak fitting in Fig. 4e)? | C-AVAILABILITY 2 | Methods pp. 16–17; Fig. 4e, f |
| P-3 | Does each headline quantity carry an uncertainty, and is its origin stated (nCrystal, θ, g = 16.0 ± 1.1, Tc 3.1 K and 4.2 K, n)? | C-UNCERTAINTY 1 | Figs. 2i–k, 3i–k, 4f |
| P-4 | Are uncertainties carried into derived quantities (n from VG, nCrystal/n, g from ΔAB)? | C-UNCERTAINTY 2 | pp. 3, 6, 10; Methods |
| P-5 | Is the calibration of each instrument and of the gate-to-density conversion described (d, ε, n0, E0, bias divider, lock-in)? | C-UNCERTAINTY 3 | p. 3; Methods p. 15 |
| P-6 | Is there a comparison in which each claimed effect should be absent and is shown absent (outside the crystal range, other temperatures; B-field controls)? | C-CONTROLS 1 | Figs. 2a, b, g, h; 3; 4 |
| P-7 | Were steps taken against selection: how representative images, tips and locations were chosen; blinding of peak-picking? | C-CONTROLS 2 | Figs. 2–4; ED5–12 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (CDW with a Fermi-surface vector, tip or setpoint artefact, strain or stacking disorder, spin/Landau-level effects on the field response)? | C-CONTROLS 3 | Discussion; pp. 6–7, 10 |
| P-9 | Is every processing step between raw data and the plotted result described (Gaussian masks, smoothing, normalization, FFT windows)? | C-PROCESSING 1 | Methods pp. 16–17 |
| P-10 | Are unprocessed data shown alongside processed ones for the key results (raw dI/dV maps, spectra, FT without mask)? | C-PROCESSING 2 | Figs. 2, 4; ED6–11 |
| P-11 | Do the features survive reasonable changes in processing (mask width, peak neighbourhood, ΔAB peak definition)? | C-PROCESSING 3 | Figs. 3i, j, 4f |
| P-12 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H4, H5, H7, H8, H10 |
| P-13 | Is each headline claim supported by more than one independent kind of measurement? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each conclusion in the abstract and discussion correspond to a result in the body, stated no more strongly? | C-EVIDENCE 3 | abstract; p. 12 |
| P-15 | Does any quoted value lie beyond an established limit (g = 16; 30 nm period; modulation depth 1:2; crystal temperatures 3–4 K)? | C-EVIDENCE 4 | pp. 5, 10, 11 |
| P-16 | Are samples, devices and values the same wherever they appear (one device; 3.1 vs 3.3 K; 4.2 vs 4.14 K; −2.57 vs −2.55 V; abstract wording vs listing)? | C-CONSISTENCY 1 | abstract; Figs. 2–4; ED10 |
| P-17 | Can the quoted numbers be recomputed (g from ΔAB, nCrystal from period, ratio nCrystal/n, flux per cell)? | C-CONSISTENCY 2 | pp. 6, 10; Fig. 2i, 4f |
| P-18 | Do figures show what the text says, with axes, units and scale bars (e.g. ED12 text against caption, ED11 panel size)? | C-CONSISTENCY 3 | pp. 10, 31, 30 |
| P-19 | Where panels are presented as separate measurements, do they show different data (Fig. 2 a–h against ED5–7; Fig. 3 a–c against ED9)? | C-CONSISTENCY 4 | Figs. 2, 3; ED5–9 |
| P-20 | Is the number of independent units (devices, locations, tips, cool-downs) behind each result stated? | C-STATISTICS 1 | whole paper; one device |
| P-21 | Are conclusions based on effect sizes with uncertainties and not only on a visual threshold ("clear", "abrupt")? | C-STATISTICS 2 | pp. 5–9 |
| P-22 | Were data choices (which images to show, exclusions, stopping rule, setpoints) disclosed? | C-STATISTICS 3 | Methods; ED captions |
| P-23 | Does the scatter fit the measurement (Fig. 2i–k with no error bars; Fig. 4f points against line)? | C-STATISTICS 4 | Figs. 2i–k, 4f |

### Ad hoc items

| Id | Question | Technique | Benchmark source | Where |
|---|---|---|---|---|
| P-24 | Is the electronic (not topographic or setpoint) origin of the contrast shown: topography without contrast, contrast independent of setpoint and tip, and reproduced with more than one tip? | STM/STS mapping | Fischer et al., Rev. Mod. Phys. 79, 353 (2007) [doi:10.1103/RevModPhys.79.353] (abstract read in Phase 7, C-012: a reproducibility benchmark for STS only) | Methods p. 15; ED1 |
| P-25 | Are crystal wavevectors and amplitudes extracted with a stated peak-finding procedure, window and uncertainty, so that nCrystal and θ have error bars? | FFT lattice analysis | Fischer et al., Rev. Mod. Phys. 79, 353 (2007) | Methods pp. 16–17; Fig. 2i–k |
| P-26 | Is the Fermi surface measured at the same gate voltage, field and temperature as the order, and are all candidate vectors (intra- and inter-pocket, inter-flavour, inter-layer) compared with the observed wavevector, before nesting is excluded? | QPI / nesting | Grüner, Rev. Mod. Phys. 60, 1129 (1988) [doi:10.1103/RevModPhys.60.1129] (abstract read in Phase 7, C-011; the nesting test itself is the reviewer's own reasoning) | Fig. 1b–d; ED3, ED7 |
| P-27 | Is the field response separated from spin Zeeman splitting, Landau quantization of the itinerant carriers and field-induced density change, with field reversal and the zero-field A/B symmetry stated? | field-dependent STS | Xiao, Chang, Niu, Rev. Mod. Phys. 82, 1959 (2010) [arXiv:0907.2021] (orbital moment and Berry curvature of Bloch electrons) | Fig. 4; ED11, ED12 |
| P-28 | Is a "Pomeranchuk-like" strengthening with temperature supported by a thermodynamic or entropy measurement, and separated from domain or stripe rearrangement and from tip or setpoint changes? | temperature series | Rozen et al., Nature 592, 214 (2021) [arXiv:2009.01836] | Fig. 3j, k; ED10 |

## Part B: Reference triage

The paper has 61 references. Record lookups were run on 28 references that have an arXiv identifier or a DOI that I supplied, using `verify_citations.py` (output kept in the work folder): 25 match, 1 year mismatch, 2 not found (my recalled DOIs for refs. 31 and 56 were wrong; the references themselves are not in doubt and were not checked further). The other references were not looked up (no identifier in the paper): marked `not checked`.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 10 Deng et al., arXiv:2508.15909 | source of the (n, E) phase diagram (Fig. 1e), the band-structure picture, the orbital-magnetism phase space and the statement about resistance fluctuations in the triangular region | pp. 3, 4, 10; Fig. 1e; ED2, ED3 | matches (arXiv v2, March 2026) | none found | high |
| 1 Dong et al., PRL 133, 206503 | theoretical basis of the anomalous-Hall-crystal reading and of the honeycomb two-site description | abstract; pp. 2, 7 (with 5) | matches | none found | high |
| 5 Zhou, Yang, Zhang, PRL 133, 206504 | theoretical basis, cited with 1 for the honeycomb sublattice description | p. 7 | matches | none found | medium |
| 7 Dong et al., arXiv:2604.00114 | theory of metallic Wigner crystals | abstract | matches | none found | high |
| 8 Han et al., arXiv:2604.00113 | transport evidence for metallic Wigner crystal in rhombohedral graphene | abstract | matches | none found | high |
| 9 Abouelkomsan et al., arXiv:2608.00167 | theory of several electron crystals including self-doped crystals | abstract | matches | none found | high |
| 59 Morissette et al., arXiv:2503.09954 | cited in ED2 caption for device-to-device variation of the anomalous-Hall region | ED2 caption p. 19 | matches | none found | medium |
| 36 Qin et al., arXiv:2504.05129 | stripe order in R6G transport; background for real-space order | p. 2 | year differs (record: first posted 2025; the version read is v5 of June 2026, so the cited year is that of the latest version) | none found | medium |
| 48–51 Pomeranchuk effect (Richardson; Rozen; Saito; Spivak–Kivelson) | basis for the "Pomeranchuk-like" reading | p. 9 | all four match | none found | medium |
| 3, 4, 2 AHC theory | background on AHC | abstract; p. 2 | match | none found | low |
| 53 Liu et al., Science 375, 321 | basis of the tip-contact Corbino method | Methods p. 16 | matches | none found | medium |
| 56, 57 (CDW amplitude method) | basis of the RMS-over-neighbourhood amplitude | Methods p. 17 | 57 matches; 56 not found (my DOI) | none found | low |

### Background references (low priority)

Refs 11–35, 37–47, 52, 54, 55, 58, 60, 61: background or fabrication references. Records checked for 11, 21, 37, 38, 46, 47, 52, 58, 61 (all match). The rest were not checked (no identifier in the paper). Refs 15 and 45 are the same work (Tsui et al., Nature 628, 287–292, 2024) listed twice. No background reference was found with a mismatch, a missing record or a notice.

### Incomplete or placeholder citations

- Refs 15 and 45 are duplicates (Cosmetic).
- No placeholder citations such as "[ref]" were found; all in-text numbers have list entries.
- Text on p. 3 says previous transport "revealed strongly fluctuating resistance (Extended Data Fig. 2)" and cites ref. 10; ref. 10 as read does not report resistance fluctuations (see Phase 4); ED2 appears to hold new data from the same device.

### Relevant work not cited

- Grüner, "The dynamics of charge-density waves", Rev. Mod. Phys. 60, 1129 (1988): a general review of charge-density waves. A reader might expect it where the CDW alternative is argued (pp. 6–7). Its abstract was read in Phase 7 (C-011); it does not state the nesting tests, which are the reviewer's own reasoning.
- Fischer et al., Rev. Mod. Phys. 79, 353 (2007): a review of STS on high-temperature superconductors that stresses reproducibility; a benchmark for STS practice only in that sense. Its abstract was read in Phase 7 (C-012).
- A quantitative comparison with the crystal periods and fillings predicted by the cited theory (refs. 1, 7, 9) is absent: see Phase 4.
- Ge et al., "Nematic Wigner Crystals in Rhombohedral Multilayer Graphene", arXiv:2607.17027 (July 2026; abstract read, C-008): a Hartree–Fock theory of C3-breaking (nematic) Wigner crystals with one electron per cell in rhombohedral tetralayer graphene that proposes STM as the identifying probe. A reader would expect the paper's C3-breaking oblique lattice to be compared with it. Posted seven weeks before the paper's submission; optional.
