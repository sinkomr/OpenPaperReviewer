# Methods deep-dive

## Topic 1: Raman fitting and the anharmonic baseline

**What the paper does.** Lorentzian fits; three-phonon curves (Eqs. 1, 2); residuals in Fig. S6 (Sec. 3B, Sec. 4B).

**What standard practice requires.** A stated fit window and parameters, the same model for sample and control, and lattice (quasi-harmonic) shifts considered before assigning a residual to spin. Fas et al. show lattice changes matter above TN [C-001].

**Assessment.** Gap. No window, parameters or calibration; 0.1-0.6 cm-1 shifts against about 1 cm-1 stated resolution can be fitted, but no frequency reference or repeat is given. The wide temperature coverage (4-300 K, 19 modes) and visible raw stacks (Fig. S4) are sound.

**Claims affected.** B-04, B-05, B-07, B-08, E-02.

**What would close it.** Fit table, residuals with errors, lattice term.

## Topic 2: Spin-phonon coupling extraction

**What the paper does.** Eq. 3 with phi = 1-(T/TN)^gamma and S = 3/2 (Table 1).

**What standard practice requires.** An order parameter or correlation function defined over the fitted range, with uncertainties.

**Assessment.** Gap. Fits extend above TN, gamma unreported, values not reproducible (B-09). Signs and ranking of the large A3 and A11 residuals are sound.

**Claims affected.** B-09, B-10.

**What would close it.** Publish parameters and refit with <Si.Sj> from mPDF.

## Topic 3: Heterostructure control

**What the paper does.** One device; isolated In2Se3 region as control (Figs. 7, 8).

**What standard practice requires.** Direct comparison of sample with control, a non-magnetic underlayer, strain control, more than one device.

**Assessment.** Gap. Having an isolated region on the same flake is sound. The comparison is made between each data set and its own curve; differences between data sets are small (E-04).

**Claims affected.** E-01 to E-04, E-06.

**What would close it.** Non-magnetic underlayer device and difference plots.

## Topic 4: Photoluminescence analysis

**What the paper does.** Gaussian fits; S = I(0-1)/I(0-0) (Fig. 5). Excitation, spectrometer and power for PL are not in the methods.

**What standard practice requires.** One progression from one emitter fitted consistently [C-004].

**Assessment.** Gap. Fit model changes with temperature; spacings in the figure spread over about 25-36 meV.

**Claims affected.** D-02 to D-05.

**What would close it.** Consistent fits, instrument details, lifetimes.

## Topic 5: Magnetometry and structural characterization

**What the paper does.** SQUID-VSM at 100 Oe and 2 T; STEM, EDS, XRD (Secs. 2, 3A).

**What standard practice requires.** Sample mass, units, Curie constant and fit window [C-003].

**Assessment.** Gap for magnetometry (A-05, A-06). STEM, EDS and XRD identify an ordered, c-oriented crystal and are sound for that purpose.

**Claims affected.** A-05, A-06, A-07, A-08.

**What would close it.** Moment in emu, mass, fit parameters.

## Topic 6: Transport, photoconductivity and XAS

**What the paper does.** One cooling R(T) curve; I-V at 12 temperatures with light off and on; XAS at two temperatures.

**What standard practice requires.** Repeat and warming curves, dense sampling where an onset is claimed, calibrated energy axis [C-002].

**Assessment.** Gap. Four-probe geometry and showing raw I-V curves are sound. XAS axis is offset.

**Claims affected.** C-02 to C-05, D-06, D-07.

**What would close it.** Repeats, finer steps, calibration.

## Topic 7: Data, code and sample numbers

**What the paper does.** Shows spectra stacks in the supplement; no availability statement.

**What standard practice requires.** Deposited data and stated sample counts.

**Assessment.** Gap.

**Claims affected.** None changed.

**What would close it.** A data deposit and counts of crystals and devices.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Control for absent effect | departs | E-02, E-04; Topic 3 |
| P-3 | Alternatives tested by measurement | departs | B-05, E-04, D-05 |
| P-4 | Same values everywhere | departs | A-08, C-04 (T* 110-148 K) |
| P-5 | Numbers recomputable | departs | A-05, B-09 |
| P-6 | Figures match text | departs | A-07, B-07, C-05, D-04 |
| P-7 | Separate panels, separate data | not enough detail to tell | Figs. 2, 7, S4, S10, S11: no repetition seen at the viewed resolution |
| P-8 | Evidence matches claim size | departs | B-06, F-02, E-04 |
| P-9 | Conclusions and limits | departs | A-05, D-07, F-01 |
| P-10 | Processing described | departs | Topics 1, 4 |
| P-11 | Robustness to processing | departs | A-06, B-04, D-04 |
| P-12 | Sample numbers stated | departs | Topic 7; C-02 |
| P-13 | Scatter against error bars | not enough detail to tell | error bar definition not given; Figs. 2a,b scatter exceeds bars |
| P-14 | Uncertainties and calibration | departs | B-09, D-07, E-01 |
| P-15 | Baseline and lattice shift | departs | Topic 1 |
| P-16 | Spin model defined over range | departs | B-09 |
| P-17 | One progression for S | departs | D-04 |
| P-18 | XAS energy reference | departs | D-07 |
| P-19 | Curie constant and window | departs | A-05, A-06 |

## Effect on verdicts

No verdict changed. Phase 7 later changed some verdicts and severities (see 07_verification.md).
