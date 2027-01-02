# Group B

### B-01: total intensity and S(q)

**Check.** For the total scattered intensity of a uniform sample this is the textbook relation (Eq. 1; used as such in [18] [C-004] and [19] [C-005]). It does not apply to the homodyne term (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Textbook relation for intensity.

### B-02: mean field equated to √intensity

**Claim (verbatim).** "the scattered field can be expressed as Esc = √Isc in the forward scattering, yielding Esc ∝ √(1 + N g̃(2))" (Eq. 2, p. 3)

**Internal evidence.** Asserted. The interference term in Idiff involves the field ⟨Esc⟩, whose phase is fixed relative to the probe. √Isc is the root-mean-square field and includes fluctuating parts with random phase. They are equal only when there are no fluctuations. As written, √(1 + N g̃) also drops a factor √N relative to √Isc ∝ √(N S).

**Literature.** The coherent part of scattering is given by the Fourier transform of the density, the incoherent part by the sum over final states that carries Bose stimulation [C-001]. Coherent and incoherent scattering are distinguished the same way in [19] [C-005], which shows the incoherent part probes density fluctuations.

**Alternatives.** None applies: this is the step under test.

**Standard practice.** A derivation of the homodyne signal from ⟨E⟩ and ⟨E†E⟩ separately (P-10).

**Strongest reading.** Eq. 2 could describe the amplitude of total scattering, which a homodyne signal does not measure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 2–3; C-001; C-005
- **Would settle it:** A derivation showing how a zero-mean fluctuating field survives the 50-shot average of 2 Re(Eref* Esc).
- **Summary:** The interference term depends on the mean field, not on the square root of the scattered intensity.

### B-03: C per atom

**Check.** Eq. 3 divides Idiff by N and by the probe field, and Eq. 4 takes half the peak-to-dip difference, so C is a per-atom amplitude of whatever field the interference measures. Its dependence on exposure (A-07) is a separate point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the definition.

### B-04: C related to g(2)

**Claim (verbatim).** "C = (Apeak − Adip)/2 ∝ √(1/N + g̃(2))" (Eq. 4)

**Internal evidence.** Follows only from Eq. 2. For the coherent field, C ∝ |∫n(r) exp(iq·r) d³r|/N averaged over the q values from the ring: a density form factor that grows as the cloud shrinks and does not contain g̃.

**Literature.** As for B-02 [C-001].

**Alternatives.** A form factor that rises as thermal atoms condense into a smaller cloud gives the same trend (C-02).

**Standard practice.** A test would vary N at fixed cloud shape: the proposed law and the form factor predict different N dependences (P-10).

**Strongest reading.** C is a per-atom coherent amplitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Eqs. 2–4; C-001
- **Would settle it:** Measure C against N at fixed temperature and trap.
- **Summary:** Rests on Eq. 2, which does not describe the homodyne term.

### B-05: probe-shape insensitivity

**Check.** Fig. S6: Bessel and uniform totals differ by at most about 0.04×10⁻⁷ (3 %); the density terms differ by up to 10 %. The dashed curve of Fig. 3 matches the uniform-beam curve (0.64 at T/Tc = 0.94 against 0.60 for Bessel), although the experiment uses a Bessel beam; this is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown by Fig. S6.

### B-06: long-wavelength S of a trapped gas

**Claim (verbatim).** "limq→0 S(q) ≈ 1 + Dtot /8" (§III, p. 4; Eq. S4)

**Internal evidence.** For a non-degenerate gas, ∫exp(−2πr²/λ²) d³r = λ³/2^{3/2} and the Gaussian trap average gives another 2^{-3/2}, so S(0) = 1 + n0λ³/8 with n0λ³ = N(ħω̄/kBT)³ = ζ(3)(Tc/T)³. The paper calls Dtot = nλ³ with n "the atomic peak density"; below Tc the actual peak density is far higher than this. Fig. S5 curves fall to zero at short range, unlike Eq. S3; they appear to include a factor (1 − a/r)² that the text does not state.

**Literature.** Ref. [27] gives the trapped-gas g(2) including a hard-core factor (1 − a/r)², which it finds significant [C-006]. Ref. [17] gives the ideal-gas behaviour below Tc, governed by the condensate fraction, not by this formula [C-003].

**Alternatives.** Not applicable.

**Standard practice.** State the range of validity (P-8).

**Strongest reading.** Holds for a weakly degenerate thermal gas well above Tc without interaction corrections.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. S3–S4; C-003; C-006
- **Would settle it:** State the range, and redo the inset abscissa with a condensed-phase S(q) below Tc.
- **Summary:** Valid for a thermal gas, but applied below Tc.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
