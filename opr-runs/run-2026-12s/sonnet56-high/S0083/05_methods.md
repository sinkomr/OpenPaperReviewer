# Phase 5: Methods deep-dive

## Topic 1: on-chip photoconductive sampling

**What the paper does.** A 680 nm, 100 fs pump excites the device; an LT-GaAs switch samples the current (Methods p. 11; Fig. 1a).

**What standard practice requires.** The response of switch, line and device should be known, since an electrical measurement of a TMD device can be set by its RC time [C-005].

**Assessment.** Gap. Sampling removes the bandwidth limit of external electronics, which is a real strength. But no instrument response, line geometry, device capacitance, contact resistance or reference element is reported, and how the switch is joined to the SiO2/Si device is not described. The rise of about 10 ps is unexplained. The decay, the headline quantity, could be a circuit time; position independence and weak bias dependence are what a circuit time would also give.

**Claims affected.** A-01, A-02, B-02, B-03, C-04, C-13, D-07, D-08.

**What would close it.** Measured system response; R and C of each device; decay time against electrode geometry or added capacitance at fixed flake thickness.

## Topic 2: contacts

**What the paper does.** Thermal evaporation of Ni/Au or Ag; calls the result Ohmic (pp. 4, 11).

**What standard practice requires.** Transport evidence for Ohmic behaviour, since typical metal-semiconductor interfaces show disorder and pinning [C-006] and evaporation can damage MoS2 [C-004]; ref. [16] reviews the contact physics [C-007].

**Assessment.** Gap. No I-V, contact resistance or gate sweep, although Fig. 1a says a back gate is available. The linear bias dependence in Fig. 3f is the only electrical hint.

**Claims affected.** A-03, A-04, C-03, C-11.

**What would close it.** I-V against temperature and gate; transfer-length or four-probe data on the measured devices.

## Topic 3: mechanism tests (position and bias)

**What the paper does.** Scans the pump over ±6 µm and applies ±1 V (Figs. 2, 3).

**What standard practice requires.** Gate or contact dependence to separate photovoltaic from thermoelectric current [C-016, C-015]; imaging of carrier spread to claim super-diffusion [C-017, C-018].

**Assessment.** The two scans are sound and informative: the decay time shows no trend with position, and the slow and fast parts respond differently to bias, although the fitted fast lifetime is not the same at +0.3 and -0.3 V (C-10). They cannot identify super-diffusion. The spot size is not reported, and signal from pumping the thick Au micrometres from the edge is not explained.

**Claims affected.** C-04 to C-13.

**What would close it.** Spot size by knife edge; gate, fluence and wavelength dependence; spatiotemporal imaging.

## Topic 4: pump-probe and the lifetime comparison

**What the paper does.** 400 nm pump, 680 nm probe, bi-exponential fit (p. 12; Fig. 4).

**What standard practice requires.** Fit parameters; tests that separate recombination and trapping from phonon processes [C-010, C-009].

**Assessment.** Gap, the most serious in the paper. Fig. 4a and Fig. 4c run in opposite directions with thickness. No on-chip traces exist for the three thicknesses, no parameters are tabulated, and the crosses have no error bars. The measured quantity follows carriers and excitons, not phonons.

**Claims affected.** D-05, D-06, D-07, E-06.

**What would close it.** Both sets of raw traces for all three thicknesses, fit tables, fluence and temperature series.

## Topic 5: data processing

**What the paper does.** "Deconvolution", background subtraction, FFT, bi-exponential decomposition (pp. 4, 6).

**What standard practice requires.** Each step stated so it can be repeated.

**Assessment.** Gap. No kernel, baseline, window, padding or fit equation. The quoted lifetimes and bandwidths need different baseline treatments to be reproduced from the plots (B-02, B-04). The "3-dB" threshold is drawn at half current. The Fig. 3 fits miss the data by up to about 30 pA. Fig. 2b replots the Fig. 1b MoS2 trace with a shifted time zero without saying so, which is harmless but should be stated.

**Claims affected.** B-02, B-03, B-04, C-07, C-09.

**What would close it.** Analysis code and raw traces.

## Topic 6: statistics, replication and consistency

**What the paper does.** Shows single devices.

**What standard practice requires.** Number of devices and uncertainty on each quantity.

**Assessment.** Gap. One MoS2 device for Figs. 1 to 3 (thickness unstated), one MoSe2, one WSe2, one flake per thickness. No error bars except on τPTE. Fig. 2c and 2d disagree at 4 µm; Fig. 3c and 3e disagree at -0.3 V; the fitted fast component of Fig. 3a and 3c has different lifetimes.

**Claims affected.** B-03, C-05, C-09, D-06, D-08.

**What would close it.** Several devices per condition with thickness, geometry and spread reported.

## Topic 7: availability

**What the paper does.** Data on reasonable request; no code (p. 12).

**What standard practice requires.** A repository for the data behind the main figures.

**Assessment.** Gap.

**Claims affected.** None by itself.

**What would close it.** Deposit raw traces and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on values | departs | B-02, B-03, D-06 |
| P-3 | Time axis and response calibration | departs | Topic 1 |
| P-4 | Control without the effect | departs | C-01, C-03, D-08 |
| P-5 | Alternatives tested by measurement | departs | C-11, C-13, D-07 |
| P-6 | Processing described and robust | departs | Topic 5 |
| P-7 | Evidence for tier-3 claims | departs | C-13, D-02, D-06, D-07 |
| P-8 | Independent lines of evidence | departs | C-13, D-07, E-06 |
| P-9 | Conclusions matched to results | departs | A-01, E-05, E-06 |
| P-10 | Values against prior work | departs | E-01 to E-04 |
| P-11 | Same samples and values | departs | C-05 |
| P-12 | Recomputable derived numbers | departs | B-04, D-06 |
| P-13 | Figures show what text says | departs | C-05, C-10, D-01 |
| P-14 | Separate panels, separate data | complies | Topic 5 (one replot, not presented as separate) |
| P-15 | Device count | departs | Topic 6 |
| P-16 | Choices disclosed, scatter fits errors | not enough detail to tell | Topic 6 |
| P-17 | Sampling circuit characterised | departs | Topic 1 |
| P-18 | Bandwidth consistent with lifetime | departs | B-04 |
| P-19 | Ohmic contacts shown | departs | A-03, A-04 |
| P-20 | PTE separated from PV | departs | C-03, C-11 |
| P-21 | Time constant tied to phonons | departs | D-05, D-08 |
| P-22 | Klemens energy criterion | departs | D-02 |

## Effect on verdicts

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
| 5 | B-02 | Partially Supported | Supported | yes, group_B.md (the Fig. 2b plateau fixes the baseline) |
| 5 | B-03 | Partially Supported | Supported | yes, group_B.md |
