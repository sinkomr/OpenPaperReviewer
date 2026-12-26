# 05 Methods deep-dive

## Topic 1: Mid-IR field-resolved pump-probe

**What the paper does.** CEP-stable pulses from a common seed, double chopping, shot-by-shot acquisition, fixed pump–gate delay (S1). This is a sound way to obtain amplitude and phase of the reflected field.

**What standard practice requires.** Show raw E and ΔE, pulse spectra and noise.

**Assessment.** Sound design; gap in what is shown: no mid-IR traces, pulse spectrum, duration or field.

**Claims affected.** B-01, A-05

**What would close it.** Traces and pulse characterisation.

## Topic 2: Inversion to optical constants

**What the paper does.** r = r0(1 + ΔE/E) with r0 from literature FTIR; the depth model for the mid-IR case is not set out (S2).

**What standard practice requires.** A stated layered model matching the geometry, with the profile justified [C-002].

**Assessment.** Gap.

**Claims affected.** B-01, E-01, E-02

**What would close it.** The inversion written out, with a homogeneous and a graded-profile comparison.

## Topic 3: THz depth-profile reconstruction

**What the paper does.** Exponential intensity with measured δ; Δσ ∝ I^n iterated to self-consistency (S3); saturation compared by R².

**What standard practice requires.** Profiles compared in the reconstructed spectra [C-002, C-006].

**Assessment.** Iteration on n is a real improvement over a fixed linear profile. Gap: one δ for a fluence-dependent absorption, no saturation-profile spectrum, and no mention that the equilibrium δ at 19.3 THz (0.89 µm) differs from the 0.7 µm of Ref. [8] (D-05).

**Claims affected.** C-06, C-08, E-01

**What would close it.** A depth-resolved propagation with δ(local fluence) and spectra for each profile.

## Topic 4: Model fitting and uncertainty

**What the paper does.** Power-law, saturation and two-fluid fits; R² only.

**What standard practice requires.** Parameters, uncertainties and residuals.

**Assessment.** Gap: no error bar anywhere; two-fluid formula and parameters absent; visible misfit of σ2.

**Claims affected.** D-02, D-03, C-07, C-08

**What would close it.** Parameter table with covariances.

## Topic 5: Consistency across figures and source

**What the paper does.** Reviewer checks: δ and R recomputed from ε agree with Fig. 2 (after correcting the Fig. 2d axis); F_sat curves reproduce; S3 sums reproduce S2b's top point. The 16.5 THz absorbed-fluence maximum (6.48 mJ/cm²) exceeds 7.8 × (1 − 0.26) = 5.8, so its incident fluence differs from 7.8 or a different R was used. Supplement figure numbers are swapped (p. 10).

**What standard practice requires.** Stated incident fluences and matching labels.

**Assessment.** Mostly consistent; gaps as listed.

**Claims affected.** B-06, D-05, C-02

**What would close it.** State the incident fluences for each data set and fix labels.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Deposit data and analysis code.

**Assessment.** Gap.

**Claims affected.** none

**What would close it.** A repository with mid-IR and THz traces and reconstruction code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties quoted and propagated | departs | Topic 4 |
| P-3 | Controls where effect absent | not enough detail to tell | low-fluence points only; B-05 |
| P-4 | Alternatives tested in conductivity | departs | C-08, E-03 |
| P-5 | Processing described and robust | departs | Topic 2 |
| P-6 | Evidence proportionate to conclusion | departs | E-03 |
| P-7 | Values and labels agree | departs | B-06, D-01, D-05 |
| P-8 | Derived numbers recomputable | complies | δ, R, exponents reproduced; Topic 5 |
| P-9 | Repeats and samples stated | departs | one crystal implied, repeats not given |
| P-10 | Mid-IR inversion profile stated | departs | B-01 |
| P-11 | Profile dependence of spectra shown | departs | C-08 |
| P-12 | Pump bandwidth and averaging | departs | A-05, C-02 |
| P-13 | Spot sizes in fluence | not enough detail to tell | S1 gives spots, no correction stated; probe/pump ratio 0.78 |
| P-14 | Two-fluid fit quality and parameters | departs | D-02, D-03 |

## Effect on verdicts

No verdict changed.
