# Phase 5: Methods deep-dive

## Topic 1: ToF-SIMS acquisition, registration and unmixing

**What the paper does.** Dual-beam profile at unit mass resolution; transients flagged; segment jumps plus drift, integer shifts; three-pattern linear unmixing with held-out regions (IV-B, V-A, V-B).

**What standard practice requires.** Correction of lateral image shift with its limits stated [C-004].

**Assessment.** Sound. Held-out unmixing checks and reported registration residuals are good practice. Dead-time correction is omitted with a stated bound of 4 % for quantitative channels.

**Claims affected.** A-01 to A-04.

**What would close it.** Nothing needed.

## Topic 2: AFM height reference and trench

**What the paper does.** Absolute heights from unsputtered surface of stitched line profiles; trench correction from the TE-line profile applied to all regions (V-C, VII-C).

**What standard practice requires.** A stated z calibration and an uncertainty on the datum.

**Assessment.** Gap. AFM z calibration is not described; the trench values in the text exceed those in Fig. S2; the trench measured along one line is assumed for all regions. The field heights in Fig. 6e (-183 nm at the end) differ from the field corners in Figs. 6c and S7 (about -241 nm) by more than that trench.

**Claims affected.** A-05, B-05, D-02.

**What would close it.** Table of subtracted trench depths; z-standard calibration; check of the cycle-135 datum.

## Topic 3: Interface detection and depth assignment

**What the paper does.** Half-rise on binned 30Si+ for maps; interfaces from region-summed profiles for calibration (VI).

**What standard practice requires.** A result that carries a conclusion should be shown for reasonable changes of criterion; per-material rates checked independently [C-002].

**Assessment.** Gap. Binning and smoothing are tested; the criterion is not, although the substrate rise is broad and two-step and the substrate level is used as a test of Tier 3. The Tier 3 line thicknesses follow from these interface scans (the TE-line value changes little between nearby scans).

**Claims affected.** E-02, D-06.

**What would close it.** Model test and layer-thickness table at 25/50/75 % rise criteria.

## Topic 4: Validation design

**What the paper does.** Model-geometry test and intermediate-AFM test, with imposed quantities marked; leave-one-out for Tier 3 (VIII-IX).

**What standard practice requires.** Test against information not used; include the quantity the user wants, here layer thickness (judgement).

**Assessment.** Mostly sound, with a gap. Using two tests and leave-one-out is a strength. Neither test covers layer thicknesses on the lines. The Tier 1a+ steps are inputs, so their agreement with AFM checks the nominal stacks, not the correction.

**Claims affected.** B-04, D-04, D-05, D-06.

**What would close it.** Cross-section microscopy of the same device or a sister device.

## Topic 5: Tier 1 implementation

**What the paper does.** Eqs. 1-5.

**What standard practice requires.** Reported numbers follow from stated equations.

**Assessment.** Table 2 is consistent with the equations when the field is read at the AFM-image corners. The 136 nm value in VI-C is not reproduced: see B-05.

**Claims affected.** B-05, E-01.

**What would close it.** Run the archived code.

## Topic 6: Sample size, uncertainty and availability

**What the paper does.** One device, one profile, stated. Rates carry uncertainties; Table 2 values do not. Data on Zenodo.

**What standard practice requires.** Stated unit of replication; uncertainties on compared values; accessible data.

**Assessment.** Single-device scope is stated; the generality of numerical tier rankings is untested. Archive not opened in this run.

**Claims affected.** F-05, F-07.

**What would close it.** A second device; uncertainties on Table 2 (at least the ±1 cycle and datum terms).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell | F-05 |
| P-2 | Uncertainties carried through | departs | Topic 6 |
| P-3 | Instrument calibration described | departs | Topic 2 |
| P-4 | Uncorrected baseline shown | complies | Topic 4 |
| P-5 | Alternatives tested | departs | D-06, D-02 |
| P-6 | Processing described | complies | Topic 1 |
| P-7 | Robust to processing choices | departs | Topic 3 |
| P-8 | Independent lines of evidence | complies | Topic 4; B-04 |
| P-9 | Conclusions match results | departs | D-06 |
| P-10 | Values beyond limits | complies | none found |
| P-11 | Internal consistency of values | departs | A-05, B-05, Topic 2 |
| P-12 | Separate panels, separate data | complies | none found |
| P-13 | Number of samples stated | complies | Topic 6 |
| P-14 | Exclusions disclosed | complies | VI-D |
| P-15 | Scatter fits noise | complies | Figs. 5, 6 |
| P-16 | Depth scale checked per material | departs | Topic 3 |
| P-17 | Lateral shift corrected and reported | complies | Topic 1 |
| P-18 | Thicknesses tested in all regions | departs | Topic 4 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed some; see 07_verification.md.
