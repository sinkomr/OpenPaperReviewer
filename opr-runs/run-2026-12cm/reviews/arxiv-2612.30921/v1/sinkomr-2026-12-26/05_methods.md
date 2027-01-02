# Methods

## Topic 1: sample, loss spectroscopy, field calibration

**What the paper does.** 162Dy, 1.5×10^5 atoms, 350 nK, lowest Zeeman state; losses at 6 mG steps (p. 2).

**What standard practice requires.** State hold times, line-shape model and field calibration.

**Assessment.** The survey is dense and the 22 G feature unambiguous. Field calibration is not described; hold time near 22 G differs in Ref. [19] [C-005].

**Claims affected.** A-02, A-06.

**What would close it.** Calibration procedure and uncertainty.

## Topic 2: bound-state spectroscopy

**What the paper does.** Modulated spin-dependent light shift; h f = |E|; sign from the pole position. Ref. [19] states the pole displacement from the light is below the 6 mG step [C-005].

**What standard practice requires.** Example spectrum, fit model, systematic budget, comparison with earlier values.

**Assessment.** Coverage from 0.9 to 21 G is a clear strength. Gap: no spectrum or budget; earlier energies differ by 0.05–0.09 MHz [C-002].

**Claims affected.** A-03, A-06.

**What would close it.** Spectra, budget, comparison with [36].

## Topic 3: coupled-channel model and calibration

**What the paper does.** 14 channels, ℓ ≤ 4, one C12, two (C6iso, k) families.

**What standard practice requires.** Unique or justified short-range solution, convergence for each family, joint fit.

**Assessment.** Field-by-field diagonalization is sound. The reviewer's independent solver (dipole and C6iso only) finds a C12 solution at 2.6704×10^8 a.u., where the paper's C12(k) values extrapolate, which supports the implementation. Gaps: C12 branch not discussed [C-001]; C6iso and k never fitted jointly; convergence untested at k ≈ 8.5.

**Claims affected.** C-01, C-02, D-06.

**What would close it.** Joint fit, ℓmax test per family.

## Topic 4: RMS comparison and point selection

**What the paper does.** Akima resampling, eight windows, nearest calculated state, 0.5 MHz/G cut, block bootstrap.

**What standard practice requires.** Disclosed rules (done) and a goodness-of-fit against uncertainties.

**Assessment.** Rules are disclosed and the values reproduce from the figure. The cut depends on the model, so N varies; common-point comparison keeps the preference for small k. Nearest-state selection can flatter dense spectra. No per-point uncertainty is given, so goodness of fit cannot be judged.

**Claims affected.** D-01 to D-05.

**What would close it.** Quote common-point values; follow one state by composition.

## Topic 5: scattering length

**What the paper does.** Three values per family, "preliminary".

**What standard practice requires.** a(B) with resonance poles separated [C-003].

**Assessment.** Gap: no method, no curve, pole not separated.

**Claims affected.** E-01 to E-05.

**What would close it.** a(B), decomposed, for both families.

## Topic 6: data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Deposited energies and code.

**Assessment.** Gap; the measured energies are recoverable only from the figure.

**Claims affected.** None changed.

**What would close it.** A table of B, E, uncertainty.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | code and analysis detail | not enough detail to tell | Topic 6; E-03 |
| P-3 | uncertainties stated | departs | A-06; E-02; E-03 |
| P-4 | uncertainties propagated | departs | E-03; E-07 |
| P-5 | calibration described | departs | Topic 1 |
| P-6 | contrasting comparison | complies | other branches in Fig. 1b |
| P-7 | alternatives tested | departs | B-03; D-06; E-01 |
| P-8 | processing described | not enough detail to tell | Topic 2 |
| P-9 | unprocessed spectra | departs | Topic 2 |
| P-10 | robustness to choices | departs | C-01 |
| P-11 | evidence in proportion | departs | A-04; B-03; E-03 |
| P-12 | conclusions match results | departs | D-06; E-04 |
| P-13 | values beyond limits | complies | none found |
| P-14 | internal consistency | departs | A-01; C-04 |
| P-15 | numbers recomputable | departs | B-01 and A-03 reproduce; B-02 does not |
| P-16 | figures match text | complies | D-04 wording note |
| P-17 | separate panels, data | complies | Fig. 2 shares data by design, stated |
| P-18 | independent points | complies | 43 points, 8 windows |
| P-19 | effect sizes with intervals | complies | Fig. 3 |
| P-20 | exclusion rules | complies | End Matter; D-03 |
| P-21 | scatter against uncertainty | departs | D-01; A-03 |
| P-22 | halo criterion | complies on the paper's definition (reviewer's calculation); universal regime not stated | A-05 |
| P-23 | background separated | departs | E-01 |
| P-24 | earlier energies compared | departs | A-03; A-06 |
| P-25 | C12 uniqueness | departs | C-01 |
| P-26 | convergence per family | departs | C-02 |

## Effect on verdicts

No verdict changed.
