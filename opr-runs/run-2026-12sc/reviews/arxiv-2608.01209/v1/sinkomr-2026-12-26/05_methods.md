# Methods deep-dive

## Topic 1: Upper critical field and Pauli ratio
**What the paper does.** Transport Bc2 for three bulk crystals (to 15 T) and seven flakes (to 14 T); Bp = 1.86 Tc; KLB and 2D GL fits near Tc.
**What standard practice requires.** A stated criterion, field-alignment procedure, and data to low temperature before extrapolating; separation of orbital, Pauli and spin–orbit-scattering terms [C-004].
**Assessment.** Sound for the existence of ratios well above 1 (three crystals agree). Gap: criterion and alignment not stated; flake ratios are near-Tc values (T/Tc ≳ 0.83); the 33 T and ratio ≈10 curves in Fig. 2(c,g) are extrapolations.
**Claims affected.** B-02, C-01, C-03, D-08.
**What would close it.** Low-temperature high-field data and fit parameters for all samples.

## Topic 2: Samples and devices
**What the paper does.** Flakes exfoliated from crystal S15, resist processing, Ar etch, PMMA cap.
**What standard practice requires.** Device dimensions, sheet resistance and degradation checks.
**Assessment.** Gap. Sheet resistance times thickness from Fig. 3 gives ρ ≈ 4800 Ω × 5.7 nm = 2.8 mΩ cm for S1, 138 Ω × 11.5 nm = 160 µΩ cm for S3, 48 Ω × 17.2 nm = 83 µΩ cm for S4 and 21 Ω × 28.7 nm = 60 µΩ cm for S6, against 135 µΩ cm for bulk (Rs read at the tops of the Fig. 3 panels, ±5%). S1 is 20 times bulk: with nh ≈ 1.14e20 m^-2 and the free-electron mass, τ = m/(n e² Rs) ≈ 0.07 fs, and each of its six TaSe2 layers has about 29 kΩ per square, above h/e². S1 carries the zν analysis and the fits shown. Device widths, which set the edge-diode field scale, are not given. Different 1-UC devices (S1, S2) behave very differently.
**Claims affected.** C-03, D-04, E-10.
**What would close it.** A device table with dimensions, Rs, RRR and Tc; replicate thin devices.

## Topic 3: Diode-effect measurement and controls
**What the paper does.** dV/dI maps against Bz at 0.3 K; ΔIc with a drawn guide; exclusion of other mechanisms mostly by argument.
**What standard practice requires.** Repeated sweeps with statistics, field-offset handling, and tests that separate edge-barrier or vortex effects [C-001] from intrinsic ones: temperature dependence, hysteresis and dissipation checks, in-plane-field response, and current direction in clean devices (the last not settled even in ref. 5) [C-002].
**Assessment.** Sound for the existence of a field-odd effect in the 1- and 2-UC flakes, with a rectification demonstration. Gap: sweep protocol, current step, remanence and widths absent; no symmetry or edge test; the 5–12 UC effect is weak and its shape near zero field is not resolved; polarity labels in Fig. 4(i) conflict with 4(a,e,j).
**Claims affected.** E-01, E-03, E-05, E-10, E-13.
**What would close it.** Multi-direction devices and Ic statistics.

## Topic 4: Structure, composition and calculations
**What the paper does.** SXRD, HRTEM, EDS, ICP-AES; PBE bands for an ordered model.
**What standard practice requires.** Refinement statistics including an absolute-structure test; calculation settings including spin–orbit coupling.
**Assessment.** Gap in what can be checked: all refinement and composition numbers are in supplementary material that was not supplied; Br occupancy is acknowledged as uncertain; the methods do not mention spin–orbit coupling although the bands are split and spin-resolved; a 12×12×1 mesh is used.
**Claims affected.** A-01 to A-07.
**What would close it.** Supply the supplement; state DFT settings.

## Topic 5: Statistics, uncertainty and thickness trends
**What the paper does.** Mostly one device per thickness; guide lines and bands drawn through trends; error bars without stated definition.
**What standard practice requires.** Stated uncertainty definitions and replicates for trends.
**Assessment.** Gap. Scatter among devices of equal thickness (ratio 3.0–5.0 at 1 UC; Tc 1.60–1.91 K) is as large as the effects discussed; guide bands in Fig. 3(j,k) suggest a sharper pattern than the points fix.
**Claims affected.** C-02, C-03, D-08.
**What would close it.** Replicates and uncertainty definitions.

## Topic 6: Availability and internal consistency
**What the paper does.** Data on request; no code.
**What standard practice requires.** Deposited data for main results; consistent sample labels and call-outs.
**Assessment.** Gap: Fig. 2(a) caption (3-UC) against panel and text (bulk); Fig. 4(i) signs; thickness ranges for the diode effect given three ways; a 4-UC point with no device; a 7-UC point in the Fig. 4(k) inset where the legend lists 12 UC; panel call-outs "2(e)", "2(f)", "2(d)" that should be 2(f), 2(g), 2(g).
**Claims affected.** B-04, E-03, E-05.
**What would close it.** Corrected figures and a sample table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties stated and carried | departs | Topic 5 |
| P-3 | field, angle, current calibration | departs | Topic 3; claim E-01 |
| P-4 | controls where effect absent | not enough detail to tell | claims A-09, E-11 |
| P-5 | alternatives measured, not argued | departs | claims D-08, E-10 |
| P-6 | extraction and smoothing robustness | departs | claims E-05, D-02 |
| P-7 | evidence for tier-3 claims | departs | claims D-08, E-13, F-01 |
| P-8 | conclusions match results | departs | claim F-01 |
| P-9 | consistency of samples and figures | departs | Topic 6 |
| P-10 | replication and scatter | departs | Topic 5 |
| P-11 | spin–orbit scattering bounded | departs | claim D-08 |
| P-12 | FFLO bound regime | complies | claim B-05 |
| P-13 | diverging exponent shown | departs | claim D-04 |
| P-14 | edge-diode field scale tested | departs | claim E-10 |
| P-15 | current-direction symmetry tested | departs | claim E-13 |

## Effect on verdicts

No verdict changed.
