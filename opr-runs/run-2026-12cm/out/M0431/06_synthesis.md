# Review of "Density-dependent photocarrier recombination in γ-InSe"

| | |
|---|---|
| Paper | arXiv:2611.31537v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pump-probe reflectance of one 87 nm hBN-capped γ-InSe flake, converts the signal to carrier density with a saturation calibration, and concludes that recombination is second order at high density (γ = 3.8×10^-6 cm^3 s^-1) and first order at low density (lifetime about 7 ps). The measured fluence dependence is clear. Neither rate is established as stated. The main reason is that the paper's own curves do not behave as the model requires: after a few picoseconds, traces that started at higher density lie below traces that started lower, which dN/dt = −N/τ − γN^2 cannot do; and the plotted "single-exponential" fits contain a constant of 31–42% of the signal that is not stated.

**In plain language.** The authors lit a thin crystal with short laser pulses and watched how quickly the excited charges disappear. The data show that stronger pulses give a faster early decay. The two numbers meant to describe this do not follow from the data as analysed.

## 2. What the paper establishes

- The sample: an 87 nm γ-InSe flake under 33 nm hBN (A-01), with room-temperature PL near 1.26 eV (A-05).
- A clean transient reflectance signal of negative sign, largest at 1.228 eV among six probe energies (B-01, B-02), sublinear in injected density (B-07, B-08).
- A clear fluence dependence of the decay, visible in the raw traces (C-01, E-04). The series over twelve fluences with high signal to noise is a strong data set.
- A low-density decay component near 7 ps over 2–11 ps, above a constant (part of D-02).
- A rise of 0.5–1 ps (D-04), reasonably read as carrier cooling (D-05).
- The radiative coefficient used in the cited PL study is about 900 times smaller than the early-time coefficient (C-08).
- Over about 2–4 ps, N0/N−1 grows nearly linearly, with slopes linear in N0 above 2×10^17 cm^-3 (C-05, C-06), as observations.

## 3. Main problems

### 3.1 Critical

#### I-1: The second-order description does not fit the paper's own curves (C-03, C-04, C-07, C-10, E-03)

In Fig. 4c the traces starting at 3.05×10^17 cm^-3 and higher cross below the 2.03×10^17 trace between about 3.2 and 4.4 ps, and the 2.54 trace by about 6 ps. At 9.7 ps, starting densities of 2.03, 3.56 and 4.87×10^17 leave 0.49, 0.37 and 0.31×10^17. The raw signal crosses too (Fig. 4a), so the conversion does not cause it. Any loss rate that depends only on the present density keeps a higher starting density higher, also after averaging over depth and spot or with linear diffusion. With the paper's γ and τ, Eq. (1) predicts 0.14×10^17 at 9.5 ps for all higher starting densities; 0.31–0.51 is measured.

The extraction of γ shows the same mismatch. The line in Fig. 5b extrapolates to about −0.5 ps^-1 at zero density, where the model requires +0.14 ps^-1; slope divided by N0 changes from 1.4 to 2.8×10^-6 cm^3 s^-1 across the fitted points; and refitting the drawn curves over different windows gives about 3.7 to 5.9×10^-6. The first-order term offered for the low-density departure (C-10) shifts all slopes equally and cannot produce the bend.

What would resolve it: one rate model, with all terms stated, fitted to all twelve traces over 2–75 ps, with repeated traces to exclude drift or sample change.

The authors could reply that the claim concerns early times and an "effective" second-order process (Sec. IV). The coefficient still doubles across the densities fitted in that window, so what stands is nonlinear decay (C-02), not a second-order rate constant.

![Converted densities cross, and the drawn exponential fits need a constant](figures/crossing_and_offset.png)

*(a) The higher-injection traces end below the 2.03 trace; (b) the drawn fit curves lie far above pure exponentials with the labelled times. Redrawn from the vector curves of Figs. 4c and 6 of Jain et al., arXiv:2611.31537v1; three densities selected, inset and comparison curves added.*

### 3.2 Major

#### I-2: The 7 ps lifetime is a component above an unstated offset (D-02, D-01)

The drawn fits in Fig. 6 are reproduced by A exp(−t/τ) + C with the labelled τ and C = 0.172, 0.085 and 0.059×10^17, not by N0 exp(−t/τ) as the text states. Without C the best single exponentials give 13–16 ps and fit worse. Fig. 4a shows that at the lowest fluence about half of the 2 ps signal remains at 20 ps, where a 7 ps decay would leave about 8%. The paper's wording "effective low-injection decay time" (Sec. III, p.10) is supported as a component over 2–11 ps, not as a carrier lifetime.

What would resolve it: the fit functions, and fits of the full records with all components.

#### I-3: The density conversion rests on untested assumptions (B-09)

The calibration takes the carrier density at the signal peak to equal the injected density. The paper's own rates imply that 50% (N0 = 2.03×10^17) to 68% (4.87×10^17) is lost within 1 ps. It also applies one signal-density relation from 1 to 10 ps while carriers cool [C-002] and while the carrier-induced gap shrinkage [C-004] can be expected to change. The absolute scale further depends on unstated fluence and spot definitions (B-05), and γ scales with it. A calibration at fixed delays with modelled loss would resolve it.

#### I-4: The decay is not isolated as recombination (C-02)

Faster early decay at higher fluence fits nonlinear recombination, but the crossing in I-1 shows that something else also acts. Cooling, gap shift, heating, surface recombination with diffusion, and Auger loss are not tested; earlier InSe work ties the first few picoseconds to hot carriers [C-002]. Transient spectra at several delays and fluences would separate them.

## 4. Minor and cosmetic points

- Stability over months and degradation of unprotected flakes are asserted without data (A-02, A-03).
- The plotted PL maximum is near 1.257 eV, not 1.265 eV (A-04).
- The injected-density arithmetic reproduces, but interference, fluence convention and probe weighting are not addressed (B-05).
- The 0.1% radiative share is relative to a coefficient that is not an established second-order rate (C-09).
- The device implication holds only if the fast loss is recombination (E-05).
- The 10–20 meV binding energy range could not be checked in the cited works (B-03).
- No pulse duration, repeat count, uncertainty on γ, or data statement is given.

## 6. References

[3] supports the radiative coefficient, which it calculates from previously reported values, and the free-carrier view. [24] supports Eq. (2); its data, unlike these, have slopes proportional to N0. [10] is correctly cited as background and also bears on the early-time alternatives. [14] supports the prior-results sentence from its abstract; neither [14] nor [6] could be checked for the binding energy. The paper prints no identifiers; those used here were found by this review.

## 7. Methods

Preparation is sound for an air-sensitive material, and the probe scan and fluence series are good practice. The gaps are in the analysis: the calibration (I-3), no comparison of the model with the full traces (I-1), an unstated fit offset (I-2), no uncertainty on γ, no stated time resolution or repeats, one flake, and no data statement.

## 8. What would settle the open questions

1. State the Fig. 6 fit function and refit the low-fluence records to at least 75 ps. (Item 2 is the smallest set for the Critical finding.)
2. Fit a single stated rate model to all traces over 2–75 ps and show the residuals.
3. Repeat several fluences in random order to test for drift or damage.
4. Calibrate signal against density at fixed delays after cooling.
5. Measure transient spectra at several delays and fluences.
6. State pulse duration, fluence and spot definitions, and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: calibration allows quantitative analysis | established in part |
| C-01: strong density dependence | established |
| C-02: substantial nonlinear recombination | established in part |
| C-03: second-order recombination dominates | contradicted |
| C-04: γ = 3.8×10^-6 cm^3 s^-1 | not established |
| D-02: exponential decay, lifetime about 7 ps | established in part |
| D-04: rise under 1 ps | established |
| E-03: competition of first and second order revealed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 33 and 87 nm thicknesses | 1 | Supported | | Medium |
| A-02 | Stable for months | 1 | Unsupported | Minor | High |
| A-03 | Unprotected flakes degrade | 1 | Unsupported | Minor | High |
| A-04 | PL peak 1.265 eV | 1 | Partially Supported | Minor | Medium |
| A-05 | Near reported peaks | 1 | Supported | | Medium |
| B-01 | Negative signal, rise and decay | 1 | Supported | | High |
| B-02 | Largest at 1.228 eV | 1 | Supported | | High |
| B-03 | Binding energy 10–20 meV | 1 | Cannot Evaluate | Minor | Low |
| B-04 | Mostly free carriers | 1 | Supported | | Medium |
| B-05 | Injected density | 2 | Partially Supported | Minor | Medium |
| B-06 | Linear absorption | 1 | Supported | | Medium |
| B-07 | Saturating signal | 1 | Supported | | High |
| B-08 | Saturation fit | 1 | Supported | | High |
| B-09 | Calibration enables dynamics | 2 | Partially Supported | Major | Medium |
| C-01 | Density-dependent decay | 1 | Supported | | High |
| C-02 | Nonlinear recombination | 2 | Partially Supported | Major | Medium |
| C-03 | Second order dominates | 2 | Contradicted | Critical | High |
| C-04 | γ value | 2 | Unsupported | Critical | High |
| C-05 | Early linearity | 1 | Supported | | High |
| C-06 | Slopes linear in N0 | 1 | Supported | | High |
| C-07 | Consistent with model | 2 | Contradicted | Major | High |
| C-08 | Three orders above radiative | 1 | Supported | | High |
| C-09 | Radiative 0.1% | 1 | Partially Supported | Minor | Medium |
| C-10 | 1/τ explains departure | 2 | Contradicted | Major | High |
| D-01 | Single-exponential fits | 2 | Contradicted | Major | High |
| D-02 | 7 ps lifetime | 2 | Partially Supported | Major | High |
| D-03 | No fluence trend | 1 | Supported | | Medium |
| D-04 | Sub-ps rise | 1 | Supported | | Medium |
| D-05 | Cooling | 1 | Supported | | Medium |
| E-01 | Mobility | 1 | Supported | | High |
| E-02 | Prior reflectance results | 1 | Supported | | Medium |
| E-03 | Competition revealed | 2 | Partially Supported | Major | High |
| E-04 | No single lifetime | 1 | Supported | | High |
| E-05 | Device implication | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Geng et al. 2025 [3] | full_text | corrected |
| C-002 | Zhong et al. 2019 [10] | full_text | confirmed |
| C-003 | Bandurin et al. 2017 [2] | full_text | confirmed |
| C-004 | Wu et al. 2023 [14] | abstract | corrected |
| C-006 | Liang et al. 2023 [6] | abstract | confirmed |
| C-007 | Kumar et al. 2014 [24] | full_text | confirmed |
| C-008 | Lu et al. 2020 [16] | abstract | confirmed |

## Appendix C: Limits of this review

- Curve values come from the vector drawings in the PDF, not from the authors' data; the reading of D-01 assumes the solid lines in Fig. 6 are the fits, as the caption says.
- [6], [14] and [16] were read as abstracts only; [3], [10] and [24] as open repository or preprint versions. Other references for PL peaks and background were not opened.
- No supplementary material exists for this version.
- I-1 rules out density-only rate laws; it does not identify the process responsible.
