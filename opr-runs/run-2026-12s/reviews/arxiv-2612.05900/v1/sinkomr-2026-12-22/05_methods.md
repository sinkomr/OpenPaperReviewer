# Methods deep-dive

## Topic 1: SdH analysis and densities

**What the paper does.** SdH frequencies converted with SI Eq. 1; Dingle fits (SI Eq. 2); Figs. 2, 3, SI-1, SI-2.

**What standard practice requires.** A density formula matching the dimensionality; several periods; stated background and fit; masses from dR/R0.

**Assessment.** gap: the 2D spinless formula is used for a 3D pocket (factor 2.3 to 4.6); the wire Dingle points imply about 2.5 times the quoted mobility; the background method for wires is not given; masses depend on peak and normalisation. Sound: oscillations in thinned bars recur over several periods and in two wafers.

**Claims affected.** B-03, B-04, D-01, D-03, D-04

**What would close it.** Recompute densities; give processing parameters; fan plots.

## Topic 2: Angle dependence

**What the paper does.** Rotation 0-45 degrees, FFT of dRxx.

**What standard practice requires.** Wide angle range and model comparison [C-027].

**Assessment.** gap: two periods at 45 degrees, no ellipsoid or subband model. Sound: a 2D 1/cos rise is excluded.

**Claims affected.** C-01, C-03

**What would close it.** Rotate to in-plane; model subbands.

## Topic 3: Nanowire transport geometry

**What the paper does.** Longitudinal resistance of 200 and 300 nm wires, two spacings.

**What standard practice requires.** A probe arrangement that excludes contact resistance.

**Assessment.** gap: resistance does not scale with spacing; probe count not stated; segments of one wire disagree in oscillation phase.

**Claims affected.** D-02, D-04, D-05, D-07, E-05

**What would close it.** Four-probe length series.

## Topic 4: Weak-localization fitting

**What the paper does.** Reduced HLN (SI Eq. 4) and a 1D expression (SI Eq. 6).

**What standard practice requires.** Sheet conductance, stated prefactor and fit range; regime check [C-031].

**Assessment.** gap: conductance taken as 1/Rxx; amplitude factor unreported; Eq. 6 dimensionally wrong. Sound: the low-field signature itself is clear in all device types.

**Claims affected.** B-08, D-05, D-06, H-01

**What would close it.** Report all fit parameters and correct the equations.

## Topic 5: UCF analysis

**What the paper does.** rms amplitude (SI Eq. 7) and autocorrelation (SI Eq. 8).

**What standard practice requires.** Geometry and finite-temperature forms [C-031]; a noise floor.

**Assessment.** gap: Eq. 7 omits 2D series-parallel scaling and thermal length; Eq. 8 lacks a square root. Sound: fluctuations are mirrored in B and recur in a second device.

**Claims affected.** G-03, G-05, G-06, G-08, G-09

**What would close it.** Reanalysis with the finite-temperature expression.

## Topic 6: Controls for the parallel channel

**What the paper does.** Etched-buffer Hall bars (Fig. SI-2a); change of Sn content.

**What standard practice requires.** Change one variable; quantify the shunt.

**Assessment.** gap: composition, geometry and resistance change together; no shunt model; conductivities of films of different thickness are compared. Sound: the buffers were measured directly.

**Claims affected.** E-03, E-04, E-05, F-05, H-02 (dR = R^2 dG with the measured R already includes any shunt, so expected wire fluctuations do not depend on the shunt fraction.)

**What would close it.** Buffer-removed or isolated wires; same geometry at two compositions.

## Topic 7: Uncertainty, replication and availability

**What the paper does.** Few error bars; two nano-Hall bars; two wire widths; no data statement.

**What standard practice requires.** Uncertainties on derived lengths and masses; data availability.

**Assessment.** gap: coherence lengths carry no uncertainties; no data or code statement. Sound: replicate devices are shown.

**Claims affected.** G-08, G-09

**What would close it.** Error bars and deposited traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | structural quality scale | departs | A-05 |
| P-2 | background subtraction | departs | D-01; Topic 1 |
| P-3 | derived values recompute | departs | B-03, D-03, E-02 |
| P-4 | uncertainties | departs | B-04; Topic 7 |
| P-5 | alternatives tested | departs | E-05; Topic 6 |
| P-6 | one variable, replication | departs | F-05, D-07 |
| P-7 | WL/UCF formulas | departs | D-05, D-06, G-03; Topics 4, 5 |
| P-8 | periods and phase | departs | D-01, D-07 |
| P-9 | quantitative shunt argument | departs | E-04, E-05 |
| P-10 | band inputs sourced | not enough detail to tell | A-02, A-03 |
| P-11 | wire versus contacts | departs | D-02; Topic 3 |
| P-12 | references and availability | departs | A-04, C-03; Topic 7 |

## Effect on verdicts

No verdict changed in Phase 5; Phase 7 changes are logged in 07_verification.md.
