# Methods deep-dive

## Topic 1: Profilometry and pattern-speed measurement
**What the paper does.** Fourier transform profilometry with a projector and a high-speed camera, annular region only (p.2).
**What standard practice requires.** Stated calibration, resolution, frame rate and the procedure from phase to Ωs.
**Assessment.** Sound in kind; the maps and kymographs are clear evidence of the states. Gap: none of the numbers above is given.
**Claims affected.** A-02, A-03, A-07.
**What would close it.** Calibration target data, frame rate, and the fit used for Ωs.

## Topic 2: Onset determination and hysteresis
**What the paper does.** So is raised step by step; hysteresis is shown for two sheets (Fig. 3a inset).
**What standard practice requires.** A defined criterion, step size and dwell time.
**Assessment.** Showing both sweep directions is sound. Gap: no criterion for "flat" or "whirling", and the error bars in Figs. 3b and S2 are not explained.
**Claims affected.** B-01, D-01, A-08.
**What would close it.** A threshold on the measured amplitude and the Ω step.

## Topic 3: Scaling fits and data selection
**What the paper does.** Power-law fits of So_c against Gr/ε (Gr/ε > 2.5e3) and against Gr.
**What standard practice requires.** Robustness to the cut, and fits in measured variables when both axes share R and h.
**Assessment.** The reported exponent and interval reproduce from the figure (0.59 ± 0.10, 95%), and the thicknesses recovered from the figure match the stated ones. Gap: the fit set is VPS only; without the two R = 9.5 cm points b = 0.42 ± 0.10 (s.e.); all materials give 0.50; a rate independent of R and h would give slope 0.78. Direct fits for VPS give Ω ∝ R^(-0.84±0.15) h^(0.07±0.19). Fig. S2 without its two HDPE points gives 0.63 ± 0.14 instead of 0.88.
**How computed.** Marker centres were read from the embedded figure rasters; h = [12(1-ν²)ρgR⁴/(E·Gr/ε)]^(1/3); Ω from So; least squares in log10.
**Claims affected.** B-01, C-02, D-01, D-07.
**What would close it.** A data table and more sheets at large Gr/ε.

## Topic 4: The linear model and its numerics (independent check)
**What the paper does.** Solves m²So = λ for the operator of Eq. (1); circles in Fig. 3b.
**What standard practice requires.** A stated base state and all terms of equal order.
**Assessment.** The numerics are sound. The omission of the sag stretching stress is a gap.
**How computed.** Rayleigh-Ritz, m = 2, ν = 0.5, α = 0.2. Trial functions: w = s² P_k(s) cos mθ, in-plane u = s P_k(s) cos mθ, v = s P_k(s) sin mθ, s = (r-α)/(1-α), r = R-normalised; converged to four figures between 8+8 and 20+28 functions. Energy: plate bending, plus the geometric term ½So(N̂r w_r² + N̂θ (w_θ/r)²), plus membrane energy 12·½[e_rr² + e_θθ² + 2ν e_rr e_θθ + 2(1-ν) e_rθ²] with e_rr = u_r + w0' w_r, e_θθ = (u + v_θ)/r, e_rθ = ½(u_θ/r + v_r - v/r + w0' w_θ/r), minimised over u, v. Centrifugal N̂ from Eqs. S16-S17.
Results:
- Flat limit So = 18.8; circles ÷5.5 at the plateau agree.
- With w0 from Eq. S11 (bending kept, centrifugal stress only) the circles are reproduced to about 1% at Gr/ε = 111, 3e3, 1e4. With the bending-free S18 the curve is up to about 2.4 times higher near Gr/ε = 300-3000.
- With w0 and N̂ from the full axisymmetric von Kármán equations (bending, stretching, gravity, centrifugal; clamped inner and free outer edge; base solver recovers S16 at zero gravity to 1e-7 or better at the resolution used), max λ/(m²So) is 0.615, 0.556, 0.545 at Gr/ε = 1e2, 1e3, 1e4 over So/(Gr/ε)^(2/3) up to 8, and tends to about 0.56 at high spin. For α = 0.2 a root exists up to Gr/ε of about 64 (So falling from 18 towards 0); the limit is about 43, 49, 109 and 185 for α = 0.133, 0.16, 0.267 and 0.32.
- At each of the 17 measured Gr/ε, with that sheet's α and ν, there is no root at any spin; λ/(m²So) at the measured So is 0.52-0.61, and the base hoop stress there is tensile everywhere. It turns compressive near the rim at lower spins, including So = 1.4(Gr/ε)^(2/3) where the paper's theory puts the onset; there the axisymmetric state can be unstable to m = 2.
- A finite-difference solution of the paper's Eqs. S11-S12 (Phase 7) gives the same base state: λ agrees to four figures at seven test points.
- Limits: axisymmetric base state, although at low spin its rim is in hoop compression and would flute; lowest mode only; no air; in-plane inertia neglected. A fluted base state is not excluded.
**Claims affected.** C-01, C-03, C-04, C-05, C-06, C-07.
**What would close it.** The authors' solution with the full base stress, or a nonlinear shell simulation including fluting.

## Topic 5: Air coupling and controls
**What the paper does.** Neglects fluid loading for the threshold (footnote 19), estimates the wave speed.
**What standard practice requires.** For a disc spinning in air, an estimate or a pressure control.
**Assessment.** Gap: ρaR/(ρh) up to 0.35 in the experiments and about 6.6 for the dancer's fabric; no reduced-pressure run. Flow entrained by a spinning disc loads it [C-002].
**Claims affected.** C-08, D-06, E-03.
**What would close it.** Onsets in partial vacuum.

## Topic 6: Materials, replication and availability
**What the paper does.** Three materials, seven radii; code link.
**What standard practice requires.** Sourced constants, sample counts, data deposit.
**Assessment.** The spread of radii and materials is a strength. Gap: E of rubber and VPS unsourced; number of sheets and repeats unstated; no data deposit. SI Eqs. S9-S10 carry a factor 1/So that is inconsistent with the stated scaling and with S8 (N̂ = Φ̂ derivatives needs no 1/So); the solution in S16 is not affected.
**Claims affected.** A-09, D-05, E-05.
**What would close it.** A sample table with data.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | E-05; Topic 6 |
| P-2 | uncertainties given and propagated | departs | Topic 3; A-09 |
| P-3 | profilometry calibration | not enough detail to tell | Topic 1 |
| P-4 | air or mount control | departs | Topic 5 |
| P-5 | alternative mechanisms tested | departs | Topic 5; D-05 |
| P-6 | processing to Ωs described | not enough detail to tell | Topic 1 |
| P-7 | conclusions match results | departs | D-02, E-01 |
| P-8 | internal consistency | departs | A-05, A-07, D-03, SI S9 |
| P-9 | number of sheets and runs | departs | Topic 6 |
| P-10 | fit cuts robust | departs | Topic 3 |
| P-11 | onset criterion | departs | Topic 2 |
| P-12 | null with shared variables | departs | D-01; Topic 3 |
| P-13 | terms of equal order kept | departs | C-01, C-05; Topic 4 |
| P-14 | added mass estimated | complies for the experiments; not done for the dancer | C-08, E-03 |

## Effect on verdicts
No verdict changed.
