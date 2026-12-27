# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): STM images, spectra and conductance maps.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): the through-origin fit of g0 vs 1/R_J².
- `references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): site assignment and profiles extracted from scanned maps.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the claim rests on one region and an unstated number of tips/crystals.
- `references/checklists/physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): only items 3 and 7 apply; the model is tight-binding with DFT-derived Wannier functions taken from [45], so items 1, 2, 4, 5, 6 (functional, convergence, correlation treatment, SOC, band gaps) are dropped.

Considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim a new superconductor or Tc); T-LOW-NOISE-ELECTRONICS (lock-in is used, but no claim rests on a signal near the electronics noise floor or on harmonics; its items are dropped); T-CRYOGENICS-THERMOMETRY (no temperature dependence is reported; 1.6 K enters only as a model input).

Techniques with no card: Josephson STM (pair tunnelling with a superconducting tip); tight-binding/Wannier modelling of STM pair tunnelling. Ad hoc items below cover them.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–3 available, with location and format? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the model code available, or the calculation described well enough to repeat (k-mesh, Matsubara cut-off, tip height, Wannier tails used)? | C-AVAILABILITY 2 | Eq. (1), Fig. 4 |
| P-3 | Do quantities have the same value and unit everywhere (g0 units in Fig. 1c vs 1d vs Fig. 2; a0 vs scale bars)? | C-CONSISTENCY 1, 3 | Figs. 1, 2, 4 |
| P-4 | Do figures show what the text says (O-site maxima, Cu-site suppression, diagonal suppression, "pronounced" peak)? | C-CONSISTENCY 3 | Figs. 2, 3 |
| P-5 | Is there a comparison in which the Josephson signal should be absent (normal tip, T above Tc of Pb, field) and is it absent there? | C-CONTROLS 1 | Fig. 1 |
| P-6 | Are ordinary alternatives to the d-wave interference reading tested (setpoint effect, tip anisotropy, sublattice-dependent tunnelling matrix elements, intra-unit-cell nematicity, s-wave with the same Wannier filter)? | C-CONTROLS 3 | Figs. 2–4 |
| P-7 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | headlines |
| P-8 | Are abstract and summary conclusions stated no more strongly than the results? | C-EVIDENCE 3 | abstract, summary |
| P-9 | Is each step from raw data to plotted g0 and profiles described (background, smoothing, drift correction, interpolation)? | C-PROCESSING 1; T-STM-STS 8 | Figs. 1–3 |
| P-10 | Are unprocessed maps shown alongside the overlaid/processed ones? | C-PROCESSING 2 | Fig. 2 |
| P-11 | How many independent fields of view, tips and crystals; what counts as one sample? | C-STATISTICS 1; T-REPRODUCIBILITY 1, 2 | Figs. 1–3 |
| P-12 | Are contrasts (O vs Cu g0) given with uncertainties or spread over sites? | C-STATISTICS 2, 4; C-UNCERTAINTY 1 | Fig. 2(c), 3(a,b) |
| P-13 | Were representative sites/paths chosen by a disclosed rule? | C-STATISTICS 3; T-IMAGE-ANALYSIS 7 | Figs. 2, 3 |
| P-14 | Is the measured signal (zero-bias dI/dV at a constant-current setpoint) justified as the local Josephson response? | T-STM-STS 1 | Fig. 2(b) |
| P-15 | Are key results repeated with different tips, and are spectra checked against tip-sample distance? | T-STM-STS 2 | Figs. 1–3 |
| P-16 | Is the surface termination identified and the assignment of subsurface Cu/O positions justified? | T-STM-STS 3; T-IMAGE-ANALYSIS 4 | Fig. 2(a) |
| P-17 | Are setpoint conditions given for each map, and is the intra-unit-cell pattern shown to survive a change of setpoint? | T-STM-STS 4 | Figs. 2, 3 |
| P-18 | Are temperature and modulation amplitude stated for every spectrum/map, and is the zero-bias peak resolved at that resolution? | T-STM-STS 5 | Figs. 1–3 |
| P-19 | How was the gap/coherence-peak energy (±20 meV) extracted and does it include the tip gap? | T-STM-STS 7 | Fig. 3(e), Fig. 4 parameters |
| P-20 | Is the model form for g0 vs 1/R_J² justified, residuals shown, and alternatives (free exponent, linear + quadratic) compared? | T-MODEL-FITTING 1, 4, 5 | Fig. 1(d) |
| P-21 | Is the through-origin constraint justified and its effect shown? | T-MODEL-FITTING 6 | Fig. 1(d) |
| P-22 | Is the pixel/length calibration consistent (scale bars vs lattice constant) and the map sampling adequate for sub-unit-cell features? | T-IMAGE-ANALYSIS 3 | Fig. 2 |
| P-23 | Do drift and scan distortions affect the assigned lattice? | T-IMAGE-ANALYSIS 4 | Fig. 2(a,b) |
| P-24 | Does the structural/tunnelling model correspond to the measured surface and conditions (BiO termination, tip height, Pb doping, constant-current setpoint)? | T-FIRST-PRINCIPLES-EVIDENCE 3 | Fig. 4 |
| P-25 | Does the calculation test the interpretation against competing pairing states with the same settings, or only reproduce the expected pattern? | T-FIRST-PRINCIPLES-EVIDENCE 7 | Fig. 4 |
| P-26 | Is the zero-bias feature shown to be Josephson (pair) tunnelling rather than quasiparticle or Andreev contributions, by the standard JSTM tests (I(V) at µV scale, scaling with R_N, comparison of Ic R_N with expectations)? | ad hoc; benchmarks [31] Naaman et al., PRL 87, 097004 (2001), doi:10.1103/PhysRevLett.87.097004; Randeria et al., PRB 93, 161115 (2016), doi:10.1103/PhysRevB.93.161115 | Fig. 1 |
| P-27 | Is g0 in maps normalized for local junction resistance, or is the setpoint shown to make this unnecessary (as in pair-density-wave JSTM work)? | ad hoc; benchmark [34] Hamidian et al., Nature 532, 343 (2016), doi:10.1038/nature17411 | Fig. 2 |
| P-28 | Is the quasiparticle background in g0 quantified and separated? | ad hoc; benchmark [31] | Figs. 1–3 |
| P-29 | Is the theoretical prediction for an s-wave tip on a d-wave Bi2212 surface (O-site maxima, Cu and diagonal nodes) taken from or consistent with the cited theory, including the role of the BiO layer? | ad hoc; benchmark [38] Choubey & Hirschfeld, PRB 110, 184519 (2024), doi:10.1103/PhysRevB.110.184519 | Fig. 4 |

Dropped card items: C-CONTROLS 2 (blinding; not standard for STM and not a claim driver, noted only); C-EVIDENCE 1 and 4 (no tier-3 claim, no value beyond established limits); C-CONSISTENCY 4 (no panels presented as separate measurements of different samples); C-UNCERTAINTY 2–3 (no derived quantities with calibrations beyond P-22); T-STM-STS 6 (semiconductor band bending, not applicable); T-MODEL-FITTING 2, 3, 7, 8 (single-parameter fit; noted under P-20); T-IMAGE-ANALYSIS 1, 2, 5, 6, 8 (no segmentation, illumination or ML pipeline; filtering covered in P-9); T-REPRODUCIBILITY 3–7; T-FIRST-PRINCIPLES-EVIDENCE 1, 2, 4, 5, 6.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on the 39 references that have an identifier (input at the reviewer's scratch folder, not in the review). All 39 returned `matches` (first author and year agree; titles are not given in the paper's reference style), and none carried a correction or retraction notice. References [17], [18], [39] and [9] were found on Crossref by bibliographic query and match as cited. [35] (Joo et al., Nano Lett. 19, 1112 (2019)) was not returned by two Crossref queries: not checked. [7] (book) and [43] (Sov. Phys. JETP 1969, no DOI): not checked.

### Triage of references the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [38] Choubey & Hirschfeld, PRB 110, 184519 (2024) | Theoretical basis: Eq. (1) pair-transfer amplitude; constructive/destructive interference in local pair tunnelling for d-wave | p2 L, p4 L, p4 R | matches | none | high |
| [31] Naaman, Teizer & Dynes, PRL 87, 097004 (2001) | Basis of method: phase-diffusive STM Josephson regime; g0 ∝ Ic² | p3 L | matches | none | high |
| [43] Ivanchenko & Zil'berman, Sov. Phys. JETP 28, 1272 (1969) | Basis of method: phase-diffusion I(V) | p3 L | not checked (no identifier) | — | medium (textbook-standard result, also covered by [31]) |
| [45] Choubey et al., PRB 96, 174523 (2017) | Source of the Cu dx2−y2 Wannier functions (tunnelling matrix elements) | p4 R | matches | none | high (theoretical input of Fig. 4) |
| [44] Drozdov et al., Nat. Commun. 9, 5210 (2018) | Source of bilayer tight-binding parameters | p4 R | matches | none | medium |
| [42] Liu et al., Chin. Phys. B 28, 077403 (2019) | Pb substitution suppresses the supermodulation | p2 L, p2 R | matches | none | medium |
| [39]–[41] | Pb-doped Bi2212 growth/supermodulation | p2 L | matches | none | low |
| [33], [34], [35] | Prior JSTM on cuprates | p2 L | [33], [34] match; [35] not checked | none | medium ([34] as benchmark for P-27) |
| [30], [36], [37] | Prior JSTM theory | p2 L | match | none | low |
| [32] Li et al., arXiv:2610.34382 (2026) | Prior JSTM intra-unit-cell work on FeSe by an overlapping group | p1 R | matches | none | low |
| [46] Wei et al., arXiv:2610.38421 (2026) | Independent study with similar observations (Note added) | p5 | matches | none | medium (comparison) |
| [24], [25] | Pristine Bi2212 STM (supermodulation comparison) | p2 R | match | none | low |

Background, low priority: [1]–[6], [8]–[23], [26]–[29]. All with identifiers match; [7] not checked (book); [35], [43] not checked as above. No record mismatches, no notices.

### Incomplete or placeholder citations

None found. All bracketed citations have list entries.

### Relevant work not cited

- M. J. Lawler et al., "Intra-unit-cell electronic nematicity of the high-Tc copper-oxide pseudogap states", Nature 466, 347 (2010), doi:10.1038/nature09169 (record matches; arXiv:1007.3216). It reports inequivalent conductance at the two O sublattices within the Bi2212 unit cell in quasiparticle STM. A reader would expect it because Fig. 2(b,c) shows unequal Josephson response on the two O sublattices, and because its Cu/O site-registration method is the standard one for sub-unit-cell STM in Bi2212.
- M. T. Randeria et al., "Scanning Josephson spectroscopy on the atomic scale", PRB 93, 161115 (2016), doi:10.1103/PhysRevB.93.161115 (record matches; arXiv:1603.04370). Standard reference for distinguishing Josephson from quasiparticle and Andreev contributions in STM junctions and for the Ic R_N scaling.

## Reading list for Phase 4 (fixed in Phase 2)

High: [38], [31], [45]. Added for comparison: [46].
