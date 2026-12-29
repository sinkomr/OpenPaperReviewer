# Group C: Frequency shift and dephasing

### C-01: Al frequency shift against Ref. [30]

**Check.** Both shifts are negative and reach about −600 kHz. Ref. [30] reports a square-root power law [C-001]; the Al data here (25, 82, 227, 625 kHz at 0.32–10 nW) grow with exponent about 0.9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 2d
- **Would settle it:** Compare the fitted exponents.
- **Summary:** Sign and size are similar; the power dependence is not.

### C-02: square-root fit

**Claim (verbatim).** "The dashed curve shows a fit δωq ∝ √Po, …" (Fig. 2 caption)

**Internal evidence.** δωq is defined as ωq(Po) − ωq(0), so a curve ∝ √Po passes through zero at Po = 0 and is negative at every power. The plotted curve is positive at 0.32 nW (about +10 kHz), −90 kHz at 1 nW and −595 kHz at 10 nW. These are reproduced by −234·√(Po/nW) + 144 kHz: a square root with a free offset of about +140 kHz. A square root through zero matched at 10 nW would give −200 kHz at 1 nW, against −82 measured.

**Literature.** Ref. [30] does report √P behaviour [C-001].

**Alternatives.** An offset could stand for a drift of the zero reference, which the paper does not mention; or generation may still be trapping-limited (linear) at these powers, as Ref. [30] finds at low power.

**Standard practice.** Fit form and parameters stated (P-5).

**Strongest reading.** The data are described by a shifted square root over four points; they do not show δωq ∝ √Po.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d and caption
- **Would settle it:** State the fit function, or fit a·Po^n with zero offset and report n.
- **Summary:** The plotted curve has a positive offset; the data grow nearly linearly.

### C-03: no Nb frequency shift

**Claim (verbatim).** "The Nb transmon shows no resolvable quasiparticle-induced frequency shift over the same power range." (Abstract)

**Internal evidence.** Fig. 2d: 0, +1, −2, −5 kHz from 0.32 to 10 nW, against −625 kHz for Al at 10 nW. The zero reference is the lowest-power point rather than a plotted dark measurement; T2* near 12 µs allows kHz-level resolution.

**Literature.** Not needed.

**Alternatives.** Slow frequency drift could hide or mimic a few kHz, not hundreds. Ref. [30] interleaved dark measurements; this paper does not say it did.

**Standard practice.** Quote an upper limit (P-2).

**Strongest reading.** Any shift up to 10 nW is at least tens of times smaller than in the Al device, as claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shifts stay within a few kHz up to 10 nW.

### C-04: low density near junctions

**Check.** A shift below about 1 % of the Al value implies a much smaller quasiparticle density in the Nb device's leads. It does not show where the quasiparticles went (G-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the null shift.

### C-05: Nb T2* degradation

**Check.** 25.9, 21.1, 14.4, 11.7 µs from 0.32 to 10 nW. T1 also changes (B-04), but 1/T2* − 1/2T1 rises from about 0.026 to 0.071 µs⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** More than twofold fall in T2*.

### C-06: dark T2* ratio

**Check.** Table I gives 20–30 against 5–6 µs (3.3–6×); the lowest plotted power gives 4.0×. No zero-power points are plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Roughly as tabulated.

### C-07: dephasing and SPAM rise

**Claim (verbatim).** "dephasing and state-preparation-and-measurement infidelity increase with optical power" (Abstract)

**Internal evidence.** Pure-dephasing rate roughly 2.7× higher at 10 nW than at 0.32 nW (C-05). Fig. 3d: |g⟩ infidelity 0.035 → 0.071 and |e⟩ 0.065 → 0.127 from 0.1 to 10 nW, then far larger.

**Literature.** Not needed.

**Alternatives.** Part of the SPAM rise may come from the readout resonator moving under light (Fig. 3e) with fixed readout settings; that bears on the cause, not on the increase.

**Standard practice.** Uncertainties on the fidelities are absent (P-2); the trends exceed any plausible scatter.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both quantities rise clearly with power.

### C-08: while relaxation is unchanged

**Claim (verbatim).** "… increase with optical power even while the relaxation rate remains unchanged" (Conclusion)

**Internal evidence.** C-07 holds. The relaxation rate is not unchanged over that range: it rises 35 % up to 10 nW (B-04), and more than fourfold by 32 nW, where SPAM degrades fastest.

**Literature.** Not needed.

**Alternatives.** The small relaxation rise cannot explain the dephasing: 1/2T1 contributes only +0.002 µs⁻¹ of a +0.047 µs⁻¹ change in 1/T2* from 0.32 to 10 nW. Over a 2 µs readout the T1 change from 0.1 to 10 nW raises the decay probability by at most about 1.4 points, against a 4–6 point rise in infidelity (Fig. 3d).

**Standard practice.** Conclusions worded as the results (P-6).

**Strongest reading.** Up to 10 nW, dephasing and SPAM errors grow much more than relaxation does, and far more than relaxation alone would cause.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2c
- **Would settle it:** Replace "unchanged" with the measured change in Γ.
- **Summary:** Errors outgrow relaxation, but relaxation itself is not unchanged.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-07
- Registry changes made in this phase: none
