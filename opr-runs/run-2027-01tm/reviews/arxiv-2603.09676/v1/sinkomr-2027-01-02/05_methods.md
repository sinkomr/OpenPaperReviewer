# Phase 5: Methods deep-dive

## Topic 1: Switching-current measurement and Ic extraction
**What the paper does.** Up and down I-V sweeps starting from zero (Fig. 1b), giving Ic+ and |Ic-|; rectification demonstrated with alternating bias (Fig. 1d, S1b).
**What standard practice requires.** Switching currents are stochastic, so repeats or histograms, sweep rate, threshold and filtering are stated.
**Assessment.** (Fig. 5d does carry error bars on Qmax, undefined in the caption.) Sound: sweeping from zero compares switching with switching, and the square-wave rectification is a direct demonstration. Gap: no repeats, scatter, sweep rate or threshold; ΔIc of a few nA and single-point extrema cannot be judged against noise. Fluctuations of about ±0.7 nA (Fig. 2c) and larger (Fig. 4b) are visible.
**Claims affected.** A-06, B-03, B-07, B-08, D-06, D-07.
**What would close it.** Switching histograms at fixed Vg and B; raw I-V data.

## Topic 2: Magnetic-field reference points and symmetry
**What the paper does.** Vector field in three directions; ΔIc(B) shown.
**What standard practice requires.** Zero-field reciprocity and ΔIc(-B) = -ΔIc(B) within noise, with field-offset calibration [C-002].
**Assessment.** Sound for Fig. 1c. Gap: Fig. 4b (B_out) reads about +8 nA near B = 0 and Fig. 4e has a lobe of the wrong sign near 195°, so noise, offset or trapped flux reach the size of signals discussed; Fig. 3a has +15 nA spikes near -3 mT.
**Claims affected.** C-02, C-07.
**What would close it.** Antisymmetrized and raw traces, repeated sweeps in both field directions, offset calibration.

## Topic 3: Gate reference (Dirac point)
**What the paper does.** Fig. 5d plots against Vg - Vd; Vd is not defined.
**What standard practice requires.** The charge-neutrality point identified from transport and stated.
**Assessment.** Gap. Matching Fig. 5d values to Fig. 2f (800 nm) and S2f (600 nm) puts Vd near 9-11 V, where Ic peaks (inference by this review), while Rn of device A rises at low Vg (Fig. 2a). [C-001] reports VD near -1.5 V for its long junction and heavy electron doping by Nb.
**Claims affected.** A-05, B-02, D-10, E-04.
**What would close it.** Rn(Vg) over the full depletion range for each device and the stated Vd.

## Topic 4: Two-channel Ic(T) fit
**What the paper does.** Eilenberger fit with bulk and surface channels (Fig. 5a, Table 1).
**What standard practice requires.** Equations, free parameters, uncertainties and comparison with alternatives.
**Assessment.** Partly sound: the summed curve follows the data over 0-4 K, and ξ = ħvF/(πΔ*) reproduces 300 and 330 nm. Gap: no equations or procedure although the text points to the SI; no uncertainties; Ds = 0.9999 sits at the bound; no one-channel comparison; Rn of the two channels in parallel is 713 Ω against about 850 Ω read from Fig. S2a; N=4, D=0.9999 gives h/(2e²·ND) = 3.2 kΩ against the tabulated 3.6 kΩ.
**Claims affected.** D-01 to D-05, D-08, E-01.
**What would close it.** Full model, fit covariance, one-channel and long-junction alternatives, and gate dependence of the two weights.

## Topic 5: Modelling
**What the paper does.** Remaps measured ΔIc(B_in) onto Br cos θ (Figs. 3h-l, 4f).
**What standard practice requires.** A model that is said to include finite momentum, harmonics and two channels is written down.
**Assessment.** The remapping is a sound and useful check that the response follows one field component. Gap: no model as described appears in the paper or SI.
**Claims affected.** C-04, C-05.
**What would close it.** The equations, parameters and comparison with ΔIc(B, Vg, T).

## Topic 6: Samples, replication, availability
**What the paper does.** Three devices in figures; five in Fig. S4.
**Assessment.** Reproduction of the basic effect in three devices is a strength. Gap: one device per length, so length trends are not separated from device-to-device variation; Fig. S4 caption assigns lengths differently from its panels; no data or code statement; no measurement-circuit description.
**Claims affected.** D-09, D-10, D-11, A-01.
**What would close it.** Several devices per length; a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties | departs | Topics 1, 4 |
| P-3 | calibration | not enough detail to tell | Topic 2 |
| P-4 | null configurations | complies | C-01, A-03; exception in Topic 2 |
| P-5 | alternatives measured | departs | B-04, E-02 |
| P-6 | processing described | departs | Topics 1, 3 |
| P-7 | evidence proportionate | departs | E-01 to E-04 |
| P-8 | internal agreement | departs | B-08, D-04, D-06 |
| P-9 | repeats and devices | departs | Topics 1, 6 |
| P-10 | extrema above noise | not enough detail to tell | Topic 1 |
| P-11 | reciprocity and antisymmetry | departs | Topic 2 |
| P-12 | screening-current alternative | departs | B-04, E-02 |
| P-13 | fit discrimination | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
