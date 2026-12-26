# Group C: Quantum oscillations

### C-01: Candidate oscillations, shown only after differentiation and over a cut range

**Claim (verbatim).** "it is clearly resolved in the first derivative, d(MR)/dB, revealing the presence of Shubnikov–de Haas (SdH) oscillations" (Sec. 2.3, p. 5, Fig. 2e; abstract)

**Internal evidence.** Fig. 2e shows oscillatory structure in d(MR)/dB with several extrema that recur between 2 and 10 K and shrink on warming. Only 4–7 T is plotted (1/B = 0.142–0.25 T⁻¹) although data reach 9 T, where amplitudes should be largest. The smoothing and differentiation procedure is not given; spacing is uneven below the range used for the fan; no Fourier transform is shown. With n = 5×10²⁰ cm⁻³ and ρ = 1.23 mΩ·cm the mobility is about 10 cm²/Vs, so μB ≈ 0.007 at 7 T; oscillations would then have to come from a separate high-mobility pocket. A frequency of about 79 T corresponds, for an isotropic 3D pocket, to about 4×10¹⁸ cm⁻³, under 1 % of the Hall density.

**Caveat.** The mobility argument uses the Fig. 3c density; if the scale of Fig. 3a is right instead (D-05), μB is far larger and it does not apply. The remaining points do.

**Literature.** SdH analysis usually fixes the frequency from a Fourier transform [C-003].

**Alternatives.** Noise or ripple amplified by differentiation and smoothing; instrumental field-sweep structure.

**Standard practice.** Raw MR minus background, FFT, up and down sweeps (P-7).

**Strongest reading.** Reproducible structure with a period near 0.0126 T⁻¹ that may be SdH from a small pocket.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 2a, Fig. 3c; C-003
- **Would settle it:** FFT of background-subtracted data to 9 T at several temperatures with raw curves.
- **Summary:** Candidate oscillations, shown only after differentiation and over a cut range.

### C-02: The intercept used is a 1/B value in T⁻¹, not a Landau index

**Claim (verbatim).** "Linear extrapolation yields an intercept of c = 0.1308 ± 0.0010, corresponding to a Berry phase of approximately 0.88π." (Sec. 2.3, p. 6, Fig. 2f)

**Internal evidence.** Fig. 2f plots 1/B (ordinate) against N (abscissa). Refitting its ten points gives 1/B = 0.1314 + 0.01264 N (T⁻¹). The quoted c is therefore the value of 1/B at N = 0, in T⁻¹, not the Landau index intercept. The index intercept is N(1/B = 0) = −0.1314/0.01264 ≈ −10.4. Even the printed formula c = 1/2 − ΦB/2π with c = 0.1308 gives ΦB = 0.74π, not 0.88π. Integer N was assigned to maxima of d(MR)/dB, which are shifted by a quarter period from extrema of the resistance.

**Literature.** The phase is given by the intercept on the N-index axis in the limit 1/B → 0; with resistivity derivatives the integer index carries a quarter-period offset, and using ρxx in place of σxx can shift the result by half a period [C-003].

**Alternatives.** Not applicable: the value does not follow from the plotted data.

**Standard practice.** Intercept on the N axis with slope fixed from an FFT (P-17).

**Strongest reading.** The fan gives a frequency of about 79 T; it does not give the quoted phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f, p. 6; C-003
- **Would settle it:** Refit with indices set by F/B, using σxx extrema, and quote the N-axis intercept.
- **Summary:** The intercept used is a 1/B value in T⁻¹, not a Landau index.

### C-03: The data as plotted do not yield a phase near π

**Claim (verbatim).** "The Shubnikov–de Haas oscillations with a Berry phase close to π" (Abstract)

**Internal evidence.** The only route to the phase is C-02, which is wrong. A correct reading of the same points gives an index intercept near −10.4, whose fractional part is uncertain by about ±0.2 from the slope alone (fit standard error), before the derivative and σxx/ρxx phase offsets. A phase of π is neither shown nor excluded.

**Literature.** [C-003].

**Alternatives.** A trivial phase (0) or any intermediate value is equally compatible with the data as analysed.

**Standard practice.** P-17.

**Strongest reading.** The Berry phase is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2f, p. 6; C-003
- **Would settle it:** High-field data with a smaller Landau index, FFT-fixed slope and σxx-based indexing.
- **Summary:** The data as plotted do not yield a phase near π.

### C-04: The phase it rests on is wrong and no surface origin is shown

**Claim (verbatim).** "the observation of Landau quantization together with the nearly nontrivial Berry phase provides independent evidence for the topologically nontrivial nature of the coherent electronic states" (Sec. 2.3, p. 6)

**Internal evidence.** Rests on the Berry phase of C-02/C-03. Nothing shows that the carriers giving antilocalization are those giving the oscillations, or that either is a surface state.

**Literature.** Berry's phase enters the quantisation condition when orbits link band-contact lines, so a nonzero value also occurs in bulk bands [C-008, abstract].

**Alternatives.** A small bulk pocket with any phase.

**Standard practice.** Angle dependence of the frequency to show a 2D surface (P-8).

**Strongest reading.** There may be quantum oscillations from a small pocket of unknown dimensionality.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Sec. 2.3; C-008
- **Would settle it:** Field-angle dependence and a correct phase analysis.
- **Summary:** The phase it rests on is wrong and no surface origin is shown.

### C-05: The low-field cusp is a signature of phase coherence

**Check.** The antilocalization cusp (B-04) is itself a signature of phase-coherent transport, whatever the status of the SdH analysis and of the fitted length.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** The low-field cusp is a signature of phase coherence.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
