# Methods deep-dive

## Topic 1: Growth and structure

**What the paper does.** MBE stacks on GaAs(001); θ-2θ and φ scans (Fig. 1b,c).

**What standard practice requires.** Phases, epitaxy, order parameter and thicknesses with uncertainty.

**Assessment.** Sound for epitaxy and phase identification. Gap: the two CMG orders disagree; no order parameter or thickness calibration; strain of device films not measured.

**Claims affected.** A-01, A-03, B-08

**What would close it.** Reciprocal space maps and reflectivity on the device films.

## Topic 2: Magnetometry and coupling

**What the paper does.** M–H of trilayer and bilayer; AHE to 90 kOe.

**What standard practice requires.** Stated area and volume, uncertainty, element resolution for sublattice claims.

**Assessment.** Sound for the trilayer: the moments add consistently. The bilayer moment matches antiparallel layers (50 expected, 55 measured); sublattice directions are inferred.

**Claims affected.** C-01, C-02, C-03, C-04

**What would close it.** XMCD hysteresis.

## Topic 3: Pulsed switching and controls

**What the paper does.** 50 µs pulses on 10 µm bars; Hx series; three current axes; CMG/Mn control.

**What standard practice requires.** A field-sign test, a source-free reference, a control at matched drive, device statistics [C-005].

**Assessment.** The field-sign reversal and zero-field null are sound. Gaps: no MnGa reference without CMG; the CMG/Mn control reaches the nominal current density but only at lower field; one device per case; threshold criterion unstated.

**Claims affected.** B-09, D-04, D-07, D-08, D-09

**What would close it.** MnGa/Al reference and a matched CMG control.

## Topic 4: Harmonic Hall analysis

**What the paper does.** V2ω slope over V1ω curvature; PHE and ANE neglected (S7).

**What standard practice requires.** Planar Hall correction [C-003]; separation of thermoelectric terms [C-002]; shown first-harmonic fits.

**Assessment.** Gap. PHE/AHE ≈ 0.09 matters for the field-like term; the thermal argument addresses Mz, whereas the term linear in Hx comes from mx; no curvature fit shown.

**Claims affected.** E-02, E-03, E-04, E-06

**What would close it.** Angle-resolved harmonic measurement with thermal separation.

## Topic 5: Conversion to spin Hall angle

**What the paper does.** Eq. (2) with unstated Ms and t.

**What standard practice requires.** State moment, thickness and assumed torqued layer [C-011].

**Assessment.** Gap. Only the net moment gives a value near 0.24 (0.22); MnGa values give 1.22, which is what the simulation effectively uses.

**Claims affected.** E-04, F-03

**What would close it.** One convention throughout.

## Topic 6: Macrospin modelling

**What the paper does.** Two coupled LLG moments, torque on MnGa only (Table 1).

**What standard practice requires.** Shared code, parameters consistent with data, sensitivity to assumptions, comparison with estimates.

**Assessment.** Gap. The stated parameters give thresholds about ten times below Fig. 4(f); CMG Hk = −1 kOe is far from the near 13 kOe hard-axis saturation field in Fig. 2(b) for CMG; the layers are not antiparallel in transit; torque location is assumed. The ordering of thresholds is reproduced.

**Claims affected.** F-01 to F-09

**What would close it.** Release code; vary torque location and CMG Hk.

## Topic 7: Uncertainty, replication, availability

**What the paper does.** No uncertainties except two S4 fields; no sample or device counts; no data or code statement.

**What standard practice requires.** Stated uncertainties and data access.

**Assessment.** Gap, mostly affecting precision rather than the existence of switching.

**Claims affected.** D-04, D-06, E-02, E-04

**What would close it.** Uncertainties, device counts and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | code availability | departs | F-08; Topic 6 |
| P-3 | uncertainties stated | departs | Topic 7 |
| P-4 | uncertainty propagation | departs | E-04, D-06 |
| P-5 | calibration described | not enough detail to tell | D-06 |
| P-6 | null comparison | departs | D-05 complies; D-09 does not |
| P-7 | alternatives measured | departs | B-09, D-07 |
| P-8 | processing described | not enough detail to tell | E-02 |
| P-9 | robustness of fits | not enough detail to tell | Topic 4 |
| P-10 | conclusions match results | departs | D-11, G-02, G-03 |
| P-11 | independent support | departs | F-01, F-09 |
| P-12 | consistent values | departs | A-07, D-12 |
| P-13 | numbers recompute | departs | A-01, A-10, E-04, F-08 |
| P-14 | figures match text | departs | F-04 |
| P-15 | sample numbers stated | departs | Topic 7 |
| P-16 | scatter consistent | not enough detail to tell | C-01 |
| P-17 | source-free reference | departs | B-09, D-07 |
| P-18 | planar Hall correction | departs | E-03 |
| P-19 | thermoelectric separation | departs | E-02 |
| P-20 | moment convention stated | departs | E-04, F-03 |
| P-21 | model thresholds checked | departs | F-07, F-08 |

## Effect on verdicts

No verdict changed.
