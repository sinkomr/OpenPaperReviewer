# Phase 5: methods deep-dive

## Topic 1: rf drive generation and spectral purity

**What the paper does.** Applies Vrf through an antenna (p. 2); gives nominal amplitudes per figure.
**What standard practice requires.** Calibration of the amplitude at the junction across frequency [C-008]. For a harmonic-generation claim, a bound on harmonics already present in the applied signal (judgement; no benchmark source verified).
**Assessment.** Gap: the main text states neither filtering nor spectral purity, and not how Vrf was set at each drive frequency. The supplement, unseen, contains the methods.
**Claims affected.** A-02, B-03, C-03, C-04, D-06, F-01, F-03.
**What would close it.** Spectrum-analyzer levels at 2f and 3f after the final amplifier, low-pass filtering, and the transfer function.

## Topic 2: lineshape fitting and amplitudes

**What the paper does.** Fits symmetric plus antisymmetric Lorentzians (p. 3); raw spectra shown in Figs. 2 and 4a.
**What standard practice requires.** Fit uncertainties and the offset model.
**Assessment.** Sound in form, and the raw features are visible for 1f and 2f. No error bars on amplitudes; 3f is weak; one outlying 2f point in Fig. 3a is not discussed.
**Claims affected.** B-01, B-02, B-03, D-02.
**What would close it.** Error bars and exclusion rules.

## Topic 3: controls for the origin of the nonlinearity

**What the paper does.** Drive-power dependence, constant-height maps, displacement estimate, bias dependence.
**What standard practice requires.** A measurement whose outcome differs between each alternative and the claimed mechanism.
**Assessment.** Partly sound: the maps and frequency-field relation are good checks. Maps cannot separate drive harmonics from transport nonlinearity; the differing 2f bias dependence (Fig. 4b,c) largely does for 2f, an argument the paper does not make.
**Claims affected.** C-03, C-04, F-03.
**What would close it.** The Topic 1 control.

## Topic 4: bias dependence

**What the paper does.** Constant-current bias series at 50 pA for three harmonics.
**What standard practice requires.** Tip height or constant-height data when conductance varies strongly with bias (as studied for 1f in [C-001]).
**Assessment.** Gap: no z(Vdc); 3f covers ±300 mV only.
**Claims affected.** D-02, D-03, D-06.
**What would close it.** Constant-height series over the full range.

## Topic 5: modelling

**What the paper does.** Anderson-model master equation with squared sinusoidal tip coupling.
**What standard practice requires.** Stated parameters and a comparison at matching conditions.
**Assessment.** Useful qualitative model; parameters unseen, no quantitative comparison, 3f absent, asymmetries not reproduced.
**Claims affected.** E-02, E-04, E-05, E-06.
**What would close it.** Parameters fixed from 1f, predictions for 2f overlaid on data.

## Topic 6: sampling and availability

**What the paper does.** Speaks of pentacene molecules without counts; no data or code statement.
**What standard practice requires.** Numbers of molecules, tips and repeats; data deposition.
**Assessment.** Gap, mainly affecting generality and the comparison between figures (B-03).
**Claims affected.** B-03, F-01.
**What would close it.** A table of molecules and tips per figure and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Processing and uncertainties stated | departs | Topic 2; A-04 |
| P-3 | Raw features visible | complies | Topic 2; A-02 |
| P-4 | Null control for harmonics | departs | Topic 3; C-03 |
| P-5 | Alternatives tested by measurement | departs | Topic 3; C-03, D-03 |
| P-6 | Conclusions matched to results | departs | F-01, D-06 |
| P-7 | Independent support for mechanism | not enough detail to tell | Topic 5; C-04 |
| P-8 | Consistency and recomputation | departs | B-01, B-03, D-02 |
| P-9 | Sample numbers stated | departs | Topic 6 |
| P-10 | Drive harmonic content | not enough detail to tell | Topic 1 |
| P-11 | Rf calibration per frequency | not enough detail to tell | Topic 1 |
| P-12 | Tip height and homodyne allowed for | departs | Topic 4; D-03 |

## Effect on verdicts

No verdict changed.
