# 05 Methods deep-dive

## Topic 1: Zero-field fit model and asymmetry budget

**What the paper does.** Eq. 2: three cosines with a common phase, a fast exponential, KT×exponential, a tail and a fixed background (Sec. IV B).

**What standard practice requires.** In a powder with static local fields, one third of each muon's polarization survives at long times, and that tail is sensitive to dynamics [C-012]. Constraints between parameters are stated.

**Assessment.** Gap. The plotted parameters show the tail fixed at exactly one third of the sample signal at every temperature (claim C-01), which is not stated. The resolved sample signal is 58-85% of that expected from 5 to 400 K, and the deficit therefore includes the longitudinal part, which the proposed static-field explanations do not produce. At 420 and 450 K the background does not appear in the budget. Sound: α is taken from the paramagnetic state and the background from TF data.

**Claims affected.** B-02, C-01, D-03, E-02, E-03, E-04.

**What would close it.** Publish constraints; refit with a free tail; longitudinal-field runs; A0 from a reference on the same mount.

## Topic 2: Component choice and stability of the fits

**What the paper does.** F-tests for the number of frequencies (Appendix A), phase fixed to 150 K and then scaled with AAF2.

**What standard practice requires.** The same model and constraints behind tests and plots, and correlated parameters examined.

**Assessment.** Gap, with sound parts. The F-statistics recompute correctly from the tabulated χ². But the Table S1 amplitudes at 350 and 375 K (0.039, 0.034) differ from Fig. 5a (0.002, 0.001). The p-values treat a component whose frequency is undefined under the null, so they are indicative. The phase scaling ties the fit to the crossover it is used to describe.

**Claims affected.** D-07, D-08, E-07, E-08.

**What would close it.** One consistent fit set with covariance, a free-φ comparison, and χ² for the alternative lineshapes (D-04).

## Topic 3: Separating static from dynamic effects

**What the paper does.** Reads relaxation rates of ZF fits; no longitudinal field.

**What standard practice requires.** Longitudinal-field decoupling, or a maximum in the tail rate, for a slowing-down claim [C-012].

**Assessment.** Gap. λtail falls smoothly through Tf; λAF1 at 20 K is not resolved from its neighbours. The paper's own suggestion of LF μSR addresses only the missing fraction.

**Claims affected.** C-02, C-04, C-06, C-07, F-01, F-02.

**What would close it.** LF scans at 5-40 K and dense ZF points through Tf.

## Topic 4: AC susceptibility

**What the paper does.** 500 Hz to 10 kHz, 5 Oe, real part only.

**What standard practice requires.** Fitted peak temperatures with a resolution finer than the shift sought; literature shift parameters start near 0.005 per decade [C-013].

**Assessment.** Gap: about 1.2 K point spacing bounds the parameter only at about 0.05. No χ″, and the ordering of amplitudes with frequency is not discussed. The use of six frequencies is sound.

**Claims affected.** A-08, C-04.

**What would close it.** Finer steps, lower frequencies, χ″.

## Topic 5: Sample and magnetometry

**What the paper does.** One near-stoichiometric batch (ICP-OES), ground to powder; ZFC/FC, M(H).

**What standard practice requires.** Composition, phase purity by diffraction, and the grinding history where strain matters.

**Assessment.** Largely sound: composition is measured and the impurity is bounded two ways (magnetometry, TF μSR). No diffraction pattern of the measured powder is shown, and the pellet's texture is not reported, which bears on the one-third tail.

**Claims affected.** A-01, A-07, A-09.

**What would close it.** XRD with refinement of the measured powder.

## Topic 6: Uncertainties, data and code

**What the paper does.** Error bars on fit parameters; no uncertainty on TN, Tf, Tt or the impurity fraction; data "upon reasonable request"; musrfit used.

**What standard practice requires.** Stated uncertainties and accessible data and fit files.

**Assessment.** Gap: fit window, first good bin, binning, background parameters and constraints are not given. PSI μSR data are not cited by run number.

**Claims affected.** B-01, E-02, and reproducibility generally.

**What would close it.** Deposit raw histograms and musrfit input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis reproducible from text | departs | Topics 1, 6; C-01 |
| P-3 | Uncertainties carried through | departs | Topic 6; B-01, A-09 |
| P-4 | Null or positive controls | departs | C-04 |
| P-5 | Alternatives tested by measurement | departs | C-07, E-03 |
| P-6 | Processing steps described | departs | Topic 6 |
| P-7 | Unprocessed spectra shown | complies | Figs. 3a, 4 |
| P-8 | Robustness to fit choices | departs | Topic 2; E-08 |
| P-9 | Evidence in proportion | departs | C-06, D-09 |
| P-10 | Conclusions match results | departs | F-01, F-02 |
| P-11 | Asymmetry bookkeeping against limits | departs | Topic 1; E-03 |
| P-12 | Same values everywhere | departs | E-08, B-02 |
| P-13 | Recomputable numbers | complies | D-01, E-01 (F-statistics recompute) |
| P-14 | Figures match text | departs | A-04, D-06 |
| P-15 | Differences against uncertainties | departs | C-02 |
| P-16 | One-third tail and budget | departs | Topic 1 |
| P-17 | Static against dynamic | departs | Topic 3 |
| P-18 | IC phase and width test | departs | D-04, D-05 |
| P-19 | AC temperature resolution | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
