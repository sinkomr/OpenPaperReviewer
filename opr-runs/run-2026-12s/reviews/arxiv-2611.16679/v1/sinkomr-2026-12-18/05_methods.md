# Phase 5: Methods deep-dive

## Topic 1: STM/STS measurement, resolution and calibration

**What the paper does.** Unisoku-1300 STM, PtIr tip, lock-in at 732 Hz with 0.5 mV rms unless stated (p. 11); 4.3 K spectra (Fig. 1a inset), 400 mK spectra with a stated 0.36 meV resolution calibrated on Pb (p. 5, S5), 77 K maps (S9).

**What standard practice requires.** Stated temperature, modulation and set-point for each spectrum and map, energy resolution from thermal plus modulation broadening, and calibration of a bias offset on a known sample. For a field test of a ~0.5 meV shift, resolution must be known per spectrum [C-004].

**Assessment.** Gap. The main-text spectra (Fig. 1e-f, 2, 3, 5) do not carry their temperature; the default modulation of 0.5 mV rms gives about 1.2 meV smearing, with 4.3 K thermal smearing about 1.3 meV, i.e. an instrumental width of about 1.8 meV (calculation, ±0.3 meV), close to the 2.5 meV observed linewidth. The 0.36 meV figure for the 400 mK series needs a modulation below about 0.15 mV, not stated. The Pb calibration is good practice but is in missing S5.

**Claims affected.** B-03, B-04, B-05, B-06.

**What would close it.** Per-figure temperature and modulation, and S5 shown.

## Topic 2: Sample preparation and defect identification

**What the paper does.** MBE growth, Se capping, air transfer, two-step anneal (p. 11); defect density tuned by capping (p. 4); DFT versus STM at 77 K (S4) assigns type A to Fe vacancy.

**What standard practice requires.** The number of films, a statement of which defects in which figure come from which film, and a calculation that reproduces both the STM image and the bound-state spectrum of the assigned defect. The assignment of the same dumbbell is disputed in ref. 21 [C-006] and was assigned to Fe vacancy in ref. 29 [C-007].

**Assessment.** Gap. Number of films is not stated, S4 is missing and the cited literature disagrees about which dumbbell has an in-gap state. The preparation itself is described in enough detail.

**Claims affected.** A-03 (sound), A-05, A-06.

**What would close it.** S4, with a DFT bound-state or local-density-of-states comparison for V_Fe and Se_Fe.

## Topic 3: Magnetic-field test of the defect's moment

**What the paper does.** Spectra at 0, 2 T (in-plane) and 9 T (out-of-plane) at the centre of one type A and one type B defect (Fig. 1e-f); 9 T at 400 mK (S6); comparison with KFe2Se2.

**What standard practice requires.** A fit of peak position versus field with uncertainty, the expected shift for each hypothesis, and a known magnetic defect on the same instrument [C-004]. The test is informative for a polarisable moment and is, as the cited framework [C-006] states, not what a spin-degenerate nonmagnetic bound state would be expected to show (it should split).

**Assessment.** Sound in design for the case it addresses: the peak positions in Fig. 1e-f are stable to about 0.3 meV up to 9 T, below the 0.5-0.6 meV shift that a free spin-1/2 gives in the comparison system. Gap: one defect per type in the main text, no fit, no uncertainty, no discussion of the expected splitting of a nonmagnetic state, and the high-resolution series is in missing material.

**Claims affected.** B-03 (supported), B-06, B-08.

**What would close it.** Fitted slopes for many defects, S6, and a discussion of the expected splitting.

## Topic 4: Spatial maps and e-h asymmetry

**What the paper does.** dI/dV maps at ±4.4 meV for one type A defect (Fig. 2), site-resolved spectra (S7), type B (S8), 77 K controls (S9).

**What standard practice requires.** Maps on several defects and energies across the peak, same set-point, and a comparison with a calculation of the local density of states.

**Assessment.** Sound for the observation (Fig. 2 is clear and quantitatively matches the text on e-h intensity); gap for generality (one defect in the main text) and for interpretation (no calculation). Two sentences give the opposite symmetry assignment to Fig. 2 (C-04, C-05).

**Claims affected.** C-01 to C-10.

**What would close it.** Maps on more defects; a local-density-of-states calculation for each candidate pairing; correction of the text.

## Topic 5: DBS-QPI processing and controls

**What the paper does.** Fourier transform of g(r,E), phase referenced to +E; integration over an annulus 0.24-0.64 π/a; results for one defect in the main text (Fig. 5), three annuli (S15), two further defects (S16-S17).

**What standard practice requires.** The cited method is applied channel by channel, with a simulation for the band structure and defect type and a channel that keeps its sign as an internal control [C-002, C-003, C-008]; Gu et al. add a control impurity and a field test [C-010].

**Assessment.** Gap, and it is the central one. The annulus is lower in q than the q2/q3 features of Fig. 4f (E-05, E-06); no simulation, channel resolution or control is shown; the map's symmetrisation, size and pixels are not stated; the q axes of Figs. 4-5 are not labelled; the sign at −4.4 meV can follow from the bound-state profile (E-05, point 2); no uncertainty on Fig. 5i. Sound in definition: Eqs. (1)-(2) are those of the cited method, and the origin-dependent phase cancels in the ratio of phases at ±E.

**Claims affected.** E-01 to E-08, F-05, F-09.

**What would close it.** A simulation for the FeSe/STO band structure and an Fe-site defect for s++, s± and nodeless d; channel-resolved integration; a control energy or defect; labelled axes and noise floor.

## Topic 6: Statistics and uncertainty

**What the paper does.** Gap histogram fitted with Gaussians (±0.1 meV); histogram of up to 70 bound-state energies; a scatter plot of about 11-12 points with a shaded ellipse (Fig. 3g); no uncertainties on bound-state energies, on Fig. 5i, or on the 20 meV peak shifts.

**What standard practice requires.** A stated number of independent samples and defects per result, uncertainties on every quoted energy, a correlation coefficient with an interval for Fig. 3g, and a disclosed rule for which defects are shown.

**Assessment.** Gap, mostly Minor: quantities in the main conclusions are visible qualitatively; the quantitative ones (Fig. 3g, Fig. 5i) have no uncertainty.

**Claims affected.** A-01, D-03, D-04, D-05, E-04.

**What would close it.** Uncertainties, counts, and a fit.

## Topic 7: Availability of data and supplementary material

**What the paper does.** "available within the paper, its Supplementary Information files, and from the corresponding author upon reasonable request" (p. 11); no code statement; 19 supplementary figures referred to.

**What standard practice requires.** A repository with the data for the main results and the analysis code [checklist sources].

**Assessment.** Gap. No supplementary file was available to this review (the Springer host was refused in this environment), so the controls that carry B-05, C-07, E-07, E-08 and the defect assignment could not be seen; data are on request only.

**Claims affected.** 12 claims receive Cannot Evaluate because of this.

**What would close it.** Supplementary Figs. S1-S19, and a repository for the maps and spectra behind Figs. 1-5.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis rewritable | departs | Topic 5; E-01, E-06 |
| P-3 | Uncertainty on headline quantities | departs | Topic 6; A-01, B-03 |
| P-4 | Uncertainty carried into derived quantities | departs | Topic 6; D-05, E-04 |
| P-5 | Calibration described | not enough detail to tell | Topic 1; B-04 |
| P-6 | Control where effect should be absent | not enough detail to tell | C-07 (S9), E-05 |
| P-7 | Alternatives tested by measurement | departs | C-08, C-09, F-05 |
| P-8 | Processing steps described | departs | Topic 5; E-03, E-06 |
| P-9 | Raw next to processed | not enough detail to tell | Topic 5 (Fig. 5a-d show real-space maps; the Fourier transforms before processing are not shown) |
| P-10 | Robustness to processing choices | not enough detail to tell | E-07 (S15) |
| P-11 | Tier 3 evidence proportion | departs | C-09, E-05, F-05, F-09 |
| P-12 | Independent lines of evidence | departs | E-05 (Fig. 5 not independent of Fig. 2) |
| P-13 | Conclusions match results | departs | B-08, C-10, F-09, F-10 |
| P-14 | Values beyond limits | complies | B-02 |
| P-15 | Same values everywhere | departs | C-04, C-05; abstract on arXiv listing differs from the PDF |
| P-16 | Numbers recomputable | departs | E-06 (two lattice constants), A-04 (consistent) |
| P-17 | Figures show what text says | departs | C-04, C-05, E-03; Figs. 4-5 without q axes |
| P-18 | Separate measurements, separate data | complies | B-01, B-03 (the spectra in Figs. 1e, 2e, 3d are different defects) |
| P-19 | Independent defects stated | departs | D-04, C-01 |
| P-20 | Effect sizes with uncertainties | departs | D-05 |
| P-21 | Analysis choices disclosed | departs | D-04, E-06 |
| P-22 | Scatter vs measurement | not enough detail to tell | D-03, D-05, E-04 |
| P-23 | Supplementary items exist | departs | Topic 7 |
| P-24 | Nonmagnetic nature independent of field test | departs | B-06, A-06 |
| P-25 | Zeeman test quantitative | departs | B-03, B-06, Topic 3 |
| P-26 | Sign-preserving explanations excluded | departs | F-01, C-08, C-09 |
| P-27 | e-h asymmetry diagnostic | departs | C-08, C-09, C-10 |
| P-28 | DBS-QPI applicable at the bound state, predictions per pairing | departs | E-01, E-05 |
| P-29 | DBS-QPI validated, robust | departs | E-05, E-07 |
| P-30 | Type A assigned to V_Fe by a reproducing calculation | not enough detail to tell | A-06 |

## Effect on verdicts

No verdict changed.
