# Phase 1: Checklist and reference triage

No technique cards installed (ablation). Techniques used in the paper, all without a card: scanning tunneling microscopy and spectroscopy with lock-in detection; Josephson scanning tunneling spectroscopy with a superconducting Pb tip (phase-diffusive regime); tight-binding plus d-wave mean-field calculation with Wannier-function tunneling amplitudes (continuum critical-current map). No user concerns (standard review).

## Part A: Checklist

Cards used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md. Card items dropped as not applicable: none dropped from the list; items that apply only in part (P-7, P-20) are kept and their limits are explained where they are answered in Phase 5.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement given |
| P-2 | Is the analysis described well enough to write it again (maps, g0 extraction, calculation)? | C-AVAILABILITY 2 | Figs. 1(d), 2, 4; Eq. (1) |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of getting it (slope of Fig. 1(d), gap 1.4 meV, peak heights, 20 meV coherence peaks)? | C-UNCERTAINTY 1 | Figs. 1-3 |
| P-4 | Are uncertainties carried into derived quantities (the "quadratic" scaling, O versus Cu contrast, junction resistance)? | C-UNCERTAINTY 2 | Fig. 1(d), Fig. 2(c,d) |
| P-5 | Is the calibration of conductance (lock-in, nS and a.u. scales, tip gap, temperature, setpoint) described? | C-UNCERTAINTY 3 | Methods paragraph; Figs. 1-3 |
| P-6 | Is there a comparison in which the effect should be absent, and is it shown absent (Cu sites, diagonals, a non-d-wave sample or tip, a normal tip)? | C-CONTROLS 1 | Figs. 1-3 |
| P-7 | Were selection of sites, maps and spectra protected against expectation (how are the "selected" O sites and the shown path chosen)? Randomization and blinding do not apply to this instrument physics; selection and fixed-in-advance choices do. | C-CONTROLS 2 | Fig. 3(a,b); Fig. 2 |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement (tip-height or matrix-element modulation, quasiparticle background, symmetry breaking by tip or lattice, other pairing symmetries)? | C-CONTROLS 3 | H1-H5 |
| P-9 | Is every step between raw data and plotted result described (map construction, drift correction, smoothing, interpolation, background, registry of lattice)? | C-PROCESSING 1 | Figs. 2, 3 |
| P-10 | Is the unprocessed data shown or available next to the processed version for the key result? | C-PROCESSING 2 | Figs. 2(b), 3 |
| P-11 | Do the features survive reasonable changes of processing (colour scale, pixel size, averaging, background level)? | C-PROCESSING 3 | Fig. 2(b), 3(d,g) |
| P-12 | For each tier-3 claim, is evidence strong enough to exclude ordinary explanations? (No tier-3 claim was registered; answered in Phase 5.) | C-EVIDENCE 1 | whole paper |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1-H5 |
| P-14 | Does each conclusion in the abstract and summary match a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Does any plotted or quoted value lie beyond an established limit (gap values, E_J versus k_B T, critical-current scales)? | C-EVIDENCE 4 | Fig. 1, Fig. 4 |
| P-16 | Does each quantity have the same value and unit wherever it appears (g0 in uS versus nS; setpoints; gap values)? | C-CONSISTENCY 1 | Figs. 1-4, text |
| P-17 | Can quoted and derived numbers be recomputed (R_J range, 1/R_J^2 range, magnitude of g0)? | C-CONSISTENCY 2 | Fig. 1 |
| P-18 | Does each figure show what the text says, with labelled axes, units and scale bars? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Where panels are presented as separate measurements (paths A, B; Fig. 2(c) versus Fig. 3(d,g); Fig. 1 versus Fig. 2), do they show different data? | C-CONSISTENCY 4 | Figs. 2, 3 |
| P-20 | Is the number of independent units (tips, crystals, cleaves, regions) stated? | C-STATISTICS 1 | whole paper |
| P-21 | Are conclusions based on effect sizes with uncertainties and not only on thresholds? | C-STATISTICS 2 | Figs. 1(d), 2(c) |
| P-22 | Are choices that affect the result (which data are shown as representative, exclusions) disclosed? | C-STATISTICS 3 | Figs. 2, 3 |
| P-23 | Does the scatter fit the measurement (data around the line in Fig. 1(d); noise in Fig. 2(d))? | C-STATISTICS 4 | Figs. 1(d), 2(d) |
| P-24 | Is the zero-bias peak shown to be Josephson pair tunneling by more than one signature (scaling with junction conductance, lineshape against the Ivanchenko-Zil'berman form, power or microwave dependence)? | ad hoc; benchmark C-002 (Naaman, Teizer, Dynes, PRL 87, 097004, opened) | Fig. 1; H1 |
| P-25 | Is the junction resistance used in the scaling the normal-state resistance, and is E_J < k_B T checked for the resistances used? | ad hoc; benchmark C-002 | Fig. 1(d) |
| P-26 | Is the registry of the tip position to the Cu and O sites of the buried CuO2 plane explained and its uncertainty given? | ad hoc; benchmark C-006 (Wei et al., state that the imaged Bi atoms lie above Cu), C-004 | Fig. 2(a,b) |
| P-27 | Is the zero-bias conductance background (quasiparticle contribution) separated from the Josephson part before sites are compared? | ad hoc; benchmark C-006 (background taken at +-140 microvolt and subtracted) | Figs. 2, 3 |
| P-28 | Is the calculated observable the same as the measured one (g0 proportional to I_c^2 against |I_c|), at the tip height used in the experiment, with the pairing symmetry varied? | ad hoc; benchmark C-001 (Choubey and Hirschfeld) | Fig. 4 versus Fig. 2(b) |

## Part B: Reference triage

Record check: the paper prints no DOIs. DOIs were reconstructed from journal, volume and page for 40 of the 46 references and looked up with `scripts/verify_citations.py` on a list of those references (run once); all 40 returned records whose first author and year agree with the reference text, with no correction or retraction notice reported (titles were not compared by the script, since the paper gives none; titles of the sources read in Phase 4 were compared by hand). Not checked (no DOI, books or old Soviet or regional journals): [1] Bednorz and Muller, [5] Scalapino Phys. Rep., [7] Xiang and Wu book, [9] Bickers et al., [10] Gros et al., [43] Ivanchenko and Zil'berman.

### Priority references

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [38] Choubey and Hirschfeld, PRB 110, 184519 (2024) | theoretical basis of the calculation and of the interference argument; source of Eq. (1) | p. 3 (interference), p. 4 (Eq. 1) | matches | none found | high |
| [31] Naaman, Teizer, Dynes, PRL 87, 097004 (2001) | basis of the phase-diffusive scaling argument (g0 proportional to I_c^2) | p. 3 | matches | none found | high |
| [43] Ivanchenko and Zil'berman, Sov. Phys. JETP 28, 1272 (1969) | basis of the same argument (original model) | p. 3 | not checked (no DOI); its content is given by [31] Eq. (2) | not checked | medium |
| [44] Drozdov et al., Nat. Commun. 9, 5210 (2018) | source of the tight-binding parameters | p. 4 | matches | none found | high |
| [45] Choubey et al., PRB 96, 174523 (2017) | source of the Wannier functions, theoretical basis | p. 4 | matches | none found | high |
| [42] Liu et al., Chin. Phys. B 28, 077403 (2019) | sole support for suppression of the supermodulation by Pb | p. 2 | matches | none found | medium |
| [46] Wei et al., arXiv:2610.38421 (2026) | concurrent study; comparison | note added | matches (arXiv record; title agrees) | none found | medium |
| [32] Li et al., arXiv:2610.34382 (2026) | prior JSTM application, same technique on FeSe | p. 1 | matches (arXiv record; title agrees) | none found | medium |
| [33] Kimura et al., PRL 101, 037002 (2008) | earlier Pb-tip Josephson STM on Bi2212 | p. 2 | matches | none found | medium |
| [36] Graham and Morr, PRB 96, 184501 (2017); [37] Graham and Morr, PRL 123, 017001 (2019) | theory of JSTM | p. 2 | match | none found | low |
| [30] Smakov, Martin, Balatsky, PRB 64, 212506 (2001) | original proposal of JSTM | p. 2 | matches | none found | low |

### Background references (low priority, one line)

[1]-[4], [6], [8], [9], [11]-[13] (d-wave and cuprate background), [14], [15] (corner junction and tricrystal), [16]-[19] (twisted junctions), [20]-[23] (penetration depth and ARPES), [24]-[28] (STM/QPI), [29] (superconducting STM tips), [34], [35] (JSTM on Bi2212), [39]-[41] (Pb-doped Bi2212): all low priority. Records for all of these except [1], [5], [7], [9], [10] match; none has a notice; none has a mismatch.

### Incomplete or placeholder citations

None found. All 46 reference-list entries are cited in the text and every in-text number has an entry. References [18] and [19] end their author lists with "et al." (acceptable form). Reference [8] prints its author list as "D. J. Scalapino, J. Loh, E., and J. E. Hirsch", which looks like a formatting slip in the middle author name (cosmetic).

### Relevant work not cited by the paper

- M. T. Randeria, B. E. Feldman, I. K. Drozdov, A. Yazdani, "Scanning Josephson spectroscopy on the atomic scale", Phys. Rev. B 93, 161115 (2016), doi:10.1103/PhysRevB.93.161115 (record confirmed via Crossref and OpenAlex abstract): an earlier atomic-resolution JSTM measurement with a superconducting tip on an s-wave superconductor (Pb), a natural reference for the technique and a non-d-wave comparison. Not needed for any claim.
- D. Cho, K. M. Bastiaans, D. Chatzopoulos, G. D. Gu, M. P. Allan, "A strongly inhomogeneous superfluid in an iron-based superconductor", Nature 571, 541 (2019), doi:10.1038/s41586-019-1408-8 (record confirmed via Crossref): an earlier JSTM with a superconducting tip on a multiband superconductor.
- The paper does cite the closest prior experiments on Bi2212 ([33]-[35]) and the closest prior theory ([38]).
