# Phase 5: Methods

## Topic 1: Rate extraction under injection

**What the paper does.** Two preparations, joint two-level fit over 0-16 µs for Γ↓, Γ↑ and two initial populations; interleaved sequences with and without injection; difference of rates (Sec. III B).

**What standard practice requires.** A fit window short against the recovery of the injected QPs and controls with injection absent.

**Assessment.** Sound for Γ↓: recovery takes milliseconds (Fig. 8), the background does not depend on injector bias (Fig. 3), and subtraction removes the flux-local jumps. Γ↑ is affected by population outside the two levels (Topic 3). Error bars are not defined and the number of repetitions behind Figs. 3 and 4 is not stated.

**Claims affected.** A-02, B-01 to B-07.

**What would close it.** Define the error bars and repetitions.

## Topic 2: Model, inputs and fits

**What the paper does.** Eqs. (1)-(4); δΔ from thickness and a weak 0→2 feature; Tqp from a transmon; x_qp fitted (Sec. IV).

**What standard practice requires.** Uncertainties on fixed inputs, their effect on fitted values, and goodness of fit for competing models. Inputs follow the theory of [C-001] and [C-002].

**Assessment.** Gap: the implementation is correct as far as it was reproduced, but no uncertainty, sensitivity or goodness of fit is given.

Independent reproduction made for this review: fluxonium Hamiltonian Eq. (1) on a phase grid (−9π to 9π, 901 points); Eq. (3) by Gauss quadrature with E = E_threshold + t²; Eq. (4) distribution; low gap 45.3 GHz; data taken from the vector paths of Fig. 4(c) (89 points per trace); weighted least squares with the plotted bars. It returns f01 = 1.389 and 0.276 GHz at 0 and 0.5 Φ0, the 3.9 ratio (3.82), x_qp (3.5×10⁻⁶), the ratio 1.20 and Table III's Q1 simplified values.

| Model fitted to ΔΓ↓ | Free parameters | Reduced χ² | rms (ms⁻¹) | x_array/x_small |
|---|---|---|---|---|
| δΔ = 1.72 GHz, kTqp/h = 1.2 GHz | 1 | 4.7 | 2.3 | 1 (fixed) |
| same | 2 | 4.4 | 2.2 | 1.20 |
| δΔ = 0, kTqp/h = 1.2 GHz | 2 | 2.1 | 1.5 | 0.16 |
| simplified Eq. (H1) | 2 | 2.1 | 1.5 | 0.20 |
| δΔ = 0, equal densities | 1 | 33 | 5.9 | 1 (fixed) |

| Input changed (two-density fit) | x_array/x_small |
|---|---|
| kTqp/h = 0.9, 1.0, 1.4, 1.5 GHz | 2.2, 1.7, 0.94, 0.85 |
| δΔ = 1.5, 1.6, 1.8, 1.9 GHz | 1.7, 1.4, 1.1, 1.0 |

Reading: the data exclude equal densities with no asymmetry, but not asymmetry-free unequal densities. The choice between the two rests on the independent evidence for δΔ and for warm QPs.

**Claims affected.** D-01 to D-04, E-01 to E-03.

**What would close it.** Publish the two-parameter fit, residuals and an uncertainty budget.

## Topic 3: Three and more levels

**What the paper does.** Three-preparation fit (App. J), simulated rates and dispersive shifts up to |6⟩ (Figs. 13, 14).

**What standard practice requires.** A leakage budget compared with the anomaly it is meant to explain.

**Assessment.** The three-level check on Q1 is a real strength and supports the 0↔1 rates. Gaps: Γ20 and Γ21 are dropped although the window is 2.3 level-2 lifetimes (Γ02 biased about twofold); no quantitative leakage budget; at half flux the model leaks about 2 ms⁻¹ into unresolved states against an excess of about 8 ms⁻¹ over the model (on the flanks the leakage is larger and does give an inversion); the model's 0→2 rate (about 12 ms⁻¹) is far above the measured one.

**Claims affected.** F-01 to F-06, C-04.

**What would close it.** Full fit including Γ2x, assignment matrix, readout resolving |3⟩ and |4⟩.

## Topic 4: Temperatures, bounds and tables

**What the paper does.** Quotes Tq (Sec. III C) and density bounds (Table I).

**What standard practice requires.** The numbers follow from the plotted data.

**Assessment.** Gap: Tq does not follow from Figs. 3 and 4 (A-06); the array bound in Table I rests on a competing-loss model that is not described for this qubit, so it cannot be checked (G-02).

**Claims affected.** A-06, G-02.

**What would close it.** State the inputs.

## Topic 5: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis code or an equivalent description.

**Assessment.** Gap. The model is described well enough to re-implement, which was done here; raw data are not available.

**Claims affected.** none directly.

**What would close it.** Deposit the rates and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties on quantities | departs | Topics 1, 2 |
| P-3 | Calibration of bias, readout | not enough detail to tell | Sec. III C mentions Vinj calibration only |
| P-4 | Control without the effect | complies | A-02, A-03 |
| P-5 | Alternatives tested | departs | E-01, F-02 |
| P-6 | Processing described | complies | Topic 1 |
| P-7 | Robustness to fit choices | departs | D-04, F-05 |
| P-8 | Conclusions matched to results | departs | E-01, E-03 |
| P-9 | Independent lines of evidence | complies | C-03, C-04, D-02 |
| P-10 | Values recomputable | departs | A-06, G-02 |
| P-11 | Figures show what is said | departs | F-01 |
| P-12 | Repetitions, scatter | not enough detail to tell | Topic 1 |
| P-13 | Selection disclosed | complies | Sec. III states Q1 only; others in App. H, I |
| P-14 | Inputs independent, sensitivity | departs | Topic 2 |
| P-15 | Both coherence and array terms | complies | A-07, A-08 |
| P-16 | No recovery within window | complies | A-05 |
| P-17 | Leakage quantified | departs | F-02, F-06 |

## Effect on verdicts

No verdict changed.
