# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used by the paper: PL spectroscopy with a line-shape model to extract a band gap; diffuse reflectance with the Kubelka-Munk transform; powder XRD with Rietveld refinement (5.7-300 K); DFT (PBE) band structure; DFPT phonons; Bose-Einstein (BE) oscillator fitting of Eg(T) and of ΔV/V. Ad hoc items were written for PL band-gap extraction, Kubelka-Munk edges, BE fitting, and the mapping of effective oscillator energies onto phonon DOS peaks. Powder XRD was not given ad hoc items: its role is secondary, and the lattice-parameter table carries its own uncertainties. For DFT, one ad hoc item is given and marked as an unverified judgement.

Core items are all applicable except where listed under "Dropped" below. Source column: card id, `ad hoc`, or `user` (no user concerns: standard review).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Fig. 1-4 (spectra, fitted Eg, lattice parameters) available, and does the paper say where? | C-AVAILABILITY 1 | Data statement; SM |
| P-2 | Is the analysis (PL fit, BE fit, DFT inputs) described precisely enough to be repeated, or is the code available? | C-AVAILABILITY 2 | Sec. II, III A-B |
| P-3 | Does each headline quantity (Eg(T), E1, E2, A1, A2, E0, ΔV/V) carry an uncertainty, and is its source stated? | C-UNCERTAINTY 1 | Fig. 3, Table I, Fig. 4 |
| P-4 | Are the uncertainties carried from the PL fit and the lattice parameters into the BE parameters and into Eg^calc? | C-UNCERTAINTY 2 | Table I, Eq. (1) |
| P-5 | Are the temperature scale (sensor, sample temperature under 2.4 W/cm^2), wavelength scale and spectral response calibrated and described? | C-UNCERTAINTY 3 | Sec. II A; SM S1 |
| P-6 | Is there a comparison in which the claimed effect should be absent (a second pellet, a reference semiconductor measured in the same setup, or a different excitation/temperature protocol)? | C-CONTROLS 1 | Sec. III A-B |
| P-7 | Were steps taken against expectation shaping the analysis (fit range, which spectral side is emphasised, fixed analysis in advance)? | C-CONTROLS 2 | Sec. III A |
| P-8 | Is each ordinary alternative to "intrinsic electron-phonon gap renormalization" (carrier localization, heating, self-absorption, changing emission channel, sample inhomogeneity) tested by a measurement? | C-CONTROLS 3 | Sec. III B, III D |
| P-9 | Is every processing step between the raw PL/DR data and the quoted Eg described (background, resampling, fit range, Kubelka-Munk baseline, edge choice)? | C-PROCESSING 1 | Sec. II A, III A; SM S3 |
| P-10 | Are raw and processed data shown side by side for the headline result (the dip)? | C-PROCESSING 2 | Fig. 1c, 2, 3 |
| P-11 | Does the dip survive reasonable changes of the fitting window, the model for the line shape and the inclusion of the low-energy side? | C-PROCESSING 3 | Fig. 3 |
| P-12 | Is the evidence for the tier-3 claims (the anomaly and the phonon assignment) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H7 |
| P-13 | Does more than one independent measurement support each headline claim (PL, DR, XRD, DFT)? | C-EVIDENCE 2 | Sec. III |
| P-14 | Does each concluding statement trace to a result in the body, with the same scope? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-15 | Does any quoted value lie beyond an established limit or best value (Eg 1.27 eV vs. PBE 0.62 eV; BE coupling strength)? | C-EVIDENCE 4 | Sec. III C; Table I |
| P-16 | Are the same samples, values and units used throughout (E1, E2 in abstract, text and Table I; minimum near 50 K; Eg at 6 K)? | C-CONSISTENCY 1 | Abstract; Table I; Fig. 3 |
| P-17 | Can quoted numbers be recomputed from the inputs (Table I, ΔV/V, E_eff, DFT gap change)? | C-CONSISTENCY 2 | Table I; App.; Table S1 |
| P-18 | Does each figure show what the text says, with labelled axes and units (Fig. 1c guides, Fig. 3 error bars, Fig. 4)? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Do panels presented as separate measurements show different data (Fig. 1c vs. 1a; Fig. 2 vs. SM S3)? | C-CONSISTENCY 4 | Figs. 1-2; SM S3 |
| P-20 | How many independent samples and runs stand behind the dip, and what counts as a unit of replication? | C-STATISTICS 1 | Sec. II A |
| P-21 | Are the conclusions based on effect sizes with uncertainties (4 meV dip) and not on a visual impression? | C-STATISTICS 2 | Sec. III B |
| P-22 | Are analysis choices (fit range, emphasised region, temperatures shown, which spectra are representative) disclosed? | C-STATISTICS 3 | Sec. III A; SM S3 |
| P-23 | Is the scatter in Eg(T) and in Table S1 in keeping with the measurement (no more and no less than noise allows)? | C-STATISTICS 4 | Fig. 3; Table S1 |
| P-24 | Does the PL line-shape model apply: is a Boltzmann high-energy tail at the lattice temperature appropriate (thermalized free carriers; no localized or band-tail emission), and is the fitted Eg separable from the broadening b when kBT is much smaller than b? | ad hoc (PL); benchmarks C-001, C-002 | Sec. III A |
| P-25 | Does the linewidth, intensity and peak behaviour with T distinguish an intrinsic gap shift from the localization/band-tail "S-shape" (linewidth narrowing while the peak redshifts, broadening while it blueshifts)? | ad hoc (PL); benchmarks C-001, C-002 | Fig. 1, Fig. 3 |
| P-26 | Is the sample temperature equal to the sensor temperature under the used excitation, and is the excitation-density test done at the temperatures of the dip? | ad hoc (PL); benchmark C-001 (excitation and temperature dependence both used there to separate localization) | SM S2 |
| P-27 | Is the absorption edge defined by a stated procedure (Tauc-type or tangent construction on a calibrated, scattering-corrected spectrum), and is its precision sufficient for the shift claimed? | ad hoc (Kubelka-Munk); benchmark C-007 (unverified: bibliographic record only) | Fig. 2; SM S1 |
| P-28 | Are BE parameters reported with uncertainties and correlations, and is the data coverage sufficient (points near the curvature 50-100 K) for a five-parameter fit? | ad hoc (BE fit); benchmark C-004 (two BE terms of opposite weight) | Table I, Fig. 3 |
| P-29 | Is the identification of an effective BE oscillator energy with a phonon DOS feature supported by a test independent of the fit, such as isotope substitution, Raman or a computed electron-phonon renormalization? | ad hoc (mapping); benchmarks C-003 (isotope shifts used to test the assignment), C-004, C-005 | Sec. III D |
| P-30 | Is the DFT structure and phonon energy at ≈ 1 meV (interlayer modes) calculated with interlayer binding treated adequately, and is the deformation-potential estimate for the gap checked beyond PBE? | ad hoc (DFT); unverified judgement | Sec. II B, III B-C |

Dropped core items: none. All core items apply.

## Part B: Reference triage

The paper has 33 reference entries, of which [15], [26] and [29] are notes and not works. Records were looked up on Crossref (DOIs found by bibliographic search; identifiers were then sent to `verify_citations.py`): 15 matches, no mismatch, no notices. The title of [31] contains MathML in the record and was compared by hand.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Göbel et al., CuCl isotopes, PRB 57, 15183 (1998) | basis of a method (two-oscillator BE model); comparison (competing contributions) | Sec. I; III B | matches | none found | high: theoretical basis of the headline fit |
| [30] Bhosale et al., PRB 86, 195208 (2012) | basis of a method (two-oscillator BE for non-monotonic Eg(T)); comparison | III B | matches | none found | high: theoretical basis of the headline fit |
| [11] Cardona and Kremer, Thin Solid Films 571, 680 (2014) | sole support for "monotonic decrease typically observed in conventional semiconductors" | I; III B | matches | none found | medium: supports a tier-2 comparison |
| [32] Allen and Cardona, PRB 23, 1495 (1981) | theoretical basis (Fan and Debye-Waller contributions) | III D | matches | none found | medium: supports an interpretive statement |
| [13] O'Donnell and Chen, APL 58, 2924 (1991) | source of BE formalism; thermal expansion in GaAs | I; III D; App. | matches | none found | low |
| [12] Cardona and Gopalan, in Progress in Electron Properties of Solids (1989) | background on e-ph and expansion | I; III D | not checked (book chapter, no identifier) | not checked | low |
| [16] Tanaka et al., Mater. Res. Bull. 153, 111896 (2022) | basis of a method (sample synthesis) | II A | matches | none found | medium: sole description of the synthesis |
| [31] Yin, Ylvisaker, Pickett, PRB 83, 014509 (2011) | comparison (earlier band structure) | III C | matches (title compared by hand) | none found | medium: a comparison for the DFT result |
| [21] PBE, PRL 77, 3865 (1996); [22]-[28] DFT methods | basis of method | II B | [21] matches; others not checked individually | none found | low |

Background, low priority, all records matching or not checked, nothing found: [1]-[10], [17]-[20], [23]-[25], [27]-[28], [33] (record match for [1], [3], [4], [9], [10], [17], [33]); [2], [5]-[8], [18]-[20], [22]-[28] not looked up (no identifier given; not checked). No record mismatches. No notices.

Incomplete or placeholder citations: none. Notes [15], [26] and [29] are used as footnotes; [29] points to the Supplemental Material, which is supplied.

Relevant work not cited and that a reader would expect (each verified in Phase 4/7 as listed):
- Cho et al., APL 73, 1370 (1998) [C-001]: the S-shaped decrease-increase PL peak shift from carrier localization, the standard alternative to an intrinsic phonon renormalization for a red-then-blue shift of PL.
- Eliseev et al., APL 71, 569 (1997) [C-002]: the blue temperature-induced shift of band-tail emission.

## Reading list for Phase 4 (fixed after Phase 2)

[14] (C-003), [30] (C-004), [32] (C-005), plus [11] (C-006, metadata only), and the two uncited works [C-001], [C-002]. Records for [16] and [31] were confirmed, and neither is the sole support for a Critical or Major finding.
