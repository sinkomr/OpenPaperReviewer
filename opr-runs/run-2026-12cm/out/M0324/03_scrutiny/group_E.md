# Group E: damping and scattering

### E-01: minimum transmission formula

**Check.** Eq. (41) of Ref. [4] gives Tres = γ²/(γ+Γ)², the paper's Eq. (11) [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Matches the source.

### E-02: radiative rate inversely proportional to mode number

**Claim (verbatim).** "is inversely proportional to the plasmon mode number4 ." (p. 4; said of Γe. The temperature-independence half of the sentence is judged as E-09.)

**Internal evidence.** Asserted.

**Literature.** Eqs. (47)–(48) of Ref. [4] give Γ(m) ∝ |m|Δm with Δm ∝ |m| α(Gm) exp(−2|Gm|D), where the form factor α is (sin z/z)² or (2J1(z)/z)², z = πm W/L [C-001]. This is not a 1/m law: it oscillates with filling factor. Calculated for W/L = 0.8125, D = 0.22 µm, L = 8 µm: relative Γ for m = 1, 2, 3 is 0.22 : 0.43 : 0.34 (step profile) and 0.17 : 0.057 : 0.011 (semi-elliptic profile).

**Alternatives.** Not applicable.

**Standard practice.** Quote the formula from the source.

**Strongest reading.** For this geometry mode 3 couples more weakly than mode 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** evaluating Γ from Eqs. (47)–(48) for this grating.
- **Summary:** The cited source gives a filling-factor-dependent form, not 1/m.

### E-03: optical phonons drive the increase of γ

**Claim (verbatim).** "As temperature increases, γe increases, primarily be- cause of enhanced electron scattering by optical phonons." (p. 4)

**Internal evidence.** In Fig. 4a optical-phonon scattering dominates only above about 100 K. Between 10 and 50 K the change is from acoustic scattering.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the range.

**Strongest reading.** Optical phonons dominate the increase above about 100 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** restricting the sentence to T above 100 K.
- **Summary:** True above about 100 K only, on the paper's own calculation.

### E-04: calculated mobilities

**Check.** With the quoted 5 K values, 1/µ = 1/101 000 gives µother = 1.06e5, as stated, and Fig. 4b follows from summing Fig. 4a. The models are those of Ref. [44], read as abstract only [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-010
- **Summary:** Arithmetic is consistent; model formulae not checked.

### E-05: agreement with CR relaxation times

**Claim (verbatim).** "These estimates agree well with the momentum relaxation times measured for the same heterostructure by cyclotron resonance in Ref. [37]." (p. 5)

**Internal evidence.** No measured values are shown.

**Literature.** The abstract of Ref. [37] mentions temperature-dependent relaxation time and gives no values [C-003]; no open copy.

**Alternatives.** Not applicable.

**Standard practice.** Plot measured τ on Fig. 4b.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** measured τ(T) from Ref. [37] plotted with the calculation.
- **Summary:** No comparison shown and the source was not readable.

### E-06: relaxation time explains the suppression

**Claim (verbatim).** "the temperature dependence of the electron momentum relaxation time explains the observed suppression of the two-dimensional plasmon resonance amplitudes at elevated temperatures." (p. 5)

**Internal evidence.** No calculation of depth or width against temperature is shown. Estimate from the paper's own numbers, taking Eq. (11), Δ = (γ+Γ)/2π [C-001], temperature-independent Γ, and minima relative to the local off-resonance level read from Fig. 2 (N=2: 0.58, 0.60, 0.47, 0.72 at 10, 50, 100, 150 K, ±0.05):
- γ = 2πΔ·√Tmin gives τ ≈ 0.91, 0.86, 1.5, 0.99 ps, against 4.0, 3.0, 1.8, 0.93 ps in Fig. 4b.
- Equivalently, γ/2π from Fig. 4b at 10 K is 0.040 THz, while Δ = 0.23 THz.
- Fixing Γ from the 10 K depth, Eq. (11) predicts Tmin ≈ 0.77 at 100 K; the measured value is 0.47, deeper than at 10 K.
The trend from 100 to 200 K, loss of depth, does agree in sign.

**Literature.** Ref. [28] finds τ ≈ 3 ps consistent with its narrowest lines. For the fundamental mode of 12 µm-period devices it reports a total linewidth rising from about 60 GHz to 120 GHz at f = 0.83, which it attributes to added radiative damping [C-002].

**Alternatives.** Radiative broadening (large Γ would give much deeper dips than seen), inhomogeneous broadening, fit and baseline effects, an uncertain transmission scale (A-04).

**Reply from the paper (Phase 7).** The excess width could be instrumental or inhomogeneous and independent of temperature, with γ(T) taking over above 100 K, as the nearly constant widths of p. 4 allow. The paper does not say or show this. The 0.06 THz resolution (p. 2) added even linearly to 0.04 THz stays well below 0.23 THz, and the narrowest window fit at 10 K (Δ = 4.9 cm⁻¹) still gives τ of only about 1.4 ps.

**Standard practice.** Compare predicted and measured width and depth at each temperature (P-12).

**Strongest reading.** Increased scattering plausibly contributes to the loss of the resonances above 100 K. It does not account for the widths or depths below that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (11), Fig. 2, Fig. 4b, Table I; C-001
- **Would settle it:** Δ(T) and Tmin(T) with uncertainties against γ(T) + Γ, on an absolute transmission scale.
- **Summary:** The calculated τ does not reproduce the measured widths or depths below about 100 K.

### E-07: higher harmonics vanish first because Γ is smaller

**Claim (verbatim).** "Higher-order harmonics disappear at lower temperatures because their radiative decay rates Γe are smaller." (p. 5)

**Internal evidence.** N=3 is shallower than N=2 at all temperatures (minimum 0.69–0.73 against 0.42–0.50), consistent with weaker coupling.

**Literature.** Ref. [4] allows either ordering depending on filling factor and density profile; for this geometry both profiles give Γ3 < Γ2 [C-001].

**Alternatives.** Stronger overlap with neighbouring dark modes or different broadening; not examined.

**Standard practice.** Evaluate Γ for each mode.

**Strongest reading.** N=3 is weaker than N=2 and is lost first.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Would settle it:** calculated Γ2 and Γ3 against the fitted depths.
- **Summary:** Plausible for this geometry, but argued from a 1/m law the source does not give.

### E-08: tracking into the phonon-scattering regime

**Claim (verbatim).** "tracking the second- and third-order plasmon modes from the impurity-dominated to the electron–phonon-scattering regime." (abstract)

**Internal evidence.** Both modes are resolved to 100 K. At 100 K Fig. 4a puts roughly 60% of the scattering rate on phonons; below 50 K non-phonon scattering dominates.

**Literature.** Not needed.

**Alternatives.** The regime boundary rests on the calculation, not on the linewidths (E-06).

**Standard practice.** Identify the crossover in the measured data.

**Strongest reading.** The modes are followed from a temperature where calculated impurity scattering dominates to one where calculated phonon scattering is the larger part.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4
- **Summary:** Both modes reach 100 K, where calculated phonon scattering exceeds the rest.

### E-09: radiative rate nearly temperature independent

**Check.** In Ref. [4] the radiative rate depends on the grating geometry and on the two-dimensional density over mass, not on the scattering rate [C-001]. Through the mass it would change by up to about 17% at 150 K with Fig. 3a, small beside the change in γ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Weak temperature dependence follows from the source.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
