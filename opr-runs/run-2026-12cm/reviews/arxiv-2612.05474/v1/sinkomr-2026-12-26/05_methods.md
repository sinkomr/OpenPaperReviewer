# Phase 5: Methods deep-dive

## Topic 1: Stark-shift extraction from delay traces

**What the paper does.** Lorentzian plus dispersive fit per delay, then a Gaussian plus error-function model; a heating ramp is added for MoS2 below 50 meV detuning, fitted jointly to energy and width (SM VI).

**What standard practice requires.** A background model whose residuals are examined and whose alternatives are tried. (reviewer's judgement; the same group's earlier work [C-001] is the technique benchmark).

**Assessment.** Sound for WS2 (Fig. S7) and for MoS2 1s (Fig. S8(c),(e)). Gap: MoS2 2s residuals of about 0.3 meV at 1-2 ps; no cross-circular fit near the zero crossing; no alternative background.

**Claims affected.** B-06, E-02, D-06, D-09

**What would close it.** Refit with a second background form and report the change in amplitude, crossings and U.

## Topic 2: Zero crossings and biexciton energies

**What the paper does.** Sign change of the normalized shift against detuning (Fig. 1(e), S10).

**What standard practice requires.** State how the crossing and its error are obtained, and compare with pump bandwidth and linewidth. (reviewer's judgement; the same group's earlier work [C-001] is the technique benchmark).

**Assessment.** Sound in that crossings are clear in WS2 and reproduced in two MoS2 devices to about 1 meV. Gap: the interpolation or fit and the error budget are not described; the pump bandwidth of 0.8-3 nm (p. 10) corresponds to several meV; intensity independence is not shown here (it is reported for the same method in [36] [C-001]).

**Claims affected.** B-01 to B-07

**What would close it.** Give the fitting rule, error components, pump spectrum per point and one intensity series at a near-crossing detuning.

## Topic 3: Detuning decomposition and interaction strengths

**What the paper does.** Fit of a/δ + b/δ², then U = (8π r_B²/7)(b/a) (Eqs. 1-3).

**What standard practice requires.** An error budget with fit, radius and model terms, and listed fit parameters. (reviewer's judgement; the same group's earlier work [C-001] is the technique benchmark).

**Assessment.** Sound: the two-term form follows about a decade of detuning, the ratio b/a is free of the intensity calibration, and recomputation reproduces U. Gap: fitted a, b are not listed; quoted errors are about twice the assumed Bohr-radius error, so fit and model terms are not visible; the averaged MoS2 value treats the shared radius error as independent.

**Claims affected.** D-02, D-03, D-06, D-07, D-08

**What would close it.** Tabulate a, b with fit errors and give the common Bohr-radius error separately.

## Topic 4: Charge neutrality and pump-induced effects

**What the paper does.** Gate maps, 2s amplitude as a doping gauge, pump-off versus negative-delay spectra (SM IV).

**What standard practice requires.** The same checks. (reviewer's judgement; the same group's earlier work [C-001] is the technique benchmark).

**Assessment.** Sound. The bound of 2e11 cm^-2 is reproduced from 6.1e11 cm^-2 per volt and 8-14 % amplitude change per 1e11 cm^-2. The WS2 operating voltage is outside the mapped gate range.

**Claims affected.** A-02

**What would close it.** Show the gate map down to the WS2 operating voltage.

## Topic 5: Replication and independent checks

**What the paper does.** One WS2 device, two MoS2 devices; WSe2 and MoSe2 from [36].

**What standard practice requires.** At least a second device or an independent method for headline values. (reviewer's judgement; the same group's earlier work [C-001] is the technique benchmark).

**Assessment.** Sound for MoS2, where a second device with material from another supplier was measured. WS2 rests on one device; U agrees with [52] within a wide error.

**Claims affected.** B-02, B-04, D-03

**What would close it.** Repeat WS2 on a second device.

## Topic 6: Availability of data and code

**What the paper does.** No data or code statement; SM gives fit functions.

**What standard practice requires.** Data for Table I in a repository. (reviewer's judgement; the same group's earlier work [C-001] is the technique benchmark).

**Assessment.** Gap: the detuning series, intensities and fit parameters are not available, so the fits cannot be redone beyond reading plots.

**Claims affected.** all quantitative claims

**What would close it.** Deposit delay traces, spectra and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainty with stated origin | departs | Topics 2, 3 |
| P-3 | Input and model uncertainty carried | departs | D-03, D-08; Topic 3 |
| P-4 | Peak-intensity calibration described | complies | SM I, III; Topic 3 |
| P-5 | Null or contrast measurement | complies | negative delays; co against cross-circular |
| P-6 | Alternatives tested by measurement | departs | C-10, E-03, E-09, F-05 |
| P-7 | Processing described and robust | departs | B-06, E-02; Topic 1 |
| P-8 | Conclusions match results | departs | C-06 |
| P-9 | Independent samples or methods | departs | Topic 5 |
| P-10 | Values consistent across paper | departs | A-05, B-07, E-06 |
| P-11 | Derived numbers recomputable | complies | B-02, D-03, D-07, D-13 |
| P-12 | Scatter consistent with fits | departs | E-02, D-02 |
| P-13 | Zero crossing against intensity and bandwidth | not enough detail to tell | Topic 2 |
| P-14 | Pump free of real excitation | departs | A-03, A-04 |
| P-15 | Decomposition and Bohr radius | complies | D-02, D-03 |
| P-16 | Charge neutrality shown | complies | A-02; Topic 4 |

## Effect on verdicts

No verdict changed.
