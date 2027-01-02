# Group A

### A-01: seven modes

**Check.** Fig. 1(b) shows the peaks, and Fig. 2(b) follows them from 4.6 to 300 K. Frequencies agree with Raman-scale values (dispersion and Raman data of Jiang et al. [C-006]). The text gives ω7 = 6.31 THz at 300 K while Fig. 3(c) ends near 6.33 THz (reading ±0.002), a small internal difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seven peaks are visible; ω7 differs by 0.02 THz between text and Fig. 3.

### A-02: no new modes

**Check.** Fig. 2(b) shows seven continuous ridges from 4.6 to 300 K. The Td to 1T′ transition lies near 565 K [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The map shows no appearing or vanishing mode.

### A-03: fluence below damage

**Check.** 10 µJ/cm² is about two orders of magnitude below the mJ/cm² pulses used in ref. [9] (read as the arXiv version) [C-009]. Steady-state heating is a separate question (A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fluence is far below the mJ/cm² scale of switching and damage.

### A-04: fit quality

**Check.** Fig. 2(a) shows good overlap at 100 to 300 K. In the 4.6 K trace the data visibly exceed the fit amplitude beyond about 30 ps, and no residuals or fit window are given (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Residuals and their Fourier transform at each temperature.
- **Summary:** Fits are good at higher T; the 4.6 K trace departs at late delays.

### A-05: heating estimate

**Check.** Recomputed: absorbed energy density (1−R)F/λ = 0.55 × 10 µJ/cm² / 30 nm = 1.8 J/cm³ = 85 J/mol. At 300 K with C ≈ 75 J/mol K (Dulong-Petit) this is ΔT ≈ 1.1 K, consistent with "< 4 K"; a T³ estimate with θ_D = 133 K gives about 13 K at 6 K, the same order as 21 K. The number is a single-pulse estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Single-pulse numbers are reproducible to order of magnitude.

### A-06: cumulative heating

**Claim (verbatim).** "As the thermal diffusion has not been taken into account here, the realistic temperature increase is considered to be even lower." (Appendix A)

**Internal evidence.** Eq. (A1) treats one pulse. The laser repeats every 12.5 ns, so heat accumulates until diffusion carries it away; diffusion is what sets the steady-state rise, and no spot size or average power is given.

**Literature.** None needed.

**Alternatives.** Review estimate, assumption-laden: a 25 µm spot radius gives about 9 mW absorbed at 10 µJ/cm²; with an effective conductivity of a few W/m K the steady rise would be of order 10 K. It scales inversely with spot radius and conductivity and could be much smaller.

**Standard practice.** A coherent-phonon thermometry statement needs spot sizes and a steady-state estimate (P-3, P-15).

**Strongest reading.** The single-pulse increment is probably small above 40 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix A, Eq. (A1)
- **Would settle it:** Spot sizes, average power and a steady-state thermal estimate, or an in-situ thermometer such as the Raman anti-Stokes ratio.
- **Summary:** Neglecting diffusion does not bound cumulative heating at 80 MHz.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
