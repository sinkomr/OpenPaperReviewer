# Methods deep-dive

## Topic 1: TrARPES conditions and resolution

**What the paper does.** 21.7 eV, 66 fs probe; 415 meV p-polarized pump at 5.2 mJ/cm²; 80 K (p. 3).

**What standard practice requires.** Pump duration, incidence angle, in-plane field and energy resolution, so that the gap size can be compared with expectation [C-001].

**Assessment.** Gap. None of these four is given. A 114 fs cross-correlation with a 66 fs probe implies a pump of about 93 fs (Gaussian assumption).

**Claims affected.** C-06, C-10, A-02.

**What would close it.** A table of pump parameters and resolutions.

## Topic 2: EDC fitting and gap definition

**What the paper does.** Two peaks per band fitted at k3 (Fig. 3e,f); "peak separation" is the gap; 220 meV quoted at k9.

**What standard practice requires.** The gap is the splitting at the crossing of band and replica [C-007]; line shape, background, window and error budget stated [C-001].

**Assessment.** Gap. The reference peaks in Fig. 3(d) put k3 about +60 meV and k9 about −125 meV off resonance. The zeros of Fig. 4(l) come from single-peak fits. The fit form and the origin of ±15 meV are not stated. Sound: raw points and component peaks are shown, and the splitting is visible without processing.

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Splitting against momentum through the crossing on both branches, with fits and residuals.

## Topic 3: Controls and nulls

**What the paper does.** Delays of ±200 fs; off-resonance momenta in the same image.

**What standard practice requires.** Fluence and polarization dependence to test the field scaling and the final-state contribution [C-007].

**Assessment.** Sound for the time-delay null. Gap: no fluence, polarization or photon-energy series; the momentum control is not clean (tick marks move at k10 and k11).

**Claims affected.** C-01, D-01.

**What would close it.** A fluence series (square-root law) and s- against p-polarized pump.

## Topic 4: Delay traces and timescales

**What the paper does.** Box integrals with exponential and Gaussian fits (Fig. 2n).

**What standard practice requires.** Fit constraints and time constants stated; dephasing distinguished from population decay [C-005].

**Assessment.** Gap. No fit parameters; no scattering time. Sound: the qualitative separation of a long-lived population from overlap-only features is clear in the points.

**Claims affected.** B-06, B-08, E-03.

**What would close it.** Fit table and a linewidth or dephasing estimate during the pulse.

## Topic 5: Image processing

**What the paper does.** Differential images (Fig. 2h–m) and second-derivative images (Fig. 4a–e).

**What standard practice requires.** Smoothing and derivative parameters stated, and features confirmed in raw data.

**Assessment.** Differencing is described and sound. Second-derivative parameters are not given; the valence-band gap is confirmed in raw EDCs, the conduction-band one more weakly.

**Claims affected.** C-08.

**What would close it.** Parameters, and the raw images at matching scale.

## Topic 6: Sample, kz and availability

**What the paper does.** One exfoliated flake; one photon energy; no data statement.

**What standard practice requires.** A kz assignment for the probe energy in a layered crystal [C-002]; data deposit or availability statement.

**Assessment.** Gap. The near-H assignment rests on the shape of the cone, which is reasonable, but it means interlayer splitting is absent where the gap is measured. No data or code statement.

**Claims affected.** A-04, E-01.

**What would close it.** Photon-energy dependence and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 2; C-04, C-05 |
| P-3 | Nulls where gap absent | complies | Topic 3; C-09, C-01 |
| P-4 | Processing described, raw shown | not enough detail to tell | Topic 5 |
| P-5 | Conclusions no stronger than evidence | departs | E-01 |
| P-6 | Text and figures agree | departs | C-01, C-10; synthesis section 4 |
| P-7 | Replication and scatter | not enough detail to tell | one dataset per condition; no repeats reported |
| P-8 | Square-root fluence scaling | departs | Topic 3; D-01 |
| P-9 | Gap at minimum splitting | departs | Topic 2; C-04, C-05 |
| P-10 | Volkov and Floquet separated | departs | Topic 3; D-01 |
| P-11 | Dephasing time against drive | departs | Topic 4; E-03 |
| P-12 | Pump parameters and gap size | departs | Topic 1; C-06 |

P-7: the scatter of the points in Figs. 2(n) and 4(l) is consistent with the plotted errors as far as can be judged by eye.

## Effect on verdicts

No verdict changed.
