# Phase 5: Methods

## Topic 1: Coulomb-blockade spectroscopy and electrostatic extraction

**What the paper does.** Bias-gate maps (Figs. 3, 4, S2, S3); E_C and lever arm "from the diamond size" (p. 4); SI Eq. 1.

**What standard practice requires.** Diamond height gives the addition energy and the gate period gives the gate capacitance [C-006]; in a superconducting island the blockade threshold also involves the gap [C-005].

**Assessment.** Maps are clear and extensive. Gap: no E_C definition, no fitted slopes, no uncertainty, no separation of the gap contribution.

**Claims affected.** B-03, B-04, B-05, B-06.

**What would close it.** Normal-state fit of diamond edges with stated convention.

## Topic 2: Peak-spacing parity analysis

**What the paper does.** Two long gate sweeps, peak finding, means of alternate spacings (Fig. 4e,f).

**What standard practice requires.** The same device state as the spectroscopy, and an analysis that survives missed peaks and charge jumps [C-003].

**Assessment.** Gap. The sweeps have a different gate period from every other island dataset. The peak-finding thresholds differ (prominence 0.002 e²/h and 1 µS, about 0.026 e²/h) and are not stated in the paper. Index labelling loses parity at each jump. The deposited sweeps are recorded at V_LNHR = 0 with DC_voltage about -32 µV, and their DC current rises with conductance, so they were taken at a finite DC bias of roughly +20 to +30 µV that the paper does not state. Finite-bias cuts of the maps do not reproduce the shorter period.

**Claims affected.** D-02, D-03.

**What would close it.** Sweeps at a stated bias tied to a diamond map, segment-wise analysis, stated thresholds and standard errors.

## Topic 3: Controls for the superconducting interpretation

**What the paper does.** Field dependence in two orientations; an independent ribbon with tunnel spectroscopy.

**What standard practice requires.** A condition in which the effect is absent.

**Assessment.** Sound for the qualitative claim. The island gap itself is not quantified.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** A modelled island gap.

## Topic 4: Data processing and data availability

**What the paper does.** Zenodo deposit with raw data and notebooks.

**What standard practice requires.** Disclosed processing.

**Assessment.** The deposit is a real strength: Figs. 3, 4, S2-S4 can be checked. Gap: the notebook shifts the bias axis by -10 µV (Figs. 3, 4a) and +20 µV (Fig. 4b), not mentioned in the paper; Fig. 4c and the SI are not shifted. The shifts are small against the diamond size and change no verdict. Line-cut gate voltages were chosen by hand per field; an all-gate measure gives the same field trend (C-01).

**Claims affected.** None beyond C-01.

**What would close it.** State the offsets and how they were determined.

## Topic 5: Sample preparation and replication

**What the paper does.** One island, one ribbon, TEM on a similar device.

**What standard practice requires.** A device count for statements on reproducibility and scale.

**Assessment.** Fabrication sequence is described well. Gap: composition and barrier thickness without measurements; no replication.

**Claims affected.** A-02, A-03, A-04, A-05, A-06.

**What would close it.** Device table and interface microscopy.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | complies | Topic 4 |
| P-2 | analysis description | departs | claim D-02; Topic 2 |
| P-3 | uncertainties | departs | claims B-03, B-04, D-02 |
| P-4 | control condition | complies | claim C-01; Topic 3 |
| P-5 | alternatives tested | departs | claims B-05, D-07 |
| P-6 | processing stated | departs | Topic 4 |
| P-7 | wording against evidence | departs | claims A-03, C-03 |
| P-8 | internal consistency | departs | claims D-02, D-03 |
| P-9 | figures match text | complies | claim B-01 |
| P-10 | replication | departs | claim A-04; note under A-02 |
| P-11 | E_C consistency | departs | claim B-03 |
| P-12 | gap separated from E_C | departs | claim B-03 |
| P-13 | robust even-odd analysis | departs | claim D-02 |

## Effect on verdicts

No verdict changed.
