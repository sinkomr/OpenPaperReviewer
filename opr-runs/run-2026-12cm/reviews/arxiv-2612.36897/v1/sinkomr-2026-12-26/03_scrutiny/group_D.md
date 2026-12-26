# Phase 3: Group D, Energetic model

### D-01: modelling shows vacancy driving force

**Claim (verbatim).** "Energetic modeling indicates that beam-induced vacancy supersaturation supplies the driving force for accessing these metastable configurations." (Abstract; pp. 5-6)

**Internal evidence.** Both partials move toward [1̄100] under irradiation (one widening, one narrowing), which is what one sign of climb force on two partials with the same Burgers vector gives, so vacancy absorption at whichever end the beam sits is a consistent picture. The quantitative support fails at D-02 (the vacancy term) and D-07 (fit). The paper calls the model simplified, but its abstract and conclusion rest on it.

**Literature.** Ref 29 (abstract) attributes beam-driven climb in AlN to vacancies and Fermi-level lowering [C-002].

**Alternatives.** Interstitial absorption, charge-state (Fermi-level) effects, radiation-enhanced mobility; none is excluded by measurement.

**Standard practice.** Climb force from the number of defects absorbed (P-13). (P-3, P-13)

**Strongest reading.** Beam-generated point defects are a plausible, not a demonstrated, driving force for the climb.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6; Fig. 4; fig. S15
- **Would settle it:** Rewrite the model with the per-step defect count and test its prediction against independent data, such as width versus beam current.
- **Summary:** Vacancy-driven climb is physically reasonable, but the model offered does not show it: its chemical term is not derived from defect conservation and its fit is untested.

### D-02: chemical term in the energy

**Claim (verbatim).** "ΔE = γr – (Ke b2e/2π) ln(r/roe) – (Ks b2s/2π) ln(r/ros) + ΔEc + CAkB T ln(C/C0) ... When C ≫ C0, this term becomes strongly positive, providing the energy reservoir that can push the dislocation away from its equilibrium separation." (p. 5)

**Internal evidence.** As written in ΔE, CA kT ln(C/C0) holds no r, so with C and A fixed it cannot move the preferred width. The authors' reply would be that each step consumes the reservoir (p. 5), and the rmax equation spends it as the work of one step. C·A (3.5 to 4.7 nm^-1) is indeed of the same order as the vacancies a 0.368 nm step needs (N = 2 b_e Δr/Ω = 5.1 nm^-1, Ga plus N; this review's derivation). But that count is set by geometry, not by C. With N kT ln(C/C0) as the work, calibrated to 3.8 nm at 10 s, the three concentrations give 3.8, 3.9 and 4.0 nm, and even C proportional to t gives at most 4.5 nm, not 6.6. The agreement in Fig. 4C therefore comes from C multiplying the logarithm.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** A model in which C falls as r grows would give the term a width dependence; none is written.

**Standard practice.** Osmotic climb force (P-13). (P-3, P-13)

**Strongest reading.** Supersaturation can drive climb, and C·A is a plausible order of magnitude; the written expression is not derived and its C-dependence is what fits the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5 equation; S7.3; fig. S15
- **Would settle it:** Derive the work per step from atom conservation and recompute Fig. 4C.
- **Summary:** The term holds no width and is not derived; with work fixed by the vacancies a step absorbs, predicted widths barely change and Fig. 4C is not reproduced.

### D-03: climb step length

**Claim (verbatim).** "a single climb step (∆r = 2a⁄√3 ≈ 0.368 nm)" (p. 5)

**Internal evidence.** Averaged over the structure, one GaN pair per c period gives Ω/(b_e c) = 0.276 nm = √3a/2; fig. S15B gives 0.285 nm (0.148 nm² / 0.5185 nm), and two columns reproduce the core one period (0.55 nm) on (S4, fig. S6). 2a/√3 = 0.368 nm is not this average. It could be one of two unequal halves of the 5-/9-ring cycle (the other 0.184 nm, Fig. 2G), but the paper does not say so. Refitting C0 with 0.276 nm gives 3.8, 5.5 and 6.2 nm, much the same as before, so no conclusion depends on the choice.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Unequal alternating half-steps.

**Standard practice.** State the step from the structural cycle. (P-3, P-13)

**Strongest reading.** The step is a few tenths of a nanometre.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4; fig. S15B; Fig. 2G
- **Would settle it:** State the step from the structural cycle and recompute Fig. 4C.
- **Summary:** The average step implied by the paper's structures is 0.28 nm; 0.368 nm is not derived, though the fit would change little.

### D-04: equilibrium width

**Claim (verbatim).** "Both curves reach a minimum at ~1.7 nm, which is close to the initial SF width observed experimentally." (p. 5; Fig. 4B)

**Internal evidence.** r_eq = (Ke be² + Ks bs²)/(2πγ) = 69.7 eV/nm / (2π × 5.89 eV/nm²) = 1.88 nm (1.94 nm for 5.72). Fig. 4B's minimum reads about 1.9 nm at -13 eV/nm. Fig. S13, stated to use anisotropic theory with 5.89, marks 1.6 nm and reads -9.4 eV/nm. 1.7 nm is the discrete value Δr/(exp(2πγΔr/Σ) - 1) at zero supersaturation.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None.

**Standard practice.** - (P-2, P-3)

**Strongest reading.** The elastic model gives an equilibrium width of about 1.6 to 2 nm, near the observed 1.8 nm; the value depends on which SFE is taken (1.1 to 2.1 nm over table S2).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4B; main-text equation; fig. S13
- **Would settle it:** One set of parameters for Figs. 4B and S13.
- **Summary:** The equation and Fig. 4B give 1.9 nm; fig. S13 gives 1.6 nm for the same inputs.

### D-05: local energy valleys

**Claim (verbatim).** "Configurations with widths exceeding this equilibrium value are inherently metastable: they reside in local energy valleys that would remain inaccessible without the continuous injection of vacancies." (p. 5)

**Internal evidence.** Fig. 4B is convex with one minimum. Any trapping would come from the kinetics of climb (no point defects, no motion), which is not modelled.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Periodic lattice barriers, not shown.

**Standard practice.** Barrier calculation. (P-4)

**Strongest reading.** Wide ribbons can be kinetically trapped at room temperature.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4B
- **Would settle it:** Calculated barriers between successive widths.
- **Summary:** The plotted energy has a single minimum and rises monotonically beyond it; no local valleys are computed.

### D-06: anisotropic versus isotropic

**Claim (verbatim).** "Compared with the experimental results, the anisotropy theory provides a more accurate description of the structure with the lowest energy." (S6, p. 11 of the supplement; fig. S13)

**Internal evidence.** S13: 1.6 nm (anisotropic) against 2.1 nm (isotropic), observed 1.8 nm: errors 0.2 and 0.3 nm, below the ±0.4 nm width bars. Over table S2 (5.2 to 9.9 eV/nm²) the anisotropic value runs from 2.13 to 1.12 nm.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Agreement by choice of SFE.

**Standard practice.** Uncertainty on γ. (P-11)

**Strongest reading.** Both treatments give widths of the right order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S13; table S2
- **Would settle it:** Show the band from the SFE range.
- **Summary:** Anisotropic is closer to 1.8 nm for one SFE choice, but the SFE spread moves the result more than the elasticity model does.

### D-07: fitted production rate and recovery time

**Claim (verbatim).** "the fit should yield η ≈ 0.026 cm−1 and τ ≈ 7.5 s. The former shows good agreement with previous experimental results on the production rate of N-vacancies (32,33)" (p. 6; Fig. 4C)

**Internal evidence.** C0, A and T are given no value. The curves of Fig. 4C are reproduced by the printed rmax equation with γ = 5.72, Δr = 0.368, A = 0.49 nm² and C0 ≈ 7×10^16 cm^-3 (this review's back-calculation): then rmax = 3.7, 5.2, 5.8 nm at the three concentrations, against data 3.8, 4.2, 6.6 (±0.4). A ±20 % change in A moves the 30 s prediction from 4.0 to 10 nm. An equilibrium C0 at room temperature would be far smaller than 10^16 cm^-3, and with C0 ≤ 10^10 the expression diverges at all three points. So the fit is set by unstated choices. Against plateau means (3.1 nm at both 10 and 20 s, D-09) the 20 s prediction is further off; the 30 s plateau (5.75 to 6.1 nm) does agree with 5.8. The fitted concentrations, up to 9.5×10^21 cm^-3, are 22 % of all N sites.

**Literature.** Horita et al. (abstract): production rates 0.093 and 0.109 cm^-1 at 401 keV for the two N-related traps, threshold 21.8 eV [C-008]. The rate at 300 keV would be lower, but the abstract gives none, so agreement within a factor of a few is all that can be said. Look et al. (abstract) used 0.42 MeV and states no rate; full text not opened [C-007].

**Alternatives.** Any monotonic function with two free parameters can pass near three points.

**Standard practice.** More step times than parameters, stated C0 and uncertainties. (P-3, P-11)

**Strongest reading.** The fitted η is within an order of magnitude of a measured N-vacancy production rate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4C; C-007, C-008
- **Would settle it:** State C0, A, T; fit more step times or currents; give uncertainties.
- **Summary:** Three points are fitted with unstated C0 and two free parameters; curves miss two by about two error bars, and the cited rate is about four times higher.

### D-08: kinetic relation

**Claim (verbatim).** "we use a first-order kinetic relation based on nucleation-annihilation considerations: C = ηΦ(1 − e−t⁄τ), where η, production rate of vacancies; Φ = 4.97 × 1022 e ⋅ nm−2 ⋅ s−1" (p. 6)

**Internal evidence.** ηΦ has units cm^-1 × cm^-2 s^-1 = cm^-3 s^-1. dC/dt = ηΦ - C/τ gives C = ηΦτ(1 - e^(-t/τ)): 7.1, 9.0, 9.5×10^21 cm^-3 at 10, 20, 30 s, matching Fig. 4C, so the figure used the correct form. 4.97×10^22 matches the flux per cm² (5×10^8 per nm² = 5×10^22 per cm²).

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None.

**Standard practice.** - (P-3)

**Strongest reading.** The plotted concentrations follow from the corrected expression.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 4C
- **Would settle it:** Correct the equation and unit.
- **Summary:** As printed the units give a rate, not a concentration (τ is missing), and Φ is per cm², not per nm².

### D-09: maximum width versus step time

**Claim (verbatim).** "The maximum width reaches ~3.8 nm for 10 s step irradiation and ~4.2 nm for 20 s (Fig. 4C)." (p. 6; figs. S16, S17)

**Internal evidence.** Digitised: fig. S16H 30-260 s, mean 3.12, s.d. 0.40, max 3.81 nm; fig. S17H 140-420 s, mean 3.11, s.d. 0.57, max 4.32 nm. Up to 320 s the 20 s run had mean 2.79 and maximum 3.16 nm, below the 10 s run; its high values are the last frames before the probe was moved. A maximum grows with the number of frames watched.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Scatter about a common plateau; run-to-run differences between dislocations.

**Standard practice.** Plateau mean with uncertainty, repeated runs per step time. (P-9, P-10)

**Strongest reading.** Both short-step runs saturate near 3 nm, below the roughly 6 nm of the single 30 s run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: figs. S16H, S17H
- **Would settle it:** Several runs per step time of equal length, reporting plateau means.
- **Summary:** The maxima occur, but plateau means of 10 s and 20 s runs do not differ (3.1±0.4 and 3.1±0.6 nm), so no step-time dependence is shown between them.

### D-10: two SFE values

**Claim (verbatim).** "two values were selected for the SF energy: 5.89 eV⋅nm–2, obtained from density functional theory (DFT) calculations on periodic supercells, and 5.72 eV⋅nm–2, estimated from the DFT energy-area slope for supercell-cluster models" (p. 5)

**Internal evidence.** The cluster energy contains the term -(Σ/2π) ln r, so dE/dr = γ - Σ/(2πr). At the 1.7-2.9 nm widths of n = 6 to 10 the second term is about 4 to 7 eV/nm²; the paper's own elasticity model would make 5.72 correspond to γ of order 10, or the model and the clusters disagree. S7.4 notes that elastic interaction may contribute, then uses the slope as γ, where the interaction is added again. S7.4 gives 5.72, the fig. S15 caption 5.73.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Finite cluster and fixed boundary may screen the elastic term.

**Standard practice.** Separate the interaction term before quoting γ. (P-3)

**Strongest reading.** 5.89 eV/nm² is a periodic-cell DFT fault energy within the literature range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S7.4; fig. S15
- **Would settle it:** Fit the cluster energies to γA plus the logarithmic term.
- **Summary:** The periodic value is a fault energy; the cluster slope includes the partials' elastic interaction and is not an independent fault energy.

### D-11: MD simulations

**Claim (verbatim).** "By combining an analytical model based on anisotropic elasticity with DFT calculations and MD simulations, we elucidate the energetic landscape of this irradiation-driven process" (p. 7, conclusion)

**Internal evidence.** S7.1: 'subjected to energy minimization using LAMMPS'. Fig. S14 shows structures only. Methods also give |b| = 1/2|a + c| for these dislocations, half the full mixed Burgers vector.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None.

**Standard practice.** - (P-2)

**Strongest reading.** Analytical and DFT calculations were done; structures were relaxed with a potential.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Materials and Methods; S7.1; fig. S14
- **Would settle it:** Report the MD runs or remove the mention.
- **Summary:** No molecular dynamics is reported: the atomistic step is static energy minimisation, and no energies from it are given.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-07, D-09
- Registry changes made in this phase: none
