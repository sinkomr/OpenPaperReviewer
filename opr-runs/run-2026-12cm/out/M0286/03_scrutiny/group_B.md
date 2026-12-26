# Group B: Test conditions

### B-01: Contact stress

**Check.** Assume E = 210 GPa (steel), 205 GPa (film), ν = 0.3. Then 1/E* = 2 × (1 - 0.09)/(207 GPa), E* ≈ 115 GPa; a = (3FR/4E*)^(1/3) = (3 × 10 N × 5 mm/(4 × 115 GPa))^(1/3) ≈ 69 µm; p0 = 3F/(2πa²) ≈ 1.0 GPa (peak, initial).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.3
- **Summary:** A Hertz estimate gives 1.0 GPa peak pressure.

### B-02: Sliding speed

**Check.** 2 × 6 mm × 8 s⁻¹ = 96 mm/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.3
- **Summary:** 2 × 6 mm × 8 Hz = 0.096 m/s.

### B-03: Duration and cycle count

**Claim (verbatim).** "The test duration was 32 min with a total number of cycles of 30k." (Sec. 2.3, p. 3)

**Internal evidence.** N = f t = 8 s⁻¹ × 32 × 60 s = 15 360. Reaching 30 000 cycles at 8 Hz takes 3750 s = 62.5 min.

**Literature.** Not needed.

**Alternatives.** 30k would fit if each stroke were counted as a cycle (8 × 1920 × 2 = 30 720). Sec. 2.3 counts a cycle as back and forth (speed = 2 × 6 mm × 8 Hz), so under its own unit the count is 15 360. A 16 Hz frequency (0.19 m/s) or a 62 min test would also reconcile two of the numbers; the paper does not say which applies.

**Standard practice.** Cycles, frequency and duration must agree (P-7).

**Strongest reading.** The test was 15 360 full cycles (about 30 000 strokes) if frequency and duration are right. Any cycle count inherits the ambiguity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, 8 Hz and 32 min
- **Would settle it:** The tribometer log.
- **Summary:** 8 Hz for 32 min is 15 360 cycles, not 30 000; 30k would fit only if strokes were counted.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
