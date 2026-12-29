# Group C: Fit results and phonon physics

### C-01: Parameters recoverable from the fit

**Claim (verbatim).** "With this parameterization, we can still recover the non-thermal collection efficiencies 𝜂, 𝜀, and 𝜉, the scintillation fraction S, as well as the non-thermal relaxation times in the individual detector components." (Sec. 5, p.11)

**Internal evidence.** No priors, noise model, residuals or convergence diagnostics are given. Tests from Eq. 4.11 and Table 4 (Methods, topic 2). (i) Only the sum of Parts A and B is measured, and they share their thermal exponentials: the waveform fixes 3 poles and 4 amplitude numbers for 10 unknowns (5 rates, a1, a2, b1–b3). Even with all five rates held at their quoted values, the identical pulse follows for ε anywhere from 0 to 1. (ii) τn′ is 5–9 record lengths; model pulses built with 2960 ms are reproduced below the noise with 10^4 or 10^5 ms, and S then moves from 0.17 to 0.059 or 0.006 (NaIce2). The paper states "strong parameter degeneracies" and uses Bayesian sampling (Sec. 5, p.11), but its errors (ε = 0.016 ± 0.003) are far narrower than the data allow, so they come from unreported priors or incomplete sampling, and the results are presented as physical.

**Literature.** Not needed: the tests use the paper's own equations.

**Alternatives.** Narrow posteriors can come from informative priors or unconverged chains.

**Standard practice.** Identifiability analysis, stated priors and prior-versus-posterior comparison (P-6, P-16).

**Strongest reading.** The peak ratio A/B is fixed by the waveform (within a few per cent over all equal solutions). ε, η, ξ, S, Efit and the component times rest on priors or on τn′.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2, Eq. 4.11, Tables 3–4, Fig. 5
- **Would settle it:** Publish priors and posteriors; repeat with τn′ prior widened tenfold and on simulated pulses with known parameters.
- **Summary:** An exact three-fold degeneracy leaves the efficiencies undetermined, and τn′ is essentially unconstrained; the peak ratio alone is robust.

### C-02: Signal dominated by scintillation light

**Claim (verbatim).** "The results of the pulse shape fits demonstrate that the approximation in Eq. (4.19) is justified, i.e. the phonon signal is dominated by scintillation light absorption in the carrier." (Sec. 5, p.12)

**Internal evidence.** NaIce2: A/B = 84 (67–128 over ten events), so E_ℓc ≫ E_p in peak amplitude. NaIce6, the module used for tagging: A/B = 2.4–4.3 for e−/γ and 0.85–2.15 for neutrons (Fig. 6a); several neutron events have B ≈ A. In Fig. 5b Part B exceeds Part A after about 50 ms and carries about 98 % of the deposited energy (S = 0.023).

**Literature.** None.

**Alternatives.** The result depends on the energy estimator (peak, optimum filter, integral), which is not stated.

**Standard practice.** State the estimator and apply it to both parts (P-8).

**Strongest reading.** Peak amplitude is light-dominated in NaIce2, and by a factor of a few for NaIce6 e−/γ events. Assuming peak reconstruction, LY/κ = r/(1+r) gives 0.75 for r = 3 and about 0.6 for r = 1.4: LY stays particle-dependent in NaIce6, with a neutron band at about 0.8 of the e−/γ band.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3, Fig. 5b–c, Fig. 6a
- **Would settle it:** E_p and E_ℓc computed with the estimator used for the light-yield plot, and the predicted LY bands compared with data.
- **Summary:** True of the fitted peak in NaIce2; in NaIce6 the absorber part is comparable.

### C-03: Non-thermal lifetime of about 3 s

**Claim (verbatim).** "the non-thermal decay time 𝜏n′ is very long for all detectors." (Sec. 5, p.12–13; Table 3)

**Internal evidence.** Records are 320 ms (NaIce2) and 640 ms (NaIce6). All three fits give 2.94–2.96 × 10^3 ms with 1–2 % uncertainty, including a neutron event whose signal is below the noise band (Fig. 5c). Moving τn′ by a few per cent changes its ≤ 0.02 mV Part B by far less than the ±0.035 mV noise can resolve.

**Literature.** [16] obtained a non-thermal lifetime of 3.12 ± 0.01 ms (3.81 ms in its two-component fit) for the average NaIce2-type pulse [C-001]; the models differ, so this is a tension, not a disproof.

**Alternatives.** Prior-dominated posterior; slow baseline drift or TES offset absorbed as a long source term (the NaIce6 pulse has not returned by 640 ms).

**Standard practice.** Records long enough to see the decay, or a quoted lower limit (P-14).

**Strongest reading.** The fits prefer a long τn′, but refits of the model pulses with every parameter positive reproduce them to below the noise for τn′ from about 100 ms to 10^5 ms. Neither the value nor "very long" is fixed without the unreported priors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3, Fig. 5; C-001
- **Would settle it:** Fits to long continuous traces covering the full decay, with the τn′ posterior shown against its prior.
- **Summary:** The waveform does not fix τn′: a 3 s value is far beyond the 0.32–0.64 s records, and much shorter values fit too.

### C-04: Ordering of time constants and inefficient film

**Claim (verbatim).** "In contrast, 𝜏film is significantly larger than the corresponding carrier time constants. Hence, the collection and thermalization of non-thermal phonons in the TES film is inefficient." (Sec. 5, p.13)

**Internal evidence.** The relations εη = τn′/τfilm, (1−ε)η = τn′/τc, 1−η = τn′/τa reproduce Table 3 but are not written in the paper. So τfilm/τc = (1−ε)/ε, and ε is not fixed by the waveform: with the five thermal rates at their quoted values, identical pulses follow for ε from 0 to 1 (Methods, topic 2), that is, for any ratio of τfilm to τc.

**Literature.** None needed.

**Alternatives.** A film that collects efficiently (ε near 1) fits the same data.

**Standard practice.** State the relations; show priors against posteriors (P-2, P-16).

**Strongest reading.** With its unreported priors the fit returns a small ε. The data alone do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Eq. 4.11, Tables 3–4
- **Would settle it:** An independent constraint on ε, or priors and posteriors showing the data determine it.
- **Summary:** The ordering rests on ε, which the waveform does not determine.

### C-05: Five orders of magnitude between time constants

**Claim (verbatim).** "In particular, 𝜏cℓ and 𝜏ℓfilm are about five orders of magnitude shorter than the corresponding time constants for the phonon population originating from energy depositions in the absorber." (Sec. 5, p.13)

**Internal evidence.** τc^ℓ/τc = 0.038/3040 = 1.3 × 10^-5 (NaIce2). The film ratio is 1.3 × 10^-5 for NaIce2 but 2.1/1.5 × 10^6 = 1.4 × 10^-6 for NaIce6 e−/γ. The absorber-side times cannot be shorter than τn′, but their values follow τn′ and ε, which the data do not fix (C-03, C-04).

**Literature.** τℓ = 23–40 µs is the scale of the undoped-NaI scintillation time at low temperature [C-004].

**Alternatives.** τℓ is the emission time of the light; it is also close to the 40 µs sample spacing of 25 kHz used in [16] (rate not stated here).

**Standard practice.** Both sides resolved by the data (P-14).

**Strongest reading.** One source is fast (tens of µs) and the other slower by orders of magnitude; how many orders is not fixed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3; C-004
- **Would settle it:** Independent constraints on τn′ (long records) and on the light emission time.
- **Summary:** A large separation holds, but its size rests on τn′ and ε, which the data do not fix.

### C-06: Interface efficiency comparable

**Claim (verbatim).** "the corresponding collection efficiency at the carrier-TES interface, 𝜉, is of the same order as 𝜀" (Sec. 5, p.13)

**Internal evidence.** Table 3 gives ξ/ε = 0.9, 3.7 and 1.6. The waveform does not fix either value: over solutions that reproduce the same pulse with all parameters positive, ε spans 0 to 1 and ξ about 0.01–0.07 (NaIce2) and 0.008–0.04 (NaIce6 e−/γ) (Methods, topic 2).

**Literature.** None.

**Alternatives.** ε tens of times larger or smaller than ξ fits equally well.

**Standard practice.** Identifiability check and prior-versus-posterior comparison (P-16).

**Strongest reading.** The quoted fit returns similar values under its unreported priors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Eq. 4.11, Tables 3–4
- **Would settle it:** An independent constraint on ε and ξ, or priors and posteriors.
- **Summary:** Neither efficiency is determined by the waveform, so their similarity is not shown.

### C-07: Frequency-dependent phonon dynamics

**Claim (verbatim).** "It provides a clear indication that the non-thermal phonon decay dynamics are strongly frequency dependent as theoretically expected [32]" (Sec. 5, p.13)

**Internal evidence.** The separation rests on C-05.

**Literature.** [32] is a review of Eliashberg theory of superconductivity; the copy read treats electron–phonon pairing, not down-conversion of phonons in dielectric crystals [C-006]. Undoped NaI scintillation slows to tens of µs at low temperature [C-004] (measured to 4 K, not mK).

**Alternatives.** The light source term e^(−t/τℓ) in Eq. 4.2 has no separate emission time, so τℓ = 23–40 µs may be the scintillation decay rather than phonon thermalization; sampling or readout bandwidth may also set it.

**Standard practice.** Convolve the light source with the measured emission time (P-18).

**Strongest reading.** The two source terms have very different time scales in the fit. Their physical origin is open. Frequency-dependent anharmonic decay is plausible physics, not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-006; paper: Eq. 4.2
- **Would settle it:** Fit with the NaI emission time included, or a direct-absorption calibration of the carrier (X-ray on carrier) to measure its phonon time without scintillation.
- **Summary:** The scintillation emission time is an untested alternative and [32] is about superconductivity theory.

### C-08: Absorbed scintillation fraction

**Claim (verbatim).** "The inferred S is nearly an order of magnitude smaller for NaIce6 than for NaIce2." (Sec. 5, p.13)

**Internal evidence.** 0.172/0.023 = 7.5. S = L/(L+Ph), with Ph ∝ τn′: for NaIce2 S is 0.17 at 2960 ms and 0.059 at 10^4 ms. At 2960 ms, solutions with identical pulses give S = 0.17 for NaIce2 but 0.008–0.032 for NaIce6 e−/γ, a ratio of 5 to 20 (Methods, topic 2). The quoted errors omit both.

**Literature.** The first prototype (NaIce2 dimensions) measured 3.7 % of the deposited energy as light in a separate detector with reflective foil [C-001]; a later beaker detector reached 13.1 % [C-002]. A carrier on one face absorbing 17 % exceeds both, though the setups differ.

**Alternatives.** τn′ differing between modules would change the ratio.

**Standard practice.** Cross-check against an independent light measurement (P-9).

**Strongest reading.** If both modules share one τn′, the NaIce2 fit assigns several times more of the energy to the fast source than the NaIce6 fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3; C-001; C-002
- **Would settle it:** Calibrated deposited and carrier-absorbed energies (e.g. 241Am plus a carrier X-ray source).
- **Summary:** The ratio holds for equal τn′; the absolute values are not determined and 17 % is high.

### C-09: Consistency with carrier optics

**Check.** Al2O3 transmits about 75 % and CdWO4 about 0 % at 300 nm, and both S and A/B are lower for NaIce6. Consistency only: thickness (0.45 vs 1.6 mm), crystal size and coupling also differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sign of the difference matches the transmittance curves.

### C-10: Factor of 40 between peak ratios

**Check.** 83.7/2.97 = 28 and 83.7/1.7 = 49. "About 40" is correct only as a rough middle value; the event class should be stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Would settle it:** Quote both ratios.
- **Summary:** Table 3 gives 28 (e−/γ) and 49 (neutron).

### C-11: Only source amplitudes differ between classes

**Check.** Geb/Ce 3.9±0.2 vs 4.0±0.4, τℓ 23±3 vs 40±10 µs, Gec/Ce 0.16±0.02 vs 0.09±0.04: all within 2σ. This compares one event per class; with shared, unstated priors, agreement is weak evidence that the data constrain them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** For the two example events the other parameters agree within about 2σ.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-08
- Registry changes made in this phase: none
