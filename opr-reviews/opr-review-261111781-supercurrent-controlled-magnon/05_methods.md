# Phase 5: Methods deep-dive

## Topic 1: Nonlocal thermal magnon measurement

**What the paper does.** Pt injector and detector 20 µm apart on 300 nm YIG; 17 Hz, 1.2 mA ac current in the injector; 1ω and 2ω detector voltages by lock-in; in-plane field of 30 mT rotated; A2ω from a fit to −A2ω cos α + Voffset (Sec. II, Fig. 1(c)); A2ω then measured against a dc Nb current at 2-5 K (Fig. 3).

**What standard practice requires.** The signal symmetry check (angle dependence), the lock-in output and phase used, time constant and averaging, a definition of the error bars, sweep order, and in most such studies a second device or a distance dependence (C-009 reports distance dependences and devices from one wafer).

**Assessment.** Sound in its core: the angle dependence identifies the thermal magnon signal, the modulation is many error bars in size and even in current, and the control sample is measured the same way. Gap: the lock-in output plotted (X or R), its phase, the time constant, the number of sweeps averaged, the sweep order of Is, and the meaning of the error bars are not stated, and only one device per type is reported (P-19, P-28, P-30). The 1ω channel is flat at 2 K, as reported elsewhere (C-008), so only the thermal channel is available; earlier work found the 2ω signal at low temperature and 20 µm spacing to behave non-trivially, including a sign change below about 7 K (C-009), which is a reason to show its distance or temperature dependence here.

**Claims affected.** C-01, C-02, E-02.

**What would close it.** The acquisition parameters, the error-bar definition, the current sweep order, and the Fig. 3 measurement repeated on a second YIG/Nb device.

## Topic 2: Control sample

**What the paper does.** A YIG/AlOx(20 nm)/Nb device, otherwise identical, shows neither the modulation (Fig. 3) nor the Nb voltage (Fig. 2(b)).

**What standard practice requires.** A control that removes only the proposed coupling, with the other relevant parameters matched or measured.

**Assessment.** Sound as a test of whether the effect needs direct contact. Gap: the control's Nb is a stronger superconductor (Tc ≈ 8.8 K against 6.5-6.6 K), so its critical current, its Is/Ic at a given current and its gap suppression differ; its Ic is not reported. The control therefore does not test the gap-suppression step separately (C-06, E-01). Its one-sided low points at −1.5 mA at 2 and 3 K are not discussed (C-04).

**Claims affected.** C-04, C-06, E-01.

**What would close it.** The control's Ic(T); a comparison at equal Is/Ic; or a second control in which the coupling is kept but the superconductivity is removed (the same device measured above Tc of the Nb with the same current, at a temperature where the magnon signal is still measurable).

## Topic 3: Normalization B and the device-to-device correction

**What the paper does.** M(Is) = (B − A(Is))/(B − A(0)), with B the detector signal of the control device measured at an injector current scaled by sqrt(40.584/32.186) so that the injectors' local spin Seebeck amplitudes match (Sec. V, App. D, Fig. 8).

**What standard practice requires.** A normalization that sets the size of the headline comparison should be shown with its raw data and its uncertainty, and should correct the efficiencies of both injector and detector when separate devices are compared (P-32, unverified judgement).

**Assessment.** Gap. B is not reported at any temperature; the B measurement at 1.347 mA is not shown; the correction addresses the injector only; and because B − A(0) is a difference of two numbers about five times larger, a 10% error in B changes M − 1 by about a factor of two. Estimated from the figures, B ≈ 156 nV at 2 K and ≈ 124 nV at 3 K, 27-35% above an I² scaling of the plotted control signal (D-01, D-02). Which device "without Nb" in Fig. 8 refers to is not stated (Q-4).

**Claims affected.** D-01, D-02, D-07, D-08, E-01.

**What would close it.** B with its raw data and uncertainty at each temperature; a detector-side calibration; ideally a same-device reference.

## Topic 4: Gap suppression and critical current

**What the paper does.** Eq. (2), Δ = Δ0 sqrt(1 − Is²/Ic²), with the measured Ic of the 10 µm × 20 nm strip (with the injector current on), citing [29]; Ic(T) fitted with β = 0.504 (App. E).

**What standard practice requires.** The gap under current follows from depairing theory (Ginzburg-Landau or Usadel); in GL theory the reduced order parameter stays at or above √(2/3) ≈ 0.82 of its zero-current value up to the depairing current (C-007), and the depairing current varies approximately as (1 − t²)^3/2 (C-007). Uniform-current treatments apply to strips narrower than the penetration or Pearl length (C-004, C-007).

**Assessment.** Gap. Eq. (2) overstates the gap reduction about sixfold at the 2 K, 1.5 mA condition (1 − Δ/Δ0 = 0.34 against 0.05 from GL, even if Ic were the depairing current). The fitted β = 0.504 indicates that Ic is not the depairing current, so the true suppression is smaller still. The strip is far wider than the Pearl length of thin Nb, so the current is not uniform. This single input carries the quantitative agreement (D-03, D-08).

**Claims affected.** D-03, D-07, D-08, D-10, E-01.

**What would close it.** A measured Δ(Is) (tunnel junction on the Nb, or kinetic inductance), or a depairing calculation for the actual current distribution, used in Eq. (3).

## Topic 5: Temperature and heating

**What the paper does.** Base temperatures of 2-5 K; heating by the injector estimated by comparing Ic with and without the ac current against the Ic(T) fit, giving 1.35, 0.96, 0.75 and 0.71 K (App. E, Fig. 9). The heated temperatures are used in Eq. (3).

**What standard practice requires.** A stated thermometer and its location; a sample temperature known under the measurement conditions (P-31).

**Assessment.** Sound as an estimate: the method uses the Nb itself as a thermometer, and the reviewer's inversion of the fit reproduces the stated rises within reading accuracy (D-04). Gaps: the thermometer and its calibration are not stated; the rise is that of the part of the Nb that limits Ic, not necessarily of the whole interface; heating oscillates at 2ω; no uncertainty is given. These are minor in comparison with Topic 4.

**Claims affected.** D-04, D-07.

**What would close it.** The thermometer used, and an uncertainty on the heating estimate.

## Topic 6: The quasiparticle voltage on Nb

**What the paper does.** Vth = [V(+I)+V(−I)]/2 on the Nb wire for 1 mA dc in the injector, 5 mT, 2-5 K (Fig. 2(b)).

**What standard practice requires.** The cited work identifies the quasiparticle inverse spin Hall effect through temperature dependence through Tc, current density, Nb thickness and contact-separation dependences (C-002), and separates it from thermoelectric voltages (P-24).

**Assessment.** Gap. The signal requires direct YIG/Nb contact and is magnetization dependent, which is informative, but its identification as the quasiparticle inverse spin Hall effect is not tested, its temperature dependence is opposite to the cited work (C-002), and the model the paper uses predicts more, not less, excitation at 4-5 K (B-04, D-12). How a dc voltage develops on a Nb wire at T/Tc ≈ 0.3-0.6 is not discussed.

**Claims affected.** B-02, B-04, D-11, E-01, E-03.

**What would close it.** The Nb voltage measured through Tc and against Is on the same device.

## Topic 7: YIG characterization

**What the paper does.** VNA-FMR of an unprocessed film at 2 K and 300 K (App. A); local spin Seebeck hysteresis (App. B).

**What standard practice requires.** Damping from a linewidth-frequency fit over a broad range with uncertainties (P-23); structural data for a claim of epitaxy.

**Assessment.** Sound for its purpose (low damping, small coercive field), with two gaps: the claimed damping increase at 2 K is within one combined uncertainty (A-02), and the 300 K inhomogeneous linewidth is negative by two uncertainties; the fit range is 10-16 GHz. No XRD is shown for "epitaxially crystallized" (A-01). None of this affects the main result.

**Claims affected.** A-01, A-02, A-03.

**What would close it.** A wider frequency range at 2 K; an XRD scan.

## Topic 8: Data and code availability

**What the paper does.** "There is no publicly available research data or software supporting this manuscript." (p. 6)

**What standard practice requires.** Data behind the main figures in a repository, and enough detail (or code) to recompute the model (P-1, P-2).

**Assessment.** Gap for data. For the model, the description of Eq. (3) and its inputs was sufficient for the reviewer to reproduce Fig. 4(b), except that which Ic was used had to be inferred. B is not given.

**Claims affected.** D-02, D-07, D-08.

**What would close it.** Deposit the Fig. 3, 4 and 9 data and the B values; state the Ic values used in Eq. (2).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 8; D-02 (B not given; Ic inferred) |
| P-3 | Uncertainties stated | departs | A-07, D-02, D-04; Topic 1 |
| P-4 | Uncertainty propagated into M | departs | D-01, D-08; Topic 3 |
| P-5 | Control comparison | complies | C-04, C-06; Topic 2 |
| P-6 | Protection against expectation | not enough detail to tell | not stated anywhere in the paper |
| P-7 | Alternatives tested by measurement | departs | C-05, C-07 (tested); E-01, B-02 (not tested) |
| P-8 | Processing steps described | complies | A-07; D-02 (described but not shown) |
| P-9 | Unprocessed data shown | departs | Topic 1 (only one raw angle sweep, Fig. 1(c)) |
| P-10 | Robustness to processing choices | departs | D-01, D-02 (sensitivity to B); D-09 (robust to δμ) |
| P-11 | Evidence for tier-3 claim | departs | E-01 |
| P-12 | Independent lines of evidence | departs | E-01, E-03, B-04 |
| P-13 | Conclusions match results | departs | C-01 (temperature range omitted in abstract), E-03, E-06 |
| P-14 | Values beyond established limits | departs | D-03 (gap suppression beyond depairing theory) |
| P-15 | Same value throughout | complies | A-08, C-08, D-05 |
| P-16 | Derived numbers recompute | complies | A-10, C-08, D-02, D-04 |
| P-17 | Figures show what text says | complies | A-04, B-03, C-02 (minor qualification at 4 K) |
| P-18 | Separate panels, separate data | complies | Figs. 3, 4(b) panels show different noise patterns |
| P-19 | Number of independent devices | departs | C-01; Topic 1 |
| P-20 | Effect sizes with uncertainties | not enough detail to tell | C-01 (error bars undefined) |
| P-21 | Data-selection choices disclosed | not enough detail to tell | C-03 |
| P-22 | Scatter fits error bars | complies | C-01, C-04 |
| P-23 | FMR damping extraction | departs | A-02; Topic 7 |
| P-24 | ISHE separated from other voltages | departs | B-02; Topic 6 |
| P-25 | Terminals and contacts | not enough detail to tell | C-03, C-05 |
| P-26 | Uniform current in the Nb strip | departs | C-07, D-03; Topic 4 |
| P-27 | Independence of excitation level | departs | Topic 1 (one injector current) |
| P-28 | Lock-in output, phase, settings | not enough detail to tell | Topic 1 |
| P-29 | Model choices, residuals, fixed parameters | not enough detail to tell | D-05, D-07 |
| P-30 | More than one device | departs | C-01, E-02 |
| P-31 | Sample temperature under heating | complies | D-04; Topic 5 |
| P-32 | Cross-device efficiency correction | departs | D-01, D-02; Topic 3 (unverified judgement) |
| P-33 | Gap-current relation vs depairing theory | departs | D-03; Topic 4 |
| P-34 | Kernel consistent with spin Seebeck theory | departs | D-06 |

## Effect on verdicts

No verdict changed.
