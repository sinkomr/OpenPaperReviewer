# Phase 5: Methods

## Topic 1: GW-to-flux transduction

**What the paper does.** Takes δΦ = N A B0 F h (Eq. 10) and places the source in the detector loop (Sec. III). Magnet and pickup resonances are said to lie outside the band.

**What standard practice requires.** Solving for the field or current response with stated mechanical boundary conditions, and checking symmetry cancellations [C-001] [C-002] [C-003].

**Assessment.** Gap. No solution is given. For a coaxial pickup inside a persistent solenoid with both free, flux conservation gives zero; with both rigid the direct term is of order (ωL/c)^3; an order-one signal needs one body free and the other rigid across the band.

**Claims affected.** A-01 to A-06, E-04, F-05.

**What would close it.** A combined mechanical and electromagnetic model of magnet and pickup, 1-20 kHz, with a pickup geometry chosen for non-zero coupling.

## Topic 2: Circuit and noise model

**What the paper does.** Three coupled loops, four noise terms, quantum-limited uncorrelated SQUID, minimax optimization (Secs. III, V).

**What standard practice requires.** Correct referral of each source, stated noise convention, and sensitivity to the assumed noise energy [C-010].

**Assessment.** Sound algebra: Eqs. (41)-(44) and Table III were reproduced, and the 5 kHz solution was recovered. Gaps: circuit parameters not listed; ε = ħ is 200 times better than the SQUID resolution in [C-010] and no curve for realistic ε is given; SQUID-induced damping of Q is not modelled.

**Claims affected.** B-01, B-03, E-01 to E-04.

**What would close it.** A parameter table, the code, and curves for demonstrated ε.

## Topic 3: Prototype ring-down measurements

**What the paper does.** Envelope decay of one resonator in four configurations (Fig. 3, Eqs. 57-59).

**What standard practice requires.** Fit function, uncertainty, repeats, loading control.

**Assessment.** Largely sound: the loading control (intermittent versus continuous amplifier) and shield in/out contrast are good practice, and the decay times read from Fig. 3 reproduce the quoted Q. Gaps: no uncertainties, repeat count or amplitude dependence; frequency without shield not given.

**Claims affected.** C-02 to C-04.

**What would close it.** Fitted Q with uncertainty from repeated ring-downs at several amplitudes.

## Topic 4: Transfer from prototype to projected detector

**What the paper does.** Uses the prototype as a benchmark and projects Q = 1e7 at 14 T.

**What standard practice requires.** Demonstration under the operating field and shielding, or an explicit loss budget [C-006].

**Assessment.** Gap. Zero field, lead shield, non-detecting coil arrangement, 1.5 kHz only. NbTi is at or above its usable field at 14 T ([C-006] uses Bc2 = 13 T for its film; bulk wire values near 14.5 T are recalled, not checked).

**Claims affected.** C-05, D-02 to D-04.

**What would close it.** Q versus B for a candidate pickup wire and coil, without a type-I shield.

## Topic 5: Temperature scaling

**What the paper does.** Evaluates fixed circuits at 1, 0.1 and 0.01 mK.

**What standard practice requires.** Distinguishing physical temperature from feedback-damped effective temperature [C-004].

**Assessment.** Gap for the justification offered; the arithmetic is sound.

**Claims affected.** D-05, D-06, E-05.

**What would close it.** Treat the cold cases as physical temperatures, or include feedback damping.

## Topic 6: Backgrounds

**What the paper does.** Order-of-magnitude vibration estimate, persistent-mode drift, feedback attenuation (Sec. VI).

**What standard practice requires.** A noise budget in the same units as the projected sensitivity.

**Assessment.** Qualitative discussion is reasonable and states that values are not established. Gaps: thermal mechanical noise of magnet and pickup is not budgeted, though [C-001] finds it dominant on resonance; g_B is unjustified; targets mix 1e-23 and 1e-21.

**Claims affected.** F-01, F-02.

**What would close it.** A budget including mechanical thermal noise.

## Topic 7: Data and code

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited traces and optimization code.

**Assessment.** Gap, small in volume and easy to close.

**Claims affected.** C-02, E-01.

**What would close it.** Deposit ring-down traces, parameter sets and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or full description | departs | Topic 7; E-01 |
| P-3 | Uncertainty on measurements | departs | Topic 3; C-02 |
| P-4 | Uncertainty on projections | departs | Topics 2, 6 |
| P-5 | Calibration of C, constants | not enough detail to tell | C-01 (geometry agrees) |
| P-6 | Loss-absent comparison | complies | Topic 3 |
| P-7 | Alternatives tested | departs | A-04, A-06 |
| P-8 | Processing steps described | not enough detail to tell | Topic 3 |
| P-9 | Raw data shown | complies | Fig. 3 |
| P-10 | Tier-3 evidence | departs | A-02, E-04 |
| P-11 | Independent support | departs | A-03 |
| P-12 | Conclusions match results | departs | F-05 |
| P-13 | Values beyond demonstrations | departs | D-02 |
| P-14 | Consistent values | departs | E-05, F-01 |
| P-15 | Numbers recomputed | complies | E-02, E-03, C-01, C-03 |
| P-16 | Figures match text | complies | Fig. 3 panels differ; Fig. 5 see E-05 |
| P-17 | Number of measurements | departs | C-02 |
| P-18 | Mechanical boundary conditions | departs | Topic 1 |
| P-19 | ωL power and symmetry | departs | Topic 1 |
| P-20 | Feedback temperature and SNR | departs | Topic 5 |
| P-21 | Q under detector conditions | departs | Topic 4 |
| P-22 | SQUID resolution vs demonstrated | departs | Topic 2; E-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
