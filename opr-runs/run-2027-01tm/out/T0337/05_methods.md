# Phase 5: Methods deep-dive

## Topic 1: THz emission, symmetry separation and current extraction

**What the paper does.** Odd/even decomposition in Bext, x and y polarizations, sample turned by 180°, current extraction after Ref. [29] (p. 2–4, Fig. 1, 3c).

**What standard practice requires.** The raw and separated signals, the response function, and currents in absolute units when a number is compared with a model [C-007].

**Assessment.** Sound: linearity, transverse geometry and the turning test are well designed and shown. Gap: Fig. 1c is a factor 2 above Eq. (1) applied to Fig. 1b; no absolute J is plotted; the response function and pump parameters are not in the main text.

**Claims affected.** B-05, E-03.

**What would close it.** Correct the convention, plot J_x− in A/m, state pump wavelength, duration and fluence.

## Topic 2: Samples and the In series

**What the paper does.** MBE films, ARPES reused from Ref. [25], THz Hall data in the supplement.

**What standard practice requires.** Mobility and carrier density of each composition when a mechanism depending on them is in play [C-004].

**Assessment.** Gap: one film per composition; mobility, which falls with In [C-004], is not brought into the argument; ε_F used in the model is an upper bound [C-001].

**Claims affected.** A-01, C-05, E-07, E-17.

**What would close it.** A table of n, μ, ε_F per film and scenario B evaluated with it.

## Topic 3: Thickness series

**What the paper does.** Extracts the SIA part and compares it with two curves (Fig. 3b).

**What standard practice requires.** Normalization to measured absorbed fluence and THz outcoupling (unverified judgement).

**Assessment.** Gap: both curves are reproduced, to reading accuracy, by Eqs. (3)–(4) with absorbed fraction proportional to d (calculation in E-11). That assumption is not stated in the main text, and it decides which scenario fits.

**Claims affected.** E-11, E-12, D-01.

**What would close it.** Measured absorptance and impedance factor per thickness, put into both models.

## Topic 4: Model parameters

**What the paper does.** Estimates P_s, J, N_SC from an analytical model (p. 4–6).

**What standard practice requires.** The material's g-factor and temperature-appropriate statistics [C-014]; conversion lengths compared with measurements [C-012]; uncertainties.

**Assessment.** Gap: g ≈ 2, degenerate statistics at k_BT > ε_F, a space-charge expression whose compensating charge is not stated, and a conversion length near 50 nm.

**Claims affected.** D-07, D-08, E-01, E-02, E-03.

**What would close it.** A parameter table with ranges and a sensitivity statement.

## Topic 5: Controls, replication, availability

**What the paper does.** 20% In film as a near-null; Se-cap, azimuth, polarization and pump-power checks in the supplement.

**What standard practice requires.** Controls shown, replicate numbers, data availability.

**Assessment.** Partly sound: the 20% film shows that a large B-odd signal is not produced by substrate or setup. Gap: no replicates or data statement; supplement not supplied.

**Claims affected.** A-05, B-06 to B-09, C-06, C-07, E-08.

**What would close it.** Supplement, replicate films, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, supplement | departs | Topic 5 |
| P-2 | uncertainties on derived numbers | departs | D-03, E-03 |
| P-3 | response function, absolute units | not enough detail to tell | Topic 1 |
| P-4 | null control | complies | Topic 5; C-03 |
| P-5 | alternatives measured | departs | E-07, E-12 |
| P-6 | processing steps shown | not enough detail to tell | B-04, Topic 1 |
| P-7 | independent lines | departs | E-04, E-17 |
| P-8 | abstract matched to results | departs | C-01, E-17, F-03 |
| P-9 | values agree everywhere | departs | C-01, B-05, A-01 |
| P-10 | numbers recompute | departs | E-01, D-06, D-08 |
| P-11 | replicates stated | departs | Topic 5 |
| P-12 | scatter fits noise | not enough detail to tell | D-03 |
| P-13 | absolute current shown | departs | E-03 |
| P-14 | absorption normalization | not enough detail to tell | Topic 3 |
| P-15 | mobility of doped series | departs | Topic 2 |
| P-16 | g-factor and statistics | departs | E-01 |
| P-17 | conversion length compared | departs | E-03 |

## Effect on verdicts

No verdict changed.
