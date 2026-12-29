# Group F: Theory

### F-01: simulation reproduces the hardening

**Claim (verbatim).** "Many-body simulations of a three-band Hubbard model reproduce the charge-transfer hardening" (Abstract)

**Internal evidence.** Fig. 5d: the time-dependent cluster result rises with fluence to about 50 meV at 10 mJ/cm² against 72(5) meV measured (about 70%). The simulated equilibrium CT peak is at about 2.55 eV (Fig. 5b) against 2.18 eV measured. The cluster is at x = 0.5 and cannot address doping. The fluence axis of the theory cannot be checked (F-02).

**Literature.** Parameters match those of Chen et al. (ε_p − ε_d = 3.23, Ud = 8.5, Up = 4.1, tpd = 1.13, tpp = 0.49 eV; the paper uses 0.5) [C-004].

**Alternatives.** A closed four-cell cluster has no dissipation, so agreement in sign does not test whether populations produce the measured tail.

**Standard practice.** P-14: convergence with cluster size, pulse length and core-hole lifetime (Γ = 1 eV) is not shown.

**Reply from the paper.** The claim is qualitative. p. 6 prints the model and measured shifts side by side (about 50 against 72(5) meV), and the Discussion claims only "the sign and approximate magnitude". Sign and fluence trend do not depend on the unstated amplitude scale. The undisclosed conversion is judged under F-02.

**Strongest reading.** A three-band cluster gives a hardening of the same sign and fluence trend, about 70% of the measured size at 10 mJ/cm².

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,d; p. 6
- **Summary:** The model hardens the peak and follows the fluence trend; the paper states the smaller magnitude.

### F-02: "without ad hoc parameters"

**Claim (verbatim).** "Without introducing any ad hoc parameters, the model reproduces the observed trend toward stronger charge-transfer hardening at higher pump fluence." (p. 6)

**Internal evidence.** Methods give A(t) with amplitude A0 and width σ, but neither value, nor the relation between A0 and the experimental fluence (which needs refractive index, or an internal-field factor, and a pulse duration). The comparison in Fig. 5d rests on that relation.

**Literature.** Not needed.

**Alternatives.** Calculation: at 10 mJ/cm² and 40 fs the vacuum peak field is about 13 MV/cm, giving eEa/ħΩ ≈ 0.32; with an internal-field factor of 0.67 it is 0.22. The second-order shift scales as the square, so this one choice moves the prediction by about a factor of two.

**Standard practice.** P-14.

**Reply from the paper.** The parameters are taken from earlier work [C-004], and a rising trend follows for any amplitude proportional to √F. That protects the trend, not the approximate magnitude (p. 6) on which the reading that the measured hardening is primarily Floquet engineering (Methods) rests.

**Strongest reading.** The model Hamiltonian parameters are taken from earlier equilibrium work.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods, Eq. (4); Fig. 5d
- **Would settle it:** State A0 per fluence, σ, and how the field inside the film was obtained.
- **Summary:** The fluence-to-field conversion is not stated, so the absence of free choices cannot be checked.

### F-03: simulated CT exciton around 2 eV

**Check.** Fig. 5a,b put the equilibrium peak at about 2.55 eV (±0.03 eV read), 0.37 eV above the measured 2.18 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Quote the simulated value and compare it with the data.
- **Summary:** The simulated peak is at 2.55 eV.

### F-04: optical dressing leads the simulated response

**Claim (verbatim).** "Floquet theory supports optical dressing as the leading mechanism in the simulated response." (Abstract)

**Internal evidence.** Fig. 5d: the many-body Floquet shifts lie close to, slightly above, the time-dependent ones at all fluences.

**Literature.** Floquet theory for periodically driven systems is standard. Not needed further.

**Alternatives.** In a short-pulse closed-system simulation real excitation also occurs (in-gap weight in Fig. 5a); the match with a steady-state calculation on the initial-state-like Floquet branch indicates it contributes little to the peak position.

**Standard practice.** P-13: the sector cutoff M = 4 is not tested for convergence (optional at these amplitudes).

**Strongest reading.** Within the cluster model, the hardening during the pulse is accounted for by the Floquet Hamiltonian. The claim is scoped to the simulation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Two calculations agree, and the claim is limited to the model.

### F-05: second-order projection gives 70%

**Claim (verbatim).** "This projection accounts for about 70% of the many-body Floquet result" (p. 6)

**Internal evidence.** Supp. Fig. 13 shows a positive analytic curve (about 38 meV at 10 mJ/cm²). But every renormalization listed in Supp. Note 5 lowers a parameter: the pumped hoppings carry J0 < 1, Eqs. (24)–(26) lower Ud and Up, and Eqs. (21)–(23) and (27) lower ∆ (F-06). The note does not show how these give a hardening.

**Literature.** The high-frequency expansion requires ħΩ large compared with the energy scales involved, and is not expected to converge in general for many-body systems [C-005]. Here ∆/ħΩ = 3.23/1.55 = 2.1.

**Alternatives.** A positive peak shift might arise in the cluster from a combination not visible in the single-particle parameters; this review did not rerun the calculation.

**Standard practice.** P-13.

**Strongest reading.** A curve labelled analytic Floquet RIXS gives about 70% of the many-body result; that it follows from the listed formulas is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 5, Eqs. (12), (21)–(27); C-005
- **Would settle it:** Tabulate the renormalized parameters at one fluence and the resulting spectrum.
- **Summary:** The listed renormalizations point to softening, and the expansion is outside its range.

### F-06: level repulsion in the second-order expansion raises ∆

**Claim (verbatim).** "Because these secondorder processes connect the copper d and oxygen p orbitals in every Floquet sector (labeled by m), they generate an effective level repulsion between them. This dressing is primarily reflected in the charge-transfer energy" (p. 6)

**Internal evidence.** With the paper's values (tpd = 1.13, tpp = 0.5, ∆ = 3.23, Up = 4.1 eV, ħΩ = 1.55 eV) the bracket of Eq. (27) is −1.27 eV³, so ∆F < ∆: about −1.6 to −3.4 meV for eEa/ħΩ = 0.22 to 0.32. Eqs. (21) and (23) move the d level up and the p_y level down for ∆ > 0, which lowers ε_p − ε_d; with those signs the bracket would be −31.9 eV³ (−40 to −85 meV). The text says the second-order processes raise the CT energy.

**Literature.** Calculation (this review): ordinary second-order perturbation in the drive, with energy denominators ∆ ∓ ħΩ, gives ∆ increasing by 4|V|²∆/(∆² − ħ²Ω²) > 0 when ħΩ < ∆. The 1/Ω² expansion replaces this by −4|V|²∆/Ω², of opposite sign. The level repulsion that hardens ∆ therefore exists for this red-detuned pump, but the high-frequency expansion does not contain it. The expansion's validity condition is in [C-005].

**Alternatives.** None: this is a matter of the printed formulas.

**Standard practice.** P-13.

**Strongest reading.** A red-detuned drive is expected to raise the d–p splitting (single-particle estimate about +12 to +26 meV here); the paper's second-order formulas give the opposite sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supp. Note 5, Eqs. (21)–(23), (27); Methods parameters
- **Would settle it:** Replace the high-frequency picture with a red-detuned (Schrieffer–Wolff-type, denominators ∆ ∓ ħΩ) expansion, or correct the equations.
- **Summary:** The paper's own Eqs. (21)–(27) lower ∆ for its parameters.

### F-07: Eq. (27) as printed

**Check.** From Eqs. (21)–(23) the p_y − d difference is ∆ + (−8tpd²∆ − 24tpd²tpp)ΣJm²/(m²Ω²) before any Hartree term; Eq. (27) prints +24tpd²tpp. The p_x difference is ∆ − 4tpd²∆ΣJm²/(m²Ω²), so no average of p_x and p_y gives +24 either. The Hartree term 16Up tpp² is not derived.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Eqs. (21)–(23), (27)
- **Would settle it:** A corrected derivation showing which orbital defines ∆F.
- **Summary:** Sign of the tpp term disagrees with Eqs. (21)–(23).

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-05
- Registry changes made in this phase: none
