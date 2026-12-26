# Phase 5: Methods deep-dive

## Topic 1: Spacing and tilt metrology

**What the paper does.** SEM at coincident edges (nine points per edge, under 100 nm each), three profilometer lines, quadratic and plane fits (App. B).

**What standard practice requires.** A plane fit to profilometry with SEM cross-check is established [C-002]. A tilt claim near the resolution also needs the fit's uncertainty, from repeats or a known sample.

**Assessment.** Sound in design: two techniques, and the same processing for all groups, which returns large tilts where expected. Gap: no uncertainty on a fitted tilt, no repeat, no per-sample table; the 14.3 mm assemblies have no data shown.

**Claims affected.** B-06, B-07, B-12.

**What would close it.** Per-sample tilt with fit uncertainty; one assembly measured twice.

## Topic 2: Design of the bonding comparison

**What the paper does.** Three groups: single step without spacers, single step with, four rotated steps with spacers (Sec. III).

**What standard practice requires.** Change one factor at a time, or cross them.

**Assessment.** Gap: rotation and number of compressions change together; no rotated sequence without spacers. Group sizes are 2, 2 and 4.

**Claims affected.** B-04, B-09.

**What would close it.** Four compressions at fixed orientation; a single step at rotated initial orientation.

## Topic 3: Statistics and uncertainty conventions

**What the paper does.** Quotes ± without saying what it is.

**What standard practice requires.** State the statistic and n; paired analysis for before/after data.

**Assessment.** Gap. Recomputation shows the tilt, Table I and Qint ± are divide-by-n spreads, while the coherence-time ± are divide-by-(n−1). The before/after comparison ignores pairing.

**Claims affected.** B-03, C-04, C-05, C-06.

**What would close it.** One stated convention; paired differences.

## Topic 4: Parameter targeting against simulation

**What the paper does.** Compares measured fr, fq, Ec with HFSS and Maxwell targets in two geometries (App. E).

**What standard practice requires.** A simulation uncertainty smaller than the effect sought.

**Assessment.** Gap: the stated convergence limit is below 1 %, above the 0.2 % limits discussed. Planar measurement before bonding on the same device is a strong design choice.

**Claims affected.** C-02, C-05, C-07, C-08.

**What would close it.** Simulations converged to about 0.1 % at the measured spacing.

## Topic 5: Resonator loss

**What the paper does.** Power sweeps at 15 mK, circle fits [31], three-parameter loss model (Sec. V).

**What standard practice requires.** Power sweeps to the single-photon level with stated systematics [C-009].

**Assessment.** Sound: power sweeps to about 0.1 photon, reference resonators on the same chip. Gap: x values not printed, six points for three parameters, bound given at 1σ.

**Claims affected.** E-07, E-08, E-10.

**What would close it.** Print x; more resonators; 95 % limits.

## Topic 6: Coherence comparison

**What the paper does.** 100 repeats of T1 and T2,echo over 24 h on six qubits (Sec. V, Table A2).

**What standard practice requires.** Compare at matched frequency or as quality factors (reviewer's judgement).

**Assessment.** Time-domain statistics are sound. Gap: the reference's frequency and identity are unclear.

**Claims affected.** F-03, G-01.

**What would close it.** Q for the same qubits before and after.

## Topic 7: DC characterisation

**What the paper does.** R(T) of a 3810-joint chain, I-V of a 10-joint chain (App. D).

**What standard practice requires.** Stated excitation and lead configuration.

**Assessment.** Sound in outline; excitation current, bump size and the chains' bonding procedure are not stated.

**Claims affected.** D-02, D-03.

**What would close it.** Those three details.

## Topic 8: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data for the main results, or a reason.

**Assessment.** Gap. Table A1 and A2 help; spacing maps and resonator data are not available.

**Claims affected.** none.

**What would close it.** A data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 8 |
| P-2 | Consistency across sections and tables | departs | C-05; Topic 4 |
| P-3 | Derived numbers recompute | departs | C-01, C-02; other sums agree (B-13, D-02, F-01) |
| P-4 | Control for claimed effect | departs | B-09; Topic 2 |
| P-5 | Alternatives tested | departs | B-04, B-09, E-05 |
| P-6 | Conclusions match results | departs | F-03, G-01, D-03 |
| P-7 | Sample numbers adequate | departs | B-03, B-07; Topic 2 |
| P-8 | Right test and effect sizes | departs | C-04 |
| P-9 | Uncertainty meaning and propagation | departs | Topic 3 |
| P-10 | Instrument calibration described | not enough detail to tell | Topic 1, Topic 7 |
| P-11 | Processing described and robust | complies | Topics 1, 5 (x values missing) |
| P-12 | Tilt noise floor established | departs | Topic 1 |
| P-13 | Loss at matched low photon number | complies | Topic 5 |
| P-14 | T1 compared at matched frequency | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
