# Group F: Model and mechanism

### F-01: the dependence "can be understood through the third-order" Jaynes-Cummings term

**Claim (verbatim).** "This dependence can be understood through the third-order occupation-dependent term in the Jaynes-Cummings Hamiltonian" (Sec. 1, p. 4; Sec. 5, pp. 15-16, Eqs. (8)-(9))

**Internal evidence.** The paper's own variant (2), "replacing the Hamiltonian with its second-order dispersive expansion without the third-order terms", "still produces changes in both resonance detuning and inverse Q-factor with temperature" (pp. 16-17), so the third-order term is not needed for the effect. Magnitude, from the paper's numbers: ζ = −g^4/Δ³ = −(73.3 MHz)^4/(2.98 GHz)³ = −1.09 kHz (recomputed), so the term in Eq. (9), 2ζ⟨n⟩σ_z, is ≈ −2 kHz per thermal photon, about 9 kHz at 1.3 K (⟨n⟩ = 4.2), against −79 ± 2 kHz measured at 1.2 K (Fig. 6b).

**Literature.** Eq. (3.11) of Ref. [46] [C-002] is derived for a two-level qubit, with ζ(a†a)²σ_z the leading correction. A transmon has state-dependent shifts of g² E_C/(Δ(Δ − E_C)) = 0.08 MHz, not g²/Δ [C-006, App. B]; the paper applies the two-level formula to a transmon with E_C/Δ = 4%.

**Alternatives and my test.** I re-solved the paper's steady-state thermal master equation (Eq. (10)-(11), Table 3 parameters, drive 0.01 photons, same circle-fit idea; truncation 6 × 10 levels) and found: full model, Δf = −102 kHz and Δ(1/Q_L) = −6.7 × 10^-5 at 1.2 K (8 × 12 levels: −95 kHz and −7.2 × 10^-5, in agreement with Fig. 6c). With the transmon thermal occupation held at its 50 mK value but the resonator's thermal occupation kept, with the full Hamiltonian including the ζ term, Δf = −0.3 kHz at 1.2 K, and Δ(1/Q_L) = −2.2 × 10^-5. With the resonator occupation held and the transmon's thermal, Δf = −96 kHz. The detuning therefore comes from thermal population of the transmon levels (state-dependent pull of ≈ 0.16 MHz between levels 0 and 1 in a multilevel diagonalisation), not from the n-dependent term or from resonator photons.

**Standard practice.** Show which term produces the effect by removing it (P-28). The paper describes this test but shows no result.

**Strongest reading.** The temperature dependence comes from thermal Lindblad populations of the transmon in a model whose Hamiltonian includes the third-order term at negligible weight.

**Defence pass (Phase 7).** The registered text is the first half of a sentence on p. 4: "... Hamiltonian and the Bose-Einstein occupation factors entering the thermal Lindblad dynamics", and on p. 15 the paper speaks of "the interplay between the occupation-dependent bosonic terms in the Jaynes-Cummings Hamiltonian and the thermal excitation and dissipation described by the Lindblad operators"; on p. 16 it warns against assigning the Hamiltonian to the frequency shift alone. The authors' strongest reply is therefore that the explanation has two parts and the QuTiP model with both reproduces the data. The Lindblad half is judged separately in F-02 (Supported) and in my runs it is the transmon's thermal occupations that carry the detuning. What F-01 contradicts is the other half, the third-order Hamiltonian term: the paper's Eq. (9) puts the detuning at 2ζ⟨n⟩ ≈ 9 kHz at 1.3 K against ≈ 80 kHz measured (Fig. 6b), and the paper's own variant (2) without that term still gives the effect (pp. 16-17). The objection does not remove the finding. Severity re-rated on the rubric's test: Sec. 5 states its aim as to "confirm the physical origin of the observed temperature dependences" (p. 16), so the origin of the central measured effect is a substantial conclusion; it survives in changed form (thermal population of the transmon levels in the Lindblad model, not the photon-number-dependent term), so Major stands. The headline claim F-03 is not affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: pp. 15-17, Eq. (9), Table 3; C-002; C-006
- **Would settle it:** the paper's own variant (2) with the detuning and loss plotted against the full model
- **Summary:** the paper's variant without the third-order term still gives the effect, the term is ≈ 1 kHz per photon against ≈ 80 kHz measured, and holding the transmon occupation fixed removes the detuning

### F-02: thermal occupations in the Lindblad operators carry the temperature dependence

**Check.** Consistent with my runs (F-01): with all thermal occupations of the Table 3 model active, Δf and Δ(1/Q_L) follow the data's form; the transmon occupations carry the detuning and, with the resonator's, the loss. The paper states the claim in generic terms ("leading-order corrections proportional to n_r,j(T)"), which is standard Lindblad physics [47]-[50]; sources not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** confirmed by my own solution of the same equation; the paper does not say which occupations matter

### F-03: consistent with a driven open-system circuit-QED model

**Claim (verbatim).** "consistent with a driven open-system circuit-QED model" (Abstract; Sec. 5; Fig. 6c)

**Internal evidence.** Fig. 6c shows the simulated Δf/f0 and Δ(1/Q_L) following the same thermally activated form, f_fit = 9.97 GHz and R² = 0.996. My independent solution of the model (F-01) agrees with Fig. 6c (e.g. −1.64 × 10^-5 and −7.2 × 10^-5 at 1.2 K against ≈ −1.6 × 10^-5 and ≈ −6.8 × 10^-5 read from Fig. 6c), so the simulation is reproducible from Table 3. The model contains no fit to these data. In the data, Δf/f0 = −1.37 × 10^-5 at 1.2 K (the model is 20% higher), and Δ(1/Q_L) = −2.9 × 10^-5 (the model is 2.5 times higher): see F-04.

**Alternatives.** None for this wording; the model predicts the form, and the amplitude of the frequency shift to 20%.

**Standard practice.** Overlay data and model on common axes (P-19, P-28); not done.

**Strongest reading.** A parameter-free driven thermal circuit-QED model reproduces the thermally activated form of both quantities and the size of the frequency shift; its loss is larger than measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c, Table 3
- **Summary:** the model reproduces the form and the detuning size, and I reproduced the paper's simulation

### F-04: the simulation "reproduces the dominant temperature-dependent response"

**Claim (verbatim).** "The simulation also replicates the close correspondence between the detuning and the change in inverse Q-factor. The model therefore reproduces the dominant temperature-dependent response of the coupled resonator-qubit system." (Sec. 5, p. 16)

**Internal evidence.** Fig. 6b and 6c are separate panels with different right-hand axes (0 to −3 × 10^-5 in the data, 0 to −9 × 10^-5 in the model). At the last points (1.2 and 1.3 K), data and model give Δ(1/Q_L)/(Δf/f0) ≈ 2.1 and ≈ 4.4; at ≈ 600 mK the data are ≈ −1.2 × 10^-5 against ≈ −2.6 × 10^-5 in the model. The model's loss is 2.2-2.5 times the measured loss at all temperatures read. The text does not mention this.

**Strongest reading.** The model reproduces the detuning and the form of the loss, and over-predicts the loss by a factor of about 2.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c
- **Would settle it:** data and simulation on shared axes, with the model's κ or γ1 varied within their uncertainty
- **Summary:** the loss amplitude is over-predicted by about 2.4 times, which the text does not state

### F-05: both model variants "still produces changes" with temperature

**Check.** No figure or number is given for either variant. As described, variant (1) fixes the thermal occupation factors "at constant values" and keeps the Hamiltonian; if all occupations are fixed no temperature enters the model. In my runs, fixing only the transmon occupations leaves Δf ≈ 0 (−0.3 kHz at 1.2 K) while Δ(1/Q_L) still changes (−2.2 × 10^-5); fixing only the resonator occupations leaves Δf = −96 kHz. Variant (2) was not run by me; given F-01 it should behave like the full model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 16-17, no results shown
- **Would settle it:** the plotted results of both variants and the exact meaning of "at constant values"
- **Summary:** asserted without results; its first variant is ambiguous and for one reading the detuning does not change

### F-06: a resonator occupancy of 4-8 photons at −60 dBm

**Check.** The number is stated without a calibration or a total attenuation: powers are referenced at the VNA output and the line has 60 dB of discrete attenuators plus cables of unstated loss (S1). With Q_L = 6.4 × 10^4, Q_c ≈ 6.7 × 10^4, n = 2Q_L² P/(Q_c ħω_r²) gives 4-8 photons at an on-chip power of ≈ −141 dBm, i.e. ≈ 81 dB total line loss: plausible, not shown. The simulation drive is "0.01 photons" (S3), three orders of magnitude lower.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, S1, S3
- **Would settle it:** the line attenuation or a photon-number calibration (AC Stark or measurement-induced dephasing)
- **Summary:** stated without calibration; plausible for the line described

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-03
- Registry changes made in this phase: none
