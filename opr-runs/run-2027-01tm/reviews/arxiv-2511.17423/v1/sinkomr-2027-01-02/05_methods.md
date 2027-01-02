# Methods deep-dive

## Topic 1: Layer-resolved capacitance and its calibration

**What the paper does.** Cryogenic HEMT bridge measuring C_t, C_b and C_pen; parasitic offsets of 0.56, 0.60 and 1.69 c subtracted by assuming zero signal in chosen regions; c defined by C_sym = 2c in the dual-surface region (p. 9); four-plate model (Eqs. 1-12).

**What standard practice requires.** A calibration independent of the effect measured, with uncertainties.

**Assessment.** Sound for contrasts between regions; gap for absolute values. The algebra of Eqs. 1-12 was spot-checked (Eqs. 5, 6 and 12 follow from Eqs. 1-4). The offsets are large compared with c, and no uncertainty on them or on c is given.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** Report c and hBN thickness, offset uncertainties and an independent gate calibration.

## Topic 2: nanoSQUID-on-tip magnetometry

**What the paper does.** In SOT at 340-350 mK, gate-square-wave contrast against a reference point, lock-in scale factor 0.447 checked with a boxcar averager; in-plane signal isolated by differencing two field polarities (pp. 5, 11-12).

**What standard practice requires.** Separation of spin from orbital and background signals; stated geometry for converting field to magnetization.

**Assessment.** Sound for detecting and mapping spin polarization; the difference measurement and the in-plane field motion of the phase boundaries (Fig. S3) support the spin reading. Gap in the magnetization estimate: two-polarity difference versus single moment.

**Claims affected.** B-03; B-02 (Supported).

**What would close it.** State the convention, show a single-polarity trace or hysteresis.

## Topic 3: Transport identification of superconductivity

**What the paper does.** R_xx(T), dV/dI versus current and B⊥, R_xx versus n and B∥ (Figs. 3, 4, S6, S7). Residual resistance is finite and disclosed. Measurement currents and frequencies, filtering, contact geometry and electron temperature are not stated.

**What standard practice requires.** The same criteria for each pocket [C-001]; one Pauli convention [C-008].

**Assessment.** Sound for SC1-SC4 at B∥ = 0 or in field; gap: no dV/dI or B⊥ data at D = 0, no in-plane-field data for SC4, and a wrong Pauli field in one caption.

**Claims affected.** C-01, C-07, C-08, D-02.

**What would close it.** The D = 0 dV/dI, SC4 against B∥, and excitation parameters.

## Topic 4: Replication and device accounting

**What the paper does.** Devices 1 and 2 (13 layers), 3A and 3C (14 layers). Capacitance and magnetometry on Device 1; transport, including the labelled superconducting data, on Device 2. Figs. 3, S6, S7 carry no device label. No superconductivity is reported for Devices 1 or 3.

**What standard practice requires.** The number of devices behind each result.

**Assessment.** Gap: superconductivity and its phase-diagram placement are not shown to repeat; cross-device overlays carry no alignment uncertainty.

**Claims affected.** B-04, C-01, C-09.

**What would close it.** Label every panel; report whether Device 3 superconducts.

## Topic 5: Modelling

**What the paper does.** Self-consistent Hartree bands (ε⊥ = 3) and two-flavour Hartree-Fock (ε = 10, ferromagnetic and layer-antiferromagnetic trial states).

**What standard practice requires.** Sensitivity to the interaction strength and a fuller set of trial states when a model is used to assign a mechanism.

**Assessment.** Sound as qualitative support (parameters stated, momentum cut-off covers t1/v_F = 0.65 nm^-1); gap where it is read as establishing a mechanism.

**Claims affected.** B-06, D-06.

**What would close it.** Scan ε; compute the inter-surface splitting against the gap.

## Topic 6: Availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** Deposited data for the main figures or a stated reason.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** A repository with gate maps, line cuts and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on quantities | departs (T_c in Fig. S6d has bars) | A-03, Topic 1 |
| P-3 | Instrument calibration described | complies in part | Topics 1, 2 |
| P-4 | Control where effect absent | complies in part (high-density, bulk regions) | A-01, D-02 |
| P-5 | Alternatives tested by measurement | complies in part | B-02, D-06 |
| P-6 | Processing described | complies in part (derivative smoothing not stated) | D-05 |
| P-7 | Evidence for tier-3 claim | departs | D-06 |
| P-8 | Independent lines of evidence | complies for most headlines; departs for D-06 | A-01, B-01, D-06 |
| P-9 | Conclusions match results | departs in places | C-08, E-06 |
| P-10 | Samples, values, labels consistent | departs | C-07, Topic 4 |
| P-11 | Numbers recompute | departs in one caption; others agree | C-07, B-03 |
| P-12 | Separate panels show separate data | complies (no repeats seen; Fig. S3a is stated as reproduced) | figures |
| P-13 | Number of devices | departs | Topic 4 |
| P-14 | Capacitance scale independent | departs | A-02 |
| P-15 | Spin separated from orbital signals | complies | B-02 |
| P-16 | T, V-I, B⊥ for each pocket | complies in part (not at D = 0) | Topic 3 |
| P-17 | Pauli ratio convention | departs in one caption | C-07 |

## Effect on verdicts

No verdict changed.
