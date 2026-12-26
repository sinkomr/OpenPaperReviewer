# Phase 3: Group D, Phase-fluctuation analysis

### D-01: linearity as hallmark of thermal phase fluctuations

**Claim (verbatim).** "varies linearly over a wide temperature range—a hallmark of thermal phase fluctuations" (Abstract)

**Internal evidence.** Eq. (3) is the first term of a small-fluctuation (spin-wave) expansion. With ⟨Δθ²⟩ = k_BT/J_s and J_s/k_B = 0.5 K, ⟨Δθ²⟩ = 2.4 rad² at 1.2 K, 4.2 rad² at 2.1 K and 5.6 rad² at 2.8 K, and the depletion ⟨Δθ²⟩/6 runs from 40 % to 93 %. The expansion is not controlled there. The fitted line reaches zero at 6J_s/k_B = 3.0 K, which is simply where the data vanish.

Second, a phase-only model has its own transition. On a simple cubic lattice with coupling J the 3D XY model orders at k_BT = J/0.45417 = 2.20 J [C-001]. For J = J_s = 0.5 K that is 1.1 K, below most of the fitted window, yet the film stays superconducting to 3 K. Quantum fluctuations would lower it further.

**Literature.** Mondal et al. saw similar linear behaviour in disordered NbN and found that classical phase fluctuations alone could not explain it, because the estimated quantum-to-classical crossover (about 75 K) lay far above the measured range; they invoked dissipation to lower it [C-002].

**Alternatives.** (i) Temperature dependence of each junction coupling, E_J(T), from Δ(T) and quasiparticles: the paper’s own I′_c(T) falls from 1.35 mA (0.45 K) to 1.08, 0.71, 0.28 mA at 1.5, 2.1, 2.6 K, ratios 0.80, 0.53, 0.21, against n_s ratios 0.66, 0.39, 0.18. This is of the same order; I′_c is itself lowered by phase slips, so it is a lead, not a proof. (ii) A distribution of local gaps or junction T_c. (iii) Percolation of a diluted network. Nothing in the paper excludes these.

**Standard practice.** A valid-regime check, an alternative model and a second sample showing the behaviour (P-3, P-11, P-7).

**Strongest reading.** n_s(T) is approximately linear between 1.2 and 2.8 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: eq. (3), Fig. 3(c), p. 6; C-001; C-002
- **Would settle it:** Show a phase-only calculation (Monte Carlo) with couplings fixed by λ(0) and grain size that reproduces n_s(T) and T_c together.
- **Summary:** Eq. (3) is used far outside small fluctuations and the fitted J_s is incompatible with a 3 K transition.

### D-02: fitted J_s and n_s0

**Claim (verbatim).** "we obtain Js/kB ~ 0.5 K and ns0 = 4.8 × 1023 m−3" (p. 6)

**Internal evidence.** Refit of digitized data gives n_s^0 = 4.4 to 5.2×10²³ m⁻³ and J_s/k_B = 0.47 to 0.51 K over different windows, so the numbers follow from the plot. Their meaning as a bare density and a stiffness rests on D-01.

**Literature.** See [C-001].

**Alternatives.** The slope may measure dE_J/dT or a distribution of couplings.

**Standard practice.** No uncertainty or window dependence is given.

**Strongest reading.** The empirical slope corresponds to 0.5 K if read through eq. (3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p. 6, Fig. 3(c); C-001
- **Would settle it:** Fit with a model valid at large fluctuations, with J fixed independently.
- **Summary:** The fit is reproducible, but the coefficient is not established as a stiffness.

### D-03: cutoff length 6.1 nm

**Claim (verbatim).** "this gives, a ≈ 6.1 nm. This is of the same order of magnitude as the coherence length" (p. 6)

**Internal evidence.** a is computed as J_s/ρ_s with J_s from the fit, so agreement in order of magnitude with ξ is the only check. ρ_s = ħ²/(4µ0e²λ²) = 1.11×10⁻¹⁵ J/m, or ρ_s/k_B = 8.1×10⁷ K/m at λ = 8.8 µm. Hence a = 0.5 K / 8.1×10⁷ K/m = 6.2 nm (agrees). But the paper’s model is a network of junctions between grains of 50 to 500 nm. The phase is then roughly uniform over a grain and the cutoff is the grain spacing d: J = ρ_s d = 4, 8 and 16 K for d = 50, 100, 200 nm. With J = 4 to 16 K, T/(6J) at 2.5 K is 10 % to 3 %, against an observed depletion of 1 − 0.81/3.65 = 78 %, and 2.20 J is 9 to 35 K.

**Literature.** Mondal et al. set a ≈ ξ for a homogeneous disordered film [C-002], which is not the granular case.

**Alternatives.** Phase fluctuations inside grains would need intragrain stiffness, not the macroscopic one.

**Standard practice.** The cutoff should be independent of the fit (P-12).

**Strongest reading.** A length of 6 nm follows if J_s = 0.5 K is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eq. (2), p. 4 grain sizes, p. 3 network description; C-001
- **Would settle it:** Fix a from the structure and test whether λ(0) and the slope then agree.
- **Summary:** a is solved for from the fit, and is 8 to 80 times smaller than the grains that define the junctions.

### D-04: coherence length

**Check.** ξ = (Φ0/2πH_c2)^½ = (2.07×10⁻¹⁵ / (2π × 4.1 T))^½ = 9.0 nm. H_c2 uses a 90 % resistive criterion, stated in the supplement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Summary:** Arithmetic matches H_c2 = 41 kOe.

### D-05: stiffness 0.5-0.8 K

**Claim (verbatim).** "Both the large low-temperature penetration depth, λ0 ≈ 8.8 μm, and the slope of the linear ns variation in the thermal regime reveal a remarkably low superfluid stiffness in the range of 0.5–0.8 K" (Abstract)

**Internal evidence.** λ(0) fixes ρ_s = 8×10⁷ K/m, not an energy. An energy needs a length a, which the text obtains from the slope (D-03), so the two are not independent. The value 0.8 K appears only in the abstract; a = ξ = 8.9 nm would give 0.72 K and a = 10 nm 0.81 K, but the text does not say.

**Literature.** No source needed.

**Alternatives.** With a set by the grains, λ(0) gives 4 to 16 K.

**Standard practice.** One cutoff, stated, and independent estimates (P-12).

**Strongest reading.** The macroscopic superfluid stiffness per unit length is low, ρ_s/k_B ≈ 8×10⁷ K/m.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: eq. (2), p. 6; paper: p. 4 grain sizes
- **Would settle it:** State the cutoff used for each number and derive the two estimates independently.
- **Summary:** λ shows a small stiffness per unit length; the kelvin values depend on a cutoff taken from the other estimate.

### D-06: T² predicted from dissipative quantum fluctuations

**Claim (verbatim).** "The T2 at low temperatures has been predicted from quantum fluctuations, when there are low energy sub-gap dissipative modes in the superconductor" (p. 6)

**Internal evidence.** Cited only.

**Literature.** Benfatto et al. find that dissipative phase fluctuations alone give a T² stiffness reduction, in a d-wave cuprate model [C-003]. Khvalyuk et al. find δΘ ∝ T^b with b ≈ 1.6 to 3 from a broad distribution of the order parameter and low-energy collective excitations in a disordered pseudogapped superconductor [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State the regime of each source.

**Strongest reading.** Theory allows a T² form when there is low-energy dissipation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** Separate the two sources: [16] gives T² for d-wave with dissipation; [39] gives T^b, b ≈ 1.6 to 3, from a spread of local gaps.
- **Summary:** One source supports it for d-wave cuprates; the other finds a disorder-dependent power from inhomogeneity.

### D-07: T² regime is quantum phase fluctuations

**Claim (verbatim).** "the low-temperature T2 dependence reflects the quantum-fluctuation regime in the presence of sub-gap dissipative modes" (Fig. 3 caption, p. 12)

**Internal evidence.** The only evidence is the functional form. δ⁻² in Fig. 3(b) is indistinguishable from zero below 2.3 K at 30 kHz, so dissipative modes are not observed.

**Literature.** [C-003] gives the mechanism for d-wave; [C-004] gets similar power laws from gap inhomogeneity; Swanson et al. find enhanced low-frequency absorption in simulations of a disordered 2D quantum XY (junction-array) model [C-005].

**Alternatives.** A spread of small gaps or weak junctions; low-energy states in weak links; ordinary crossover of E_J(T). Oripov et al. fit BDD λ(T) with a gapped s-wave form [C-008].

**Standard practice.** Independent evidence for the mechanism (P-5).

**Strongest reading.** n_s follows 1 − BT² between 0.33 and 1.1 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 3(b); C-003; C-004; C-008
- **Would settle it:** Measure sub-gap dissipation at low T and test whether B scales with it; extend data below 0.3 K.
- **Summary:** A T² fit over 0.33 to 1.1 K does not identify its cause; no sub-gap dissipation is measured.

### D-08: size of quantum suppression

**Claim (verbatim).** "the extent of suppression of superfluid density from quantum fluctuations is obtained from the ratio nq0s / n0s ∼ 0.77" (p. 6)

**Internal evidence.** 3.74/4.8 = 0.78 from refitting (paper 0.77). The numerator and denominator are extrapolations of two different fits to T = 0.

**Literature.** None.

**Alternatives.** The linear-fit intercept is not a physical density if eq. (3) does not apply.

**Standard practice.** Uncertainty on both intercepts.

**Strongest reading.** The two extrapolations differ by about 23 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, D-07
- **Basis:** paper: p. 6, Fig. 3(c)
- **Would settle it:** An independent measure of the unrenormalized density.
- **Summary:** The ratio of two intercepts is right; calling it quantum suppression depends on the two interpretations.

### D-09: consistency estimate 0.82

**Claim (verbatim).** "we obtain Ec/kB = 2.42 K , giving nq0s / n0s = 0.82. This is remarkably close to the experimental value" (p. 6)

**Internal evidence.** E_c = (k_B T^cross)²/J_s = 1.1²/0.5 = 2.42 K; 1 − (1/12)√(2.42/0.5) = 0.817. This reduces to 1 − T^cross/(12J_s/k_B). T^cross is read from the same n_s(T), and T^cross ≈ √(E_cJ_s) is an order-of-magnitude relation: a factor of 2 either way in T^cross moves the estimate from 0.91 to 0.63. Here √(E_c/J_s)/2 = ⟨Δθ²⟩ = 1.1 rad².

**Literature.** Relations as used by Mondal et al. with an independently estimated E_c [C-002].

**Alternatives.** Agreement by chance.

**Standard practice.** Independent inputs and an uncertainty.

**Strongest reading.** The numbers are mutually compatible at order of magnitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Obtain E_c from grain capacitance, or T^cross from a measurement other than the same n_s(T).
- **Summary:** Both inputs come from the same curve and the relations carry unknown factors, so it is a weak test.

### D-10: direction of the dissipative correction

**Claim (verbatim).** "The slightly larger value of the theoretical estimate is in fact consistent with the fact that low energy dissipative modes which give rise to the T2 dependence of ns, also makes quantum phase fluctuations somewhat less effective" (p. 6)

**Internal evidence.** The estimate 0.82 predicts 18 % suppression without dissipation; the measured 0.77 is 23 %. If dissipation weakens quantum fluctuations, the prediction with dissipation is a suppression below 18 % (ratio above 0.82), which moves away from the data.

**Literature.** Benfatto et al.: dissipation reduces the zero-point fluctuations [C-003].

**Alternatives.** The 0.05 gap is within the uncertainty of the estimate (D-09), so no tension need be explained; but the stated argument has the wrong sign.

**Standard practice.** Not applicable.

**Strongest reading.** The two numbers differ by less than the estimate’s uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 (0.82 against 0.77); C-003
- **Would settle it:** Correct the sentence: a non-dissipative estimate should lie below the measured ratio.
- **Summary:** Less suppression would raise the ratio above 0.82, away from 0.77.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05, D-07
- Registry changes made in this phase: none
