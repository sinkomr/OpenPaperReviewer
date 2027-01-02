# 05 Methods deep-dive

## Topic 1: Samples and measurement description

**What the paper does.** There is no methods or experimental section. Sample form, synthesis, dimensions, contacts, thermal set-up and temperature gradient are not given; σxx and Sxx are taken from [19] (p.4).

**What standard practice requires.** Enough to reproduce and to judge the noise floor.

**Assessment.** Gap. [19] describes polycrystalline bars, PPMS and a home-built thermoelectric stage [C-001], but this paper does not say that the same sample was used.

**Claims affected.** C-06, E-01, E-02.

**What would close it.** A methods section with sample, geometry, ΔT, resolution.

## Topic 2: Extraction of anomalous signals

**What the paper does.** Antisymmetrizes ρxy and Sxy and extrapolates the high-field linear part to zero field (pp.2–3).

**What standard practice requires.** Stated fit window and its effect on the result.

**Assessment.** Sound in method; the fit window and its uncertainty are not given. The Hall loops follow M(H).

**Claims affected.** B-02, C-06.

**What would close it.** Fit window and resulting error bars.

## Topic 3: Scaling fits and parameter uncertainty

**What the paper does.** Log–log fit (γ = 1.75), two-term fit (Eq. 3), three-parameter fits of Eqs. (6) and (7).

**What standard practice requires.** Residual-resistivity scaling for separating terms [C-007]; side jump acknowledged [C-006]; uncertainties and correlations.

**Assessment.** γ = 1.75 reproduces from the plotted points. The quoted Eq. (3) parameters do not give the drawn line, which corresponds to a ≈ 3.0×10⁻⁴ and σ ≈ 0.61. γ from Eq. (6) is unconstrained; from Eq. (7) it is broad (about 0.9–2.2). Eqs. (6) and (7) are misprinted relative to [C-002, C-003].

**Claims affected.** B-03, B-08, B-09, D-01 to D-05.

**What would close it.** Fit tables, χ² profiles, disorder series.

## Topic 4: Consistency between panels

**What the paper does.** Derives θAH, SH, αxy, α/σ and θAN from a common data set.

**What standard practice requires.** Derived panels follow from the primary ones.

**Assessment.** αxy (Fig. 3c), SAxy (3b) and θAN (3f, up to 200 K) are mutually consistent with Eq. (5). Fig. 3(d) and the Mn3SnC point in 3(e) are not consistent with 3(c) and 1(e), because they combine the two terms of Eq. (5) with the opposite relative sign; θAH (2b) is up to 25% below σA ρxx; Fig. 2(a) exceeds Fig. 1(c) above 180 K; text values of σ, SAxy and αxy disagree with figures; θAN is plotted as zero at 250–270 K.

**Claims affected.** B-05, B-06, B-10, B-11, C-03 to C-05, E-03 to E-05, E-08.

**What would close it.** One table of primary data from which every panel is regenerated.

## Topic 5: Absolute scale of the Nernst signal

**What the paper does.** Reports Sxy of order 10 nV/K.

**What standard practice requires.** A resolution statement and agreement with, or explanation of, earlier data.

**Assessment.** Gap. The preprint of [19] plots ν of µV K⁻¹T⁻¹ size [C-001], hundreds to thousands of times larger in Sxy at 1–8 T. A 7 nV/K signal at 2 K is not shown to exceed the noise, and no error is given for it (the error bars in Fig. 3b,c are barely visible and undefined).

**Claims affected.** C-06, and everything derived from Sxy.

**What would close it.** Raw voltage traces, ΔT, and a reconciliation.

## Topic 6: Data availability

**What the paper does.** No statement.

**What standard practice requires.** Data or a statement of access.

**Assessment.** Gap; the vector figures allowed plotted values to be recovered.

**Claims affected.** None directly.

**What would close it.** Deposit of field sweeps and derived tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties including systematics | departs | claims B-03, B-09; Topic 3 |
| P-3 | Nulls and field reversal | not enough detail to tell | Topic 1 |
| P-4 | Processing defined and stable | not enough detail to tell | Topic 2 |
| P-5 | Evidence matches mechanism claims | departs | claims E-02, F-01 |
| P-6 | Values and units agree | departs | Topic 4 |
| P-7 | Fit parameters constrained | departs | claims D-03, D-04 |
| P-8 | Conductivity regime considered | departs | claims B-04, E-01 |
| P-9 | Side jump and residual resistivity | departs | claims B-04, B-09 |
| P-10 | Fit reproduces plotted data | departs | claims B-08, B-10 |
| P-11 | Correct Mott exponents | departs | claim D-01 |
| P-12 | Tensor relations consistent | departs | claims E-03, E-04 |
| P-13 | Low-T behaviour and noise floor | not enough detail to tell | Topic 5 |
| P-14 | Nernst set-up and earlier data | departs | claim C-06; Topic 5 |
| P-15 | Nodal line demonstrated | departs | claim A-01 |

## Effect on verdicts

No verdict changed.
