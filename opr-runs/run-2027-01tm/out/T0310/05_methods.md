# Phase 5: Methods deep-dive

## Topic 1: Samples and their characterization

**What the paper does.** Bi- and Pb-flux crystals (Sec. II); a separate solid-state powder for neutrons (p. 5); EDX, Laue, XRD.

**What standard practice requires.** Showing that the powder and crystals are the same magnetic material, and saying which crystal gave which data.

**Assessment.** Gap. No magnetization or specific heat of the powder, no EDX numbers, no crystal labels; Pb-flux data are not shown. The Laue spots are very faint against a strong background. The 10 K powder refinement and (000l) XRD are sound evidence for the structure.

**Claims affected.** A-02, C-02, C-05, F-02.

**What would close it.** M(T) of the powder; a table of crystals against figures.

## Topic 2: Neutron powder refinement

**What the paper does.** WISH data at seven temperatures; FULLPROF and JANA2020 (Fig. 3).

**What standard practice requires.** Magnetic agreement factors, moment components with uncertainties, a propagation-vector search, absorption treatment.

**Assessment.** Gap. None of these is reported. Fig. 3e shows all moments with the same sense, so it lacks the propagation-vector modulation; no reflections are visible at 4 K. Using an annular container against Eu absorption is a sound choice.

**Claims affected.** C-02, C-03, C-04, C-05, G-01.

**What would close it.** The magnetic CIF, agreement factors and a k-search.

## Topic 3: Magnetization and ac susceptibility

**What the paper does.** dc to 14 T; ac at 9 Oe, 1-1000 Hz (Figs. 2, 4-9).

**What standard practice requires.** Stated offsets and units, χ″, sweep protocols for boundary points; recognition that ac and dc differ at first-order steps [C-002].

**Assessment.** Gap in presentation, sound in coverage. Sound: both field directions, FCC and FCW, many fields and temperatures. Gaps: no χ″; χ′ in Fig. 6c is about 0.017 "emu/Oe-mol" at 2.5 T while Fig. 5a shows about 0.55 and dM/dB about 0.5 in the same units (a factor near 30); Fig. 5a is offset without saying so; demagnetization and mounting are not described.

**Claims affected.** D-06, D-07, D-08, E-02, E-03.

**What would close it.** Absolute, unoffset χ′ and χ″ with calibration.

## Topic 4: Critical-slowing-down analysis

**What the paper does.** Tf from polynomial fits at five frequencies, 3-233 Hz, three-parameter power law (Fig. 6e,f).

**What standard practice requires.** Several decades of frequency, independent Tg, uncertainties and parameter correlation.

**Assessment.** Gap. Less than two decades and 44 mK of shift. The reviewer's refit shows τ0 runs from 10⁻⁷ to 10⁻¹² s as Tg goes from 2.282 to 2.25 K, with a better fit at the lower value.

**Claims affected.** E-04, E-05.

**What would close it.** A wider frequency range and an error analysis.

## Topic 5: Transport and specific heat

**What the paper does.** Four-probe ρxx, Hall ρzx, relaxation Cp.

**What standard practice requires.** Consistent absolute resistivity, antisymmetrized Hall data, stated geometry; care with relaxation Cp at first-order transitions.

**Assessment.** Gap. Fig. 2d gives about 54 µΩ cm at 2 K and Fig. 10b about 31 µΩ cm, and the 1.8 K zero-field dip of Fig. 10b runs off the axis; dimensions and antisymmetrization are not given. The Hall density recomputes correctly and the Dulong-Petit value is consistent.

**Claims affected.** F-02, F-03, D-09.

**What would close it.** Sample dimensions, crystal labels, Hall residuals.

## Topic 6: Data and analysis availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposited data, or a stated reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Depositing M, χ, ρ, Cp and neutron data with the fit inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | A-04, E-04; Topic 2 |
| P-3 | Uncertainties stated | departs | C-03, E-04, F-02 |
| P-4 | Uncertainties propagated | departs | E-04, F-02 |
| P-5 | Calibration described | departs | D-09; Topic 3 |
| P-6 | Null controls | complies | D-03, E-01 |
| P-7 | Alternatives tested | departs | B-07, D-10, F-04 |
| P-8 | Processing described | departs | D-06, E-02 |
| P-9 | Raw data for headlines | not enough detail to tell | E-02; Topic 2 |
| P-10 | Robust to processing | departs | E-04 |
| P-11 | Evidence for tier-3 claims | departs | D-10, E-05, G-02 |
| P-12 | Independent methods | complies | D-02; departs for B-01 third transition |
| P-13 | Conclusions match results | departs | C-04, G-01, G-02 |
| P-14 | Values beyond limits | complies | C-03; χ′ units in Topic 3 |
| P-15 | Same values everywhere | departs | F-02, D-08; Topic 3 |
| P-16 | Numbers recompute | complies | B-02, B-03; F-02 mobility depends on which ρ |
| P-17 | Figures match text | departs | A-02, C-04, C-05 |
| P-18 | Panels separate data | complies | no repeated traces seen in Figs. 5, 6 at the rendered resolution |
| P-19 | Samples stated | departs | B-04; Topic 1 |
| P-20 | Effect sizes with uncertainty | departs | E-02 |
| P-21 | Analysis choices disclosed | departs | E-04 |
| P-22 | Scatter fits noise | not enough detail to tell | E-02 |
| P-23 | Topology shown beyond χ | departs | D-10 |
| P-24 | Tg independent | departs | E-04 |
| P-25 | Refinement reporting | departs | C-02, C-05 |
| P-26 | Superconductivity tested below Tc | departs | B-06, B-07 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
