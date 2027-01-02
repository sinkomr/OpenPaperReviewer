# Phase 5: Methods deep-dive

## Topic 1: circuit and reconstruction

**What the paper does.** INIC and negative-resistance modules (Fig. 2); two excitations of one cell; U(T) built by translation symmetry; principal logarithm at T = 0.48 ms (p. 3).

**What standard practice requires.** Component values and tolerances, raw traces, a check of the symmetry used (unverified judgement).

**Assessment.** Sound in algebra; gap in disclosure. C0, κ and tolerances are not in the main text. The principal branch needs |Re E| T < π: with max |Re E|/t2 ≈ 3.0 (t1/t2 = 2) this is t2 < π/(3.0 × 0.48 ms) ≈ 2.2 × 10³ s⁻¹, i.e. C0 > 1/(t2 R2) ≈ 0.9 µF for R2 = 500 Ω. The photographed board holds 3 unit cells.

**Claims affected.** A-05, A-06, B-01.

**What would close it.** Supplement with parameters and traces; excitation of a second cell.

## Topic 2: filling rule in point-gap phases

**What the paper does.** Follows one branch from Re E < 0 at k = 0 over [0, 2π) (p. 4).

**What standard practice requires.** It is not clear which state to use; topological 1/2 modes were found insensitive to it, other modes not [C-001].

**Assessment.** Gap. Moving the cut (same Eq. (1), same L and LA as the paper) gives:

| Case | Cut at k = 0 (paper) | Cut at k = π |
|---|---|---|
| W = 1/2, t3 = 0: ξ values away from 0, 1 | 0.247, 0.753 | 0.357, 0.643 |
| W = 1/2, t3 = 0: S_A at LA = 3 to 7 | 1.17 to 1.36 | 1.48 to 1.62 |
| W = 1/2, t3 = 0.5 t2: ξ values | 0.233, 0.767 | 0.111, 0.352, 0.648, 0.889 |
| W = 3/2: ξ values | 0.242, 0.50, 0.50, 0.758 | 0.367, 0.50 ± 0.02i, 0.633 |

Values of ξ are listed where 0.05 < Re ξ < 0.95. The pair at 0.5 and the asymptotic slope 1/3 persist; offsets and other eigenvalues do not. At t3 = 0 and 0.5 t2, and at W = 3/2, the cut at k = π is the same as occupying all states with Re E < 0, the rule the paper uses for line gaps.

All of these have one jump. With W half-integer the number of jumps must be odd, so a logarithm always appears; a three-jump filling (jumps at k = 0, 2π/3, 4π/3) gives a slope of about 1.0 in all three cases and no 0.5 pair at W = 3/2. The coefficient 1/3 and the pair therefore rest on the continuity rule, which is the minimal choice.

**Claims affected.** C-02, C-04, C-05, D-03, D-04.

**What would close it.** Show the results for two or more cuts and say which are convention-independent.

## Topic 3: finite-size scaling and fits

**What the paper does.** S_A for LA = 3–7 (L = 15) and 3–10 (L = 21), with reference and fit curves (Figs. 3e, 4e).

**What standard practice requires.** A reported coefficient and a size check [C-004].

**Assessment.** Gap in reporting; the model supports the conclusion. Fits to values read from the plots give slopes 0.36, 0.35, 0.34. The theory at L = 15 or 21 gives 0.37, 0.35, 0.33, and 0.333 at L = 201 and 401.

**Claims affected.** D-02.

**What would close it.** Quote the fitted coefficient with its uncertainty.

## Topic 4: uncertainty, repeats and availability

**What the paper does.** No uncertainties, repeat counts or data statement; Re parts only for ξ and S_A.

**What standard practice requires.** Uncertainties on derived quantities and accessible data.

**Assessment.** Gap. The theory values have |Im S_A| up to about 0.06, not mentioned.

**Claims affected.** B-01, B-02.

**What would close it.** Repeated runs, propagated uncertainties, imaginary parts, public traces and code.

## Topic 5: controls

**What the paper does.** Line-gap phases, run on the same platform, serve as cases without the logarithm and with known midgap counts.

**What standard practice requires.** A case where the effect should be absent.

**Assessment.** Sound.

**Claims affected.** C-01, C-03, D-01.

**What would close it.** Nothing needed.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 4; A-06 |
| P-2 | Uncertainties | departs | Topic 4 |
| P-3 | Component calibration | not enough detail to tell | Topic 1 |
| P-4 | Null cases | complies | Topic 5 |
| P-5 | Processing and robustness | departs | Topics 1, 2 |
| P-6 | Conclusions match results | complies | D-04, E-01 |
| P-7 | Internal consistency | complies | Topic 1 |
| P-8 | Repeats and fit choices | departs | Topics 3, 4 |
| P-9 | Choice of occupied state | departs | Topic 2 |
| P-10 | Coefficient and size test | departs | Topic 3 |
| P-11 | Logarithm branch | not enough detail to tell | Topic 1 |
| P-12 | Symmetry tested | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
