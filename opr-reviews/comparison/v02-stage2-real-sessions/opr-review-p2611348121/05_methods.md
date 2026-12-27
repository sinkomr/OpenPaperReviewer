# Phase 5: Methods deep-dive

The paper is a computational analysis of one set of published measurements ([15]). Its method is one pipeline: electrostatic forward model, grid search, interval-overlap test, synthetic validation. Topics follow that order.

## Topic 1: Provenance and fitness of the experimental inputs

**What the paper does.** Takes six numbers from [15]: the gate-referred shift (200 µV, App. A), five detuning lever arms (p. 3) and α_P = 0.053 eV/V (p. 3).

**What standard practice requires.** Inputs to an inverse problem come with uncertainties and a stated provenance (C-UNCERTAINTY 1, 2, via the GUM, JCGM 100:2008, listed in the core card; not opened in this run).

**Assessment.** Gap, with sound parts. The five lever-arm values and levels match Table I of [15] exactly (C-001). Gaps: the 200 µV has no uncertainty in the paper or in [15]; α_P is not printed in [15] as read; [15] fits the five lever arms jointly in one 12-parameter model with the 95 % level taken from a χ² threshold, with data pooled across months and temperatures; three lever arms include zero; the paper's "five most strongly coupled gates" are, in [15], the five gates that were measured. The mirrored P3/P4 occupancy relative to [15] is unexplained.

**Claims affected.** A-01, A-02, A-03, C-02, D-01, D-02.

**What would close it.** An uncertainty on the 200 µV and on α_P, the covariance of the five lever arms from [15], and a statement on the dot numbering.

## Topic 2: The lever-arm extraction

**What the paper does.** Summarises detailed balance with T_eff and ΔE = sqrt(t² + ε²), then says ε was inferred at each voltage and fitted linearly (p. 3).

**What standard practice requires.** Calibration of the thermometer that scales every λ (C-UNCERTAINTY 3). All λ are proportional to the temperature assumed for the TLF.

**Assessment.** Gap. In [15] (C-001) T_TLF is a fitted model temperature (heating law, β = 3 fixed, κ fitted per dataset), t_c = 1.30 [0.00, 2.90] µeV and the sign of ε has no physical mapping. A common scale error in T_TLF multiplies all five lever arms, and with them the inferred dipole magnitude; the intervals in Table I include the fitted κ and t_c but not β or the heating-law form. The paper's summary differs from the procedure in [15] (A-04).

**Claims affected.** A-04, C-02, D-01, D-03, D-08.

**What would close it.** Propagate the temperature-model uncertainty into the dipole range and state the sign convention.

## Topic 3: Fidelity of the electrostatic model

**What the paper does.** Schrödinger-Poisson in z with a Thomas-Fermi treatment in the plane (p. 2), nominal εr = 10 for the alumina, 18 electrons in the sensing dot, geometry of a nominally identical device.

**What standard practice requires.** Validation against independent measured properties of the same device; sensitivity of outputs to all uncertain inputs over the search domain (P-24; benchmark C-014, Saltelli et al., not reached, unverified judgement); a sourced εr (P-25; benchmark C-015, Groner et al., record confirmed at metadata level only, unverified judgement).

**Assessment.** Gap. The simulation is not compared with any measured property beyond the six inputs, and it could be (plunger lever arm, peak spacing). The thermal-broadening α_P and the simulated sensing-dot response are not cross-checked.

**Claims affected.** A-01, B-03, D-01, D-02, D-04.

**What would close it.** Reproduce α_P and the measured dot spacings in the simulation; report the oxide εr source.

## Topic 4: Uncertainty budget and the consistency rule

**What the paper does.** Applies an interval-overlap rule between the experimental 95 % intervals and a simulated interval from εr (8 vs 10), electron number (16 to 20) and mesh error, taken from one linecut as a relative error (App. B, p. 3).

**What standard practice requires.** A combined uncertainty with all components, a confidence level for a multi-observable region, and a joint treatment of correlated inputs (JCGM 101:2008, C-013, not reached, unverified judgement; P-22).

**Assessment.** Gap. Sound parts: the rule is explicit, and Fig. 8 shows how each observable constrains the set. Gaps: no uncertainty on the gate-referred shift; no combined confidence (0.95^6 = 0.735 for six independent tests at 95 %); if the maximum relative deviation of App. B is applied as a relative error to every simulated lever arm (the paper does not say so), then for a lever arm that is near zero at the result (the measured SS2 value is 0.005 ± 0.05 µeV/mV; whether the simulated one crosses zero there is the hypothesis under D-01, not established) the absolute simulated uncertainty would be small there; geometry, thicknesses and Ge fraction not varied.

**Claims affected.** B-01, B-02, B-03, D-01.

**What would close it.** A Monte Carlo over all uncertain inputs and the observables' covariance, giving a region with a stated probability.

## Topic 5: Search design

**What the paper does.** 1 nm grid in x and y (−200 to −10 and 160 to 300 nm), z = 0 to 79 nm in 1 nm steps excluding the well and "the interfaces between layers", three axis-aligned orientations, magnitudes of 1 to 10 Å in integer steps (p. 2).

**What standard practice requires.** A search space that can return every candidate hypothesis, with a resolution finer than the reported width (P-21, P-10).

**Assessment.** Gap. The 1 nm x width equals the grid spacing (Q-3), the planes at the layer boundaries are skipped (their neighbours 1 nm away are sampled) and z < 0 is not searched, oblique dipoles and non-integer magnitudes are not searched. Sound: the box is centred on the gate of strongest coupling and the result is interior to it (B-04).

**Claims affected.** D-01, D-04, D-08, F-03.

**What would close it.** A refinement of the grid and interpolation, the boundary planes and the gate metal in the search, and an orientation scan.

## Topic 6: Validation with synthetic fluctuators

**What the paper does.** Generates five synthetic TLFs from the same simulator and inverts with assumed uncertainties of 50 µV and 1 µeV/mV, then 20 µV and 0.1 µeV/mV (Figs. 3, 7, App. D).

**What standard practice requires.** Data generated by a model different from the inverting one, or with perturbed parameters, and a coverage statistic over many cases (P-23; "inverse crime", C-012, Wirgin, abstract read).

**Assessment.** Gap, with a sound result: the true location appears to lie within, or at the edge of, the surviving volume in the four cases of Fig. 7 (read by eye from 3-D plots) and the trend with orientation (E-03) is physically sensible. The assumed uncertainties are unlike the measured ones, so the synthetic volumes do not predict the real volume: the real data (lever arms ±0.05 to ±0.8 µeV/mV) give about 124 nm³, the high-uncertainty case about 7 × 10^5 nm³ and the reduced case about 220 nm³ (calculation).

**Claims affected.** E-01, E-02, E-03, E-06, D-01, F-01.

**What would close it.** Many synthetic cases, including the depth and uncertainties of the real TLF, with perturbed model parameters.

## Topic 7: The charge-trap alternative

**What the paper does.** Tests traps at 0.1 and 1 nm below the gates and 1 nm above the well over x ≈ −155 to −50 nm (App. A, Fig. 5).

**What standard practice requires.** Each ordinary alternative tested by a calculation over its whole allowed range (C-CONTROLS 3).

**Assessment.** Sound for the planes tested (a factor of 12 or more in the paper's own simulation, D-07; not independently checked), a gap for the volume: other depths, and the reported x (−157 nm) lie outside the mapped range.

**Claims affected.** D-06, D-07.

**What would close it.** Trap maps over the oxide and spacer volume, including the reported location.

## Topic 8: Consistency of the physical scales

**What the paper does.** Reports λ_P = −5.6 µeV/mV and a vertical dipole of 3 to 4 eÅ.

**What standard practice requires.** An order-of-magnitude check of values against a simple model (C-EVIDENCE 4).

**Assessment.** Sound at the order-of-magnitude level. A rough plate-capacitor estimate p ≈ λ d_eff with d_eff ≈ 58 nm gives 3.3 eÅ (2.8 to 3.8 for εr 8 to 12; it ignores gate edges and would underestimate p at the P/SS2 edge by up to about a factor of 2), so it agrees with the paper to about a factor of 2 if the dipole is vertical; the shift 10.6 µeV (200 µV × 0.053 eV/V) agrees with "a few to about 10 µeV" in [15], which is a general statement of TLF amplitudes there; the trap shift of 2.4 mV is not independently checked (an unscreened charge would give 1.6 meV, so a screening factor of about 0.08 is needed). The dipole magnitude is at or above the top of the measured range in alumina resonators (C-005: up to 3.3 eÅ; C-006: up to 1.7 eÅ in SiNx), so its physical nature is open.

**Claims affected.** D-03, D-07, A-07.

**What would close it.** Compare with dipole moments of the Si/SiGe TLFs measured elsewhere, or with a defect model of alumina (a standard review, C-011, Müller et al., abstract read).

## Topic 9: Availability of data and code

**What the paper does.** No data or code statement. Experimental numbers come from [15], whose data record is on Zenodo (not opened here). The simulation, interpolation and search code is not described beyond App. C.

**What standard practice requires.** Data and analysis code availability (C-AVAILABILITY 1, 2).

**Assessment.** Gap. The result cannot be reproduced from the paper: the geometry, mesh settings, interpolation order and uncertainty values are not given.

**Claims affected.** D-01, B-01.

**What would close it.** A code and input-file release.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; A-03 |
| P-2 | Code or enough detail | departs | Topic 9; A-06 |
| P-3 | Uncertainty on each quantity | departs | Topic 1; A-02, B-02, D-01 |
| P-4 | Uncertainty propagated | departs | Topic 4; B-03, D-01 |
| P-5 | Calibration described | departs | Topic 2; A-02, A-04 |
| P-6 | Control where effect absent | departs | Topic 6; E-06 |
| P-7 | Alternatives tested | departs | Topics 5, 7; D-04, D-06, D-08 |
| P-8 | Processing steps repeatable | departs | Topic 2; A-04 |
| P-9 | Unprocessed data available | departs | Topic 1; A-03 |
| P-10 | Robustness to processing choices | departs | Topic 5; A-06, D-01 |
| P-11 | Evidence for the tier-3 claim | departs | D-01 |
| P-12 | Independent lines of evidence | departs | D-01, F-01, C-02 |
| P-13 | Conclusions match results | departs | D-04, D-08, F-01, F-03 |
| P-14 | Values beyond established limits | complies | Topic 8; A-07, D-03 |
| P-15 | Same value everywhere | complies | D-01 (region sizes agree); A-01 (occupancy mirrored vs [15]) |
| P-16 | Recomputable numbers | complies | Topic 8; D-07 |
| P-17 | Figures show what text says | complies | C-01, C-03, D-05; two cross-reference errors (Q-14) |
| P-18 | Separate panels, separate data | complies | Figs. 2, 3, 7 show different fluctuators and uncertainties |
| P-19 | Number of independent units | departs | Topic 6; E-06 |
| P-20 | Effect sizes and intervals | departs | B-02, E-05 |
| P-21 | Analysis choices disclosed | departs | Topic 5; B-04, D-08 |
| P-22 | Joint confidence of region | departs | Topic 4; B-02, D-01 |
| P-23 | Validation avoiding inverse crime | departs | Topic 6; E-01 |
| P-24 | Sensitivity over the domain | departs | Topic 3; B-03 |
| P-25 | Sourced εr of the oxide | not enough detail to tell | Topic 3; B-03 (benchmark unverified) |
| P-26 | TLF model matches literature | departs | A-05, A-07, D-08; Topic 8 |

## Effect on verdicts

No verdict changed.

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|

## Sources

| Id | Source | Access | Used for |
|---|---|---|---|
| C-011 | C. Müller, J. H. Cole, J. Lisenfeld, Towards understanding two-level-systems in amorphous solids, Rep. Prog. Phys. 82, 124501 (2019), arXiv:1705.01108 | abstract | checklist P-26, Topic 8 |
| C-012 | A. Wirgin, The inverse crime, arXiv:math-ph/0401050 (2004) | abstract | checklist P-23, D-01, E-01, E-06, Topic 6 |
| C-013 | JCGM 101:2008, Supplement 1 to the GUM, BIPM | none (the host was not reachable) | checklist P-22, Topic 4 |
| C-014 | A. Saltelli et al., Global Sensitivity Analysis: The Primer (Wiley, 2008) | none | checklist P-24, Topic 3 |
| C-015 | J. D. Groner et al., Electrical characterization of thin Al2O3 films grown by atomic layer deposition on silicon and various metal substrates, Thin Solid Films 413, 186 (2002), doi:10.1016/s0040-6090(02)00438-8 | metadata (Crossref record; no abstract) | checklist P-25, Topic 3 |
