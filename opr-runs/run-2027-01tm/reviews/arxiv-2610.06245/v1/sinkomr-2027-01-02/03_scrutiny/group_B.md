# Group B: exceptional point

### B-01: condition for coalescence

**Claim (verbatim).** "as one directional effective coupling approaches zero while the reverse coupling remains finite, the complex eigenvalues and corresponding eigenvectors coalesce" (Sec. III)

**Internal evidence.** In Eq. S1 the matrix is [[a, G12], [G21, b]] with a = ω_LC − iκ_LC/2 and b = ω_EMP − iκ_EMP/2. Setting G12 = 0 leaves a triangular matrix with eigenvalues a and b. These coincide, and the matrix is defective, only if also a = b, that is equal frequencies and equal decay rates. With a ≠ b it has two distinct eigenvalues and two independent eigenvectors. The paper's own estimates are Δf_LC = 22.9 MHz and Δf_EMP = 42.3 MHz at 550 MHz (Table I), so a ≠ b even at zero detuning.

**Literature.** An exceptional point is where eigenvalues coalesce and the matrix becomes defective [C-003]. Ref. 23 reaches one in a pair of identical resonators [C-006].

**Alternatives.** The authors could say equal diagonals are implied: Sec. I speaks of varying resonance frequencies and dissipation rates. Neither passage states equality, and Table I gives unequal linewidths.

**Scope.** This is a statement about the model.

**Standard practice.** State both conditions (P-18).

**Strongest reading.** A vanishing one-way coupling gives an exceptional point when the two diagonal elements are equal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. S1, Table I
- **Would settle it:** Show that ω_LC − iκ_LC/2 = ω_EMP − iκ_EMP/2 at the operating point.
- **Summary:** One coupling going to zero does not coalesce modes whose complex frequencies differ.

### B-02: 642.3 MHz is near an exceptional point

**Claim (verbatim).** "Near 642.3 MHz, |S32| exhibits a pronounced suppression and a correspondingly strong nonreciprocal response, indicating operation in the regime where the directional coupling is strongly modified and the system approaches the EP." (Sec. III)

**Internal evidence.** The only evidence is a deep minimum of |S32|. No effective Hamiltonian is extracted, no G12 or G21 value is given, no eigenvalue or eigenvector is shown to approach another, and no phase winding or branch-switching is shown. The paper itself says the avoided crossing "does not by itself signify an exceptional point". Its own fit (Fig. 3, Eq. 2) gives two real branches never closer than 2 g f = 79 MHz, and about 96 MHz apart at −68 dBm (from α = 0.003694 GHz/dBm, P − P0 = 14.8 dB: sqrt(54.7² + 79.3²) = 96). That is about twice the larger linewidth (46 to 50 MHz at 600 to 650 MHz, Table I and Q = 13). Even if G12 vanished at this power, the eigenvalues would be the uncoupled ones, whose fitted detuning is 55 MHz and whose linewidths differ. Eq. S2 drops the decay terms, so the fit cannot locate an exceptional point in any case (P-20). An exceptional point is a point in parameter space, not a probe frequency.

**Literature.** Definition: eigenvalues coalesce and the matrix becomes defective [C-003]. Ref. 5, on which the device description rests, says strong suppression "could in principle" drive the reduced system towards one and claims consistency with asymmetric coupling, not a demonstrated exceptional point [C-001].

The authors might reply that "approaches" is only directional, but the paper gives no distance to an exceptional point, and its fitted splitting is larger at −68 dBm than at −82 dBm.

**Alternatives.** A transmission zero from destructive interference between the plasmon path and the parasitic capacitive path, which the paper itself invokes (Sec. III) and Ref. 5 describes: nothing excludes it, and it needs no eigenvalue degeneracy.

**Standard practice.** Locate the exceptional point from extracted eigenvalues as a function of two parameters, showing coalescence (P-9, P-18).

**Strongest reading.** At 642.3 MHz the 2 → 3 transmission has a deep interference-type minimum with large nonreciprocity.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3, Eq. 2, Supp. II and Table I; C-003
- **Would settle it:** Eigenvalues of a complex fit to S31 and S32, tracked in power and temperature, showing them coalesce.
- **Summary:** The paper's own fit keeps the two modes 79 MHz or more apart; only a transmission minimum is shown.

### B-03: 551.5 MHz is farther from the exceptional point

**Claim (verbatim).** "the response at 551.5 MHz provides a reference farther from the EP." (Sec. III)

**Internal evidence.** In the paper's model 551.5 and 642.3 MHz are the lower and upper branch of the same two-mode system at the same operating point (Fig. 3). Closeness to an exceptional point is set by the system's parameters, which are the same for both probe frequencies in one sweep. No distance measure is given. What does differ is the depth of the two |S32| notches: about −20 dB against about −45 dB at low pump power (Figs. 4, 5).

**Literature.** As for B-02 [C-003].

**Alternatives.** The two features differ in notch depth, which alone changes how far |S32| can move on a dB scale (see E-02, E-03).

**Standard practice.** A control differs from the test case only in the quantity under study, here the distance to the exceptional point at a fixed feature (P-7).

**Strongest reading.** 551.5 MHz is a second, shallower nonreciprocal notch. It is not a control for exceptional-point proximity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 5
- **Would settle it:** The same feature measured at parameter settings nearer to and farther from a located exceptional point.
- **Summary:** Both probe frequencies belong to one operating point and differ mainly in notch depth.

## Group B summary

- Verdicts: 0 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
