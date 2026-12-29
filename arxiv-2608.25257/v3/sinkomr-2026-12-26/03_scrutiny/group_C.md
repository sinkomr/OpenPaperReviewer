# 03 Scrutiny, group C: Exclusions and mechanism

### C-01: Extrinsic jumps are disfavoured, but anisotropy-set wall motion is not addressed and scans are not always reproducible

**Claim (verbatim).** "Two features argue strongly against it." (p. 3-4 (against current-driven depinning))

**Internal evidence.** First argument: the threshold tracks B∥ (only partly, see B-06). Second: the signal is 'reproducible and reversible, growing smoothly with bias and recurring on every sweep', while p. 5 says the features 'were not observed in every scan' and maps at low B⊥ often jumped.

**Literature.** Spin-transfer theory has an intrinsic threshold for wall motion set by the hard-axis anisotropy rather than by disorder, with a precessing wall above it [C-012]. A depinning threshold can therefore depend on an anisotropy that an in-plane field controls.

**Alternatives.** A moving wall with field-set intrinsic pinning; several walls with different states.

**Standard practice.** Position of the wall is assumed pinned (Methods), not tested (P-10). (P-10)

**Strongest reading.** Irreversible extrinsic depinning is an unlikely source of the smooth, field-tuned branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3-5; C-012
- **Would settle it:** Repeated sweeps of one branch showing no change of state, and an argument or measurement excluding wall translation.
- **Summary:** Extrinsic jumps are disfavoured, but anisotropy-set wall motion is not addressed and scans are not always reproducible.

### C-02: The minimal model conflicts with several observations: field cutoff, weak current scaling, finite intercept, non-dispersing branches

**Claim (verbatim).** "The sole mechanism we have identified that is consistent with all observations is the ferro-Josephson effect [13]." (p. 4)

**Internal evidence.** Eq. 11 gives Ic ∝ |B∥| without limit. At the quoted 2.5 nA/mT a threshold of about 1.3 nA is expected at -0.5 mT, inside the range of Fig. 2b, but that trace is flat; ED Fig. 4 branches end near 0.5-0.6 mT at about 1.2 nA, well inside its ±2 nA window, so the flat trace is not simply a threshold that has left the range. In Fig. 2a the peak half-width grows from about 0.5 to 0.9 mT when Iac goes from 1.6 to 9.6 nA; Eq. 11 predicts a width proportional to current (0.9 to 5.4 mT if Iac is rms), so a ratio of 6 against about 1.8. Fig. 2b at B∥ = 0 has sharp peaks at several currents up to about 1.8 nA, where Eq. 11 gives no threshold at all. Intercept and static branches: B-06. Thermal noise: E-02.

**Literature.** Berger proposed the effect for a metallic ferromagnet in the adiabatic limit [C-004]; the paper itself says (p. 6) the graphene case is not deeply adiabatic.

**Alternatives.** Multiple walls (offered as 'may'); field-induced change of the domain state above some field; intrinsic-pinning wall motion; current-driven switching between metastable domain states.

**Standard practice.** A frequency-locking test (P-11) is proposed but not done. (P-5, P-11)

**Strongest reading.** A precessing-wall threshold is a candidate that accounts for a threshold rising with |B∥| on the observed order of magnitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-b, ED Fig. 4, Eqs. 11 and 13
- **Would settle it:** Shapiro-type locking of a resonance to a known drive frequency.
- **Summary:** The minimal model conflicts with several observations: field cutoff, weak current scaling, peaks at B∥ = 0, finite intercept, non-dispersing branches.

### C-03: A threshold rising with |B∥| is consistent; other features of the data do not follow the model as given

**Claim (verbatim).** "We report signatures consistent with this effect in a twisted graphene van der Waals heterostructure" (Abstract (also title))

**Internal evidence.** Current activation, a µT field scale and a threshold that rises with |B∥| are what a pinned precessing wall would do (Eqs. 11-13). The departures listed under C-02 and the thermal estimate under E-02 limit the consistency. No frequency, phase or emf measurement tests the Josephson relation.

**Literature.** Berger's abstract states the threshold and the frequency relation that identify the effect [C-004]; only the threshold side is probed.

**Alternatives.** See C-02.

**Standard practice.** Naming a Josephson-type effect normally rests on the frequency-voltage relation (P-11); the paper says so on p. 6. (P-5, P-11)

**Strongest reading.** Some of the signatures (threshold, its increase with |B∥|) resemble those expected for field-pinned domain-wall precession.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6 (Shapiro proposal); Fig. 2; C-004
- **Would settle it:** Shapiro-type steps at V = (ħ/e)2πf.
- **Summary:** A threshold rising with |B∥| is consistent; other features of the data do not follow the model as given.

### C-04: A current-driven, field-set nonlinearity is shown; wall precession is not isolated, and the thermalized model gives no sharp resonance

**Claim (verbatim).** "We argue that these arise from the current-driven precession of spin-domain-wall moments, in competition with the in-plane anisotropy set by a minuscule applied field" (Abstract; p. 4-5)

**Internal evidence.** Walls, their moments and their precession are all inferred from resistance. The model's own numbers give a barrier ħIc/e of 1-3 µeV for Ic of 0.25-0.8 nA, comparable to kBT at 10-25 mK; a thermally rounded washboard then has almost no dV/dI peak (calculation in 05_methods.md, Topic 4). Fig. 3c-f show history dependence, which supports a role for domains.

**Literature.** Thermal noise removes intrinsic wall pinning at any nonzero temperature in the stochastic wall model [C-013]. The in-plane moment of Ref. 22 appears only above a Hund-to-spin-orbit ratio and is computed for rhombohedral graphene [C-005].

**Alternatives.** Domain-state switching, wall translation, or another current-driven collective mode coupled to in-plane spin.

**Standard practice.** P-9 (temperature dependence of the resonances) and P-11 are not met. (P-5, P-9, P-11)

**Strongest reading.** The resonances are a current-driven nonlinearity controlled by in-plane field and dependent on domain history; a collective magnetic degree of freedom is a reasonable hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods Eqs. 8-13; Fig. 2c,e; C-005; C-013
- **Would settle it:** Temperature dependence of one resonance compared with the thermally rounded model, and a frequency-locking test.
- **Summary:** A current-driven, field-set nonlinearity is shown; wall precession is not isolated, and the thermalized model gives no sharp resonance.

### C-05: Algebra checks: Ic = eM∥|B∥|/ħ and V_FJ = Rdw√(I² - Ic²) at zero temperature

**Check.** From Γφ̇ + M∥B sin φ = ħI/e: Ic = eM∥B/ħ, period 2πeΓ/(ħ√(I² - Ic²)), V = (ħ/e)⟨φ̇⟩ = (ħ²/e²Γ)√(I² - Ic²). Correct for a single pinned coordinate at T = 0 with fully spin-polarized current. The main text writes the balance once with 2N∥µB (p. 4) and gives Ic with N∥µB, a factor-2 slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra checks: Ic = eM∥|B∥|/ħ and V_FJ = Rdw√(I² - Ic²) at zero temperature.

### C-06: Arithmetic holds, but the inputs are chosen freely and count all three carriers per cell as polarized

**Claim (verbatim).** "we obtain N∥ ∼ 2 × 102 . Using g = 2, we find dIc /dB∥ ∼ 2.5 nA mT−1 , which agrees within a factor of two to the field-dependence of the I-V peak dispersions" (Methods; also p. 5)

**Internal evidence.** aM = 0.246 nm/(2 sin 0.645°) = 10.9 nm; AM = 103 nm²; N = (3/103) × 50 aM² = 173; dIc/dB = N eµB/ħ (g = 2) = 173 × 0.0141 = 2.4 nA/mT. Correct. Observed average slopes are about 1.5-3.3 nA/mT. But s∥ ne with ne = ν/AM assigns all three carriers per cell to the in-plane moment; three occupied flavours out of four have a net spin of at most one electron per cell, which would give about 60 and 0.8 nA/mT if the current stayed fully polarized (partial current polarization would offset this). λ and Ly are called hypothetical.

**Literature.** Refs. 10-11 image orbital and valley domains, not these spin walls [C-006, C-007].

**Alternatives.** Any N from a few tens to a few hundred is reachable with plausible λ, Ly.

**Standard practice.** Treat as a consistency estimate with about an order of magnitude of freedom, not as a test. (P-6)

**Strongest reading.** Observed slopes correspond to of order 100 moments under the model's assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, Eq. 15 paragraph
- **Would settle it:** Independent measurement of wall length and width, and of the current spin polarization.
- **Summary:** Arithmetic holds, but the inputs are chosen freely and count all three carriers per cell as polarized.

### C-07: Eq. 13 gives dV/dI → R0 + Rdw at high current, not R0

**Claim (verbatim).** "but once the precessing domain wall moments are again in steady-state due to a balance between damping and torque, dV /dI will drop to the value set by conventional transport scattering channels." (p. 5)

**Internal evidence.** Differentiating Eqs. 13-14: dV/dI = R0 + Rdw |I|/√(I² - Ic²) for |I| > Ic, which tends to R0 + Rdw. The data agree with the equations here: in Fig. 2b the B∥ = 0 trace sits about 1 kΩ above the -0.5 mT trace, as a step Rdw would.

**Literature.** Standard overdamped-junction result.

**Alternatives.** Damping that rises with precession rate would remove the step; the model does not include it.

**Standard practice.** Text and Methods should agree (P-6). (P-6)

**Strongest reading.** dV/dI falls after the threshold to R0 + Rdw.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 13-14
- **Would settle it:** Correct the sentence, or add the mechanism that removes Rdw.
- **Summary:** Eq. 13 gives dV/dI → R0 + Rdw at high current, not R0.

### C-08: Spin-motive force from wall motion was also observed directly in permalloy nanowires (2012)

**Claim (verbatim).** "predicted nearly 40 years ago [13] but only once reported in the literature [14, 15]" (p. 1)

**Internal evidence.** Background statement.

**Literature.** Ref. 14 calculates and measures the emf of a moving wall [C-008]. Hayashi et al. report a direct time-domain observation of the spin-motive force of a moving wall in permalloy nanowires [C-011], a later independent report of the same class of emf.

**Alternatives.** The authors might mean only the current-driven (not field-driven) case; Refs. 14-15 are field-driven, so that reading does not fit.

**Standard practice.** Cite the later observations.

**Strongest reading.** The emf from domain-wall precession has been reported a small number of times.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-008
- **Would settle it:** Cite Hayashi et al. (2012) or state the narrower sense meant.
- **Summary:** Spin-motive force from wall motion was also observed directly in permalloy nanowires (2012).

### C-09: The needed link between N∥ and Rdw is not stated; Eq. 13 contains no N∥ in Rdw

**Claim (verbatim).** "In this regime, increasing the field in the −B direction reduces the domain wall width λ and the in-plane spin polarization ∝ N∥ . This, in turn, enhances the resistance R above the critical current. Therefore, our model can explain why the magnetoresistance grows with |B⊥ | in the small B⊥ regime." (Methods, third comment)

**Internal evidence.** Eq. 13 has Rdw = ħ²/(e²Γ) and Eq. 11 has Ic ∝ N∥. A smaller N∥ raises Rdw only if the damping Γ scales with N∥, which is not said; it also lowers Ic at the 1 mT reference field, which acts the other way.

**Literature.** None cited.

**Alternatives.** B⊥ changes domain populations or wall positions.

**Standard practice.** State Γ(N∥) and evaluate MR. (P-6)

**Strongest reading.** The argument can work if Γ ∝ N∥ and Ic at 1 mT still exceeds the bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 11, 13
- **Would settle it:** An explicit MR(B⊥) from the model with Γ(λ) stated.
- **Summary:** The needed link between N∥ and Rdw is not stated; Eq. 13 contains no N∥ in Rdw.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
