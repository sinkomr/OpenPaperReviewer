# Phase 5: Methods

## Topic 1: Photon-flux calibration and efficiency

**What the paper does.** Calibrates input attenuation from the power-dependent reflection of |s⟩ (App. B), then takes η_cyc from a slope against n̄ and η_cont from a slope against flux (Figs. 2b, 3c).

**What standard practice requires.** Calibration of incoming power and efficiency counted against all incoming photons, with duty cycle and losses stated [C-003].

**Assessment.** Sound in design: an in-situ qubit calibration refers the power to the device, and slopes separate dark counts from efficiency. Gap: no uncertainty on attenuation, Γs, or either efficiency; the cyclic estimator is a straight-line fit that is about 8% low for coherent pulses if p = 1 − exp(−ηn̄); the estimator in Figs. 2e,f is not stated.

**Claims affected.** B-01, B-06, C-02.

**What would close it.** Error budget; fit p_dark + 1 − exp(−ηn̄); state one estimator.

## Topic 2: Continuous-record processing and timing

**What the paper does.** 1 µs bins, matched filter (5 or 25 taps), constant threshold, peak counting (Sec. II C).

**What standard practice requires.** Stated threshold rule, robustness to it, and a timing-resolution measurement (checklist P-9, P-14; reviewer judgement).

**Assessment.** Sound: the slope method is insensitive to a flux-independent false-click rate, and the raw trace is shown. Gap: threshold choice and its effect on dark rate and efficiency not shown; time resolution not measured; kernel differs between points of Fig. 3d.

**Claims affected.** C-04, C-05, C-08.

**What would close it.** Efficiency and dark rate against threshold; click-time histogram for timed pulses.

## Topic 3: Dark counts

**What the paper does.** p_a/T1 (cyclic), intercept (continuous); subtracts the pump-off readout error.

**What standard practice requires.** Separate qubit, pump-induced and input-photon terms by controls [C-003].

**Assessment.** Sound: two methods agree (1.38 and 1.3 kHz). Gap: pump-induced excitation not separated.

**Claims affected.** B-03, B-04.

**What would close it.** Detuned-pump measurement; dark rate against injected thermal noise.

## Topic 4: Backaction model

**What the paper does.** Product of a readout fidelity (Eq. 10) and a non-Hermitian absorption probability (Eqs. 7 to 9) with inputs from Table I.

**What standard practice requires.** Dephasing enters a master equation as dephasing, and shifts and dephasing apply to every level coupled to the resonator [C-005, C-006].

**Assessment.** Sound: inputs are measured separately and the maximum is reproduced; this review recomputed the curve from Table I. Gap: the |s⟩ and |2−⟩ terms are assumed; dephasing is treated as loss; the ac-Stark shift of |s⟩ is omitted and retuning is not reported.

**Review's own calculation (not in the paper).** Lindblad equation on {|g⟩,|s⟩,|2−⟩,|a⟩} with |a⟩ absorbing: weak coherent drive on g-s, pump 2π×2.17 MHz on s-2, decay s→g 2π×7.26 MHz, 2−→a 2π×1.32 MHz, and one pure-dephasing operator √(2·2πw_φ)·diag(0,1,2) on (g,s,2−). The diag(0,1,2) weighting assumes the doubly excited state is pulled twice as far as |s⟩. w_φ is the excess half width from Eq. (6) with 0.33 MHz intrinsic. η_abs = 2πΓ2−·ρ_22 / flux, multiplied by F of Eq. (10). Results at Γm/2π = 0.026, 0.05, 0.10, 0.20, 0.40, 0.80, 1.58 MHz: η_cont = 0.34, 0.39, 0.41, 0.39, 0.33, 0.25, 0.18; at w_φ = 0, η_abs = 0.894 as in Eq. (9). The measured values are 0.22, 0.34, 0.47, 0.44, 0.40, 0.32, 0.23. This is an estimate, not a fit; it ignores the non-Lorentzian noise and the ac-Stark shift.

**Claims affected.** C-07, C-08, D-06.

**What would close it.** A master-equation or cascaded simulation with the measured χa, χs and stated drive frequencies.

## Topic 5: Availability, statistics and uncertainty

**What the paper does.** No data or code statement; record lengths given only for App. G and H; no error bars.

**What standard practice requires.** Data availability and uncertainties (P-1, P-10, P-11).

**Assessment.** Gap. The scatter in Figs. 2 and 3c looks consistent with shot-limited measurements, but cannot be checked without the numbers of shots and records.

**Claims affected.** All quantities.

**What would close it.** Deposit the records; state shot numbers and uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 5 |
| P-2 | One value per quantity | departs | claims B-06, C-05 |
| P-3 | Derived numbers recompute | departs | claims B-04, B-05, C-09 |
| P-4 | Figures match text | departs | claims B-05, B-07, C-08 |
| P-5 | Effect-absent control | departs | Topic 3 |
| P-6 | Alternatives tested | departs | claims B-03, C-07 |
| P-7 | Conclusions match results | departs | claims C-03, D-05 |
| P-8 | Earlier best values | departs | claims D-01, D-03, D-05 |
| P-9 | Processing described | not enough detail to tell | Topic 2 |
| P-10 | Sample numbers | not enough detail to tell | Topic 5 |
| P-11 | Uncertainties | departs | Topic 1 |
| P-12 | Dark-count budget | departs | Topic 3 |
| P-13 | Efficiency accounting | complies | claims C-02, D-04 |
| P-14 | Timing resolution measured | departs | claim C-04 |
| P-15 | Backaction on all levels | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
