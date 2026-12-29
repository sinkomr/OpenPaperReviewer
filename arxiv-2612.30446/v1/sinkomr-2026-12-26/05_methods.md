# Phase 5: Methods deep-dive

## Topic 1: Meniscus curvature

**What the paper does.** Fits side views to the axisymmetric Young–Laplace equation with γ and R0 free (App. A 4, Fig. 8).

**What standard practice requires.** A fit with residuals or uncertainties on γ and curvature.

**Assessment.** Sound in method. An independent solution (RK4 in arclength, profile shot so that it drops by h at r = R) reproduces κx and κy of Fig. 8b and the plate and geometric curves of Fig. 3c. Gap: no curvature uncertainty; R = 17.7 and 18.5 mm both appear (A-09).

**Claims affected.** A-09.

**What would close it.** Fit uncertainties and the R used for each figure.

## Topic 2: From video to energy

**What the paper does.** Manual positions, finite-difference speeds, F = 𝒲μv, sum from the last point with U = 0 there (App. A 5).

**What standard practice requires.** A calibrated or bounded drag coefficient and propagated uncertainties [C-005 states the condition of the wall correction].

**Assessment.** The viscosity collapse over a factor of 30 is a good internal test of the overdamped assumption. Gap: 𝒲 includes depth only, not the pinned rim or sloping interface, and is uncalibrated; no uncertainties or numbers of films are given. Data in Figs. 2 and 3 reach x below W, where the sheet would meet the edge region.

**Claims affected.** A-07, A-08.

**What would close it.** Drag measured or computed against x; positions, frame rate and trial counts.

## Topic 3: Comparing theory with a non-uniform meniscus

**What the paper does.** Evaluates uniform-curvature energies at the curvature under the sheet centre (p. 3, App. B 1), and says the variation condition is not met.

**What standard practice requires.** A probe small compared with the variation length, or theory evaluated with the measured field.

**Assessment.** Gap. ℓc ≈ 2.3 mm against a diameter of 9.2 mm. Reviewer's calculation: small-slope (Föppl–von Kármán) membrane energy on the Young–Laplace meniscus of the 49 cP run (R = 18.5 mm, h = 3.5 mm, γ = 65 mN/m, W = 4.6 mm, t = 120 nm), bending neglected. Three levels, at x = 8, 9 and 10 mm:

- Centre-value Eq. 2: 88, 22, 5.8 pJ.
- Sheet forced onto the bare meniscus: 527, 125, 31 pJ (the footprint average of K is 3.4 to 3.5 times the centre value). Two independent solution methods agreed (Fourier modes; polynomial Rayleigh–Ritz, done in Phase 7).
- Liquid surface free to deform (surface tension and gravity) and sheet free to wrinkle (tension field): 228, 80, 24 pJ. Also 1.4 nJ at x = 6 mm and 580 pJ at 7 mm.

The last is the fair comparison, and is about 2.5 to 3 times the measured energy from 6 to 9 mm; the force at 8.5 and 9.5 mm is about 2.7 times the measured one. At x = 9 mm its ratio to the centre-value result ranges from 3.1 to 4.1 for h 3.3–3.7 mm, γ 63–70 mN/m, R 17.7–18.5 mm and W 4.4–4.9 mm. Checks: uniform K with a rigid interface returns Eq. 2; very large γ returns the forced-conformity value; changing the basis size changes values at x ≥ 7 mm by under 1%, at 6 mm by under 2%. Limits: small slopes (up to about 0.6 under the sheet at x = 6 mm); one parameter set; not peer-reviewed; the measured drag scale is taken from the paper. Falsifier: a finite-element solution on the measured surface that returns the centre-value energy.

**Claims affected.** B-02, B-03, B-08.

**What would close it.** Smaller sheets, numerics on the measured meniscus, and a drag calibration.

## Topic 4: Finite-viscosity dynamics

**What the paper does.** Adds the flat-plate history force to Stokes drag (App. C); no fitted parameter.

**What standard practice requires.** A statement of the Reynolds-number range (reviewer's judgement; textbook source not opened, [C-009]).

**Assessment.** The inversion to Eq. 8 is correct. Caveat: ρvW/μ ≈ 30 on water, not discussed; the agreement in Figs. 2 and 10 is good in shape and scale.

**Claims affected.** C-02, C-04.

**What would close it.** Finite-Reynolds-number numerics or measured drag (would refine, not overturn, C-02 and C-04).

## Topic 5: Controls

**What the paper does.** Flat interface (h = 0), singly curved meniscus, thickness series, viscosity series.

**What standard practice requires.** Nulls where the effect should vanish.

**Assessment.** Sound for the existence and sign of the flat-sheet effect. For shells there is one curvature, so no test that changes the predicted target independently of h.

**Claims affected.** A-02, A-03, D-02.

**What would close it.** Shells of different Rfilm.

## Topic 6: Data and code availability

**What the paper does.** Cites a Zenodo deposit [34] with no DOI or URL.

**What standard practice requires.** A persistent identifier.

**Assessment.** Gap: the deposit could not be located from the paper, so data and code were not inspected.

**Claims affected.** none.

**What would close it.** The DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposit identifier | departs | Topic 6 |
| P-2 | Analysis code or description | not enough detail to tell | Topic 6; App. A 5, C 2 describe the steps |
| P-3 | Uncertainties on results | departs | Topics 1, 2 |
| P-4 | Input uncertainties carried through | departs | Topic 3 |
| P-5 | Drag coefficient calibration | departs | A-07; Topic 2 |
| P-6 | Null comparisons | complies | A-02, A-03; Topic 5 |
| P-7 | Alternatives tested | departs | D-02, C-04, B-04 |
| P-8 | Processing steps described | complies | Topic 2 |
| P-9 | Robustness to processing choices | departs | C-01; Topic 2 |
| P-10 | Conclusions no stronger than results | departs | B-02, B-08, D-02 |
| P-11 | Independent evidence | complies | B-06 imaging; C-02 dynamics |
| P-12 | Consistent values | departs | A-09 |
| P-13 | Numbers recomputable | departs | D-02, D-04 (one point); B-09 complies |
| P-14 | Figures match text | complies | B-10, C-03 |
| P-15 | Numbers of samples | departs | Topic 2; D-01 |
| P-16 | Scatter in keeping with method | complies | A-05, A-06, B-01 |
| P-17 | Sheet far from boundaries | departs | A-07 |
| P-18 | Curvature slowly varying | departs | Topic 3 |
| P-19 | Confinement within theory's range | departs | B-02 |
| P-20 | Low Reynolds number | departs | Topic 4 |

## Effect on verdicts

Methods topics changed no verdict in Phase 5. Phase 7 lowered C-02 and C-04 to Supported (see the verification log).
