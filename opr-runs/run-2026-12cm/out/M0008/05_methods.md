# Phase 5: Methods deep-dive

## Topic 1: Two-step relaxation measurements

**What the paper does.** Instron tests on polycarbonate film; biaxial frame with image-based strain on a knit; reset protocol and five repeats for the knit (p. 9-10).

**What standard practice requires.** Step duration short against the peak time, stated loading history, repeats [C-002].

**Assessment.** Sound: zero and positive steps serve as nulls; knit strain is measured on the sample. Gap: no polymer specimen or repeat count, no step rate, no knit loading rate, no temperature.

**Claims affected.** B-01, B-03, B-05.

**What would close it.** State these and give repeat scatter.

## Topic 2: Peak extraction, scaling and uncertainty

**What the paper does.** Peak time and α_K in Fig. 3; exponents on p. 3.

**What standard practice requires.** Fitted form, range, uncertainty; comparison with a linear-superposition prediction [C-001].

**Assessment.** Gap: no fit lines or uncertainties; step dependence described as linear from a semi-log plot; no superposition baseline although single-step relaxations were measured.

**Claims affected.** B-01, B-02, B-04, D-08.

**What would close it.** Fits with errors; superposition prediction from the zero-step curve overlaid on the data.

## Topic 3: Consistency of methods and figures

**What the paper does.** Lists conditions on p. 9-10.

**What standard practice requires.** Listed conditions match plotted ones.

**Assessment.** Gap. Polymer steps 0.020 and 0.025 are listed but not in Fig. 3; polymer waiting times listed (0.5 to 200 s, with 50) differ from the plotted set (0.25, 0.75 present, 50 absent). Knit lists 8 waiting times; Fig. 3 shows about 15. Model step increments are listed as 0.0025 and Fig. 3 shows 0.002; 0.04 ≤ ε2 ≤ 0.06 about 0.05 cannot give ±0.02. Model time is given in seconds once ("2.25 s"). Fig. 2 normalizes by ΔF_W while Eq. (1) uses ΔF_K.

**Claims affected.** B-01 to B-04, C-02.

**What would close it.** A table of every run behind each panel.

## Topic 4: Separating the mechanism in the materials

**What the paper does.** Argues from similarity and from a model.

**What standard practice requires.** A control that isolates the proposed ingredient [C-001].

**Assessment.** Gap: no filament control, no imaging during relaxation, no temperature variation.

**Claims affected.** C-05, E-01.

**What would close it.** Bare-filament relaxation; stitch tracking during holds.

## Topic 5: Simulation

**What the paper does.** N = 32, one disorder law, 500 realizations (p. 10).

**What standard practice requires.** Size dependence; fitted scaling over decades [C-004].

**Assessment.** Sound: ensemble size and rules are stated, and [62] reports collapse with size. Gap: waiting times span about one decade; no scalar-barrier control.

**Claims affected.** C-01, C-02, D-08.

**What would close it.** Longer waits, larger N, a control without directionality.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Access to curves and simulation code.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit both.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | B-01 to B-04; Topic 2 |
| P-3 | Null and control runs | departs | A-01 (nulls present); D-08 (optional model control absent) |
| P-4 | Processing and peak finding stated | not enough detail to tell | Topic 2 |
| P-5 | Evidence proportional to mechanism claims | departs | C-05, D-08, E-01 |
| P-6 | Text, captions, figures agree | departs | D-07, C-02; Topic 3 |
| P-7 | Specimen numbers and spread | departs | Topic 1 |
| P-8 | Linear-superposition baseline | departs | D-08; Topic 2 |
| P-9 | Step duration and loading history | not enough detail to tell | Topic 1 |
| P-10 | Yarn viscoelasticity separated | departs | E-01; Topic 4 |
| P-11 | Model robustness | not enough detail to tell | Topic 5 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 later changed some; see 07_verification.md).
