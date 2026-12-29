# Methods deep-dive

## Topic 1: Rate spectroscopy of excitation and relaxation

**What the paper does.** Postselects the ground state, parks the qubit at f for Δt, fits Eq. 1 and splits ΓΣ with P1(∞) (pp. 2–3).

**What standard practice requires.** Detailed-balance analysis of two rates is standard; with populations near 0.01 it also needs the readout error matrix and uncertainties. Unverified judgement.

**Assessment.** Sound design: broadband, no π pulses, both rates from one trace. Gap: readout fidelity, postselection criterion, shots and uncertainties are not given.

**Claims affected.** A-01, A-05, A-13.

**What would close it.** Confusion matrix, kept fraction, error bars.

## Topic 2: Noise budget and decomposition

**What the paper does.** Measures instrument noise, derives C_c from Rabi data, adds thermal noise of the line stages, fits one intrinsic bath to the rest (Secs. IV–V).

**What standard practice requires.** Stated losses and couplings, and a test in which the modelled source is changed. Unverified judgement.

**Assessment.** The thermal terms follow from the stated attenuators. Gap: cable loss has no value; the plotted instrument term implies about 17 dB beyond the 56 dB of attenuators at 5.5 GHz, plausible for coaxial cable but uncheckable (my estimate: n = 10^((−146 − 56 + 204.4)/10) = 1.7; times 2.6×10³ s⁻¹ = 4.5×10³ s⁻¹ against ≈95 s⁻¹ plotted; a factor-two convention difference would change it by 3 dB). The Γ↓ model lies below the data, and its quantum line does not match the stated Q.

**Claims affected.** A-02, A-06, A-07, A-09, A-10, A-12.

**What would close it.** Loss table, noise-injection test, fit residuals.

## Topic 3: Pump–probe TLS detection and counting

**What the paper does.** Pumps with π pulse and 10 µs swap, resets, probes; subtracts a no-pump reference; thresholds max ΔP1 at mean + 1σ (Figs. 3, 4).

**What standard practice requires.** A null on the reference, a threshold study, and evidence that the resonances are two-level defects such as tuning or saturation [C-010].

**Assessment.** The reference subtraction and delayed probe are good controls: retained excitation is shown directly. Gap: no threshold or false-positive study; no defect-identification test; no repeat to show stability.

**Claims affected.** B-01, B-06, B-09, B-10.

**What would close it.** Peak finder on reference data, several thresholds, strain or field tuning.

## Topic 4: Lifetime statistics and selection

**What the paper does.** Fits Γ1,Env per detected TLS and excludes fits with more than 50 % error (p. 4).

**What standard practice requires.** Numbers detected, fitted and excluded. Unverified judgement.

**Assessment.** Error bars are plotted. Gap: about 109 counted against roughly 70–75 plotted, without statement; slow and weak cases are probably excluded preferentially.

**Claims affected.** C-01, C-03, C-05.

**What would close it.** Exclusion table and censoring-aware statistics.

## Topic 5: STM analysis and simulation

**What the paper does.** Eqs. 2–4, rate equations checked against QuTiP, visibility simulations (Secs. VI–VIII).

**What standard practice requires.** Standard constants [C-002] and a forward model compared with the measured distributions [C-010].

**Assessment.** The analytic solution S9–S11 agrees with the master equation (Fig. S4). Gaps: Eq. 4's prefactor is wrong by (2π)⁶; D0 is fitted from the counts; Fig. S5 lacks the qubit frequency and qubit dephasing, and my re-run reproduces it only with a coupling about a quarter of Eq. 3 as printed; no count-against-rate prediction.

**Claims affected.** B-08, C-06, C-07, C-08, C-09.

**What would close it.** Corrected formula, released code, predicted histograms.

## Topic 6: Scope, replication and availability

**What the paper does.** One transmon; no data or code statement.

**Assessment.** Gap: statistics across frequency are not replication across devices or cooldowns; data and code are not available.

**Claims affected.** D-01, D-05, D-06.

**What would close it.** A second device or cooldown and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Agreement between text and figures | departs | A-02, C-08 |
| P-3 | Null controls | complies | Topic 3 (reference subtraction) |
| P-4 | Conclusions no stronger than results | departs | A-09, D-05 |
| P-5 | Thresholds stated and robust | departs | B-06 |
| P-6 | Sample size and exclusions | departs | C-01, Topic 4 |
| P-7 | Uncertainties on headline values | departs | A-01, A-12 |
| P-8 | Derived numbers recompute | departs | B-07 (44 and 9 % recompute) |
| P-9 | Noise model tested by intervention | departs | A-07 |
| P-10 | Noise budget fully stated | departs | Topic 2 |
| P-11 | Readout error separated | not enough detail to tell | Topic 1 |
| P-12 | Resonances shown to be TLSs | departs | Topic 3 |
| P-13 | STM relations standard and tested | departs | Topic 5 |

## Effect on verdicts

No verdict changed in this phase (later changes are logged in 07_verification.md).
