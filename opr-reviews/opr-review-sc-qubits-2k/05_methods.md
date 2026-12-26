# Phase 5: Methods deep-dive

## Topic 1: Junction stack and its characterisation

**What the paper does.** In-situ Nb/Al/AlOx/Al/Nb deposition, e-beam patterning and ICP etching following [22], with nominal thicknesses "based on previous calibrations" (Sec. 2). The sidewall spacer could not be fully removed (Sec. 2). No measurement of the fabricated stack is reported: no thickness (XRR, profilometry, TEM), no Tc, no normal-state resistance, no I-V gap voltage.

**What standard practice requires.** For a paper whose argument is that the proximitised junction has a large gap, the gap or Tc of the actual stack is the natural measurement; the earlier process measured 2Δ = 2.89 meV from junction I-V and Tc = 9.28 K from resistivity [C-002], and Brammertz et al. fitted interface parameters to measured junction gaps [C-007].

**Assessment.** Gap. The process description is clear and follows a published route (sound). The link between model and device rests on the dispersive signature at 1.6-2 K, which is indirect.

**Claims affected.** A-05, G-03.

**What would close it.** The I-V gap voltage of a test junction from the same wafer, or the Tc of a co-deposited Nb/Al bilayer.

## Topic 2: Usadel calculation inputs

**What the paper does.** A single 120 nm Nb / variable Al bilayer at 50 mK with literature parameters (Table 1) and a "clean" interface (Sec. 3). It notes Dynes broadening and parameter variation qualitatively.

**What standard practice requires.** The interface parameter γB = RB/(ρξ) is an explicit input of this framework [C-006] and was found to be finite for Nb-Al junctions [C-007]; a calculation intended to predict a device gap normally shows the sensitivity to it and to ξ.

**Assessment.** Gap in reporting, sound in method. The equations and boundary conditions are the standard ones, the parameters are traceable (A-04), and the bulk gap label checks (1.764 kBTc = 1.398 meV). Missing: the RB value used, the effect of a finite RB, the effect of a thickness-limited ξAl (about 73 nm rather than 147 nm for 10 nm Al), and the fact that the 5 nm top Al is backed by 50 nm, not 120 nm, of Nb. None of these changes the calculation's own result (A-02), only its transfer to the device (A-05).

**Claims affected.** A-05.

**What would close it.** A plot of the predicted gap at 10 nm Al versus γB from 0 to a few, with ξAl varied over 70-170 nm.

## Topic 3: Time-domain coherence measurements and their models

**What the paper does.** T1 by π-pulse and exponential decay, T2* by Ramsey, 4096-8192 shots per point, five repeats per temperature with standard-deviation bars (Sec. 4, Fig. 4). Ranges over five runs at 50 mK (Table 2). Two models per quantity overlaid without parameters.

**What standard practice requires.** Stated Ramsey detuning and π-pulse calibration; fit parameters with uncertainties; a comparison criterion when one model is preferred; environmental and designed limits excluded before a mechanism is assigned (P-24, P-25, P-29). The parameter-free models of [5] for both T1 heating and readout dephasing are available [C-001].

**Assessment.** Data acquisition sound (repeats, error bars, delays covering several T1). Gap in the modelling: no parameters, one T2* model visibly outside the error bars (C-04), and the quasiparticle attribution is not distinguished from the heating-only model, which fits without any quasiparticle term (C-03). The Purcell limit, ≈2.9 ms, is far from limiting (B-03).

**Claims affected.** C-03, C-04.

**What would close it.** A table of fit parameters with uncertainties for every curve in Fig. 4 and Fig. S3, and residuals.

## Topic 4: Temperature control and thermometry from 50 mK to 2 K

**What the paper does.** Mixing-chamber plate held by PID with a stage heater, 15 min additional settling (Sec. 5); input lines with 60 dB of cold attenuation, isolator, magnetic shield (S1).

**What standard practice requires.** The thermometer, its calibration range (to 2 K), its location relative to the sample, and evidence that the chip is at that temperature (P-36, P-37); how the settling time was chosen (P-39).

**Assessment.** Gap in reporting. The thermometer is not named, nor its calibration; at 2 K a dilution-refrigerator mixing chamber is far above its normal range, and how the plate was held there (circulation on or off) is not said. The smoothness of Fig. 6 against temperature argues against gross lags, and above about 0.3 K chip-to-plate thermalisation is usually good, so the temperature axis is probably right to within the precision the conclusions need. The 15 min settling is stated but not justified.

**Claims affected.** D-01 (noted, verdict unchanged); indirectly every temperature-dependent claim.

**What would close it.** The thermometer model and calibration range, and a check that Δf/f0 at one temperature does not drift with waiting time.

## Topic 5: Resonator analysis and controls

**What the paper does.** Circle fits [44] of the dressed (−60 dBm) and decoupled (0 dBm) resonances at each temperature; the decoupled resonance serves as a bare-resonator control (Sec. 5, Fig. 6a); the same fit is applied to simulated S21 (S3).

**What standard practice requires.** A robust complex-plane fit with background removal [C-011]; a control in which the effect is absent (P-7); a calibrated photon number (P-32); attribution of shifts to mechanisms with others bounded (P-34).

**Assessment.** Largely sound. The circle fit is the right tool and is applied identically to data and simulation; the decoupled control is well chosen and shows changes 15-50 times smaller (E-03). Gaps: the photon number is asserted (E-02); the attributions of the decoupled features (Al bondwires, TLS plus quasiparticles) are not tested (E-05, E-06); the decoupled control is taken at a power where TLS are saturated, which does not affect the conclusion because of the sign of TLS loss (E-04).

**Claims affected.** E-02, E-05, E-06.

**What would close it.** An ac-Stark photon-number calibration; a fit of the [45] model to Fig. 6a [C-012].

## Topic 6: Bose-Einstein fits and model comparison

**What the paper does.** Two-parameter fit of Eq. (7) by unweighted least squares to the dressed Δf/f0 (and with ffit fixed, to Δ(1/QL)), reported by R² (Sec. 5); QuTiP simulation with device parameters fitted the same way (Fig. 6c); data and simulation shown on separate panels with independent right-hand axes.

**What standard practice requires.** Parameter uncertainties, residuals, a comparison of competing forms by a stated criterion, and display choices that do not hide differences (P-41 to P-46, P-5).

**Assessment.** Gap. R² is high for any smooth activated form; the paper's own fixed-fr fit shows the data do not pin down ffit (E-08, E-09). The dual axes make the detuning and loss curves coincide by construction, hiding a factor of about two between simulated and measured loss-to-shift ratios (F-04). The analytic mechanism offered (Eq. 9) is contradicted in size and sign by the device's own parameters (F-02), while the simulation, which includes thermal excitation of the transmon, is consistent. The quantitative analysis ends at ≈1.25 K (H-06). Sound: the simulation uses parameters fixed by the device and the same fitting pipeline as the data, and its convergence is checked (F-07).

**Claims affected.** E-08, E-09, F-01, F-02, F-04, H-06.

**What would close it.** Data and simulation on common axes to 2 K; R² or χ² profiles in ffit; a simulation with only the resonator thermal to separate the mechanisms.

## Topic 7: Replication across devices and cooldowns

**What the paper does.** Three qubits on one chip characterised at 50 mK (Table 2); all temperature-dependent results from Qubit 3; one Al reference device; five measurement runs at 50 mK, number of cooldowns not stated.

**What standard practice requires.** Statements of how many devices were measured versus temperature and how many show the effect, and whether results repeat across cooldowns (P-47 to P-50).

**Assessment.** Gap. Every temperature-dependent claim rests on one device; the Al comparison on one device of each kind. For the qualitative headline (a signature persists to 2 K) this is acceptable as a demonstration; for typical behaviour it is not.

**Claims affected.** D-04, G-02, H-07 (noted; verdicts unchanged because they are worded as demonstrations).

**What would close it.** The punchout versus temperature for Qubits 1 and 2.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement; the circle-fit code is in the public Qkit repository [60]; the Usadel solver and QuTiP script are described but not provided.

**What standard practice requires.** Data behind the figures and the analysis code, or enough detail to rewrite them (P-1, P-2).

**Assessment.** Gap for data and for the Usadel calculation (RB missing). The QuTiP model is described well enough to rewrite (Eqs. 10-11, Table 3, truncation, solver).

**Claims affected.** A-02 (cannot be recomputed), E-07 (R² cannot be recomputed).

**What would close it.** A data and code deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topic 8; A-02 |
| P-3 | Same value everywhere | departs | C-01 (400 vs 450 mK); otherwise consistent |
| P-4 | Recomputable derived numbers | complies | B-01, B-02, F-02, H-11 |
| P-5 | Figures show what text says | departs | F-04 (dual axes); H-06 (Fig. 6 range) |
| P-6 | Separate panels, separate data | complies | D-02 |
| P-7 | Control comparison | complies | E-03, E-04, G-02 |
| P-8 | Protection against expectation | not enough detail to tell | not stated; not expected for this kind of device study |
| P-9 | Alternatives tested | departs | C-03, F-02, G-03; D-04 complies by shape and size |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | D-03, D-04 (punchout only at 2 K) |
| P-12 | Conclusions matched to results | departs | H-06, H-08, H-10 |
| P-13 | Values beyond limits | complies | B-03 (T2* ≤ 2T1); A-02 (gap below bulk Nb) |
| P-14 | Processing steps described | complies | E-01, F-03 |
| P-15 | Unprocessed data shown | complies | Figs. 3, 5, 7 maps; F-06 departs |
| P-16 | Robustness to processing | not enough detail to tell | ffit fixed vs free only (E-08); F-07 |
| P-17 | Sample size stated | departs | Topic 7 |
| P-18 | Effect sizes with uncertainties | departs | E-07, E-09 |
| P-19 | Analysis choices disclosed | not enough detail to tell | representative runs in Fig. 3c-d not identified |
| P-20 | Scatter fits measurement | complies | C-01 |
| P-21 | Uncertainty stated | departs | ffit, A, gap, fr, fq all without uncertainty |
| P-22 | Uncertainty propagated | departs | Δf/f0, Δ(1/QL) without error bars |
| P-23 | Calibration described | departs | Topic 4; E-02 |
| P-24 | T1 method, Purcell limit | departs | B-03 (no Purcell comparison in the paper; computed here, not limiting) |
| P-25 | Dephasing time details | departs | B-03, C-04 (Ramsey detuning not stated) |
| P-26 | Residual excitation measured | departs | not measured; baseline of Fig. 6 assumes zero |
| P-27 | Spectroscopy powers, assignments | complies | B-02 |
| P-28 | T1/T2 statistics | complies | B-03, C-01 |
| P-29 | Mechanism attribution of coherence | departs | C-03 |
| P-30 | Which Q reported | complies | E-01 (loaded Q) |
| P-31 | Line-shape model | complies | E-01 |
| P-32 | Photon-number calibration | departs | E-02 |
| P-33 | Sample temperature and shielding | not enough detail to tell | D-01, Topic 4 |
| P-34 | Loss or shift attributed to one mechanism | departs | E-05, E-06, F-02 |
| P-35 | Dispersive shift model and regime | departs | F-02 (two-level formulas for a transmon) |
| P-36 | Thermometer and calibration | departs | Topic 4 |
| P-37 | Sensor vs sample temperature | not enough detail to tell | Topic 4 |
| P-38 | RF heating and wiring | not enough detail to tell | S1 attenuation given; heating by the 0 dBm tone not discussed |
| P-39 | Settling time | complies | D-01 (stated; choice not justified) |
| P-40 | Model form justified | departs | E-08, C-03 |
| P-41 | Parameter correlations | departs | E-09 |
| P-42 | Weighting and error model | departs | unweighted, no error bars (E-07) |
| P-43 | Residuals and goodness of fit | departs | R² only (E-07, C-04) |
| P-44 | Model comparison | departs | C-03, C-04, E-08 |
| P-45 | Fixed parameters | departs | ffit fixed at fr disclosed; Fig. 4 parameters not |
| P-46 | Fitted uncertainties | departs | none given |
| P-47 | Yield, best vs typical | departs | Topic 7 |
| P-48 | Independent preparations | departs | one chip |
| P-49 | Spread related to properties | not applicable | single temperature-dependent device |
| P-50 | Ageing and cooldown history | not enough detail to tell | Table 2 "five measurement runs" |
| P-51 | Film thickness measured | departs | Topic 1 |
| P-52 | Interface quality | departs | Topic 1, A-05 |
| P-53 | Interface parameter in Usadel | departs | Topic 2 |
| P-54 | Gap tested against measurement | departs | Topic 1, A-05 |
| P-55 | Material inputs appropriate | departs | A-04, Topic 2 |

## Effect on verdicts

No verdict changed.
