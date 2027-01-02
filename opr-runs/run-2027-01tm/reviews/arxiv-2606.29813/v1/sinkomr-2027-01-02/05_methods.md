# Phase 5: Methods deep-dive

## Topic 1: Crystals and their characterization
**What the paper does.** Bi-flux growth, powder and single-crystal XRD, EDS (Sec. II, Fig. 1).
**What standard practice requires.** Structure and measured composition of the crystals used.
**Assessment.** Sound for structure. Gap: no EDS numbers; the crystals used for each measurement are not identified; dimensions and masses are not given.
**Claims affected.** A-02, A-05, B-07.
**What would close it.** A table of crystals with composition, mass, dimensions and the figures each appears in.

## Topic 2: Magnetometry
**What the paper does.** χ(T) ZFC/FC at 0.1 T, Curie-Weiss fits 50-300 K, M(H) to 7 T in two orientations (Fig. 2).
**What standard practice requires.** Mass-normalized data whose saturated moment and Curie constant agree with the ion unless explained; demagnetization stated for easy-plane comparisons.
**Assessment.** Fits recompute and both orientations are measured, which is good practice. Gap: 10-12 % anisotropy in saturated moment and Curie constant for an L = 0 ion; no demagnetization statement.
**Claims affected.** B-03, B-07, B-08.
**What would close it.** Weighed-crystal remeasurement in both orientations.

## Topic 3: Resistivity and magnetoresistance
**What the paper does.** ρ(T) for I∥ab and I∥c, MR versus T and angle, with butterfly loops for both field directions (Figs. 1e, 4).
**What standard practice requires.** Contact geometry, current, symmetrization in ±H, sweep rate; independent work on this compound states its symmetrization [C-006].
**Assessment.** The angle and temperature coverage is a strength. Gap: none of these details is given; the small H∥c hysteresis is the kind of feature sweep-rate and thermal lag affect, and its size differs between Figs. 4b and 4d.
**Claims affected.** E-04, E-05.
**What would close it.** Methods detail and a sweep-rate series.

## Topic 4: Hall measurement and field parity
**What the paper does.** ρxz shown for positive field (Fig. 3a).
**What standard practice requires.** Antisymmetrization of ±H data [C-004], [C-006].
**Assessment.** Gap: not stated; crystal S2 has remainders up to 0.063 µΩ cm at H = 0.
**Claims affected.** C-01, C-02, C-12.
**What would close it.** Statement of the procedure and raw ±H curves.

## Topic 5: Hall decomposition
**What the paper does.** Fits ρxz/µ0H against M/µ0H over 4-7 T and subtracts (Eq. 1). Units of M used for RS are not given (RS is printed in µΩ cm/T).
**What standard practice requires.** Test of RS ∝ ρ and ρ² when ρ(H) changes [C-001]; attention to other non-topological routes to the same shape [C-002].
**Assessment.** Gap, decisive. ρzz changes about eightfold. The review's refits of extracted points (C-04) show the remainder changes from +0.32 to about −0.34 µΩ cm at 1.1 T when a ρ-proportional AHE is calibrated on the same 4-7 T window. Sound: the high-field linear fit itself is reproducible (R0 = 0.735).
**Claims affected.** C-04, C-05, C-06, D-04, F-01.
**What would close it.** Conductivity-tensor analysis with ρxx, ρzz, ρxz from one crystal.

**Branch check.** The resistivity curve used is that of Fig. 4c; repeating the refits with either sweep branch of Fig. 4a changes the largest full-range remainders by 0.01 µΩ cm or less, and the 1.1 T value of the 4-7 T a·r·M fit stays between −0.30 and −0.33 µΩ cm.

## Topic 6: Evidence for a magnetic structure
**What the paper does.** Infers textures from bulk transport and magnetization.
**What standard practice requires.** An independent probe of noncoplanar order; the one cited precedent that fits used x-ray scattering [C-011].
**Assessment.** Gap: none presented.
**Claims affected.** B-10, D-03, D-04, E-05.
**What would close it.** Neutron (with isotopic or hot-neutron strategy for Eu absorption) or resonant x-ray diffraction in field.

## Topic 7: Consistency and availability
**What the paper does.** Values given in text, captions and figures.
**What standard practice requires.** One value per quantity; data available.
**Assessment.** Gap: Hs appears as 2.5, 3.0, 3.35 and 3.55 T; THE maximum 0.35 and 0.32; TN labels swapped; H∥c MR at 2 K differs between Figs. 4b and 4d; axis labels dM/dT for dM/dH; colour bar ρT_yx for ρT_xz; M in µB/f.u. in Fig. 4c against µB/Eu elsewhere. No data statement.
**Claims affected.** A-06, C-07, E-04.
**What would close it.** Correction and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 5 |
| P-3 | Uncertainties stated | departs | B-01, C-06 |
| P-4 | Calibration and geometry | departs | Topic 1 |
| P-5 | Null comparison | complies | H∥c M(H); C-11 |
| P-6 | Alternatives tested | departs | C-05, E-05 |
| P-7 | Processing described | departs | Topics 3, 4 |
| P-8 | Robust to processing | departs | C-04 |
| P-9 | Independent evidence | departs | Topic 6 |
| P-10 | Conclusions matched | departs | F-01 |
| P-11 | Values beyond limits | departs | B-07 |
| P-12 | Same values everywhere | departs | Topic 7 |
| P-13 | Numbers recompute | departs | C-07, C-08 |
| P-14 | Figures match text | departs | E-01, E-08, C-11 |
| P-15 | Separate data | complies | no duplicated traces noticed |
| P-16 | Replication stated | departs | C-12 |
| P-17 | Scatter plausible | complies | Figs. 2-4 |
| P-18 | Field parity processing | not enough detail to tell | Topic 4 |
| P-19 | ρ-dependence of AHE | departs | Topic 5 |
| P-20 | Multi-band, multi-AHE | departs | C-02, C-05 |
| P-21 | Independent noncoplanar evidence | departs | Topic 6 |

## Effect on verdicts
No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
