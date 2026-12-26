# Group A

### A-01: sample preparation

**Check.** Stated in §II and Supp. II with Fig. S2 (N0/N up to about 0.94). N at other temperatures is not given (see 05_methods.md).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine preparation, shown in Fig. S2.

### A-02: 174Yb as a two-level target

**Check.** A J = 0 ground state with zero nuclear spin has a single internal state, so Rayleigh scattering cannot become Raman scattering or spin exchange; consistent with the role of Raman scattering described in [17] [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the atomic structure.

### A-03: homodyne gain

**Check.** Interfering a weak scattered field with the unscattered probe gives a signal linear in that field (Fig. 1c), as in phase-contrast imaging [C-001]. The gain applies to the coherent field only (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard property of homodyne detection.

### A-04: what the interference encodes

**Claim (verbatim).** "The scattering is precisely encoded in the interference between the reference and scattered fields in the Fourier plane" (abstract)

**Internal evidence.** With Idiff = |Eref + Esc|² − |Eref|² = 2 Re(Eref* Esc) + |Esc|², the average over 50 shots of the interference term contains ⟨Esc⟩ only. For single, weak scattering ⟨Esc⟩ ∝ ⟨Σj exp(iq·rj)⟩ = ∫n(r) exp(iq·r) d³r, a function of the mean density alone. (For the coldest cloud the phase shift is a few radians, D-03, so the coherent field is a nonlinear function of the density and needs a propagation calculation; it is still the mean field.) Light scattered by density fluctuations has zero mean field; it enters only |Esc|². Order of magnitude from the paper: A ≈ 1×10⁻⁷ per atom and N ≈ 2×10⁵ give a coherent field ratio of about 2×10⁻², matching the few-percent difference image (±4 on 100). The incoherent intensity relative to the probe is of order (10⁻⁷)² × N S ≈ 10⁻⁸ for S ≈ 5, some six orders below the cross term (estimate assuming a similar per-atom amplitude for both).

**Literature.** The standard account separates the coherent term, the Fourier transform of the density, which gives the dispersive imaging signal, from the incoherent term, which carries Bose enhancement and which it calls much weaker than the diffractive signal [C-001]. A forward-scattering dispersive signal was measured to be unaltered by quantum statistics while transmission changed (Fermi gas) [C-002].

**Alternatives.** Correlations can enter the mean field in higher order: as a correction to the refractive index, which [C-001] calls small, noticeable only near the transition and vanishing as T → 0, and as extinction of the coherent beam by light lost to incoherent scattering (optical theorem). For this detuning the absorptive part is about Γ/2Δ ≈ 2 % of the dispersive part, and statistics change only a fraction of it, so neither can carry a rise of a factor 3.4 in C. Nothing in the paper invokes or sizes these terms.

**Standard practice.** A homodyne measurement of correlations needs a way to access the fluctuating field: variance or noise of the signal, or off-diagonal (incoherent) intensity away from the probe (P-10). None is reported.

**Strongest reading.** The interference encodes the coherent forward-scattered field, that is, the column density or refractive-index profile of the cloud. It does not encode the incoherently scattered light.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 2–4; C-001; C-002
- **Would settle it:** Compute the diffracted field of the measured density profiles for the Bessel probe, with no S(q) term, and compare it with C; or analyse the shot-to-shot variance of Idiff.
- **Summary:** The homodyne signal measures the mean field set by the density profile, not the scattering from fluctuations.

### A-05: fringes in the difference image

**Check.** Fig. 1c shows ring-shaped fringes of about ±4 counts on an intensity of about 100; they show that the atoms alter the probe field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 1c.

### A-06: adaptive intensity calibration

**Claim (verbatim).** "the detection sensitivity is further improved by an adaptive intensity calibration" (abstract)

**Internal evidence.** Supp. I: on 30 atom-free pairs, dividing by the monitor-spot ratio lowers the RMS residual from 1.43 to 0.06; 1.43/0.06 = 23.8, matching the quoted 24-fold. No units are given, and the raw profiles are not shown (Fig. S1b shows corrected profiles only).

**Literature.** Normalising to a pick-off reference is standard; [26] (by its title, an adaptive-optics primer; not opened) is cited only as an analogy.

**Alternatives.** The improvement is measured on atom-free pairs, so it cannot be produced by the atoms.

**Standard practice.** Units and a raw-against-corrected plot would complete the demonstration (P-5); they are optional for the claim.

**Strongest reading.** On atom-free pairs the normalisation removes most of the shot-to-shot intensity noise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. I
- **Summary:** The atom-free test shows the quoted noise reduction.

### A-07: linear response

**Claim (verbatim).** "the system remains within the linear-response regime, as shown in Fig. S3" (Supp. II; split from the sentence on atomic motion, A-08)

**Internal evidence.** Fig. S3 shows C² rising from about 0.8×10⁻¹⁴ at 4 µs to 7.1×10⁻¹⁴ at 25 µs. Eqs. 3–4 define C as Idiff divided by the reference intensity, so for a linear, unchanging sample C is independent of pulse length. The plotted C instead grows about threefold (√9.4). Nor does the figure look like an un-normalized signal, which would give C ∝ t and C² ∝ t² (a factor 39 between 4 and 25 µs, against about 9). The sample used is not stated; C² at 10 µs (1.9×10⁻¹⁴) matches the cold end of Fig. 3.

**Literature.** With Γ = 2π × 29.1 MHz [C-008], Δ = 750 MHz and I/Isat = 9, the scattering rate (Γ/2)·s/(1 + s + 4Δ²/Γ²) is 3.1×10⁵ s⁻¹: about 3 photons per atom in 10 µs at peak intensity. Recoil energy/kB is 0.35 µK, so about 2 µK per atom is deposited, against a 100 nK sample. Ref. [17] kept below 0.14 photon per atom [C-003].

**Alternatives.** A different normalization in Fig. S3, or a change of the atoms during the pulse. The paper's caption ("proportional to the scattered photon number") does not say which quantity is plotted.

**Standard practice.** The observable should be shown to be independent of exposure and intensity, and heating measured (P-11, P-12).

**Strongest reading.** Linearity of the normalised signal is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, Eqs. 3–4; C-008
- **Would settle it:** State how C in Fig. S3 is normalised; plot C against exposure and intensity at fixed sample; measure the temperature after a 10 µs pulse.
- **Summary:** The figure offered shows a quantity that depends on exposure time although it is defined to be independent of it.

### A-08: atomic motion during the pulse

**Claim (verbatim).** "atomic motion is negligible" (Supp. II)

**Check.** One recoil velocity is about 6 mm/s, so even a few photon recoils move an atom by only about 0.1 µm in 10 µs, against a cloud radius of about 5 µm (Fig. S4). The density profile is effectively static during the pulse. Fig. S3 is not what shows this, and it says nothing about heating, which changes momenta (A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. II, Fig. S4
- **Summary:** Displacement during the pulse is small compared with the cloud.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none (A-07 split into A-07 and A-08 in Phase 7)
