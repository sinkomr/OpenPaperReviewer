# Phase 5: Methods deep-dive

## Topic 1: Samples and replication

**What the paper does.** Two hBN-aligned devices; stacking by SNOM and Raman (SI 1); D2 in fig. S13.

**What standard practice requires.** A stated thickness calibration and the key results on each device claimed to agree.

**Assessment.** Sound for stacking and twist angle. Gap: thickness method unstated; D2 has no superconductivity characterization beyond Rxx maps.

**Claims affected.** A-02, A-04.

**What would close it.** Thickness calibration; Tc, dV/dI and angle data for D2.

## Topic 2: Field alignment and vector-field protocol

**What the paper does.** Tilt measured from SC3 (fig. S8), about 1 degree; compensation stated.

**What standard practice requires.** Residual after compensation and the datasets it applies to.

**Assessment.** Sound in design: using a superconductor as the alignment sensor is a sensitive method, and isotropy of the QAH loops is itself a check against tilt. Gap: no residual bound.

**Claims affected.** C-08.

**What would close it.** Residual B-perp at 0.9 T.

## Topic 3: Angular-dependence analysis

**What the paper does.** Rotates B-parallel at 0.6 T (QAH) and 0.5 T (SC3) and reads isotropy as excluding orbital coupling (pp. 5-7).

**What standard practice requires.** The angular form and size expected from the symmetry and model of the device, compared with the resolution [C-013].

**Assessment.** Gap. Under C3 the B-squared response is isotropic; anisotropy in even terms starts at B to the sixth. The QAH window width cancels a valley-odd cos(3 theta) term.

**Claims affected.** C-05, D-01, F-04, F-05.

**What would close it.** A calculation of the orbital terms; loop-centre against angle; multi-field rotation.

## Topic 4: Superconducting characterization and processing

**What the paper does.** Rxx maps, Rxx(T), dV/dI against B-perp and B-parallel; Tc at 50 %.

**What standard practice requires.** Stated criteria for Tc and BC2, uncertainties, electron-temperature information.

**Assessment.** Sound for the existence of superconductivity. Gap: BC2 criterion unstated; electron temperature not discussed; all three domes move in nu by about -0.2 over 0.9 T (Fig. 4A-C) with no comment. A Streda slope at 20 mT of stray B-perp is far too small to produce this (about 5e8 per square cm), so it is either a property of the electronic system or a gate or drift effect; the paper does not say.

**Claims affected.** E-04, F-01, G-01.

**What would close it.** BC2 from Rxx(B-perp); a field-independent reference feature measured alongside the domes.

## Topic 5: Modelling

**What the paper does.** Valley-spin two-level model, ellipse fits, Landau free energy with a hand-set threshold (SI 8).

**What standard practice requires.** Fit range, uncertainties and a test on data not fitted; sign consistency with microscopic calculation [C-003].

**Assessment.** The algebra of Eq. (2) is correct and SI 8.2 states the Hartree-Fock sign conflict and that the theory is not first-principles. Gap: two parameters per filling, nu = 1.00 to 1.03 only, no uncertainties; magnitudes of coercive fields off by factors of 4 to 5.

**Claims affected.** D-01 to D-04.

**What would close it.** Fit with uncertainties over the full boundary and a held-out test.

## Topic 6: Pairing inference and Pauli comparison

**What the paper does.** BCS Pauli estimate and an SOC protection field of 0.5 T.

**What standard practice requires.** Comparison with the Ising-protected limit [C-009] over the plausible SOC range [C-007].

**Assessment.** Sound for the Pauli violation. Gap: protection field not computed with temperature and the range of SOC; SC2 assignment conflicts with the paper's estimate.

**Claims affected.** E-02, G-01, G-02, G-03.

**What would close it.** SOC on the hole side; Tc(B-parallel).

## Topic 7: Uncertainty, statistics and availability

**What the paper does.** No uncertainties on Tc, BC, BC2, coherence length or SOC; single hysteresis sweeps; data on request; no code statement.

**What standard practice requires.** Uncertainties, repeat loops, deposited data.

**Assessment.** Gap.

**Claims affected.** C-02, D-03, E-03, E-04.

**What would close it.** Repository with raw sweeps and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | A-02; Topic 4 |
| P-3 | Same values everywhere | departs | C-02, F-02, G-06 |
| P-4 | Derived numbers recompute | complies | A-03, D-03, E-04 |
| P-5 | Figures show the text | departs | C-06 |
| P-6 | Separate data in separate panels | complies | no repeated traces noticed in Figs. 1-4, S13 |
| P-7 | Comparison with effect absent | complies | C-01, C-04 |
| P-8 | Alternatives tested | departs | C-05, F-05, G-01 |
| P-9 | Tier-3 evidence strength | departs | G-01 |
| P-10 | Independent lines of evidence | complies | B-01, E-01 |
| P-11 | Conclusions match results | departs | G-01, H-01 |
| P-12 | Values beyond limits accounted for | complies | E-02 |
| P-13 | Processing described | not enough detail to tell | Topic 4 |
| P-14 | Robust to processing choices | not enough detail to tell | E-04 |
| P-15 | Repeat and sample numbers | departs | A-04, C-02 |
| P-16 | Uncertainties | departs | Topic 7 |
| P-17 | Calibration described | complies | C-08 (residual missing); n and D in Methods |
| P-18 | Symmetry expectation before isotropy argument | departs | Topic 3 |
| P-19 | Pauli against Ising limit | complies | E-02, G-02: compared, but coarsely |
| P-20 | SOC and Hund scales against literature | complies | D-03, G-04 |
| P-21 | Model tested on unfitted data | departs | D-02, D-04 |
| P-22 | Competing order excluded | departs | G-01 |

## Effect on verdicts

No verdict changed in this phase.
