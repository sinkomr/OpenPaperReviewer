# Phase 5: Methods

## Topic 1: Cavity-perturbation loss tangent

**What the paper does.** 6 mm cubes on the floor of superconducting cylindrical cavities, one-port S11, p from finite-element simulation, tan δ = 1/(pQ0) (Eqs. 8, 9; Table 3).

**What standard practice requires.** Participation with its uncertainty, and a background bounded by measurement, ideally by varying participation [C-003].

**Assessment.** Sound: two polarizations per crystal, very high crystal participation in TE011 (93-94 %), superconducting walls, single-photon sensitivity. Gap: no background or reference measurement in the loaded geometry; p uses room-temperature permittivity; its ±0.1 point uncertainty is not supported; TM010 p is under half, so about half the field energy is outside the crystal; the split between field components is not given; two materials sit in two different cavity metals.

**Claims affected.** A-02, A-04, E-01, F-06.

**What would close it.** Reference cube of known loss in each cavity; participation uncertainty from permittivity, shape and placement.

## Topic 2: Power and photon-number calibration

**What the paper does.** Round-trip line calibration (Suppl. Table 1), Eq. (10).

**What standard practice requires.** A stated line calibration with uncertainty and a correct photon-number relation [C-002].

**Assessment.** Gap: Eq. (10) is high by 2π; the AlN TE011 photon axis is impossible by two orders of magnitude; its attenuation is 30 dB above the other lines; no uncertainty on power.

**Claims affected.** A-05, A-06, B-09.

**What would close it.** Report Ql, Qext, delivered power and its uncertainty per mode.

## Topic 3: Circle fit and amplifier decompression

**What the paper does.** Circle fit [33] extended to an ellipse to undo HEMT compression (Suppl. Note 2).

**What standard practice requires.** Avoid compression, or validate the correction against uncompressed data.

**Assessment.** Gap: validation is by goodness of fit on examples; one case fails; corrected points are not identified. The plateau and the main saturation rise are at lower power and are not affected.

**Claims affected.** A-07, B-06, E-05.

**What would close it.** Repeat the top points with the amplifier linear.

## Topic 4: TLS power and temperature fits

**What the paper does.** Eqs. (3)-(7); frequency shift in Suppl. Note 4.

**What standard practice requires.** Saturable, quasiparticle and residual terms, checked against the frequency shift [C-004].

**Assessment.** Sound: the decomposition is the usual one, and QTLS,0 and Qother agree between power and temperature sweeps. Gap: Eq. (3b) is misprinted; the high-power data exceed Qother; β1 and D are unconstrained; frequency shifts disagree with loss (tenfold in AlN, incompatible in LiNbO3); the saturable share (10-23 %) is never stated.

**Claims affected.** B-03 to B-07, C-01 to C-09.

**What would close it.** A joint fit of all data with shared parameters and a stated loss budget.

## Topic 5: XPS and ToF-SIMS

**What the paper does.** Survey and high-resolution XPS; SIMS depth profiles on sister crystals.

**What standard practice requires.** Fit constraints and sensitivity factors for composition; calibration for concentration; correlation with the property explained.

**Assessment.** Sound for showing that contaminants and reduced Nb exist at surfaces. Gap: Li ratio from a peak at noise level; no '3D' XPS; no link to loss.

**Claims affected.** D-01 to D-05, E-03, E-07.

**What would close it.** Loss and surface analysis on the same pieces before and after treatment.

## Topic 6: Consistency, replication and availability

**What the paper does.** Two cool-downs stated; data and code on request.

**What standard practice requires.** Replicate values shown; data in a repository.

**Assessment.** Gap: the second run is not shown; Tables 1 and Suppl. 2 differ; Table 3 uncertainties do not propagate; several supplementary plots disagree with statements about them.

**Claims affected.** A-04, A-08, B-04, C-02, C-04, C-06.

**What would close it.** Deposit the S11 traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code obtainable | departs (on request only) | Topic 6 |
| P-2 | Traceable uncertainties | departs | A-04, B-04; Topic 6 |
| P-3 | Power and photon calibration | departs | A-05, A-06; Topic 2 |
| P-4 | Empty or null measurement | departs | A-02; Topic 1 |
| P-5 | Alternatives tested by measurement | departs | E-01, E-02, B-06 |
| P-6 | Processing validated | departs | A-07; Topic 3 |
| P-7 | Evidence proportional to claims | departs | E-01, E-02, F-01 |
| P-8 | Conclusions match results | departs | F-01, F-06, E-08 |
| P-9 | Values consistent and recomputable | departs | A-03, A-04, B-04, B-05 |
| P-10 | Figures match text | departs | B-07, C-04, C-06, D-02 |
| P-11 | Replication disclosed | not enough detail to tell | A-08 |
| P-12 | Participation and uncertainty | departs | A-01, A-04; Topic 1 |
| P-13 | Surface versus bulk tested | departs | E-01, E-03 |
| P-14 | Loaded background bounded | departs | A-02; Topic 1 |
| P-15 | Fits constrained, loss and shift consistent | departs | C-01, C-08, C-09 |
| P-16 | Saturable loss reported separately | departs (values given, share not discussed) | B-03 |

## Effect on verdicts

No verdict changed.
