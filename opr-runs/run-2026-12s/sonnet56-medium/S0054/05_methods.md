# Methods deep-dive

## Topic 1: NDP inventory

**What the paper does.** One NDP measurement before bias, boron reference NIST SRM 2137, 2.21 ± 0.08e16 Li/cm2 (p. 4). No spectrum is shown.

**What standard practice requires.** Show the spectrum; to test conservation, measure the states being compared; NDP can be run in situ [C-008] [C-009].

**Assessment.** Gap. The value is about 23 times below the integral of the plotted ERDA profiles, and no post-bias value exists.

**Claims affected.** B-04, C-05, D-05.

**What would close it.** Spectrum, statement of whether the value is total Li or one isotope, layer-by-layer reconciliation, NDP after each bias state.

## Topic 2: ToF-ERDA quantification and depth scale

**What the paper does.** 45 MeV iodine, 20.3° incidence and exit, profiles in at.% against 1e15 at/cm2 (p. 4, Figs. 2, 3).

**What standard practice requires.** Stated depth resolution, quantification procedure, uncertainties, fluence and damage checks [C-013].

**Assessment.** The multi-element profiles showing the layer order are sound as a qualitative result. Gap: no resolution, fluence, uncertainty or damage check. Figs. 2 and 3 disagree: Li in Fig. 2 peaks near 1900e15 and is about 5 at.% at 3000e15; the 0 V profiles of Fig. 3 peak near 2500e15 and are about 20 at.% at 3000e15. Fig. 2 does not state its bias state.

**Claims affected.** B-03, B-06, C-01, C-03, D-02.

**What would close it.** Both figures from one analysis with the same depth conversion, markers for Co, P, Fe and Cu in every run, resolution versus depth, fluence series.

## Topic 3: Integration, controls and statistics

**What the paper does.** One sequence 0 V, +1 V, 0 V, -1 V; integration "across the LCO and LAGP layers"; 9.3% without a computation (p. 5-6).

**What standard practice requires.** Stated limits, uncertainties from repeats, several cycles and samples.

**Assessment.** Gap. Sound part: a repeated 0 V measurement gives a useful internal control. Digitised Fig. 3 (axes calibrated from the frame; hidden stretches of curves interpolated; about ±10% on absolute values, a few percent of the total on differences):

| Curve | Integral 0-6500e15 (1e17 Li/cm2) | 0-3400e15 | 3400-6500e15 |
|---|---|---|---|
| 0 V, first | 5.19 | 3.70 | 1.49 |
| +1 V | 5.24 | 3.28 | 1.95 |
| 0 V, second | 5.09 | 3.82 | 1.27 |
| -1 V | 4.98 | 3.83 | 1.15 |

Against the first 0 V run, +1 V loses 10% and gains 11% of the total. The two 0 V runs differ by gain 4% and loss 6%.

**Claims affected.** C-02, C-04, C-07, D-01.

**What would close it.** Repeated cycles, a directly alternating ±1 V sequence, unbiased exposure series, tabulated integrals.

## Topic 4: Electrical biasing

**What the paper does.** Names +1 V "to the anode" and -1 V (p. 4-6). No duration, current, contact scheme, in situ or ex situ statement, or cell voltage.

**What standard practice requires.** Electrical record alongside profiles [C-009].

**Assessment.** Gap. Without it the charge passed, the polarity convention and the time scale are unknown, and faradaic transfer cannot be separated from polarization.

**Claims affected.** C-01, C-05, D-01, E-02, E-03.

**What would close it.** Wiring diagram, current-time record, coulometry, voltage and time series.

## Topic 5: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Raw ERDA and NDP data in a repository.

**Assessment.** Gap.

**Claims affected.** All quantitative claims.

**What would close it.** Deposit raw ToF-energy data and analysis settings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Uncertainty and calibration | departs | Topics 1-3 |
| P-3 | Null comparison | complies in part: second 0 V run | Topic 3 |
| P-4 | Alternatives measured | departs | D-01, D-02 |
| P-5 | Processing described | departs | Topic 3 |
| P-6 | Evidence proportionate | departs | D-01, E-01, E-02 |
| P-7 | Internal consistency | departs | Topics 1, 2 |
| P-8 | Sample and cycle numbers | departs | Topic 3 |
| P-9 | NDP consistency and repeat | departs | Topic 1 |
| P-10 | ERDA depth resolution | departs | B-03 |
| P-11 | Beam damage check | departs | D-02 |
| P-12 | Electrical record | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
