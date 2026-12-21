# Phase 5: Methods deep-dive

## Topic 1: Film growth and roughness control

**What the paper does.** Bottom Nb sputtered at 1 × 10⁻² mbar (rough) or ten times lower (smooth), other parameters fixed (Ar 20 SCCM, 55 W); base vacuum ≈2 × 10⁻⁸ mbar after a 24 h bake and Ti sublimation, RGA monitoring (pp. 3, 5–6). AFM on single 80 nm Nb films; SEM cross-sections of devices.

**What standard practice requires.** A one-parameter change is a good design; its side effects on Nb (density, impurity uptake, grain size, Tc) need checking, since deposition pressure changes Nb microstructure and electrical properties ([38], record only). Device-level roughness should be characterised on the device stack.

**Assessment.** Sound in design (one growth variable, vacuum well controlled and described); gap in that the rough condition is not shown to change only roughness. The rough devices' broad R(T) (S2) differs from the smooth devices' sharp one (S1), which a change of Nb quality could cause. AFM is on 80 nm films, not 160 nm electrodes; no roughness value for the actual interfaces.

**Claims affected.** A-01, A-02, B-07, D-05, D-06, D-12.

**What would close it.** Tc, RRR and R(T) of single rough and smooth Nb films and of tracks; AFM or XRR on the full stacks.

## Topic 2: Magnetometry and the out-of-plane component

**What the paper does.** In-plane SQUID loops at 10 K on one stack per condition, first quadrant only, normalised at 200 mT (Fig. 2c).

**What standard practice requires.** Canting is shown by comparing in-plane and out-of-plane remanence, as in [28] (MrIP ≈ MrOOP ≈ 0.5Ms) [C-004].

**Assessment.** Gap. No out-of-plane loop, no saturation criterion, no absolute Ms, one sample each. The in-plane remanence is the same for both stacks within ≈0.02, which does not suggest a large out-of-plane fraction.

**Claims affected.** A-03, A-04, A-05, D-07, D-12.

**What would close it.** Out-of-plane and 45° loops on both stacks, and loops at 2 K.

## Topic 3: Device fabrication and imaging

**What the paper does.** UV lithography of 2 µm tracks, then a three-stage FIB process (100 pA, 10 pA, 5 pA at 87° tilt) to define ≈300 × 200 nm pillars; SEM of each device (pp. 3, 6, Figs. 3, S1, S2).

**What standard practice requires.** Description of the FIB recipe, imaging of each device, and the active area used for resistance-area products.

**Assessment.** Sound as described: the FIB sequence is given in enough detail to repeat, and every device shown is imaged. Gap: the active area and the junction's own normal-state resistance are not given, so ΔR cannot be expressed as AΔR or ΔR/R of the barrier. Ga implantation and side-wall damage are not discussed; they affect Nb in narrow electrodes and could contribute to the broad transitions.

**Claims affected.** C-07, D-01, D-11.

**What would close it.** Measured pillar areas, the junction resistance separated from track resistance, and AΔR.

## Topic 4: Transport measurement

**What the paper does.** Closed-cycle cryostat to 2 K, "high-precision low-current magnet power supply", in-plane field (p. 3). Nothing else is given: no bias current magnitude, DC or AC, terminal configuration, sweep rate, field calibration or remanent-field correction. The earlier work [34] used four-probe DC-type measurements with RC filtering and ±150 µA [C-002].

**What standard practice requires.** For a current-induced effect: the current, the dependence of ΔR on |I|, both raw ±I branches, the terminal configuration (to judge Hall-like admixture) and whether R = V/I with DC current (to judge offsets) [C-010], [C-009].

**Assessment.** Gap, and the central one. Without the current and its dependence, the current-reversal test (C-08) cannot distinguish a current-set spin moment from any nonreciprocal or offset term, and the reciprocity violation of Fig. 4(a) cannot be traced to its source.

**Claims affected.** C-05, C-07, C-08, D-01, D-04, D-08, E-03.

**What would close it.** Bias current and configuration stated; ΔR versus I over a decade; raw R(H) for ±I; the same at T > Tc.

## Topic 5: Controls and the rough/smooth comparison

**What the paper does.** Smooth-interface devices are the control (Figs. 4a,b, S1). Tc of trilayers versus one Nb/Ni bilayer is the triplet control (Fig. 1).

**What standard practice requires.** A control should differ from the test case only in the variable of interest. Same-sample triplet tests (magnetization-angle Tc) are the field's benchmark [C-005], [C-006], [C-007]. Stray-field and domain-state effects in a resistive superconductor need separating [C-011], [C-005].

**Assessment.** Gap. Smooth and rough devices differ in their superconducting state at 2 K (flat ≈0.07 Ω residual and field-independent 2 K resistance, vs a ≈0.4 Ω residual reached through a broad transition and a 2 K resistance that varies by ≈0.6 Ω with field), so the absence of switching in smooth devices does not isolate interface SOC. No control replaces Pt (by Cu), removes Ni, or measures above Tc. The Tc comparison lacks Nb and Nb/Pt references.

**Claims affected.** B-02, C-05, D-01, D-05, D-06, D-08, D-10, D-12.

**What would close it.** Rough pillars with Pt replaced by Cu; rough pillars without Ni; same-run Nb and Nb/Pt Tc references; comparison at matched R/Rn.

## Topic 6: Data processing

**What the paper does.** ΔR(H) = reverse branch − forward branch (p. 4); Lorentzian lines on 10 K MR as guides to the eye; Tc at zero resistance.

**What standard practice requires.** Description of the subtraction (interpolation onto a common field grid, any smoothing), raw data for every processed curve [C-010 for symmetry analysis].

**Assessment.** Mostly sound and simple. Fig. 4(a) shows the raw branches for the +I, 2 K case, from which ΔR can be checked (agrees: ≈0.42 Ω). Gap: raw branches are not shown for −I, for the other temperatures of Fig. 4(d), or for S2(c),(d). The subtraction removes the large odd-in-H background common to both branches; that background, ≈0.5 Ω over ±150 mT, is itself a reciprocity-violating signal that the paper does not discuss.

**Claims affected.** C-05, C-08, C-09, D-01.

**What would close it.** Raw ±I branches for every ΔR curve; the even and odd parts of R(H, M) under (H, M) → (−H, −M).

## Topic 7: Replication and sample counts

**What the paper does.** Three rough and three smooth devices are shown; "all devices" and "multiple devices" are not counted. One magnetometry stack per condition; one film per Pt thickness in Fig. 1.

**What standard practice requires.** The number of devices measured and how the shown ones were chosen.

**Assessment.** Gap, Minor in itself: the rough/smooth contrast is large (≥400×) and seen in three of each, but the count and selection are not stated, and ±I data exist for only two rough devices.

**Claims affected.** C-02, C-09, B-01, B-03, A-03.

**What would close it.** A table of all devices measured with their Ni thickness, R(T) and ΔR.

## Topic 8: Data availability

**What the paper does.** "available within the Article and its Supplementary Information ... on reasonable request" (p. 6).

**What standard practice requires.** Data in a repository with an identifier (checklist card C-AVAILABILITY).

**Assessment.** Gap (Minor): no repository; values must be read off plots.

**Claims affected.** none directly.

**What would close it.** Deposit of the R(H), R(T) and M(H) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Raw data available | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | A-03; Topic 6 |
| P-3 | Uncertainties on headline values | departs | A-01, A-03, C-02, C-07 |
| P-4 | Uncertainty in derived comparisons | departs | E-01 |
| P-5 | Transport measurement described | departs | Topic 4; C-08 |
| P-6 | Control where effect absent | departs | Topic 5; B-02, D-06 |
| P-7 | Device selection disclosed | departs | Topic 7; C-09 |
| P-8 | Ordinary alternatives tested | departs | C-05, D-01, D-08 |
| P-9 | Processing steps described | complies | Topic 6 |
| P-10 | Raw data beside processed | departs | Topic 6; C-08 |
| P-11 | Robust to processing choices | not enough detail to tell | Topic 6 |
| P-12 | Tier-3 evidence excludes alternatives | departs | D-01, E-04 |
| P-13 | Independent lines of evidence | departs | D-01, A-04, A-08 |
| P-14 | Conclusions matched to results | departs | D-05, E-03, E-04 |
| P-15 | Values beyond plausible limits | departs | C-07; group C size check |
| P-16 | Samples consistent throughout | departs | A-09, E-01 |
| P-17 | Derived numbers recomputable | departs | E-01 (factor ≈400 vs "order of magnitude") |
| P-18 | Figures show what text says | departs | A-09; Fig. 1 called "Figure 2"; Fig. 3 caption letters; Fig. 4(d) temperatures unlabelled |
| P-19 | Separate panels show different data | complies | Figs. 3, 4, S1, S2 show independent noise |
| P-20 | Number of independent units | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | C-07, B-01 |
| P-22 | Choice of shown data disclosed | departs | Topic 7 |
| P-23 | Scatter fits noise; fits marked | complies | A-07 (Lorentz lines labelled as guides) |
| P-24 | Same-sample triplet Tc test | departs | B-02 |
| P-25 | Stray-field/domain effects separated | departs | C-05, D-01 |
| P-26 | Nonreciprocal analysis and I-dependence | departs | C-05, D-04, D-08 |
| P-27 | ΔR versus junction resistance | departs | C-07; Topic 3 |
| P-28 | Out-of-plane component measured | departs | A-04; Topic 2 |
| P-29 | Established long-range triplet signature | departs | D-01, D-02 [C-014] |

## Effect on verdicts

No verdict changed.
