# Group C: The EFS-KZ model

I reproduced the model from Suppl. S1-S2 (log-normal f with ⟨ln L⟩ and σ_ln L as given, ν = 0.672, z = 2, ξ̄0 = 1, τ0/Tc = 1, Eq. S7 for ξ̃ and Eq. S9 for the freeze-out). The result matches Fig. 1c in shape: n is flat (local slope below 0.01) for log10 R̄ ≤ −1, the local exponent (the log-log slope over one decade centred on the point) is 0.12 at −0.5, 0.36 at 0, 0.55 at 0.5 and 0.60 at 1, and the bulk exponent is 0.573; the instantaneous slopes are 0.07, 0.39, 0.58 and 0.61. Phase 7 recomputed these independently and obtained the same values. The calculation is a reviewer's check (scratch code in the work folder, not published).

### C-01: The EFS-KZ extension (headline)

**Claim (verbatim).** "Here we establish an ensemble-finite-size extension of the KZM that describes critical dynamics in collections of independent finite subsystems with distributed sizes." (Abstract)

**Internal evidence.** Eq. (2) is a sharp cutoff ξ = min(ξ∞, L), Eq. (3) averages ξ over f(L), and Eq. (5) solves one freeze-out condition with τ̃ = ξ̃^z. Three steps are assumptions: the sharp truncation (motivated by a mean-field Ginzburg-Pitaevskii calculation which, the paper says, "does not capture the critical fluctuations of the 3D XY universality class"); the effective-medium use of one ξ̃ and one freeze-out time for the whole ensemble; and τ̃ = ξ̃^z. The text says each subsystem has "independent KZ dynamics", but in Eq. (5) the grains share one θf. I computed the alternative in which each grain freezes out on its own and the densities are averaged: the crossover shifts by about half a decade in R̄ (local slope at log10 R̄ = 0: 0.18 instead of 0.36; at 0.5: 0.38 instead of 0.55), with the same shape. No comparison with an independent simulation, with the exact finite-size scaling of [9, 10] or with an isolated single grain is shown.

**Literature.** Refs. [9, 10, 33, 34] concern finite-size scaling of one confined system; [36] (1958) was not opened [C-005, unverified]. Ref. [23] supplies the freeze-out formulation [C-001].

**Alternatives.** Standard finite-size scaling would give a crossover function with exponents, not a sharp cutoff; a lower density from annihilation would also flatten n(R) (see group E).

**Standard practice.** A model offered as an extension is tested against numerical simulation of the same quench (P-8, P-14).

**Strongest reading.** The paper introduces a phenomenological effective-medium ansatz that gives a smooth crossover from a saturated regime to the bulk KZ exponent; it is not derived or numerically validated, and "establish" is not met.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2)-(5), pp. 2-3; Suppl. S1B Eqs. S5-S8, p. 10; Suppl. S3A p. 13; C-005
- **Would settle it:** a numerical quench of a grain-structured XY or time-dependent Ginzburg-Landau model, compared with Eq. (5) and with the per-grain average.
- **Summary:** a phenomenological ansatz, not an established extension; its averaging step contradicts "independent" subsystems.

### C-02: Systematic reduction of the apparent exponent

**Claim (verbatim).** "This ensemble treatment predicts a systematic reduction of the apparent scaling exponent, µeff < µbulk , with the degree of renormalization determined by the distribution of subsystem sizes." (p. 2)

**Internal evidence.** In the model the local exponent goes from 0 to 0.573 across about two decades of R̄ (my reproduction, above). That µeff < µbulk follows from any saturation of ξ. The effective exponent over a finite window depends on the width of f(L) and equally on where the window sits relative to the crossover, which is set by ξ̄0 = ξ0/L̄ and τ0 (the crossover is at R̄* ∝ (ξ0/L̄)^((1+zν)/ν)).

**Literature.** None needed.

**Alternatives.** Not applicable (a model statement).

**Standard practice.** State all parameters that fix the effective exponent (P-27).

**Strongest reading.** Within the model µeff < µbulk over the crossover; the value depends on the size distribution and on ξ0, τ0 and the window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c, p. 3; Suppl. S1C-S2, pp. 10-11
- **Would settle it:** the effective exponent as a function of ξ0/L̄ and the window, stated alongside f(L).
- **Summary:** a reduction is built in; "determined by the distribution of subsystem sizes" omits the window and ξ0.

### C-03: Insensitivity to the sharpness of the cutoff

**Claim (verbatim).** "rendering the predicted scaling insensitive to whether the crossover at an individual grain is perfectly sharp" (p. 3; the sentence continues on p. 4 with "or smoothly rounded over a length scale small compared with the width of f (L)")

**Internal evidence.** Asserted. I tested rounded cutoffs ξL = (ξ∞^-p + L^-p)^(-1/p) with p = 8, 4, 2: the local exponent at log10 R̄ = 0 is 0.36 for the sharp cutoff and for all three; at log10 R̄ = −0.5 it is 0.12 (sharp), 0.13, 0.16, 0.22 (p = 2), and at 0.5 it is 0.55 (sharp), 0.54, 0.51, 0.47 (p = 2); Phase 7 reproduced all these values. The claim is plausible within the model for moderate rounding, but it is not shown in the paper.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** A robustness claim is normally shown by a calculation (P-11).

**Strongest reading.** A plausible robustness property that the reviewer's check supports at the centre of the crossover and for p ≥ 4 elsewhere, that is weaker for p = 2 away from the centre, and that the paper does not demonstrate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, no calculation shown
- **Would settle it:** the model curve recomputed with a rounded cutoff, shown in the supplement.
- **Summary:** asserted; a reviewer's check with rounded cutoffs agrees at the centre of the crossover.

### C-04: Negligible finite-size shift of Tc

**Claim (verbatim).** "the finite-size shift of the critical temperature is negligible (∆Tc < 10−6 K; Supplementary Sec. S3 B)" (p. 4)

**Internal evidence.** Eq. S17 gives 7.8 × 10^-7 K for Ls = 30 µm (30 × 10^4 Å). The formula scales as 1/Ls²: numerator π² × 18.9 eV × 1429 K = 2.67 × 10^5 eV K, denominator 3.8 eV Å^-2 × Ls². For Ls = 14.9 µm (the mean grain size): 2.67e5/(3.8 × (1.49e5)²) = 3.2 × 10^-6 K. For Ls = 1 µm (1e4 Å): 2.67e5/(3.8 × 1e8) = 7.0 × 10^-4 K. The stated bound "< 10^-6 K for Ls ≥ 1 µm" holds only for Ls above about 27 µm. It is the mean-field Ginzburg-Pitaevskii result, not the 3D XY shift ΔTc/Tc ∝ L^(-1/ν).

**Literature.** [36] was not opened [C-005].

**Alternatives.** None.

**Standard practice.** Recompute numbers from the stated formula (P-17).

**Strongest reading.** The shift is a few µK at the mean grain size and below about 1 mK for grains above 1 µm; that is small against the quench but not below 10^-6 K. Whether it is negligible depends on the freeze-out offset θf·Tc, which the paper does not give. With the DFT ξ0 = 1.41 Å of [31] (Table I; C-002) and a 5 µm length it is 0.24 mK, above the shift for grains larger than about 1.7 µm (nearly all grains). With the 0.06 Å fitted in [23] it is 2.2 µK, comparable with the 3.2 µK at the mean grain size, so negligibility is not established for that calibration. The effect on the exponent is not quantified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Suppl. Eq. S17 and Eq. S22, pp. 11 and 13; C-001; C-002
- **Would settle it:** the stated bound corrected to the formula, and the shift expressed relative to the freeze-out offset θf Tc.
- **Summary:** the printed formula gives 3 µK at the mean grain size and 0.7 mK at 1 µm, not below 1 µK; whether that is negligible depends on ξ0.

### C-05: Dynamical scaling unaffected by truncation

**Claim (verbatim).** "We therefore assume that the dynamical scaling form is left unaffected by the length truncation" (Suppl. S1B, p. 10)

**Internal evidence.** An assumption: τ̃ = ξ̃^z, with the ensemble-averaged length (Eq. S8). In a grain of size L with ξ truncated to L one would write τ_L ∝ ξ_L^z; the paper uses the ensemble ξ̃ in all grains (see C-01). Not tested.

**Literature.** Ref. [24] (finite-size scaling of the Glauber model, a one-dimensional kinetic Ising model) was not opened [C-004, unverified]; whether it covers an XY system in three dimensions cannot be judged here.

**Alternatives.** Per-grain relaxation times, which change where the crossover lies (C-01).

**Standard practice.** Stated assumptions tested or bounded (P-27).

**Strongest reading.** An untested modelling assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Suppl. S1B, Eq. S8, p. 10; C-004
- **Would settle it:** the per-grain version of the calculation, or a numerical quench of one confined grain.
- **Summary:** an assumption; cited source not opened.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
