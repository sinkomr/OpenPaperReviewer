# Phase 5: Methods deep-dive

## Topic 1: Surface preparation and sample state

**What the paper does.** Reactive crystals are cleaved with tape at ambient conditions just before pumping (p. 3), after stating that Tc goes to zero in minutes in air. No check of the measured surface or crystal is reported. The number of crystals and cleaves is not given.

**What standard practice requires.** Inert-atmosphere or vacuum cleaving for reactive surfaces, or a post-measurement check; a repeat on a second surface. Related work cleaves and pumps quickly and sees a superconducting response [C-002], and the authors' related paper did so with the same procedure [C-005].

**Assessment.** Gap. No superconducting response is resolved here, and carbonate or hydroxide films are not excluded; carbonates absorb strongly at 1400-1500 cm−1 [C-017].

**Claims affected.** B-09, E-03, F-04, G-02.

**What would close it.** Glovebox or UHV cleave, repeat cleave, susceptibility of the measured crystal afterwards.

## Topic 2: Reflectance, ellipsometry and Kramers-Kronig analysis

**What the paper does.** In situ Al overcoating from 25 to 10000 cm−1, ellipsometry from 4000 to 30000 cm−1, Drude extrapolation at low frequency (pp. 2-3).

**What standard practice requires.** The same overcoating method is used in related work [C-002]. Uncertainty of R, the high-frequency extrapolation and the sensitivity of σ1 to both extrapolations are normally stated.

**Assessment.** Sound in its main choices: absolute reflectance with in situ overcoating, and measured optical constants above the infrared. The extrapolation matches the data (B-02). Gaps: no uncertainty on R; high-frequency extrapolation not stated; a step between the two instruments near 10000 cm−1; curves plotted below 25 cm−1.

**Claims affected.** B-01, B-02, B-05.

**What would close it.** State uncertainties and extrapolations; show the overlap region.

## Topic 3: Drude-Lorentz decomposition

**What the paper does.** One Drude term and Lorentzians, with γ fixed for 100-300 K (p. 9).

**What standard practice requires.** Parameter errors from the covariance [C-002] and tests of fixed parameters.

**Assessment.** The fits are good and Table 1 is consistent with Fig. 5. Gap: the Drude term is small beside an overlapping broad band, γ is fixed over most of the range, and no uncertainties are given. Fig. 6d carries a unit error of 10^4.

**Claims affected.** C-02, C-03, C-05, C-07, C-08.

**What would close it.** Refits with γ free and fixed at several values, errors, and the measured resistivity overlaid.

## Topic 4: Fano analysis and magnetic assignments

**What the paper does.** Fits one line with a Fano profile at 40 K and assigns it to coupling with a two-magnon continuum; assigns the broad band to the acoustic magnon (pp. 5-8).

**What standard practice requires.** A stated background [C-016]; an intensity and selection-rule argument for any magnetic excitation seen in optics.

**Assessment.** Gap. No baseline or parameters beyond q; the assignments rest on energy coincidence. The band's weight is far above what magnetic-dipole absorption allows (F-03).

**Claims affected.** E-02, E-03, E-04, F-03.

**What would close it.** Baseline and errors; composition or field dependence; an intensity calculation.

## Topic 5: Consistency and availability

**What the paper does.** Reports values in figures and one table; no data or code statement.

**What standard practice requires.** Consistent units, and spectra made available.

**Assessment.** Gap: Fig. 6d units; Fano prefactor missing a square; As for Se in two formulas (p. 4); no data availability; characterization delegated to a paper with no open copy [C-019].

**Claims affected.** C-06, C-07, E-05, A-06.

**What would close it.** Corrections and deposition of R(ω) and σ1(ω).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 4 |
| P-3 | Same samples and units | departs | C-07, A-06 |
| P-4 | Numbers recomputable | departs | C-07, E-05; D-03 complies |
| P-5 | Figures match text | departs | B-01, B-08, C-05 |
| P-6 | Separate data distinct | complies | Figs. 2, 5 spectra differ between temperatures or nearly coincide as expected |
| P-7 | Control where effect absent | departs | E-03 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-9 | Alternatives tested | departs | E-03, F-03, G-02 |
| P-10 | Evidence matches claim | departs | E-03, F-03 |
| P-11 | Independent evidence | departs | C-06, G-02 |
| P-12 | Conclusions match results | departs | G-02 |
| P-13 | Values beyond limits | departs | F-03 (band weight against magnetic-dipole bound) |
| P-14 | Processing robust | departs | C-02, E-02 |
| P-15 | Uncertainty and calibration | departs | C-03, E-02 |
| P-16 | Sample number and choices | departs | Topic 1 |
| P-17 | Superconducting response seen | departs | B-09, F-04 |
| P-18 | Fit errors given | departs | C-02, D-03 |
| P-19 | Fano baseline stated | departs | E-02 |
| P-20 | Surface species excluded | departs | E-03 |
| P-21 | Low-frequency extrapolation tested | not enough detail to tell | B-02 |

## Effect on verdicts

No verdict changed.
