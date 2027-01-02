# Phase 5: Methods deep-dive

## Topic 1: STM imaging and the stripe search

**What the paper does.** Topographs at 1 V, 100 mV and 10 mV (Figs. 1–3); states that no stripes were seen at any bias (p. 2).

**What standard practice requires.** On HOPG, stripe contrast in monolayer NiI2 is bias dependent: it appears at conduction-band energies and not inside the gap [C-002]. A search on a substrate that shifts the bands has to follow the shift.

**Assessment.** Gap. The images shown are all below the band onset of about 1.4 V seen in Fig. 2b. The line spectra of Fig. 2c cross the band and show only the moiré period, but along one line. No image series, Fourier transform or island count is given.

**Claims affected.** B-03, B-05, F-01.

**What would close it.** dI/dV maps from 1.4 to 2 V, and spin-polarized imaging.

## Topic 2: Length calibration and structure

**What the paper does.** Quotes a = 3.91 Å for Fig. 1b.

**What standard practice requires.** A stated calibration; a quoted value that the image reproduces. Reported values on HOPG are near 3.85 Å [C-002].

**Assessment.** Gap. Fig. 1b with its bar gives 4.40 Å. The moiré period in Fig. 2a (about 2.9–3.2 nm) is consistent with 3.91 Å on NbSe2.

**Claims affected.** A-02.

**What would close it.** Corrected scale bar or value, with uncertainty.

## Topic 3: In-gap spectroscopy and controls

**What the paper does.** 5 K line spectra under the island; 350 mK point spectra on island and bare NbSe2; a line along an edge. Stabilization and modulation amplitudes are given in most captions.

**What standard practice requires.** Stated tip state and resolution [C-009], a reference at the same temperature, several positions, and, to tie a signature to a magnetic order, a case where it differs.

**Assessment.** Sound in part: the 350 mK island and substrate spectra differ clearly and were taken with similar currents. Gaps: no 5 K reference, tip state not stated, one spectrum of each at 350 mK, no control overlayer. On other ferromagnet/NbSe2 islands the interior gap is reported as nearly unchanged [C-006, C-007] or as holding Shiba bands [C-008], so the presence or absence of interior in-gap states depends on coupling strength.

**Claims affected.** D-02, D-03, D-04, D-06, F-02.

**What would close it.** Spectral statistics, tip characterization, and a magnetization-sensitive measurement.

## Topic 4: DFT spin-spiral calculations

**What the paper does.** E(q) for free-standing and NbSe2-supported NiI2 (Fig. 1d,e).

**What standard practice requires.** Code, functional, U, spin-orbit coupling, mesh, geometry and strain. DFT tends to overestimate |J3/J1| in NiI2 [C-002], so the position of the minimum is sensitive to these.

**Assessment.** Gap: none of these is stated, and no component of the substrate effect is separated.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Publish inputs; strain-only and doping-only control calculations.

## Topic 5: BdG model and comparison with data

**What the paper does.** Exchange field on an NbSe2 tight-binding model, moiré and edge modulated (Eqs. 1–4; Fig. 3b,c,g).

**What standard practice requires.** Stated parameters and a comparison on the same axes. This is the reviewer's judgement (unverified).

**Assessment.** Gap. Parameters, map energy and length scale are missing; the FM curve does not show the measured lowering and filling; Fig. 3g has a different length scale from the measured period.

**Claims affected.** E-01, E-05, E-08.

**What would close it.** Parameter table, q and J scan against Fig. 3a and 3f.

## Topic 6: Sample numbers, selection and availability

**What the paper does.** Shows representative images and spectra; data on request (p. 5); cites pyqula [36] for code; refers to supplementary figures.

**What standard practice requires.** Numbers of islands, edges and spectra; data and inputs in a repository; supplementary material with the preprint.

**Assessment.** Gap. No numbers; no supplementary material with arXiv v2.

**Claims affected.** B-03, D-04, E-03, E-04, E-07.

**What would close it.** Post the supplementary material and the data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs (on request only) | Topic 6 |
| P-2 | Code and calculation detail | departs | C-04; Topic 4 |
| P-3 | Uncertainties on quantities | departs | A-02, C-03 |
| P-4 | Length calibration | departs | A-02; Topic 2 |
| P-5 | Control with effect absent | not enough detail to tell (350 mK reference only) | D-01, D-03; Topic 3 |
| P-6 | Alternatives tested | departs | B-05, D-06, E-05 |
| P-7 | Independent evidence for ferromagnetism | departs | F-01 |
| P-8 | Strength for new ground state | departs | F-01 |
| P-9 | Conclusions traceable to results | departs | C-05, F-03, F-04 |
| P-10 | Processing steps stated | not enough detail to tell | D-01; Topic 3 |
| P-11 | Text, figures and numbers agree | departs | A-02, E-07, E-08 |
| P-12 | Sample numbers | departs | Topic 6 |
| P-13 | Choice of examples | departs | E-04, D-04 |
| P-14 | Stripe search energies | departs | B-05; Topic 1 |
| P-15 | Lattice against image scale | departs | A-02; Topic 2 |
| P-16 | Tip, temperature, resolution | departs | D-02, E-06 |
| P-17 | Signature discriminates orders | departs | D-06, E-05 |
| P-18 | DFT strain, U, SOC | departs | C-04; Topic 4 |
| P-19 | Model parameters and fit | departs | E-01, E-08; Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made later are logged in `07_verification.md`.
