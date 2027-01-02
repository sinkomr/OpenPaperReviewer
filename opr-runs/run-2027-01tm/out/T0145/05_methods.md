# Methods deep-dive

## Topic 1: Growth and composition

**What the paper does.** One recipe, Te deposition 0–16 min at room temperature; XRD θ–2θ (pp.12–13).

**What standard practice requires.** A composition measurement where stoichiometry is the claimed variable (checklist P-21, unverified judgement).

**Assessment.** Sound: many films, monotonic trends in lattice spacing and density, fringes show flat films. Gap: no composition or free-Te measurement in the main text; 21–29° window only.

**Claims affected.** A-01, A-04, E-02.

**What would close it.** RBS/EDS/XPS depth profile against cap time; wide XRD scan.

## Topic 2: Hall and quantum Hall transport

**What the paper does.** Six indium contacts on 2 × 5 mm pieces; (anti)symmetrization; n2D and µ from Hall data; two-carrier fits for p-type.

**What standard practice requires.** Stated probe geometry for sheet resistance, fit ranges, uncertainties.

**Assessment.** Sound: h/e² plateaus with near-zero Rxx, many films. Gap: µ carries an unstated geometry factor (hand-cut pieces); Hall fit range, plateau-field rule, two-carrier fit details and all uncertainties are not given.

**Claims affected.** B-04, C-08, D-06.

**What would close it.** Fit procedures, a Hall-bar or van der Pauw cross-check, tabulated per-film values.

## Topic 3: SdH and Lifshitz–Kosevich analysis

**What the paper does.** FFT, LK mass, Dingle time (Fig. 3).

**What standard practice requires.** Stated background subtraction, field window, uncertainties.

**Assessment.** Sound for the 8-min film: LK and Dingle fits are visibly good and mutually consistent. Gap: background subtraction not described; B_F near 50 T for films whose Fig. 2(a) trace shows no oscillation is unexplained.

**Claims affected.** C-03, C-04, D-01.

**What would close it.** Processing description and raw traces for high-density films.

## Topic 4: The Dirac analysis (Fig. 4) and consistency between quantities

**What the paper does.** E − E_DP = ℏv_F k_F with v_F = ℏk_F/m_eff per film; plateau energies compared with LL curves.

**What standard practice requires.** An energy scale that does not presuppose the dispersion, or one v_F for all curves; fitted exponents (P-17, P-18; [C-002]).

**Assessment.** Gap, decisive. Values from the PDF vector paths:

- Fig. 4(b), 27 films: m_eff ∝ n^(0.19 ± 0.01); below 2.5×10^12 cm^-2, n^(0.22 ± 0.02). √n is not followed.
- Per film v_F = ℏk_F/m_eff: 3.0×10^5 m/s (n = 5.3×10^11) to 5.7×10^5 m/s (n = 4.1×10^12).
- E − E_DP recomputed as 2ℏeB_F/m_eff agrees with Fig. 4(d) to better than 1 %.
- Fig. 4(f) dotted curves: E ∝ B^0.66 to B^0.75 (fit over 1–14 T); one common v_F(E) = 3.2, 3.5, 3.9, 4.4, 4.8 ×10^5 m/s at 25, 35, 50, 70, 90 meV.
- νB/(2B_F): means 1.18, 1.10, 1.07 for ν = 3, 5, 7 (range 0.94–1.47).
- Fig. 4(f) points by filling factor: E ∝ B^0.89, B^0.75, B^0.72 (ν = 3, 5, 7; 16, 23, 19 points). With one v_F of 3.5–4.3×10^5 m/s, fewer than half lie between their assigned curves.
- 2eB_F/h over Hall density: 0.41–0.85 for films below 4.2×10^12 cm^-2; about 0.2 near 10^13.
- Fig. 4(e) n_QHE/n_Hall means: 0.97 (ν=1, six points), 0.71, 0.68, 0.68 (ν = 3, 5, 7).

Calibration used (PDF local units): 4(a–d) log n = 11 + (x − x0)/39.43; 4(f) B = (x − 150.64)/90.71 × 14 T, E = (304.3 − y)/0.907 meV.

**Claims affected.** D-01 to D-07.

**What would close it.** Constant-v_F curves or independent E(k); Landau-fan intercepts; m² against n with uncertainties.

## Topic 5: Statistics, data and supplement

**What the paper does.** Shows about 30–40 films in scatter plots; no data statement.

**What standard practice requires.** Sample counts, per-film table, data deposit (checklist cards).

**Assessment.** Sound: unusually large film series shown. Gap: no counts, table, error bars or data statement; Supplementary Notes S1–S12 not available.

**Claims affected.** A-04, B-07, D-06.

**What would close it.** Per-film table and the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Supplement supplied | departs | Topic 5; A-04 |
| P-3 | Uncertainties | departs | Topic 2 |
| P-4 | Geometry calibration | not enough detail to tell | Topic 2 |
| P-5 | Control comparison | complies | 0 and 15 min films; B-01, C-09 |
| P-6 | Alternatives measured | departs | A-04, B-07 |
| P-7 | Protection against expectation | not enough detail to tell | D-03, D-06 |
| P-8 | Processing described | departs | Topic 3 |
| P-9 | Robustness, raw data | not enough detail to tell | Topic 3; A-01 |
| P-10 | Independent evidence | complies | C-01, C-07, D-05 |
| P-11 | Conclusions matched | departs | E-02 |
| P-12 | Values beyond limits | complies | none found |
| P-13 | Recomputable, consistent | departs | C-05, C-03, D-01 |
| P-14 | Figures match text | departs | B-03, C-08, E-04 |
| P-15 | Separate data differ | complies | Figs. 1–3 show distinct traces |
| P-16 | Counts and selection | departs | Topic 5 |
| P-17 | Curves and fits | departs | D-03 |
| P-18 | √n mass test | departs | D-02 |
| P-19 | Quantization and surfaces | not enough detail to tell | C-01, D-06 |
| P-20 | Exponents against theory | departs | B-05, B-06 |
| P-21 | Composition probe | departs | A-04 |

Smaller points: the Fig. 2 caption says solid guide lines and dashed p-type tie lines where the figure has dashed and dotted; Fig. 4(f) omits ν = 1; references [30] and [36] are the same paper and [53] has no year.

## Effect on verdicts

No verdict changed.
