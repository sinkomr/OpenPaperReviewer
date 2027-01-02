# Phase 5: Methods deep-dive

## Topic 1: Pulsed-field transport

**What the paper does.** Four-probe lock-in at 220 kHz and 100 µA, self-heating test at 4 K, falling-field data only, liquid or gas helium bath (4.3).

**What standard practice requires.** Demonstrated thermometry of the sample during the pulse and ohmic response.

**Assessment.** Sound. Supplementary section 10 compares 10 T and 60 T pulses and rising and falling sweeps, states where hysteresis appears and why the falling branch is used.

**Claims affected.** B-03, B-04, D-01 (support).

**What would close it.** Nothing needed.

## Topic 2: Background subtraction and extremum positions

**What the paper does.** Piecewise polynomial in a low- and a high-field window, then local sinusoid fits. The supplement states third-order fits over 0.1–5 and 5–60 T; the temperature analysis (2.4) uses [0.3, 5] and [15, 60] T.

**What standard practice requires.** Features and positions stable against reasonable changes of background.

**Assessment.** Gap. No stability test is shown. In my refit of the deposited 4 K trace, extremum positions agree between degrees 3 and 4 and change at degree 5 and above; the residual amplitude falls. Positions below 5 T are the most sensitive. Position errors in Fig. 3a are not explained.

**Claims affected.** B-02, and through positions C-04, E-02.

**What would close it.** Several subtraction methods plus the second derivative of raw data, with the spread as the position error.

## Topic 3: Extremum indexing and fit

**What the paper does.** Fits nine (or fewer, off-axis) extrema to Eq. 5 with v, EF and θ free.

**What standard practice requires.** The phase of the oscillation follows the level index n(B) at EF; the model's crossings are compared with the data.

**Assessment.** Gap, and decisive. With the stated EF > M, Eq. 5 has the opposite sign of the term linear in B to n(B) from Eq. 2 and supplementary Eq. 11 (the curve is a level index only for |EF| < M, where low-field levels are absent). The model's own crossings leave 1.06–13.9 T empty where four extrema lie.

**Claims affected.** C-03, C-04, C-07, C-08, C-09, E-02, E-03, F-02, F-03.

**What would close it.** Direct simulation of crossing fields (or of the density of states with broadening) and a fit of those to the data.

## Topic 4: Two-component temperature analysis

**What the paper does.** Fits Eq. 6 with five parameters per field.

**What standard practice requires.** Parameter identifiability, uncertainties with correlations, comparison with the model used to interpret them.

**Assessment.** Partly sound. The amplitude formula is correct and the deposited fits are reproducible with the correct LK argument. Gaps: the printed χ is wrong; ϕ is defined only up to its sign and 2π; the 0.8 T and 35 T solutions are not unique; masses disagree with the Dirac model.

**Claims affected.** D-02 to D-06.

**What would close it.** Profile likelihoods, ϕ restricted to one branch, and a parameter-free model prediction.

## Topic 5: Samples, carrier density and chemical potential

**What the paper does.** Flux-grown crystals; one sample in the main text, a second in the supplement. Gap from an Arrhenius slope; density from fitted F0; EF held fixed.

**What standard practice requires.** Hall measurement for density and carrier type; chemical potential solved at fixed density in the quantum limit.

**Assessment.** Gap. No Hall data are shown, so density, carrier sign and quantum-limit field rest on the oscillation fit itself.

**Claims affected.** A-04, B-04, C-10, E-03, E-04.

**What would close it.** Low- and high-field Hall data on the same crystal and a self-consistent EF(B).

## Topic 6: Data availability

**What the paper does.** v1 has no availability statement. The published version deposits source data for all five figures (Fig. 1 only 20–60 K) and offers other data on request.

**What standard practice requires.** Data behind the main results openly available.

**Assessment.** Sound for the published version; the deposited data made the checks in this review possible. No analysis code is given.

**Claims affected.** None.

**What would close it.** Analysis code and full-range R(T).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | departs | Topic 6 |
| P-2 | uncertainties including inputs | departs | C-04, E-02, E-03 |
| P-3 | control against background structure | departs | B-02; Topic 2 |
| P-4 | alternatives tested | departs | C-07, C-09, F-02 |
| P-5 | processing described and robust | departs | B-02; Topic 2 |
| P-6 | evidence proportionate to tier | departs | D-05, F-01, F-02 |
| P-7 | internal agreement | departs | B-01, D-03, E-04; synthesis section 4 |
| P-8 | sample number and scatter | not enough detail to tell | Topic 5; B-03 |
| P-9 | phase follows level index | departs | C-03 |
| P-10 | crossings match extrema | departs | C-07 |
| P-11 | n = 0 level treated correctly | departs | C-01 |
| P-12 | LK fits identifiable and consistent | departs | D-04, D-05, D-06 |
| P-13 | fixed chemical potential justified | departs | C-10 |

## Effect on verdicts

No verdict changed.
