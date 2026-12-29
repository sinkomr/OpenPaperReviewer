# Phase 5: Methods deep-dive

## Topic 1: critical-current extraction and ΔIc

**What the paper does.** Takes dV/dI peak positions (Fig. 4) for ±H and both current signs at 20 mT; ΔIc at 20–200 mT (Fig. 4d).

**What standard practice requires.** Repeated sweeps, stated switching-position scatter, zero-field and ±H data.

**Assessment.** Gap. Peak traces for one field pair; no repeats; error bars undefined and equal to 10% of each value; no zero or negative field in Fig. 4d. Sound: both field signs and both current signs are shown at 20 mT, and a low-temperature comparison is shown.

**Claims affected.** C-01, C-03, C-04, C-05.

**What would close it.** Repeated ±I, ±H sweeps including H = 0; define uncertainties from repeats.

## Topic 2: field alignment and alternative diode mechanisms

**What the paper does.** Applies the field in plane (p. 4); no alignment accuracy, angle dependence or remanence procedure.

**What standard practice requires.** Nulling of out-of-plane components, since very small ones can produce a diode effect [C-001].

**Assessment.** Gap.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** ΔIc versus polar and azimuthal field angle.

## Topic 3: bias heating and the two critical currents

**What the paper does.** DC V–I to ±1.5 mA; states no hysteresis; fits IcHigh with AB and Bardeen forms.

**What standard practice requires.** Pulsed or duty-cycle tests where large power is dissipated; absence of hysteresis alone is limited [C-019].

**Assessment.** Gap. About 12 µW is dissipated just below the upper jump.

**Claims affected.** D-02, D-04.

**What would close it.** Pulsed V–I, thermometry under bias, both sweep directions plotted.

## Topic 4: criteria and fits

**What the paper does.** IcLow at 0.1 mV; IcHigh from dV/dI peak; fits over split ranges.

**What standard practice requires.** Criteria applied only where a zero-resistance state exists; parameter uncertainties; models compared on the same data.

**Assessment.** Gap for the two IcLow points above 4.65 K and the split-range comparison. Sound: criteria are stated, raw V–I curves are shown, and the fit parameters reproduce on refitting.

**Claims affected.** D-03, D-05, D-06.

**What would close it.** Refit excluding resistive-state points; residuals.

## Topic 5: device structure and controls

**What the paper does.** FIB-deposited stack; SEM; three structures on one flake with data for two (a, bc).

**What standard practice requires.** Imaging of the morphology a mechanism relies on; a control lacking the key layer.

**Assessment.** Gap: islands not resolved here; no Pt-free control; "four samples" not identified. Sound: fabrication precursors, beam current, thicknesses and gaps are stated; reentrance is shown in two structures.

**Claims affected.** A-01, A-02, A-06, C-02, E-01.

**What would close it.** Sectional imaging with element maps; Pt-free and varied-gap structures; a sample table.

## Topic 6: availability and reporting

**What the paper does.** No data or code statement; excitation current for Fig. 3 and sweep parameters not given.

**What standard practice requires.** A data statement and measurement settings.

**Assessment.** Gap.

**Claims affected.** B-01 (settings), C-04.

**What would close it.** Deposit traces; state settings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | C-04, D-05; Topic 1 |
| P-3 | Controls for the effect | departs | A-06, E-01; Topic 5 |
| P-4 | Alternatives tested by measurement | departs | B-05, E-02; Topics 2, 3 |
| P-5 | Processing described and robust | departs | D-05; Topic 4 |
| P-6 | Evidence in proportion | departs | E-01, E-06 |
| P-7 | Consistent samples and values | departs | C-02; A-03 |
| P-8 | Device numbers and repeats | departs | C-02; Topic 5 |
| P-9 | Out-of-plane field excluded | departs | E-02; Topic 2 |
| P-10 | Joule heating excluded | departs | D-02; Topic 3 |
| P-11 | Both thresholds, both polarities | departs | C-06 |
| P-12 | Model applied within conditions | departs | D-04 |

## Effect on verdicts

No verdict changed. (Phase 7 lowered the severity of C-04, D-02, D-04 and E-03 to Minor; see 07_verification.md.)
