# Group C: magnetic bias and compensation

### C-01: the field shifts the balance point

**Claim (verbatim).** "A finite magnetic field breaks this symmetry and shifts the balance point... The direction and magnitude of the shift depend on the sign and strength of the field" (p. 3)

**Internal evidence.** Zero crossings of ⟨ρc⟩ extracted for this review from Fig. 3b (±0.005): −0.087, −0.036, −0.001, +0.017, +0.042 at B = +0.75, +0.50, 0, −0.50, −0.75 T (±0.005 up to 0.5 T; about ±0.015 at 0.75 T, where the balance point moves with power). Monotonic and odd in sign; Fig. 2a agrees. The magnitudes are not odd: |+0.75 T| is about 1.7 to 2 times |−0.75 T|. The paper does not comment.

**Literature.** A field-induced shift of the selection probability is predicted in [C-003].

**Alternatives.** Drift of the ellipticity zero with field (for example polarization optics or birefringence in the field) could add an offset; the zero at B = 0 and the sign reversal argue that it is not the whole effect. The asymmetry is unexplained.

**Standard practice.** Balance points with uncertainties and a repeat after field reversal (P-3, P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** maps show a monotonic, sign-reversing shift

### C-02: why a negative ellipticity balances a positive field

**Claim (verbatim).** "Since g < 0, a positive field lowers the σ+ exciton energy and favors the σ+ reservoir population, so a pump with a small negative ρcpump is needed to restore the balance." (p. 3)

**Internal evidence.** The sign agrees with the data (C-01). Size: the equilibrium reservoir imbalance from the paper's own ξ at 9 K is tanh(gμB B/2kT) = tanh(1.19×10⁻⁵ eV / 1.55×10⁻³ eV) = 0.0077 at 0.75 T, against a compensating pump ellipticity of 0.087. The two match only if about 9% of the pump ellipticity survives as reservoir imbalance, which is not measured (P-26).

**Literature.** [C-003] attributes a shift of the selection probability to the field acting on the condensate itself, toward the spin aligned with the interaction-induced field. With repulsive same-spin interaction that is, in its convention, the higher Zeeman level, so this direct bias would act against the reservoir bias invoked here.

**Alternatives.** A Zeeman bias of the condensate states at formation, whose sign depends on the condensate's own splitting; not excluded.

**Standard practice.** A measured reservoir imbalance, or the transfer factor from ρc^pump to m (P-8).

**Strongest reading.** A positive field favours σ+ and a σ− component in the pump offsets it; the share of the reservoir in the field's bias is not determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3b, model section
- **Would settle it:** a measurement of reservoir circular polarization against field and pump ellipticity
- **Summary:** direction agrees; the reservoir route is not measured

### C-03: ellipticity restores balanced selection

**Claim (verbatim).** "an elliptically polarized pump restores balanced spin selection" (p. 2)

**Internal evidence.** Fig. 3a shows dip values up to about 0.2 (near-equal weights) at finite ellipticity for each field up to |B| = 0.75 T. Balance depends on power: at 0.75 T the bright ridge slants across several percent of ρc^pump, and above the window in Fig. 2b ρc rises to +0.4 or more at 0.75–1.25 T.

**Literature.** Consistent with [C-001], [C-003].

**Alternatives.** None for the observation itself.

**Standard practice.** Outcome counts at each balance point (P-20).

**Strongest reading.** As written, at a given power inside the bistable window.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** balanced outcomes recovered at finite ellipticity, at a given power

### C-04: compensation through the reservoir imbalance

**Claim (verbatim).** "a magnetic field restores equal probabilities by compensating the pump-induced spin imbalance of the reservoir" (abstract)

**Internal evidence.** That field and ellipticity offset each other is shown (C-01, C-03). That the offset happens in the reservoir imbalance is not measured: no reservoir polarization data, and the polariton Zeeman splitting of the condensate is not measured, only the bare exciton's (P-27). The order-of-magnitude estimate under C-02 allows the mechanism but does not select it. The model's account of it has the difficulty set out in C-05.

**Literature.** The polariton splitting in trapped condensates can be suppressed or inverted [C-004], so the exciton g factor does not fix it. [C-006] links ellipticity-dependent spin behaviour in such traps to small energy differences between the spin components.

**Alternatives.** (1) Zeeman splitting of the condensate levels biasing gain or relaxation directly (its sign is not established; see C-02). (2) A field-dependent change of the sample's linear-polarization splitting. Neither is tested.

**Standard practice.** A measurement that separates reservoir and condensate contributions (P-8, P-12).

**Strongest reading.** A magnetic field and a pump ellipticity of opposite effect can be chosen to give equal probabilities.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3; model section; C-004
- **Would settle it:** reservoir spin imbalance and condensate Zeeman splitting measured at the balance points
- **Summary:** compensation observed; its attribution to the reservoir is not

### C-05: the reservoir term can oppose the Zeeman splitting

**Claim (verbatim).** "The last term is controlled by the pump polarization, since m ∝ ρcpump, and can oppose the Zeeman splitting." (p. 4)

**Internal evidence.** Eq. (1): Ωz = Δ + 2(α1 − α2)sz + (α1r − α2r)m, with m = n+ − n−. Take Δ with the sign of the measured exciton splitting E+ − E− (negative for B > 0), and α1r > α2r. With m ∝ ρcpump as written, balance at B > 0 (ρcpump < 0, data) gives a term of the same sign as Δ: it adds. The model also has a field-driven asymmetry ξ, favouring σ+. The net m is then positive, and the term opposes Δ, only if less than about 9% of the pump ellipticity reaches the reservoir (C-02 estimate, assuming equilibrium). The pump's own share adds to Δ in either case.

**Literature.** [C-003] uses the same self-field form for the condensate with α1 − α2 > 0; it does not address the reservoir term.

**Alternatives.** Balance through gain compensation (spin-dependent scattering from n±) against whatever bias the level splitting gives, without cancellation in Ωz. A different sign for Δ or for α1r − α2r would change the argument.

**Standard practice.** Stated signs and values of all constants (P-28).

**Strongest reading.** The reservoir term follows the net imbalance and would oppose the Zeeman splitting if the field-driven imbalance outweighed the pump's. The simulated maps shift the observed way, but which terms produce the shift is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), model section, Figs. 1c, 3b
- **Would settle it:** the parameter table and sign conventions, with each term of Ωz and the gain imbalance evaluated at the simulated balance point
- **Summary:** term can oppose only if the field-driven imbalance exceeds the pump's; the pump's share itself adds to the splitting

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
