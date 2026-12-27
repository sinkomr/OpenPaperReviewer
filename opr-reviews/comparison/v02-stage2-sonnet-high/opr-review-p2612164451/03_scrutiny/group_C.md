# Group C: Magnetoresistance and the low-field cusp

### C-01: MR of about 1200% at 2 K and 9 T

**Claim (verbatim).** "reaching up to 1200% at 2 K under a maximum applied field of 9 T" (p. 7; Fig. 4a; Abstract)

**Internal evidence.** Fig. 4a, 11.4 nm film: MR(9 T, 2 K) ≈ 1220% (read ±30%), from the definition [ρ(B) − ρ(0)]/ρ(0). The curve is symmetrized, a stated step. The other films give ≈ 180% (22.3 nm), ≈ 185% (32.5 nm) and ≈ 340% (41.2 nm). One film per thickness; the 8.3 and 56.8 nm films are not shown.

**Literature.** A large non-saturating MR is typical of the system: [28] reports ≈ 4×10^4 % at 9 T for an STA/STO film [C-001].

**Alternatives.** The measured MR is that of the whole conducting stack (film, interface, substrate), which the paper acknowledges (B-04).

**Standard practice.** A repeat on a second film of the same thickness (P-20); unsymmetrized data (P-10).

**Strongest reading.** The 11.4 nm film shows ≈ 1200% MR at 2 K, 9 T; this is a property of the measured stack, not necessarily of the STA layer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The value is read from Fig. 4a and agrees with the text.

### C-02: "Tenfold increase compared to thicker films"

**Check.** Ratios of the 2 K, 9 T MR read from Fig. 4: 1200/180 = 6.7 (22.3 nm), 1200/185 = 6.5 (32.5 nm), 1200/340 = 3.5 (41.2 nm); reading uncertainty ≈ 10%. None is ten. The 8.3 and 56.8 nm films are absent. The caption and text say "order-of-magnitude" and "tenfold".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4
- **Summary:** The enhancement is a factor of 3.5 to 6.7, not 10.

### C-03: MR "consistent with values previously reported" for STA and SrNbO3 [43]

**Check.** The cited [43] is about SrNbO3/SrTiO3 and, in its abstract, gives MR "as high as 150 000%" [C-006]. For STA/STO, [28] (opened) reports MR rising to "nearly 40,000%" at 9 T [C-001]. The present 180-1200% is 30 to 125 times smaller. The sign and the large positive size are shared, not the values. [43] was not read beyond the abstract; the comparison with [28] rests on the full text of [28].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: p. 7; C-001; C-006
- **Would settle it:** a plot of MR against the mobility and the conducting thickness for [28], [43] and these films.
- **Summary:** Same large positive MR, but the cited values are 30 to 125 times larger.

### C-04: Field dependence of the MR

**Claim (verbatim).** "its lowfield dependence shifts from parabolic to linear behavior, whereas the high-field regime remains parabolic" (p. 7; Fig. 4)

**Check.** In Fig. 4a the 2 K curve is rounded below about 1-2 T and then rises nearly linearly to 9 T with no saturation (1220% at 9 T, about 500% at 4-5 T); the text's "tendency toward saturation at high fields" and "high-field regime remains parabolic" do not describe it. Kohler's rule is invoked but no Kohler scaling (MR against B/ρ0) is shown. A non-saturating linear MR in a high-mobility, multi-channel system is the mobility-driven linear MR described in [28] and [43] [C-001, C-006].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** log-log MR against B and a Kohler plot.
- **Summary:** The low-field curvature is described; the high-field part is closer to linear than parabolic.

### C-05: The low-field cusp is weak antilocalization

**Claim (verbatim).** "Near zero magnetic field, a sharp linear dip emerges in the low-temperature MR, signaling the onset of the weak antilocalization (WAL) effect" (p. 7; Fig. 4; Abstract)

**Internal evidence.** What is shown is a positive MR cusp that is part of a continuous, non-saturating MR of hundreds of per cent (Fig. 4). The size is the test. Fig. 5a gives, for the 22.3 nm film at 2 K and 5 T, Δσ ≈ −5.2×10² S/µm, i.e. −5.2×10^8 S/m; the film conductivity is σ(2 K) ≈ 1/(9×10^-8 Ω cm) = 1.1×10^9 S/m (Table S1), so Δσ/σ ≈ −47%. As a sheet quantity, Δσ × t = 5.2×10^8 × 22.3×10^-9 = 11.6 S per square, or 3×10^5 e²/h. A weak-antilocalization correction is of order e²/h per two-dimensional channel, ≈ 4×10^-5 S, a factor of ≈ 3×10^5 smaller; for a 3D film of this thickness the corresponding scale is ≈ 10^-3 S/µm, 5 orders below the plotted values. The plotted Δσ is therefore the classical orbital MR of a very conductive stack (D-01 shows the fit absorbs it with a prefactor of ≈ 10^6). A real WAL term of ≈ 10^-6 of σ, in a channel in parallel with a conductance of 32-38 S per square (11.4 nm, 2 K), is not resolved by any analysis shown. The cusp may contain a WAL term; the paper does not show that it does.

**Literature.** [30] and [59] fit sheet conductance in units of e²/πh with a fixed prefactor, on insulating substrates [C-002, C-003]; [55] does the same for LAO/STO [C-010].

**Alternatives.** Classical linear MR of a multi-band high-mobility system [C-001, C-006]; field-dependent mobility; contact or current-distribution effects in a parallel-conducting stack. The paper tests none.

**Standard practice.** Show a cusp at a field scale set by Bφ and Bso with an amplitude of order e²/h in the relevant channel; a sample on an insulating substrate; angular dependence (P-8, P-24, P-26).

**Strongest reading.** A sharp positive-MR cusp is observed at low field and low temperature. That it is weak antilocalization is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5a, p. 8, Table S1 (arithmetic above)
- **Would settle it:** MR against the angle between field and film plane at 2 K, and a film on an insulating substrate with the same sheet resistance.
- **Summary:** The fitted Δσ is about 3×10^5 times a WAL amplitude; it is classical MR.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (all of group D)
- Registry changes made in this phase: none
