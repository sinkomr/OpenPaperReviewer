# Phase 3: Group E, Mechanism and interpretation

### E-01: Spin polarization 0.3%

**Claim (verbatim).** "imply a spin polarization of 𝑃s = (𝑁↑ − 𝑁↓)/(𝑁↑ + 𝑁↓) ≈ 0.3% for 𝐵ext = 0.3 T" (p. 4, (A1))

**Internal evidence.** Measurements are at ambient temperature, k_BT = 25.9 meV > ε_F = 15 meV, so the carriers are not degenerate. Non-degenerate: P = tanh(g μB B/2k_BT) = (2 × 57.9 µeV/T × 0.3 T)/(2 × 25.9 meV) = 0.067% for g = 2. Degenerate, as used: splitting g μB B = 34.7 µeV, N↑−N↓ = (g μB B/2) D, n = 2Dε_F/3, P = 3 g μB B/(4ε_F) = 0.17%. The quoted 0.3% corresponds to N↑−N↓ = g μB B D; the stated band shifts of ±g μB B are twice the Zeeman shift.

**Literature.** ESR gives g = 19.48 for conduction electrons with B perpendicular to c, the geometry here (Wolos et al., as quoted in [C-014]). With g = 19.5: 0.65% (non-degenerate, ε_F = 15 meV). With ε_F ≈ 0.15 eV instead (degenerate): 3 × 338 µeV/(4 × 150 meV) = 0.17%.

**Alternatives.** Cancellation between a larger g and a larger ε_F could leave a few 0.1%, but that is not shown.

**Standard practice.** P-16.

**Strongest reading.** P_s is small and proportional to B, somewhere around 0.1–1% at 0.3 T; the value is uncertain by at least a factor of several.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; p. 2-3 (ambient); C-014; C-001
- **Would settle it:** P_s computed with the measured in-plane g-factor, room-temperature statistics and a measured ε_F, with an uncertainty.
- **Summary:** The estimate uses the free-electron g-factor, a degenerate formula at k_BT > ε_F, and an ε_F that is only a bound.

### E-02: Photoexcited spin density

**Claim (verbatim).** "The initial pump-induced photoexcited spin density of Δ(𝑁↑ − 𝑁↓)0 ∼ 10²² m−3 is estimated by multiplying the excited electron density Δ(𝑁↑ + 𝑁↓) with 𝑃s." (p. 4, (A1))

**Internal evidence.** No argument is given. Pauli polarization is a property of states near ε_F; optical excitation moves electrons from deeper bands to states far above it.

**Literature.** Zhu et al. describe the Ti:sapphire excitation of Bi2Se3 as mainly valence-to-conduction [C-010]; the pump wavelength here is not stated.

**Alternatives.** The polarization could be set instead by g-factors and optical matrix elements of the initial and final states, or by relaxation into the field-split band edge.

**Standard practice.** P-16.

**Strongest reading.** An assumption that the excited electrons carry a polarization of order P_s.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-010
- **Would settle it:** A calculation or measurement of the field-induced spin polarization of the photoexcited population, including its relaxation time.
- **Summary:** Nothing shows that electrons excited from filled bands carry the equilibrium polarization of carriers at the Fermi level.

### E-03: Modeled and measured amplitude agree

**Claim (verbatim).** "The modeled (𝑣TSS𝜏TSS𝐴jz𝑃s ≈ 8 A/m) and measured peak magnitude (≈ 5 A/m) of the current sheet density 𝐽x− agree well, too." (p. 5)

**Internal evidence.** v_TSS τ_TSS ≈ 0.5 nm/fs × 100 fs = 50 nm (v_TSS assumed; the paper gives no value) acts as the conversion length: every arriving spin enters the TSS. Reproduction: excited density 1e22/0.003 ≈ 3e24 m^-3, A_jz = 3e24 × 1e5 m/s, times e, P_s and 50 nm gives about 7 A/m. The convolution peak is only 0.37–0.67 of v τ A P for τ_TSS = 100 fs and τ_jz = 0.1–0.5 ps. The factor-2 ambiguity of B-05 may also enter the measured value.

**Literature.** Measured inverse-Edelstein lengths: 1.1–35 pm for Bi2Se3/YIG [C-012]; λ < 1 nm and injection fraction f < 1e-2 inferred for ferromagnet/Bi2Te3 by an overlapping author group [C-007].

**Alternatives.** A bare surface may couple better than an interface with a magnet, but no value is measured here. With g = 19.5 and unchanged ε_F the model would give tens of A/m.

**Standard practice.** P-13, P-17.

**Strongest reading.** The model can be made to give a current of the observed order for some choice of inputs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5; C-012; C-007; C-014
- **Would settle it:** Absolute J_x−(t) for a named film, and a model amplitude with uncertainties on P_s, excited density, v_TSS τ_TSS and injection fraction.
- **Summary:** The model value carries order-of-magnitude uncertainty in P_s and assumes a conversion length far above measured ones, and the measured current is never shown.

### E-04: Scenario explains rise, decay, amplitude

**Claim (verbatim).** "The rise time, decay time and amplitude of the THz magneto-photocurrent can consistently be explained by a scenario in which optically excited spin-polarized electrons propagate toward the film surface" (Abstract)

**Internal evidence.** τ_TSS, τ_jz and the amplitude are fitted in Fig. 3c; Eq. (4) of scenario B reproduces the same two-exponential shape (paper, p. 6).

**Literature.** See E-01 and E-03.

**Alternatives.** Any z-drift followed by a conversion step with ≈100 fs response gives the same waveforms.

**Standard practice.** P-7.

**Strongest reading.** The data are compatible with a drift-limited current followed by a ≈100 fs conversion response; spin injection into the TSS is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4-6; Fig. 3c; C-014; C-012
- **Would settle it:** An independent prediction of τ_jz and J (measured charge profile, μ, g, ε_F) that the data could have failed.
- **Summary:** Time constants can be fitted, but they are free parameters and the amplitude is not a constraining test.

### E-05: Hall-type physics

**Claim (verbatim).** "Finding (F1) suggests that the magneto-photocurrent arises from Hall-effect-type physics, i.e., a primary current 𝑗z along the 𝑧 axis, followed by its conversion into an 𝑥-directed charge current" (p. 4)

**Internal evidence.** Symmetry permits J ∝ B × z; the z-directed primary current is inferred and not measured to change with B.

**Literature.** Ref. [33] uses magnetic deflection of surface-field currents [C-011].

**Alternatives.** Magnetic-field-induced changes of in-plane injection or shift-type responses share the symmetry; their exclusion rests on Fig. S3 (unseen).

**Standard practice.** P-5.

**Strongest reading.** As a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c-d
- **Summary:** Linear, odd and transverse response from a z-asymmetric film fits a primary z-current converted into x.

### E-06: Both scenarios fit symmetry

**Check.** Spin-velocity locking with spin along y and the Lorentz force on a z-current both give x-directed current.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Both give a current along B × z that is linear and odd in B.

### E-07: In dependence points to SCC in TSS

**Claim (verbatim).** "Finding (F2) suggests that this conversion is related to TSS and, thus, SCC." (p. 4)

**Internal evidence.** The paper excludes a change of pump absorptance, and reports that τ_jz depends only weakly on r (p. 5), so the drift velocity in its model is nearly unchanged. It does not show that the mobility entering the Hall angle μB (p. 6) is unchanged: τ_jz fixes only the product μ n0, and THz Hall data showing r-dependent density are not used here.

**Literature.** Hall mobility drops fast above x = 6% [C-004]; transport lifetime collapses near the transition [C-005].

**Alternatives.** A lower mobility lowers the ordinary-Hall angle, with the space charge changing so that μ n0 stays similar.

**Standard practice.** P-15.

**Strongest reading.** The conversion efficiency changes with In content; the data do not say which of several changing properties is responsible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 2; C-004; C-005
- **Would settle it:** Show μ and n for the five films and that scenario B, evaluated with them, does not fall as the data do.
- **Summary:** In substitution also changes mobility and carrier density, which the ordinary Hall effect depends on directly.

### E-08: Scenario B peak estimate

**Check.** The comparison is notable because it is no worse than the 8 against 5 A/m of scenario A.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Table S1.
- **Summary:** The inputs are in a table that was not supplied.

### E-09: Opposite-sign carriers reduce B

**Check.** The physics is standard: in a common field, electrons and holes drift oppositely and are deflected to the same side, so their Hall currents partly cancel, by an amount set by the two mobilities. Zhu et al. do not state this; they call electron and hole mobilities similar (photo-Dember context) [C-010], which would make the cancellation large. The paper gives no hole mobility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** Electron and hole mobilities of the photoexcited carriers, and a source for them.
- **Summary:** Opposite-sign contributions do reduce an ordinary Hall current, but Ref. [42] does not state it and the paper does not quantify the reduction.

### E-10: Rise time argues against B

**Check.** The Drude time of equilibrium carriers need not equal that of photoexcited ones; pump duration and time resolution are not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Instrument response and the momentum relaxation time of photoexcited carriers.
- **Summary:** A 100 fs rise disfavours the simplest Eq. (4) but not a Hall current of hot or still-thermalizing carriers.

### E-11: B implies quasilinear thickness dependence

**Claim (verbatim).** "scenario (B) implies a quasilinear increase with 𝑑 (Supplemental Section IV)" (p. 6; Fig. 3b)

**Internal evidence.** From Eq. (2) and uniform excitation ΔN = N_abs/d: ∫j_z dz ∝ N_abs, j_z(d) ∝ N_abs/d. Peak of the convolution of two exponentials f = τ1 (τ1/τ2)^{τ1/(τ2−τ1)}, τ2 = 10 fs/QL × d. With N_abs ∝ d, A gives 1 : 1.57 : 1.82 at 10, 30, 50 QL (plotted 1.3, 2.05, 2.35: 1 : 1.58 : 1.81) and B 1 : 4.0 : 7.3 (plotted 0.45, 1.75, 3.3: 1 : 3.9 : 7.3). With illustrative N_abs ∝ 1 − exp(−d/25 QL): A 1 : 1.11 : 0.95, B 1 : 2.8 : 3.8, data 1 : 2.15 : 2.15; with one free scale over five points (±0.4 as 1σ) χ² is 7.7 for A and 3.9 for B. For a 50 QL depth it is 3.5 and 7.7. The paper quotes 37–41% absorptance for 30 QL (r ≥ 7%); proportionality would need about 67% at 50 QL. The calculation uses J peaks; the fitted data are electro-optic amplitudes.

**Literature.** Not needed.

**Alternatives.** THz outcoupling, which falls with sheet conductance, would flatten both curves further. The supplement may contain measured absorptance; if it matches A ∝ d, the paper's argument stands.

**Standard practice.** P-14.

**Strongest reading.** Under optically thin excitation the two scenarios predict different thickness dependences and A matches better.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Eqs. (3)-(4)
- **Would settle it:** Measured absorptance and THz outcoupling for each thickness, used in both model curves.
- **Summary:** Both plotted curves are reproduced if absorbed pump fraction grows in proportion to d; with strongly saturating absorption the preference for A over B is lost.

### E-12: B is minor

**Claim (verbatim).** "These three arguments indicate that scenario (B) makes a minor contribution to the observed magneto-photocurrent." (p. 6)

**Internal evidence.** Amplitude: B's 3 A/m is comparable with the 5 A/m measured. Sign: the argument is physically sound but unquantified and mis-sourced (E-09); a large electron-hole cancellation would by itself make B small. Rise time: E-10. Thickness: E-11.

**Literature.** Ref. [33] finds the magnetic enhancement of surface-field THz emission from semiconductors explained by deflection of the transient current [C-011].

**Alternatives.** A mixture of A and B.

**Standard practice.** P-5.

**Strongest reading.** B is probably reduced by electron-hole cancellation and fits the thickness series less well than A under optically thin absorption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-010
- **Would settle it:** Hall-angle-resolved control: vary mobility at fixed surface states, or suppress the surface states at fixed mobility (interface engineering).
- **Summary:** The three arguments point against B but are unquantified or conditional on unshown inputs, so a minor contribution is not demonstrated.

### E-13: Carriers through the whole thickness

**Claim (verbatim).** "Finding (F5) suggests that the signal involves charge carriers throughout the TI thickness." (p. 4)

**Internal evidence.** τ ∝ d from Fig. 3c.

**Literature.** Not needed.

**Alternatives.** A thickness-dependent carrier density or trapping time could also change τ.

**Standard practice.** P-5.

**Strongest reading.** As a suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** A decay time that grows with d implies transport across a length that scales with d.

### E-14: Recombination much slower

**Check.** Wang et al. report fast (0.7 ps) and slow electron-temperature decay components and phonon-assisted surface-bulk transfer [C-009]; no recombination time of 2 ps is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** A source for the recombination time.
- **Summary:** Ref. [41] reports cooling times of about 0.7 ps and longer and no 2 ps recombination time in the version read.

### E-15: ARPES rise as fingerprint

**Check.** The source attributes the slower surface-population rise at 300 K to phonon-assisted bulk-to-surface scattering [C-009].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** Thickness dependence of the ARPES rise time.
- **Summary:** The match of one timescale in different samples and conditions is not a test, and the source gives another explanation.

### E-16: SVL without TSS at 10%

**Check.** The suggestion is hedged. If correct, the signal is not specific to topological surface states, which bears on E-17.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2i
- **Would settle it:** Spin-resolved ARPES or transport evidence for interfacial spin splitting at r = 10%.
- **Summary:** No measurement tests for Rashba-type states.

### E-17: The currents probe the surface states

**Claim (verbatim).** "Terahertz magneto-photocurrents in the topological insulator Bi2Se3 probe its topological surface states" (Title)

**Internal evidence.** Support: the In series (confounded, E-07), thickness saturation (assumption-dependent, E-11), 100 fs rise (E-10). The paper itself invokes spin-velocity locking without TSS at r = 10% (E-16).

**Literature.** See E-07.

**Alternatives.** Ordinary Hall effect of the bulk drift current; bulk spin Hall conversion.

**Standard practice.** P-7.

**Strongest reading.** The signal may contain a contribution from spin-charge conversion at the surface, and the data favour this over the simplest bulk Hall model under the paper's assumptions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; p. 6; C-004
- **Would settle it:** A control that removes the topological surface state at fixed bulk mobility and carrier density, or opposite-surface engineering that changes the sign or size as predicted.
- **Summary:** A surface conversion channel is plausible but not isolated from bulk mechanisms.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 8 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04, E-17
- Registry changes made in this phase: none
