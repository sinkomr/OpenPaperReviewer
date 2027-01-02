# Phase 3: Group D: Readout and quantum regime

### D-01: g0 /κ = 8.8 × 10−10 is more than two orders of magnitude

**Claim (verbatim).** "g0 /κ = 8.8 × 10−10 is more than two orders of magnitude larger than that inferred for the vertical mode in flux-mediated readout of a magnetically levitated superconductor [42]." (p. 7)

**Internal evidence.** 8.8×10^-10 = 0.64 µHz/723 Hz recomputes.

**Literature.** Schmidt et al. give g0z/(2πfΦ) = 0.25 mHz per GHz/Φ0, fΦ up to 4 GHz/Φ0, total linewidth up to 30 MHz [C-008]. That is g0/κ from about 2×10^-12 (fΦ = 0.19) to 3×10^-11 (fΦ = 4), ratios of about 560 to 26 (my calculation).

**Alternatives.** A measured coupling is compared with a simulated one.

**Standard practice.** State the operating point compared.

**Strongest reading.** Larger g0/κ than [42] by at least about 30.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** State which g0 and κ of Ref. [42] were used.
- **Summary:** The ratio to Ref. [42] ranges from a few tens to several hundred depending on its bias point, which is not stated.

### D-02: Recomputes: nd = 7.0×10^12 and imprecision 6.8×10^-15 m/√Hz.

**Check.** Recomputes: nd = 7.0×10^12 and imprecision 6.8×10^-15 m/√Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes: nd = 7.0×10^12 and imprecision 6.8×10^-15 m/√Hz.

### D-03: more than three orders of magnitude above the

**Check.** 1.5×10^-11 against 7×10^-15 m/√Hz recomputes; heating would raise the thermal motion further.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 1.5×10^-11 against 7×10^-15 m/√Hz recomputes; heating would raise the thermal motion further.

### D-04: the same 0.5 µW probe maintains an imprecision at least 20

**Claim (verbatim).** "the same 0.5 µW probe maintains an imprecision at least 20 times below the thermal motion." (p. 6)

**Internal evidence.** Only QL(z) is shown; G(z) and Ωz(h) are not.

**Literature.** Not needed.

**Alternatives.** A rough evanescent-field estimate suggests the margin may well hold.

**Standard practice.** Tabulate G, Ωz and κ over the range.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Plot imprecision and thermal motion against z and Qext,1.
- **Summary:** The height dependence of the frequency pull and trap frequency is not given.

### D-05: the classical cooperativity C = 4g 2 /(κΓm ) [2, 48]

**Claim (verbatim).** "the classical cooperativity C = 4g 2 /(κΓm ) [2, 48] reaches unity at the same nd ≃ 6.9 × 1012 used for the readout." (p. 7)

**Internal evidence.** nd for C = 1 is 7.0×10^12 and Pin = 0.59 µW, as stated. Power into the magnet: κ_mag nd ħω ≈ 0.76 × 4543 s^-1 × 7×10^12 × 3.6×10^-24 J ≈ 87 nW (my calculation). A 1 mm sphere in vacuum, not touching anything, radiates that at about 26 K for emissivity 1 and 47 K for 0.1.

**Literature.** Qm = 10^4 is taken from magnets without this RF load [C-010, C-011].

**Alternatives.** Exchange gas, a higher-emissivity coating or short pulsed operation could limit heating; none is discussed. The cooperativity arithmetic does not depend on the magnet temperature, but Qm at tens of kelvin under drive is not known, and any damping internal to the magnet would couple the motion to a hotter bath than the 1.5 K used for n_th.

**Standard practice.** State the absorbed power and magnet temperature (P-11). (P-11)

**Strongest reading.** C = 1 at 0.6 µW for an assumed Qm = 10^4; the magnet temperature at that drive is not estimated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, loss budget; p. 7
- **Would settle it:** Solve the magnet's heat balance, or measure its temperature under drive.
- **Summary:** The arithmetic holds, but at that drive the levitated magnet absorbs about 90 nW and is not shown to stay at 1.5 K.

### D-06: The paper's own 0.6 µW times n_th = 2.0×10^8 is 120 W.

**Claim (verbatim).** "Achieving Cq = 1 would require approximately 102 W" (p. 7–8)

**Internal evidence.** Pin scales with nd: 0.59 µW × 2.0×10^8 = 117 W.

**Literature.** Not needed.

**Alternatives.** A different linewidth or formula may have been used; none is stated.

**Standard practice.** Recompute. (P-7)

**Strongest reading.** Of order 100 W; unattainable either way.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (8), p. 7
- **Would settle it:** Correct the number.
- **Summary:** The paper's own 0.6 µW times n_th = 2.0×10^8 is 120 W.

### D-07: Recomputes to 2.1 W.

**Check.** Recomputes to 2.1 W.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes to 2.1 W.

### D-08: ħω/(k ln 2) = 0.37 K.

**Check.** ħω/(k ln 2) = 0.37 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ħω/(k ln 2) = 0.37 K.

### D-09: 7×10^-4 × 723/5460 = 9×10^-5.

**Check.** 7×10^-4 × 723/5460 = 9×10^-5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 7×10^-4 × 723/5460 = 9×10^-5.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
