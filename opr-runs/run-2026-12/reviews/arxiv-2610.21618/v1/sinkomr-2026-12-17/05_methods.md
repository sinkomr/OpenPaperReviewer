# Phase 5: Methods deep-dive

## Topic 1: Pulsed photocurrent at zero bias and its extraction

**What the paper does.** LED pulses (5 to 45 ms, 2 to 160 Hz) at 365 and 455 nm; a Keysight 34461A multimeter triggered per pulse records 3 to 5 samples; the pulse value is the mean of samples above 50 % of a local bright level; the first two pulses of a train are excluded; changes are referred to pulses 3 to 5 (Sec. 2, p. 2; S3, p. 21; Fig. S3). Fig. S1 shows the stability of the dark current at 0.5 V in batch B (0.9 % scatter, 0.06 % per minute drift).

**What standard practice requires.** A pulsed photocurrent is usually quoted at a stated phase on the plateau, with the response time and the linearity with flux given (P-24, P-25; unverified judgement). Calibrated flux with an uncertainty (P-5).

**Assessment.** Gap. The rule is clearly described and the raw samples are shown (Fig. S3), which is a strength. The samples within one pulse span a factor of up to 1.6 (about 570 to 950 nA in the 365 nm run), so the pulse is not at a plateau during sampling and the mean depends on the sampling phase and on the rise time; in the 455 nm run a lower sample cluster that falls from about 480 to 320 nA drives about half of the 22 % decrease (the highest samples fall about 12 %). The sign of each change is visible in every sample group. The photocurrent is far from proportional to flux (first-pulse values of 600 to 640 nA at 1.5e15 against 600 nA at 3.2e14, an EQE of about 3 % against 15 %), and the paper gives no linearity data; the first-pulse level of the same 455 nm line and flux differs by a factor of 2.7 between Fig. 2b,d (about 640 nA) and Fig. S2 (about 1750 nA). The equal flux (3.2e14) exceeds the stated maximum of the 365 nm LED (3.1e14) by 3 %, and no calibration instrument or uncertainty is given.

**Claims affected.** A-02, A-04, B-02, B-08, B-09.

**What would close it.** Steady-state current and response time before and after a train; fixed-phase sampling or longer pulses; a flux series at each wavelength; a flux calibration with uncertainty.

## Topic 2: Order, history and controls for the sign of the change

**What the paper does.** Trains of the two wavelengths were "recorded three minutes apart on the same device" (Fig. 1b, Fig. S2); runs of a series were acquired in sequence with rests of "one to a few minutes" (p. 2); the spectral light-soaking exposures were cumulative and in order of increasing photon energy (p. 5); the relearning powers were measured from lowest to highest (p. 10). The paper acknowledges the carry-over and compares absolute photocurrents rather than normalised ones (p. 5).

**What standard practice requires.** Alternation of conditions with a defined reset, and randomised order (P-7), so that a state written by one stimulus is not read as an effect of the next; a control showing the effect absent where it should be absent (P-6).

**Assessment.** Gap, partly mitigated. The first pulses of every 455 nm run of Fig. 2b,d start at 600 to 640 nA (about the rested level) after runs that ended at 400 to 470 nA, which shows that the starting level is regained between runs at that spacing, and the starting values at 365 and 455 nm in Fig. 1b are equal (600 and 611 nA). Against this: in Fig. S2 the 455 nm train starts at about 1650 to 1750 nA, the 365 nm train at about 650 nA, and the two end at about 1150 to 1190 nA; the order is unstated, and the 455 nm "depression" of that pair may be the erasure of a written state. No alternation (up, down, up) sequence on one device is shown anywhere. The spectral sweep is cumulative, in one order, with the dose per LED not stated.

**Claims affected.** B-03, B-08, C-02, C-04, D-05, G-05.

**What would close it.** Alternating sequences in both orders from a reset state, a dose series per wavelength, and an equal-dose randomised spectral sweep.

## Topic 3: Samples, batches and replication

**What the paper does.** Two batches "with the same stack", measured in "December 2024" (A) and "January 2024" (B) (p. 2); batch A results on "the same device"; batch B results on "a batch B device"; the flexible device is "a single device and one measurement per bending state" (p. 11). The qualitative behaviour is "reproduced over the devices which we fabricated" (p. 14); a statistical study "remains to be done".

**What standard practice requires.** The number of independent devices per result and their spread (P-20), with the unit of replication stated.

**Assessment.** Gap, stated by the paper. No result carries a count of devices or an uncertainty over devices; the two batches give opposite signs at 455 nm (Fig. 1b against Figs 3a, 5a,b) and are bridged by an untested attribution to the interface defect population (C-06). The two dates as printed are out of order (batch B before batch A).

**Claims affected.** A-05, B-02, B-03, C-06, F-03, F-06, H-02.

**What would close it.** The device count per figure, results on at least three devices per batch, and a fabrication record of what differed between batches.

## Topic 4: Spectral light soaking and dark-current measurements (Fig. 3)

**What the paper does.** I-V sweeps in the dark before and after successive 5 min exposures at seven wavelengths (1450, 850, 660, 530, 505, 455, 365 nm), reading the dark current at 1.0, 0.5 and 0.7 V; error bars are standard errors over a +/- 0.03 V window; a drift criterion of about 20 % from a dark series.

**What standard practice requires.** Equal photon doses, randomised order, a reset between exposures, and repeat uncertainty (P-3, P-7).

**Assessment.** Sound for what it shows (a clear, large effect at 365 nm, a clear erasure at 1450 nm, three read voltages), with gaps. The size and the onset depend on the read voltage (365 nm: +165 to +372 %; 530 and 505 nm: +32 to +44 % at 0.5 V against about 0 % at 1.0 V), the doses are unstated, the exposures cumulative, and the error bars are not repeat uncertainties. The measured quantity is the dark current under bias, not the zero-bias synaptic weight.

**Claims affected.** C-01, C-02, C-03, C-04, D-05.

**What would close it.** As for Topic 2, with the zero-bias photocurrent as the measured quantity.

## Topic 5: Electrical reset and read-bias measurements (Fig. 5, Fig. S1, Fig. S4)

**What the paper does.** Reverse bias of -1 V in the dark between exposure series (zero-bias read); reset at read bias 0.5 V with 1 s interruptions at 0 to -1.4 V; pulsed resets at 25 Hz; a forward-bias run (Fig. S4) described as contaminated by a short negative bias according to laboratory notes and shown as qualitative only; read stability in Fig. S1.

**What standard practice requires.** A control in which the same bias protocol is applied without the light train (P-6), the number of devices (P-20), and the exact normalisation of quoted percentages (P-16).

**Assessment.** Gap. The voltage dependence in two readout modes is a real strength (Fig. 5d,e) and the below-initial reset is clearly shown (Fig. 5b). Missing: the dark control for the bias interruption (E-06), the 10 s reverse-bias result stated but not shown (E-05), a discrepancy of the text with Fig. 5b (38 % against about 21 %, E-03), and a 19 % spread between two nominally identical first series (1.29 and 1.53). The forward-bias evidence is a run the authors flag as compromised.

**Claims affected.** E-02, E-03, E-04, E-05, E-06, E-07, E-13.

**What would close it.** Dark controls; repeats on a second device; the 10 s data; one stated normalisation.

## Topic 6: Optical and drift-diffusion modelling (Fig. 4, S5, Table S1)

**What the paper does.** Transfer-matrix absorption with measured optical constants (ZnMgO from [24] at four Mg fractions because the Mg fraction of the sputtered layer is unknown); SCAPS-1D with the parameters of Table S1, calibrated to the measured EQE by the window doping (the only parameter the authors found to reproduce a similar efficiency at both wavelengths); an interface charge shift introduced as a donor density in a 5 nm slab.

**What standard practice requires.** Parameters from cited sources (P-30), free parameters fixed by independent data (P-29), and sensitivity to the parameters not calibrated.

**Assessment.** Partly sound. The optical results are internally consistent: the absorption depths reproduce the quoted fractions within 59 to 60 % and 21 to 27 % (D-03, D-04). Table S1 values for the Se band gap and mobility are in Todorov et al. (C-003); the Se acceptor density (1e16 cm-3) is attributed to [2], which I did not open, whereas C-003 reports a Hall carrier density of 2.8e12 cm-3 for annealed Se. The model collects only carriers generated within a few nm of the interface (diffusion length about 3.4 nm from mobility 0.46 and lifetime 10 ps, a calibrated value), so it is sensitive to the interface by construction; each photocurrent ratio is fitted with one free charge parameter, and the sensitivity of the ratios to other parameters is not reported. The model has no leakage and cannot describe the dark conductance used in most electrical experiments.

**Claims affected.** D-01 to D-05, E-09, E-10, E-11, E-13.

**What would close it.** A sensitivity analysis of the ratios to interface recombination, band offset, window doping and Se lifetime; an independent lifetime; a capacitance measurement to constrain the charge.

## Topic 7: Network and array simulation (Fig. 7, S6, Table S2)

**What the paper does.** Soft-bound fits (SYNAPSYS) of the two measured trains; a 784-100-10 perceptron on MNIST with each weight stored as a differential pair, normalised states per branch, open-loop stochastic update, read and write noise equal to the plateau scatter over the window; ten seeds (twenty with noise); update-size study (Q) on a validation set; a closed-form device study (Fig. S6b).

**What standard practice requires.** Characterisation of both update directions on a device, state count, asymmetry and noise before an accuracy is quoted (P-31), and a comparison with a floating-point baseline under the same training budget (P-32) [C-004].

**Assessment.** Largely sound as a simulation, with one gap. Strengths: complete description in S6, seeds and spreads given, floating-point baseline, a validation-set study of the update size, and honest reporting of the failure of the 10 ms case (73.4 +/- 9.3 %). Gap: the two curves come from single trains from the rested state, normalised separately, and an up-down sequence on one device is not measured (G-05); the read is a writing pulse in the device but non-disturbing in the model; the 10 ms depression train starts about 2.6 times higher than the rested 455 nm photocurrent (Topic 2). Code is not available (see Topic 9).

**Claims affected.** G-01 to G-05, B-12.

**What would close it.** An alternating sequence on one device, the extracted update curves, and the released code.

## Topic 8: Flexible-substrate measurements (Fig. 6d,e)

**What the paper does.** A PET device bent with the stage of Ref. [22], measured once per state (flat, compressive 2.5 mm, tensile 2.5 mm, tensile large, flat again) with 1000-pulse trains at 160 Hz and 100-pulse trains at 2 to 160 Hz, read at about 0.7 V.

**What standard practice requires.** Repeats and several devices, a measurement of the electrode resistance in each state to separate cracking from other effects (P-20, P-8).

**Assessment.** Gap, stated by the authors ("a single device and one measurement per bending state"). The numbers in the text agree with the plot. The response under illumination is clearly changed by bending; the synaptic stored change decreases irreversibly, so no reversible mechanical modulation of the synaptic part is shown.

**Claims affected.** F-03, F-04, F-05, F-06, H-02.

**What would close it.** Repeats on several devices with electrode resistance measured in each state.

## Topic 9: Statistics, uncertainties and internal consistency

**What the paper does.** Uncertainties are given for the fit exponent (alpha = 2.5 +/- 0.6), the MNIST accuracy (seeds), the dark current over a +/- 0.03 V window and Fig. S1; none for the plasticity percentages, EQE, flux, crossover energies, retention or the number of levels.

**What standard practice requires.** An uncertainty on each headline quantity and its components (P-3, P-4).

**Assessment.** Gap. Recomputations: EQE 14.6 % (agrees); optical energies 56 to 68 nJ and 0.53 uJ (agree); levels 15.5, 6.2, 9.6, 19.4 (printed truncated); absorption fractions 59 to 60 % and 21 to 27 % (agree). Disagreements and loose ends: "38 % below its initial value" against about 21 % in Fig. 5b (E-03); equal flux 3 % above the stated maximum (A-04); power densities to 5.61 mW cm-2 against a stated maximum of 0.66 mW cm-2 (A-04); batch B dated before batch A (Topic 3); "photon energy alone" in the abstract against "the photon energy and the density of carriers generated at the interface deciding together" in the Conclusions (B-03); Table 1 captioned "batch A" but containing batch B rows; Figs S3 and S4 not cited from the main text. Sampling check of independent panels (P-19): Fig. 1b, Fig. S3 and Fig. 7a,b show the same two runs (stated), and Fig. 2b and 2d show different runs with distinct noise; I found no duplicated traces presented as separate measurements.

**Claims affected.** E-03, A-04, B-03, B-08.

**What would close it.** Uncertainties on the headline quantities, one value per quantity, and the corrections listed.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** Raw data and processing scripts "will be deposited ... upon publication" on Zenodo; SYNAPSYS is linked on GitHub without a version; SI is appended to the PDF and covers every supplementary item cited from the main text.

**What standard practice requires.** Data in a repository with an identifier, code available, analysis described precisely enough to repeat (P-1, P-2).

**Assessment.** Gap for now. The processing rule and the network are described in enough detail to write again (S3, S6), but the raw sample files and the scripts are not available at the time of review, so the exclusion and the fits cannot be reproduced. One part of the code was written with an AI model (p. 16), which the paper states.

**Claims affected.** A-02, G-01, G-03.

**What would close it.** The deposit with an identifier, including the raw multimeter blocks.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10 |
| P-2 | Code or precise analysis description | departs | Topic 10; A-02, G-03 |
| P-3 | Uncertainty on headline quantities | departs | Topic 9; B-02 |
| P-4 | Uncertainty carried to derived values | departs | Topic 9; B-08 |
| P-5 | Calibration of flux, DMM, EQE | departs | Topic 1; A-04 |
| P-6 | Control where effect absent | departs | Topics 2, 5; E-06 |
| P-7 | Order, randomisation | departs | Topic 2; B-03, C-02 |
| P-8 | Alternatives tested by measurement | departs | Topics 5, 8; E-02, E-13 |
| P-9 | Every processing step described | complies | Topic 1; A-02, A-03 |
| P-10 | Unprocessed data shown or available | departs | Topic 1; Fig. S3 shown, files unavailable |
| P-11 | Robustness to processing choices | departs | Topic 1; A-02 |
| P-12 | Evidence matches tier-3 claims | departs | B-03, C-06, E-13 |
| P-13 | Independent lines of evidence | departs | C-04, C-06, E-13 |
| P-14 | Conclusions matched to results | departs | B-09, H-02; abstract wording |
| P-15 | Values beyond established limits | complies | Topic 9; no value exceeds a limit |
| P-16 | Same quantity, same value | departs | Topic 9; E-03, A-04 |
| P-17 | Numbers recomputable | complies | Topic 9; A-06, B-08, B-10, D-03, D-04 |
| P-18 | Figures show what text says | departs | E-03 (38 % against 21 %); otherwise complies |
| P-19 | Separate panels show separate data | complies | Topic 9 |
| P-20 | Number of independent samples stated | departs | Topic 3; A-05 |
| P-21 | Effect sizes with uncertainties | departs | Topic 9; B-02 |
| P-22 | Exclusions and selection disclosed | complies | A-03; open symbols and S3 (the size of the effect of the exclusions is not given) |
| P-23 | Scatter consistent with the measurement | complies | Topic 1; sigma 9 to 13 nA against changes of 140 to 470 nA |
| P-24 | Per-pulse photocurrent is a steady-state value | departs | Topic 1; A-02 |
| P-25 | Linearity of photocurrent with flux | departs | Topic 1; E-11, A-06 |
| P-26 | Sign and site of charge change by discriminating measurement | departs | E-02, E-13 |
| P-27 | Defect model applies to the material, thresholds and signs agree | departs | E-01, E-08, E-13 (C-001) |
| P-28 | Thermal control for 1450 nm erasure | departs | C-03, E-08 |
| P-29 | Free parameters of the drift-diffusion model constrained | departs | Topic 6; E-09, E-10 |
| P-30 | Model parameters from the cited sources | not enough detail to tell | Topic 6; Se band gap and mobility match C-003, other sources not opened |
| P-31 | Both update directions characterised on one device | departs | Topic 7; G-05 |
| P-32 | Baseline and sensitivity to update size | complies | Fig. S6, Table S2; G-03, G-04 |

## Effect on verdicts

No verdict changed.
