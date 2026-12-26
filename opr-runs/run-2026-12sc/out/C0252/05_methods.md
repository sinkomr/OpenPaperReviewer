# Methods deep-dive

## Topic 1: Cleanliness verification

**What the paper does.** Describes operator distance, blow cleaning of the coupler and a contact push (p.2). It gives no particle counts, leak check or contamination measurement for the single cavities or the string.

**What standard practice requires.** Particle-count acceptance at connections, as in the Fermilab SSR1 string assembly [C-006].

**Assessment.** Gap. Without counts, "severely reduced" contamination risk is untested.

**Claims affected.** B-05, E-05.

**What would close it.** Counts per connection for cobot and manual joints, and the string leak check.

## Topic 2: RF before/after comparison

**What the paper does.** One parenthetical sentence on field emission (p.2), no data.

**What standard practice requires.** Per-cavity onset, radiation and Q0 before and after, with matched detectors; [C-001] plots this for one cavity and says more installations are needed; [C-002] reports one cavity's radiation comparable between setups, without plotting the earlier test.

**Assessment.** Gap.

**Claims affected.** B-03.

**What would close it.** A table of tested cavities with before and after values and test configuration.

## Topic 3: Pose estimation and seating accuracy

**What the paper does.** Hand-eye calibration (54 poses), coupler calibration (AX = YB), detection, ellipse fit, PnP, quaternion fusion, force seating (pp.3–4). The design is described clearly and includes divergence gates and a warning stop, which limit unsafe motion.

**What standard practice requires.** Accuracy against an independent reference and success rate compared with the mating clearance (unverified judgement).

**Assessment.** Gap. Reprojection error of about 1 px tests fit consistency only. Fusion reduces random view-to-view error; it does not reduce calibration errors shared by all views. With UR16e force accuracy quoted as ±5.5 N (Table 1, vendor value not checked), the 20 N end of the seating range carries a 28 % uncertainty.

**Claims affected.** D-03, D-05, D-06, D-07 (and a note on D-02).

**What would close it.** Residual offset and angle measured after N seatings by an independent method (dial indicator, laser tracker or flange gap), per cavity type.

## Topic 4: Data and reporting

**What the paper does.** No trials, uncertainties, data or code statement; open-source intent is stated (p.2) but no repository is given.

**What standard practice requires.** Stated number of trials and availability of code or data (C-STATISTICS, C-AVAILABILITY).

**Assessment.** Gap for a reproducible method paper; acceptable brevity for a status report.

**Claims affected.** D-02, D-03.

**What would close it.** Trial log and a code repository.

## Topic 5: Correspondence between abstract and body

**What the paper does.** The abstract announces torque control and cryomodule metrics (p.1); neither is in the body.

**What standard practice requires.** Every abstract statement traceable to the body.

**Assessment.** Gap.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** Revise the abstract or add the material.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 4 |
| P-2 | Uncertainties and calibration | departs | Topic 3; D-02, D-06 |
| P-3 | Before/after or control comparison | departs | Topic 2; B-03 |
| P-4 | Trials and failures | departs | D-02, D-03 |
| P-5 | Abstract and conclusions matched | departs | Topic 5; E-02, E-03, E-04 |
| P-6 | Consistent counts and hardware | departs | C-02, D-07 |
| P-7 | Priority against earlier work | departs | C-04 |
| P-8 | Particle counts and leak check | departs | Topic 1 |
| P-9 | RF performance before/after | departs | Topic 2 |
| P-10 | Pose accuracy against clearance | departs | Topic 3 |
| P-11 | Cleaning acceptance criterion | departs | E-05 |

## Effect on verdicts

No verdict changed.
