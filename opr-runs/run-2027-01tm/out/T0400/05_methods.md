# Phase 5: Methods deep-dive

## Topic 1: Growth and structural characterization

**What the paper does.** MBE on GaAs(001) with buffer, superlattice and digital-alloy barriers (pp. 3-4); RHEED (Fig. 2), AFM and STEM (Fig. 1).

**What standard practice requires.** For a strained-layer claim, a strain-state measurement and a defect density; Ref. [18] relates its band structure to the buffer's relaxation, which it infers rather than measures by diffraction [C-005].

**Assessment.** Sound: the growth sequence is given in usable detail and the STEM images resolve the lattice across all interfaces. Gap: no XRD, composition measurement or defect density; AFM mounds attributed to threading dislocations and a "relaxation" remark sit beside a claim of exceptional quality.

**Claims affected.** B-02, B-04, B-05, B-06, B-07.

**What would close it.** Reciprocal-space maps, satellite-fitted thicknesses and compositions, dislocation density.

## Topic 2: Bulk conductance and activation gap

**What the paper does.** Corbino discs, dual gated, 300 mK and 2-100 K (Fig. 3c,d).

**What standard practice requires.** Minimum conductance resolved (logarithmic axis) at the temperatures of the edge data; stated fit window and model [C-002] [C-004].

**Assessment.** Sound: the Corbino geometry is the right tool to isolate the bulk, and using it is a strength. Gap: linear 0-2000 µS axis hides the minimum; bulk about 10 µS per square at Vback = 0 V; flattening below 10 K; narrow, unstated fit window; disc dimensions not given.

**Claims affected.** C-03, C-04, C-05, C-06.

**What would close it.** Log-scale G(T) to 30 mK at several back-gate values, multi-term fit with uncertainties.

## Topic 3: Separating edge from bulk

**What the paper does.** Takes the Vback = 0 V Hall-bar peak as edge resistance (p. 9).

**What standard practice requires.** Bulk shown negligible at the same settings, plus length dependence, short-device plateaus or non-local signals [C-001] [C-003] [C-006].

**Assessment.** Gap. An estimate from the paper's numbers: bulk resistance per square ≈ 1/(10 µS) = 100 kΩ; times at most 2 squares (40 × 20 µm bar) = at most 200 kΩ, against 145 kΩ (30 mK) and 160 kΩ (300 mK, the Corbino temperature, 180 × 60 µm bar) measured. The Hall-bar peak also rises about eightfold as the back gate suppresses the bulk (Fig. 4b). Assumptions: the Corbino disc represents the Hall bar material; 300 mK bulk conductance is not far above its 30 mK value (not measured; if the bulk froze out far below 10 µS at 30 mK, the sample A Fig. 4c edge reading would recover).

A second estimate: at Vback = +10 V the 180 × 60 µm bar reads 1.24 MΩ, so its edge resistance there is at least that. If the edge resistance at 0 V is at least half of it (an assumption; Ref. [15] found about a factor of two, but only over 0-4 V, so this is weak), edges carry at most about 1.6 µS of the 6.3 µS measured at 0 V.

**Claims affected.** D-03, E-03, E-04, E-05.

**What would close it.** Corbino and Hall bar from the same wafer at matching temperature, gates and field.

## Topic 4: Electrical measurement at high resistance

**What the paper does.** AC lock-in at 17 Hz (p. 3); resistances to 3.6 MΩ (Fig. 4c).

**What standard practice requires.** Stated excitation current, input impedance or preamplifiers, phase check, and a current series; edge magnetoresistance in similar wells depends on current [C-003].

**Assessment.** Not enough detail to tell. A common lock-in input impedance of 10 MΩ (an assumption; the instrument is not named) would load a 3.6 MΩ measurement noticeably.

**Claims affected.** E-01, E-03.

**What would close it.** DC or low-frequency current series with stated input impedance.

## Topic 5: Controls for the topological interpretation

**What the paper does.** Perpendicular field only; a second composition (sample B) with calculation but no Corbino data.

**What standard practice requires.** In-plane field test of inversion, a non-inverted control or gate-tuned trivial regime, length and current dependence [C-002] [C-004] [C-006].

**Assessment.** Gap. Sample B is a useful comparison but not a control, since it is claimed to be a QSHI too.

**Claims affected.** E-03, E-04, E-05, E-06.

**What would close it.** In-plane-field Corbino series, length series, a trivial-regime device.

## Topic 6: Replication, uncertainty and consistency of reporting

**What the paper does.** One device of each kind is shown; no uncertainties anywhere.

**What standard practice requires.** Device and wafer counts and uncertainties on derived values (cards C-STATISTICS, C-UNCERTAINTY).

**Assessment.** Gap. Reporting inconsistencies: base temperature "20 mK" (p. 3) and "∼20 mK" (p. 9) against "∼30 mK" in Fig. 4c,d; device 40 × 20 µm against an edge length of 50 µm; density 5 (text) against 5.2 ×10^11 cm^-2 (Fig. 4a); AFM and STEM panel letters off by one or more in the text (p. 4); Fig. 3 caption writes In1-xGaxSb, puts the Arrhenius inset in (c) and labels the fit Gxx. The peak voltage of sample A is about -0.32 V in Fig. 4b (180 × 60 µm, 300 mK) and -0.56 V in Fig. 4c (40 × 20 µm, 30 mK), both at Vback = 0 V as labelled; device or cool-down differences could explain this and are not discussed. Panels show distinct data; no duplication seen by eye.

**Claims affected.** D-01, D-03, C-04.

**What would close it.** A device table with dimensions, probe spacing, temperatures and counts.

## Topic 7: Availability

**What the paper does.** No data or code statement; k·p parameters not given.

**What standard practice requires.** Data for main figures and calculation inputs (card C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** C-01.

**What would close it.** Deposited traces and an input-parameter table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Scatter and fit quality | departs | C-04 |
| P-2 | Recomputable, consistent numbers | departs | D-01, D-03; Topic 6 |
| P-3 | Separate panels, separate data | complies | Topic 6 |
| P-4 | Uncertainties on headline values | departs | C-04; Topic 6 |
| P-5 | Electrical measurement calibration, loading | not enough detail to tell | Topic 4 |
| P-6 | Fitting and calculation described | departs | C-01, C-04 |
| P-7 | Device counts and selection | departs | Topic 6 |
| P-8 | Control with effect absent | departs | Topic 5 |
| P-9 | Conclusions match results | departs | E-04, E-05, B-04 |
| P-10 | Independent lines of evidence | departs | E-04 |
| P-11 | Alternatives tested | departs | E-04; Topic 5 |
| P-12 | Literature comparisons scoped | departs | A-04, A-06 |
| P-13 | Representative structural measurement | departs | Topic 1 |
| P-14 | Bulk negligible at edge settings | departs | Topics 2, 3 |
| P-15 | Activation fit window | departs | C-04 |
| P-16 | Length or non-local test | departs | D-03 |
| P-17 | Time-reversal tests | departs | E-04; Topic 5 |

## Effect on verdicts

No verdict changed.
