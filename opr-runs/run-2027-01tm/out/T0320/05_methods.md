# Methods deep-dive

## Topic 1: Micro-ARPES under gating

**What the paper does.** Three gate voltages, one spot, normalized EDCs (Fig. 2); shifts described from curves.
**What standard practice requires.** Peak positions and widths from EDC/MDC fits with uncertainties, as in C-004, and a stated E_F reference at each voltage.
**Assessment.** Sound: in operando gating with a 2 um spot through a graphene cap, with graphene measured on the same spot as an internal monitor. Gap: no fits, uncertainties, E_F procedure, integration windows, repeats or intermediate voltages.
**Claims affected.** B-02, C-02, C-03, C-04.
**What would close it.** Fitted positions against gate voltage, both polarities, with return to 0 V.

## Topic 2: Charge budget

**What the paper does.** Graphene density from a linear-cone extrapolation (Fig. S4); TaIrTe4 density from the HSE DOS (Fig. S5b).
**What standard practice requires.** A capacitance estimate and Luttinger areas that add up.
**Assessment.** Gap: the total gate charge (about 1.3-2.2e13 /cm2 at 8 V for the quoted hBN, permittivity 3-4 assumed) is never stated; the Cs graphene density is low against its own Fermi crossings; the density in Fig. 4c quoted as matching the data exceeds the gate range.
**Claims affected.** C-02, D-02, E-03, F-03.
**What would close it.** One table of total, graphene and TaIrTe4 density per condition.

## Topic 3: Alkali dosing

**What the paper does.** In situ Cs on the same spot; core levels before and after (Fig. S2d).
**What standard practice requires.** A dose series with measured transferred charge (unverified judgement).
**Assessment.** Sound: Cs presence confirmed and graphene response shown. Gap: one dose, no diffraction, TaIrTe4 charge not determined.
**Claims affected.** D-01, D-05, D-06, D-07.
**What would close it.** Several doses with fitted shifts.

## Topic 4: Hybrid-functional and charged-cell DFT

**What the paper does.** VASP HSE with SOC, 24 A vacuum, charge added to the cell, E_F at the highest occupied state.
**What standard practice requires.** Convergence of charged 2D cells with vacuum, or a field-effect geometry (C-009).
**Assessment.** Sound: settings and cutoffs are documented and PBE is shown beside HSE. Gap: compensating background and vacuum dependence not discussed; no comparison with the transport gap; no invariants for charged states.
**Claims affected.** B-04, B-05, E-01, F-01.
**What would close it.** Gap against charge and vacuum; a gate-plane or heterostructure calculation.

## Topic 5: Sample identification

**What the paper does.** Optical contrast, AFM on comparison flakes, core levels, bilayer calculations.
**Assessment.** Sound for identification.
**Claims affected.** A-02, A-03.
**What would close it.** Nothing required.

## Topic 6: Replication and data

**What the paper does.** One device, one spot; Zenodo deposit marked restricted (C-008); no code statement.
**Assessment.** Gap: no independent replicate; data not openly accessible on the date of review.
**Claims affected.** F-04, and the generality of C-03.
**What would close it.** An open deposit and a second device.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | F-04; Topic 6 |
| P-2 | Same samples and values | departs | D-06 (superstructure against random Cs) |
| P-3 | Recomputable numbers | departs | D-02, E-03; Topic 2 |
| P-4 | Figures match the text | departs | D-07 |
| P-5 | Control measurement | departs | C-03; no null condition beyond 0 V |
| P-6 | Alternatives tested | departs | C-04, E-04 |
| P-7 | Evidence for tier-3 claims | departs | F-01, F-02 |
| P-8 | Conclusions match results | departs | F-01, F-02, D-06 |
| P-9 | Processing and robustness | not enough detail to tell | Topic 1 |
| P-10 | Devices and repeats | departs | Topic 6 (one device stated) |
| P-11 | Uncertainties | departs | C-02, D-01, D-02 |
| P-12 | Calibration of E_F, gate | not enough detail to tell | Topic 1 |
| P-13 | Fitted band shifts | departs | C-03 |
| P-14 | Gap probed or from transport | departs | B-04 |
| P-15 | Charged-slab tests | not enough detail to tell | E-01; Topic 4 |
| P-16 | Transferred charge | departs | D-05; Topic 3 |

## Effect on verdicts

No verdict changed.
