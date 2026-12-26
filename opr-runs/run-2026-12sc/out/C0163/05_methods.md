# Phase 5: Methods deep-dive

## Topic 1: Q extraction and coupling correction

**What the paper does.** Lorentzian fits of |S21|² with linear offset; Q0 = QL(1+β1+β2) from |S11|, |S22| (Sec. III, App. A).

**What standard practice requires.** Complex-plane fitting with baseline and mismatch terms [C-008].

**Assessment.** Sound for the large steps: they appear in loaded as well as unloaded Q. Gap: the β formula as printed (B-03), no line calibration, errors from fit window only, ratio errors understated (D-13).

**Claims affected.** B-03, B-04, B-05, D-13.

**What would close it.** Publish QL and β per point; state the formula used.

## Topic 2: Participation model and surface resistances

**What the paper does.** COMSOL G factors; literature resistances; one resistance solved from one Q (Sec. IV, V).

**What standard practice requires.** A conditioned inversion or state differences, errors carried through, and agreement of the model with a known state [C-006].

**Assessment.** Gap, and the central one. The model predicts 4,600 for a state measured at 6,590, is exceeded by the data after the niobium step, implies aluminium resistances from 11 to 57 mΩ across modes, and cannot produce the observed mode dependence. The input scaling contradicts Eq. 10. The state-difference method, which the data already allow, avoids the assumed aluminium value.

Worked state differences for TM010 (R_rod = G_rod × (1/Q − A − R_Cu/G_tab), A = 1/18900 − 1/163000 = 4.68e-5):

| State | Q | R_rod (mΩ) | times copper |
|---|---|---|---|
| Nb3Sn superconducting, Nb normal, 0 T | 12,260 | 10.6 | 3.1 |
| Nb3Sn and Nb superconducting, 0 T | 18,900 | 1.2 | 0.35 |
| 6 T | 10,260 | 15.8 | 4.7 |

Sensitivity: rod G ±18% scales all three by ±18% (the first row ±1.9 mΩ); tab loss doubled lowers each by about 0.8 mΩ (327 × 2.49e-6); the cavity G cancels. The second row is a small difference and is good to about a factor of three (the rod is at most about 2 mΩ, from 1/163000 alone). The 6 T row assumes the aluminium loss is unchanged by field.

**Claims affected.** C-03, C-09, D-05, D-07, D-08, E-08, E-09.

**What would close it.** The table above with a proper error budget; a reference run with a copper rod; mesh-convergence data.

## Topic 3: Thermometry and time resolution

**What the paper does.** Thermometer on the cavity base; VNA every 10 minutes; uncertainty from a mixing-chamber sensor difference.

**What standard practice requires.** Temperature of the sample, or slow sweeps with hysteresis checks (judgement of this review).

**Assessment.** Gap: the rod is thermally isolated and unmeasured, as the paper says; transition temperatures and observed critical fields carry unquantified lag and sampling errors.

**Claims affected.** D-01, D-02, E-05.

**What would close it.** A rod thermometer or a controlled warm-up; denser sweeps through transitions.

## Topic 4: Controls and replication

**What the paper does.** One rod, one cavity, one cooldown, one up-ramp.

**What standard practice requires.** A reference in which the effect is absent.

**Assessment.** Gap: no copper rod in the same cavity, so "better or worse than copper" rests on calculated copper values; no down-ramp to separate hysteresis and antenna motion. The five modes and state transitions are a sound internal control for the existence of the steps.

**Claims affected.** E-02, F-02.

**What would close it.** A copper-rod run; a down-ramp.

## Topic 5: Availability

**What the paper does.** Data on request with three laboratories' permission; no code statement.

**What standard practice requires.** Deposited data or a stated reason.

**Assessment.** Gap for reanalysis; the tabulated Q values do allow the key checks above.

**Claims affected.** none.

**What would close it.** Deposit sweeps, temperatures, field log and COMSOL model.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | sample and run counts | complies (one of each, implicit) | Topic 4 |
| P-2 | consistency across sections | departs | B-02, C-08, D-04 |
| P-3 | alternatives measured | departs | D-06, D-10, E-02 |
| P-4 | control rod | departs | Topic 4, F-02 |
| P-5 | order-of-magnitude checks | departs | D-08, D-11 |
| P-6 | numbers recompute | departs | C-03, C-04, C-05, C-11, C-13, D-13, F-04 |
| P-7 | errors on resistances | departs | D-07, E-09 |
| P-8 | sample thermometry | departs (stated by authors) | Topic 3 |
| P-9 | processing described | not enough detail to tell | Topic 1, E-05 |
| P-10 | model tested and conditioned | departs | Topic 2, C-09, D-05 |
| P-11 | scaling laws and sources | departs | C-03, C-05 |
| P-12 | one-surface isolation | departs | Topic 2 |
| P-13 | coupling analysis | departs | B-03, B-04 |

## Effect on verdicts

No verdict changed.
