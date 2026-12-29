# Phase 5: Methods deep-dive

## Topic 1: Broadband FMR and damping extraction

**What the paper does.** 5-20 GHz field-swept full-film FMR; symmetric plus antisymmetric Lorentzian; linear ΔH(f) (p. 2, 6, Fig. S4).

**What standard practice requires.** Linear fit over a fixed state of the sample; intercepts and frequency sets reported; field effects of the superconductor considered [C-010].

**Assessment.** Sound line-shape fits and clear normal-state linearity. Gap: below Tc each frequency sits at a different field and vortex state; frequency sets differ between temperatures (5-20, 7-17, 6-20 GHz); intercepts are not reported.

**Claims affected.** A-03, B-01, D-04, E-10

**What would close it.** Fixed-field or multi-geometry analysis; publish every ΔH(f).

## Topic 2: Temperature reference and the two setups

**What the paper does.** FMR Tc from H_an onset; transport Tc from a resistance threshold at 0.5 T on patterned stripes; each normalizes its own axis (p. 7-8).

**What standard practice requires.** One temperature scale, or a shown calibration between two.

**Assessment.** Gap: FMR Tc minus transport Tc runs from -0.9 to +0.4 K (zero field) and -0.7 to +0.8 K (0.5 T), changing sign, comparable to or larger than the windows being compared.

**Claims affected.** A-04, B-05, C-04, C-05

**What would close it.** Resistance and FMR on one chip.

## Topic 3: Transport

**What the paper does.** Four-probe, 1 mA, equal cross-section stripes, 0-0.5 T in-plane (Fig. S3).

**What standard practice requires.** Current and history stated; field matched to the comparison.

**Assessment.** Sound and well documented as transport: equal current density, six fields. Gap: not at the FMR fields or history.

**Claims affected.** C-02, C-03

**What would close it.** Transport at resonance fields after the FMR field history.

## Topic 4: Controls

**What the paper does.** Three Nb thicknesses, same Py.

**What standard practice requires.** A control where the proposed effect is absent.

**Assessment.** Thickness series is useful. Gap: no Nb-free, sink-free, angle, power or history control.

**Claims affected.** A-01, E-04, E-10

**What would close it.** Field-angle, power and Pt-free measurements.

## Topic 5: Uncertainty and replication

**What the paper does.** Error bars on α; one device per thickness apparent.

**What standard practice requires.** Error definition, repeats.

**Assessment.** Gap: bars undefined; Tc values carry none; no repeats; peaks at single points for two samples.

**Claims affected.** B-01, B-02, A-04

**What would close it.** Repeat cooldowns and stated errors.

## Topic 6: Theoretical model

**What the paper does.** Hartree fluctuation spin conductivity with fitted rgap and chosen µs (Note 6).

**What standard practice requires.** Realistic drive, linear response, conversion to the measured quantity [C-012].

**Assessment.** Gap: δσ ∝ µs² with µs = 2 Tc0; no peak; no conversion to α; amplitude not reproduced from the listed parameters.

**Claims affected.** E-09

**What would close it.** A linear-response α(T).

## Topic 7: Availability

**What the paper does.** Data statement without a location; no code.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap.

**Claims affected.** F-04

**What would close it.** Repository link.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and located | departs | Topic 7; F-04 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 1 |
| P-3 | Uncertainties explained, carried | departs | Topic 5 |
| P-4 | Thermometry and field calibration | departs | Topic 2 |
| P-5 | Null control | departs | Topic 4 |
| P-6 | Alternatives excluded by measurement | departs | D-01, E-10 |
| P-7 | Choices protected against expectation | not enough detail to tell | Topic 1 |
| P-8 | Robust to fit range | not enough detail to tell | Topic 1; A-03 |
| P-9 | Evidence proportionate to tier 3 | departs | E-10 |
| P-10 | Independent lines of evidence | departs | E-10 |
| P-11 | Conclusions match results | departs | F-03 |
| P-12 | Values beyond limits (µs) | departs | E-09 |
| P-13 | Same samples and values everywhere | departs | A-04, A-05 |
| P-14 | Derived numbers recompute | departs | A-05, E-02, E-09 |
| P-15 | Figures show what text says | departs | C-06, E-09 |
| P-16 | Separate panels, separate data | complies | Figs. 2, 3, S3 show distinct traces; 70 nm data are stated repeats |
| P-17 | Number of independent runs | not enough detail to tell | Topic 5 |
| P-18 | Effects judged against errors | departs | B-02 |
| P-19 | Exclusions disclosed | not enough detail to tell | Topic 1 |
| P-20 | Scatter fits stated errors | not enough detail to tell | Topic 5; B-01 |
| P-21 | Field-dependent broadening separated | departs | Topic 1 |
| P-22 | Meissner/flux fields quantified | departs | A-03 |
| P-23 | Vortex state at FMR conditions | departs | C-03 |
| P-24 | Force compatible with geometry | departs | E-02, E-04 |
| P-25 | Triplet or coherence origin tested | departs | D-01, E-10 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are logged in 07_verification.md.
