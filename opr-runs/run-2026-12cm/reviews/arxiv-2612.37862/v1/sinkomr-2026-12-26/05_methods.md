# Phase 5: Methods deep-dive

## Topic 1: Devices and gating

**What the paper does.** hBN-encapsulated monolayer FETs with graphene contacts; transfer curves with gate leakage (Fig. S1); static absorption versus gate at 8 K (Fig. 1, 3).

**What standard practice requires.** In-situ optical evidence of doping, which is provided.

**Assessment.** Sound for establishing the doping regimes. Gap: no carrier densities, hBN thickness or hysteresis; transfer curves are at room temperature; one device per material.

**Claims affected.** A-01 to A-03, E-05.

**What would close it.** Densities from the gate capacitance, and a second device.

## Topic 2: Transient reflectance and line shape

**What the paper does.** Broadband probe, differential reflectance of a layered stack read as differential absorption; 8 meV spectral integration.

**What standard practice requires.** For a multilayer stack, a check that interference does not mix absorptive and dispersive changes; a fluence series (P-10, P-11).

**Assessment.** The maps and spectra are clear and the SI shows the full gate series for WS2, which is a strength. Gap: the transfer-matrix analysis is applied to static spectra only, no fluence dependence is shown, and bleach, shift and broadening are not separated.

**Claims affected.** B-02, B-08, D-02.

**What would close it.** Transfer-matrix conversion of the transient spectra and a fluence series.

## Topic 3: Time resolution and rise times

**What the paper does.** States a resolution of 150 fs or less; no response measurement or time-zero procedure.

**What standard practice requires.** The measured response and a definition of any quoted rise time (reviewer's judgement).

**Assessment.** Fast traces are consistent with the stated resolution. Gap: no rise times are reported although rise time is the subject.

**Claims affected.** B-06, C-03, E-01, E-02.

**What would close it.** Cross-correlation trace and a rise-time table.

## Topic 4: Kinetic fitting

**What the paper does.** Two rise-plus-bi-exponential terms of opposite sign (Eq. 1, 2).

**What standard practice requires.** Correct equations, stated fit range and constraints, and evidence that parameters are identifiable.

**Assessment.** Gap: equations as printed are wrong (D-01); no τR, range or constraints. The reviewer extracted the plotted points of Fig. 3c from the vector graphics and refitted them: the model class describes the data at a residual of about 0.01 %, but the PA amplitude and the PB long decay time are poorly determined (C-05, C-07). Difference traces between voltages give a fit-free check that supports the main picture (C-04).

**Claims affected.** C-04 to C-07, D-01, D-02.

**What would close it.** Global fit across voltages with stated shared parameters, covariances and the code.

## Topic 5: Replication, uncertainty, availability

**What the paper does.** Error bars on fit parameters in Fig. 3; no statement on repeats or data.

**What standard practice requires.** Number of devices and repeats, data deposit.

**Assessment.** Gap. Scatter in the traces is visible and reasonable. No data or code statement.

**Claims affected.** E-05.

**What would close it.** A repository with traces and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 5 |
| P-2 | Rise times and uncertainties | departs | Topic 3; E-01 |
| P-3 | Instrument response measured | not enough detail to tell | Topic 3; A-04 |
| P-4 | Effect-absent comparison | complies | 0 V WSe2; B-01 |
| P-5 | Ordinary alternatives tested | departs | Topic 2; B-02 |
| P-6 | Fit range and constraints | departs | Topic 4 |
| P-7 | Conclusions matched to results | departs | E-02, E-05 |
| P-8 | Text, equations, figures agree | departs | D-01; synthesis section 4 |
| P-9 | Devices and repeats | not enough detail to tell | Topic 5 |
| P-10 | Fluence dependence | departs | Topic 2 |
| P-11 | Bleach, shift, broadening separated | departs | Topic 2; B-08 |
| P-12 | Fit identifiability | departs | Topic 4; C-05, C-07 |

## Effect on verdicts

No verdict changed.
