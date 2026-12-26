# Group D: Damping interpretation

### D-01: Not Gilbert damping

**Claim (verbatim).** "Gilbert damping cannot describe this behavior." (p. 5)

**Internal evidence.** ΔB = ΔB0 + 2αf/(γ/2π) with α ≥ 0 cannot decrease with f.

**Literature.** Standard.

**Alternatives.** none for the pure model.

**Standard practice.** (P-4).

**Strongest reading.** As written, for a frequency-independent offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** A linear-in-f Gilbert term plus constant offset cannot fall with frequency.

### D-02: Role of the metamagnetic transition

**Claim (verbatim).** "This points to a contribution of the nearby metamagnetic transition that lies beyond the macrospin Kittel picture." (p. 5)

**Internal evidence.** At fixed temperature, distance from BT, frequency and field move together. Raising T lowers BT, moving resonances farther from it, yet lines broaden; that comparison is confounded by M(T).

**Literature.** none cited.

**Alternatives.** Slow-relaxing impurities (which the paper also offers), two-magnon scattering, field-dependent spread of M.

**Standard practice.** A test that varies the distance to BT at fixed frequency, for example by field angle (P-4).

**Strongest reading.** Excess width is largest at the lowest resonance fields; a BT-related origin is one possibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Angle- or strain-dependent FMR shifting B_res relative to BT at fixed f.
- **Summary:** The correlation with distance from BT is also a correlation with frequency and field; the two are not separated.

### D-03: Upper bound on Gilbert damping

**Claim (verbatim).** "to an upper bound of 1.1 × 10−3 for the Gilbert damping parameter" (Abstract)

**Internal evidence.** α = (γ/2π) ΔB/(2f) = 27.82 x 0.00545/(2 x 67.7) = 1.12e-3. Using 7.4 mT at about 67.5 GHz: 1.52e-3. The dip-depth correction (up to one third) also enters and is untested (C-10). The logic is sound: a Gilbert term adds to the width at every frequency, so the smallest width bounds it, and the authors can reply that 5.45 mT is that width. This holds only if the point is not biased low. It differs by 2 mT from a neighbour 0.2 GHz away, and the coupling correction is untested; a loaded width, to which radiative coupling only adds, could be up to about 8 mT (correction up to one third), giving about 1.7e-3.

**Literature.** none needed.

**Alternatives.** See C-04.

**Standard practice.** A bound should carry the spread of the data it uses (P-9).

**Strongest reading.** α is bounded by roughly 1.5e-3 at 30 mK if neighbouring intrinsic widths set the uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 5, Fig. S1b
- **Would settle it:** Averaged linewidth over a frequency window with uncertainty.
- **Summary:** The arithmetic is right, but it uses the lowest of neighbouring points; 7.4 mT near the same frequency gives 1.5e-3.

### D-04: Magnon lifetime

**Claim (verbatim).** "which corresponds to a magnon lifetime of 2 ns" (Abstract)

**Internal evidence.** ∂f/∂B at 1.83 T with μ0Meff = 1.39 T is 28.9 GHz/T, so Δf = 158 MHz and 1/(πΔf) = 2.0 ns; with 7.4 mT, 1.5 ns. The population (energy) decay time is 1/(2πΔf) = 1.0 ns. The paper names its convention (Ref. 6). With inhomogeneous broadening, the linewidth gives a lower bound on the intrinsic lifetime, so this is an effective value.

**Literature.** Ref. 6 uses τ = 1/(πγΔB) [C-003].

**Alternatives.** See C-04.

**Standard practice.** Give the spread and name the lifetime type (P-9).

**Strongest reading.** An effective amplitude lifetime of about 1.5-2 ns near 67 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: p. 5; C-003
- **Would settle it:** Same as C-04.
- **Summary:** Follows from 5.45 mT only; 7.4 mT gives 1.5 ns. The stated convention is an amplitude time, twice the energy lifetime.

### D-05: Thermal processes at high frequency

**Claim (verbatim).** "which argues against thermally populated magnons and temperature-dependent scattering processes as its dominant origin" (p. 5)

**Internal evidence.** n at 27.5 GHz, 750 mK: hf/kBT = 1.76, n = 0.21. Width constant within 4 %. The sentence concerns the residual high-frequency width.

**Literature.** none needed.

**Alternatives.** A temperature-independent scattering channel remains possible and is not excluded.

**Standard practice.** (P-4).

**Strongest reading.** As worded ("argues against"), at 27.5 GHz and above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Width flat within 4 % while occupation goes from 0 to 0.2, at the frequencies tested.

### D-06: Diamagnetic substrate

**Check.** Follows from the substrate's diamagnetism. A lattice-matched diamagnetic substrate removes this channel for YIG too [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No paramagnetic substrate, so no substrate-magnetization stray field.

### D-07: No damping increase on cooling

**Claim (verbatim).** "EuSe on BaF2 shows no damping increase down to 30 mK" (p. 5)

**Internal evidence.** At 30 mK the widths are equal to or below those at higher T at all frequencies.

**Literature.** Comparable statement for YIG/YSGAG [C-003].

**Alternatives.** none.

**Standard practice.** (P-4).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Width does not rise on cooling at any frequency shown.

### D-08: Nature of the residual width

**Claim (verbatim).** "is consistent with an inhomogeneous distribution of local resonance fields" (p. 5)

**Internal evidence.** Frequency independence holds only within a scatter of 1-2 mT, comparable to the Gilbert slope being sought (2α x 23 GHz/27.82 = 1.8 mT for α = 1.1e-3 between 45 and 68 GHz).

**Literature.** Standard.

**Alternatives.** Gilbert damping of up to about 1e-3 plus a smaller offset fits as well.

**Standard practice.** Angle- and frequency-resolved line-shape analysis (P-4).

**Strongest reading.** Consistent with, not evidence for, inhomogeneity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** A width independent of f and T is what a static field distribution gives; consistency only.

### D-09: Slow-relaxer interpretation

**Claim (verbatim).** "Such a contribution is consistent with the low-frequency linewidth, which increases between 30 mK and 1 K (see Fig. 3 (a)), whereas the high-frequency linewidth stays nearly constant." (p. 5)

**Internal evidence.** The frequency and temperature trend fits a slow relaxer for suitable τ(T), which is left free.

**Literature.** Slow-relaxation theory recalled; Refs. 53, 54 [C-013, C-014] not opened.

**Alternatives.** Proximity to BT (D-02).

**Standard practice.** A fit of τ(T) would test it (P-4).

**Strongest reading.** Qualitative consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Summary:** A hedged consistency statement; no τ(T) is fitted, so it discriminates little.

### D-10: Residual width is extrinsic

**Claim (verbatim).** "The remaining broadening is extrinsic, and the narrower lines of purified bulk crystals45 indicate that it can be reduced further by materials development" (p. 5, summary)

**Internal evidence.** Nothing separates intrinsic from extrinsic width at high field: T and f independence are consistent with inhomogeneity (D-08) but the bound α ≤ ~1e-3 leaves room for an intrinsic share. A 2 mT bulk line at 24 GHz would itself allow α up to 27.82 x 0.002/(2 x 24) = 1.2e-3, which predicts about 5.7 mT at 68 GHz. So the bulk value does not show the film's high-field width can be reduced.

**Literature.** The 2 mT value is not in the abstract of Ref. 45 [C-002]; unverified.

**Alternatives.** Intrinsic Gilbert-like damping of order 1e-3; magnetic-semiconductor channels.

**Standard practice.** Thickness series or purified material at matched frequency (P-4, P-11).

**Strongest reading.** Part of the low-field broadening is sample-dependent (thickness comparison above 4 K); the high-field residual is of undetermined origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** FMR of purified bulk EuSe at 50-70 GHz and mK, or films of varied purity.
- **Summary:** No measurement shows the 5.5-7.5 mT at high field is extrinsic; the bulk value is at another frequency.

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-10
- Registry changes made in this phase: none
