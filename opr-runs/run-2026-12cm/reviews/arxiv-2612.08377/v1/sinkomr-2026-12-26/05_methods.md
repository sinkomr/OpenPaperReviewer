# Phase 5: Methods deep-dive

## Topic 1: Magnetic field characterisation

**What the paper does.** Hall-probe measurements between the empty platens at several gaps, a FEMM model, and an interpolated H(separation) (Sec. 4.2, p. 6).

**What standard practice requires.** The values, their uncertainty and the variation over the specimen; and, for a constitutive law in H, the field in the material rather than the outside field [C-002].

**Assessment.** Gap. No field value appears anywhere in the paper.

**Claims affected.** B-01, B-02, E-02, E-04.

**What would close it.** A plot of B_z(z) for each gap, the H used in each fit, and a demagnetisation estimate.

## Topic 2: Magnet pull-force and what the load cell reads

**What the paper does.** Empty-gap baseline from runs without specimen and with 0% silicone; a "minimum" specimen-induced term from a non-contact reading; subtraction (Sec. 4.3, p. 7). No values.

**Size of the baseline (reviewer's calculation, not from the paper).** Assumptions: two coaxial uniformly magnetised cylinders, radius R = 19.05 mm, height t = 12.7 mm, Br = 1.31 T (typical of grade N42; not stated in the paper), attracting orientation (not stated), δ0 = 30 mm read as the face-to-face gap. Each magnet is two charged discs with magnetic charge density M = Br/µ0 (units A/m). The force between two parallel coaxial discs a distance z apart is

F_d(z) = (µ0 M² / 4π) ∬ dA1 dA2 z / |r12|³  [N/A² × A²/m² × m² = N],

and for face gap g, F(g) = F_d(g) − 2 F_d(g + t) + F_d(g + 2t). Numerical integration (converged to 0.01 N) gives F = 44.2 N at g = 19.84 mm, 30.1 N at 24.9 mm, 21.0 N at 30 mm, 15.0 N at 35 mm, 10.9 N at 40.16 mm. So dF/dg ≈ −2 N/mm near 25 mm. The result scales as Br²; if δ0 is a centre-to-centre distance or the magnet faces are closer, the force is larger. Specimen loads are 8–51 N.

**Statics.** The load cell is under the lower platen. With N_top the contact force on the specimen's top face, P_t and P_b the magnetic pulls on the specimen toward the upper and lower magnets, and T the magnet–magnet attraction: the specimen gives N_bot = N_top + P_b − P_t; the lower assembly gives F_cell = N_bot − P_b − T. Hence F_cell = N_top − P_t − T. Subtracting the empty-gap T0 leaves N_top − P_t − (T − T0). The corrected reading therefore still contains a specimen–magnet body force and the change of magnet–magnet force due to the specimen, both of which depend on where the specimen sits. The sign and size of the net position effect need a field solution; the paper gives none.

**Assessment.** Gap.

**Claims affected.** B-03, B-04, D-04, D-05, F-03.

**What would close it.** Show the baseline curves with repeatability; show the 0% specimen processed as a null; measure force on both platens or compute the body forces.

## Topic 3: Constant-gap reconstruction

**What the paper does.** Picks, from three runs with different shims, the point at which the magnet gap equals δ0, and interpolates (Sec. 5).

**What standard practice requires.** A check of a new reconstruction against the measurement it replaces (reviewer's judgement).

**Assessment.** The geometry is sound and the idea is simple and usable: shim arithmetic is exact and, in scenario 2, the specimen stays centred. Gaps: three points; unstated interpolation; assumes no history dependence; no direct fixed-gap test; in scenario 1 the offset varies along the curve.

**Claims affected.** C-03, E-05, E-06.

**What would close it.** One fixed-gap run; more shim settings (each gives one more point).

## Topic 4: Calibration of Eq. 1

**What the paper does.** Fits c1–c4 per scenario (Table 1). Fitting method, H, units and residuals are not given.

**Assessment.** Gap, and an inconsistency. c1, c2 overpredict the mechanical curve 2.7–2.9 times; row 4 of c3, c4 has the wrong sign (E-03, E-04). With H unknown the off-centred and centred rows cannot be tested in magnitude. Two coupling terms λ² and λ⁴ are strongly correlated over λ = 0.6–1.

**Claims affected.** E-03, E-04, E-05, E-07, E-08.

**What would close it.** Corrected table with units, H, fit overlays and covariances; a cross-prediction test.

## Topic 5: Consistency between figure sets

**Assessment.** Gap. The pure-mechanical curve of Fig. 5d equals load/(area × λ) of Figs. 3–4. The magnetic curves of Fig. 5d do not: for run c the difference is 2.8 N at λ = 1, 3.0 N at 0.70 and 3.3 N at 0.605 (reading uncertainty about ±0.5 N).

**Claims affected.** D-01, D-02, D-03, D-05.

**What would close it.** The numerical data and the processing applied to each figure.

## Topic 6: Replication, specimens and availability

**What the paper does.** Two specimen sets "(n=4)"; results from "a single MRE specimen"; 0% specimens used for the baseline; data on request.

**Assessment.** Gap: one run per configuration and no scatter, so differences of a few N have no repeatability scale. Sound: all specimens from one silicone batch, mechanical preconditioning (cycles unstated), constant actuator program, non-ferrous hardware and columns separating the load cell from the magnets.

**Claims affected.** D-04, D-07, F-01, F-06.

**What would close it.** Repeats on at least three specimens with bands; deposited raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 3, 4 |
| P-3 | Uncertainties stated | departs | B-01, D-02 |
| P-4 | Uncertainty through corrections | departs | B-03 |
| P-5 | Instrument calibration | not enough detail to tell | load cell calibrated with reference weights; gaussmeter not stated |
| P-6 | Zero-effect control | not enough detail to tell | 0% specimens used, not shown |
| P-7 | Alternatives tested | departs | D-04, D-05 |
| P-8 | Processing described | departs | Topic 3 |
| P-9 | Unprocessed data shown | departs | only corrected loads |
| P-10 | Robust to processing | departs | Topics 2, 3 |
| P-11 | Conclusions match results | departs | E-08, F-03 |
| P-12 | Independent evidence | departs | A-04, B-02 |
| P-13 | Same values everywhere | departs | E-06, Topic 5 |
| P-14 | Numbers recomputable | departs | E-03, D-03 |
| P-15 | Figures match text | departs | A-01, D-01 |
| P-16 | Sample number per result | departs | Topic 6 |
| P-17 | Effect sizes with uncertainty | departs | D-03, D-04 |
| P-18 | Field in specimen | departs | Topic 1 |
| P-19 | Parasitic force reported | departs | Topic 2 |
| P-20 | Reconstruction validated | departs | Topic 3 |
| P-21 | Fits reproduce data | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
