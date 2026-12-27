# Phase 5: Methods deep-dive

## Topic 1: Measurement and extraction of Ic(B)

**What the paper does.** Dilution-refrigerator transport (Sec. IV, Suppl. Sec. C): lock-in dV/dI, or a 17 Hz sawtooth current from a QuTech IVVI source with oscilloscope-type acquisition, up and down sweeps averaged, one trace per field; a Keithley 2400 drives the magnet for fine field steps. Ic is read from V(I,B) maps (Fig. 3b) and dV/dI is obtained by numerical differentiation with 5-point smoothing along the current axis (Suppl. Sec. H). The field axis of the low-field data has a zero-field peak displaced from B = 0 by about -0.7 to -1.7 G (Figs. S7, S11a).

**What standard practice requires.** A stated criterion for Ic (voltage threshold), the field calibration and its offset, and the uncertainty of periods read from the traces [JCGM 100, checklist P-3, P-5, P-9, P-11].

**Assessment.** Gap. The measurement chain is described in useful detail, and the periods are of regular, visible ripples (S7h, S11a) that do not depend on small processing choices. The Ic criterion, the field calibration and a period uncertainty are missing; the offset of the zero-field peak is a multiple of the period (about 2 to 4 periods) and is not explained.

**Claims affected.** C-01, C-04, C-05 (uncertainties), C-07.

**What would close it.** The Ic criterion, the magnet calibration, the offset and a period with uncertainty for each device.

## Topic 2: Device series and the TI-against-Au comparison

**What the paper does.** Nine devices on TI or Au (Fig. S6), seven at R = 10 with M = 16 to 50, plus an Au 66/46 device; Au devices at 0.5-1 K, TI devices at 30 mK; Au film about 110 nm, BST film 10 nm (Secs. II, IV).

**What standard practice requires.** A control in which the effect should be absent, comparable in all but the factor tested (P-6); a design that varies the factors of interest independently (P-25).

**Assessment.** Gap. The Au arrays are a good control for the plaquette physics. They are not a like-for-like control for a topological signal: film thickness, temperature and Ic (a factor of about 600) all differ. In the series, N = M + 20 throughout (A-05), so hole, ring and whole-array areas change together and cannot be separated (C-06). That series covers a factor of 3 in M. Two M = 20 and two M = 34 devices (TI and Au) give a limited check on film dependence, and S7c, S7h agree at 0.44 G, and S7f, S7i at 0.19 G; this supports an area origin independent of the film.

**Claims affected.** C-06, C-08, E-01.

**What would close it.** Devices with M varied at fixed N and N varied at fixed M, with a closed-hole array; TI and Au measured at the same temperature where Ic allows.

## Topic 3: RCSJ simulation as a model of the experiment

**What the paper does.** pyJJAsim (Ref. [20], by a co-author, Suppl. A) solves the RCSJ model; all vortex configurations are scanned for small arrays (N up to 6, several days of computation, footnote [29]); larger arrays use hole-only configurations (Figs. 3b, S10, S11). Identical junctions, beta_L = 0, at most one vortex per plaquette (footnote [28]); no topological effects (Suppl. p. 3).

**What standard practice requires.** Simulation inputs fixed from independent measurements, a direct comparison of simulated and measured quantities (period, modulation depth), and stated parameters when rescaling [P-9, P-24].

**Assessment.** Sound for what it is: the toy-array results (Fig. 2, S1, S10) are consistent with each other apart from the geometry convention (B-01), and the code is public. Gap in the comparison with experiment: the x-axis of the simulation is rescaled by a stated but unquantified factor (about 2.3 from the paper's own numbers, Fig. S10 against Fig. 3b) and modulation depth is not compared (C-07; by the reviewer's reading the depths are of the same order). The restriction to 0 or 1 vortex per plaquette, the identical junctions and beta_L = 0 are acknowledged limits.

**Claims affected.** B-01 to B-04, C-02, C-07.

**What would close it.** The unrescaled simulation next to the data, with parameters, for each device.

## Topic 4: Effective-area and flux-focusing models

**What the paper does.** An analytical model: concentric rings in parallel with a common vortex number n (Suppl. D), with period 1/N_eff^2; a COMSOL map and a geometric formula for A_ff (Suppl. E); A_tot = A_ff + A_eff (Sec. V).

**What standard practice requires.** A derived area model is tested against the full simulation of the same geometry and its inputs are stated [P-24, P-28].

**Assessment.** Gap. The model is reasonable in spirit. The paper's own simulations (Figs. S1, S10, S11b) show periods 1.2 to 1.8 times larger than Eq. (1) predicts (C-02); A_ff is derived from a geometry drawn to scale in Fig. S5 (20 um^2 against 24 implied for the 54/34 device) but its inputs are not tabulated per device and the formula is not checked against COMSOL (C-03); the stated N_eff (29.63) is not reproduced from the ring sizes (29.36).

**Claims affected.** C-02, C-03, C-04, C-05, C-06, E-02.

**What would close it.** Eq. (1) evaluated for the simulated devices, with the lead dimensions of every device.

## Topic 5: Statistics, uncertainty and selection

**What the paper does.** No uncertainty on any period, Ic, B0 or computed area; the number of devices measured is not given; the outlier at M = 18 is attributed after the fact to disorder (Sec. V); the example device is chosen as representative (A-06).

**What standard practice requires.** Uncertainties and the rule for showing data [P-3, P-4, P-7, P-20 to P-23].

**Assessment.** Gap. Fig. 3c presents about seven or eight periods without error bars; the agreement is quantified only by "matches well". Three periods in the supplement (S7: M = 18, 24, 50) differ from those plotted (C-05).

**Claims affected.** A-06, C-04, C-05.

**What would close it.** A table of all devices with periods and uncertainties.

## Topic 6: Consistency of numbers and figures

**What the paper does.** Quotes B0 = 51.7 mT, A_hole period 1.29 G, N_eff = 29.63, L = 1.9 pH.

**What standard practice requires.** Recomputation from the stated inputs [P-16 to P-18].

**Assessment.** Mostly sound. B0 (51.696 mT), 1.29 G (1.292 G) and L (1.93 pH, by the paper's formula) recompute. N_eff recomputes to 29.36 with rings of 22, 24, ..., 40 islands per side, 0.9% from the stated 29.63. The hole-size convention differs between Sec. II and Sec. III (B-01). The theory column of Fig. 3c recomputes from N_eff and an A_ff that is drawn (Fig. S5) but not tabulated. Ref. [4] has the wrong volume (355 is correct) and Ref. [16] a non-existent arXiv identifier (2505.06334 matches).

**Claims affected.** B-01, C-01, C-04, D-05.

**What would close it.** One stated convention and the ring sizes used.

## Topic 7: Availability of data, code and supplementary material

**What the paper does.** The simulation package is cited (Ref. [20], [S7], GitHub); there is no data availability statement; a 23-page supplement is supplied and refers to no missing item.

**What standard practice requires.** Data for the main results with an identifier, or a stated reason [Wilkinson et al., checklist P-1, P-2].

**Assessment.** Gap for data, sound for code and supplement. The supplement contains the derivations and all device data shown, which is a strength.

**Claims affected.** E-03.

**What would close it.** A deposit of the device table and traces.

## Topic 8: Sensitivity of the null result

**What the paper does.** Reports TI devices without topological signals (E-01), after showing that plaquette vortices limit the window (Sec. VII).

**What standard practice requires.** A defined expected signal, a sensitivity estimate and an upper limit [P-12, P-13, P-27].

**Assessment.** Gap. No expected 4 Phi0 modulation is quantified for these devices, the TI data show few resolved periods, and the TI measurements differ from Au in temperature and Ic.

**Claims affected.** E-01, E-04, A-01.

**What would close it.** The expected modulation (period and amplitude) for the TI geometries and an upper limit from the data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | E-03; Topic 7 |
| P-2 | Code and analysis detail | departs | E-02; Topics 4, 7 (code public, analysis inputs missing) |
| P-3 | Uncertainty on reported quantities | departs | C-01, C-04, C-05; Topics 1, 5 |
| P-4 | Uncertainty carried through | departs | C-03, D-05; Topic 5 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Control comparison | departs | E-01; Topic 2 |
| P-7 | Protection against expectation | departs | A-06, C-05; Topic 5 |
| P-8 | Alternatives tested | departs | C-06, C-07, D-06, D-07; Topic 2 |
| P-9 | Processing steps described | departs | C-07; Topic 1, 3 |
| P-10 | Unprocessed data shown | complies | Fig. S7 and S11a show unprocessed Ic(B); Topic 1 |
| P-11 | Robustness to processing | complies | the regular ripples do not depend on small processing choices; Topic 1 |
| P-12 | Evidence in proportion to claim | departs | E-01; Topic 8 |
| P-13 | Independent lines of evidence | departs | C-06, D-07, E-01 |
| P-14 | Conclusions matched to results | departs | C-08, D-07, E-02, E-04 |
| P-15 | Values beyond established limits | complies | no value beyond a limit found; the beta_L in Suppl. K is inconsistent with the paper's own numbers (D-08) |
| P-16 | Same samples and values everywhere | departs | B-01, C-05; Topic 6 |
| P-17 | Numbers can be recomputed | departs | C-01, D-05, D-08; Topic 6 (mostly recomputes; N_eff and A_ff do not fully) |
| P-18 | Figures show what text says | departs | B-01, B-02, C-05 (Fig. 3c against S7) |
| P-19 | Separate measurements, separate data | complies | the TI and Au panels of Figs. 4, S7, S8 differ in noise and shape; no duplicate found |
| P-20 | Sample size and replication unit | departs | A-06, D-02, C-05; Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | C-04, C-05 |
| P-22 | Analysis choices disclosed | departs | A-06, C-05 (outlier) |
| P-23 | Scatter in keeping with noise | not enough detail to tell | C-05; no error bars to compare with |
| P-24 | Area model tested against simulation | departs | C-02, C-07 |
| P-25 | Experiment discriminates area models | departs | C-06; Topic 2 |
| P-26 | beta_L consistent with measured Ic | departs | D-05, D-08 |
| P-27 | Null result sensitivity | departs | E-01; Topic 8 |
| P-28 | Flux focusing derived from stated inputs | departs | C-03 |

## Effect on verdicts

No verdict changed.
