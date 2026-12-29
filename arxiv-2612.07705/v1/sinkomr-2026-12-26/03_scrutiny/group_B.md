# Phase 3: Group B, magnetisation

### B-01: Curie-Weiss moment

**Claim (verbatim).** "χ(T ) follows the Curie-Weiss (CW) law at high temperatures (T > 100 K), yielding an effective magnetic moment µeff = 10.6 µB" (Sec. 3.2, p. 6; Fig. 2a)

**Check.** From the plotted line, χ⁻¹ = 7.57 at 100 K and 22.0 mol/emu at 300 K, so C = 200/(22.0 − 7.57) = 13.9 emu K/mol and µeff = √(8C) = 10.5 µB (±0.1); free Ho3+ is 10.61 µB. No uncertainty or χ0 term is stated (P-25) [C-020].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-020
- **Summary:** The plotted line gives about 10.5 µB, matching the free-ion value within reading error.

### B-02: Weiss temperature

**Claim (verbatim).** "the Curie-Weiss temperature θp = -17.4 K" (Sec. 3.2, p. 6)

**Internal evidence.** Pixel positions of the red line give χ⁻¹ = 0.37 ± 0.1 mol/emu at T = 0, 7.57 at 100 K and 22.0 at 300 K. Slope = (22.0 − 0.37)/300 = 0.0721 mol emu⁻¹ K⁻¹, so θp = −0.37/0.0721 = −5 ± 2 K. The quoted pair (10.6 µB, −17.4 K) would give χ⁻¹ = (100 + 17.4)/14.05 = 8.36 at 100 K, 0.8 above the plotted line, and 1.24 at T = 0.

**Literature.** A negative θp is plausible for antiferromagnetic HoNiSb. The values for polycrystals in Ref. [41] were not accessible [C-006].

**Alternatives.** A different fit than the one plotted (another range or a χ0 term) could give −17.4 K; none is stated.

**Standard practice.** The fit plotted and the parameters quoted should be the same fit (P-25).

**Strongest reading.** θp is negative and small; the plotted fit gives about −5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** The fit parameters, range and uncertainties, or the χ(T) data file.
- **Summary:** The plotted Curie-Weiss line extrapolates to about −5 K, not −17.4 K.

### B-03: Agreement with polycrystals

**Claim (verbatim).** "Similar values of the CW parameters have been reported for polycrystalline HoNiSb samples [41]." (Sec. 3.2, p. 6)

**Check.** Only the abstract of Ref. [41] was reached [C-006]; it gives no Curie-Weiss parameters. The paper should quote the numbers, the more so as its own θp does not follow from its plot (B-02).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** Quote the values of Ref. [41] next to the new ones.
- **Summary:** The cited values are not in the accessible abstract, and the paper does not quote them.

### B-04: Canting from ZFC-FC

**Claim (verbatim).** "This irreversibility may suggest a small canting of the magnetic moments from a strictly antiparallel alignment." (Sec. 3.2, p. 6; Fig. 2a inset)

**Internal evidence.** FC and ZFC differ by about 0.03 emu/mol (3%) at 2 K. M(B) at 2 K (Fig. 2b) starts near the origin and shows no resolved remanence.

**Literature.** No source is cited.

**Alternatives.** Antiferromagnetic domains, pinning, disorder-induced glassiness, or a second magnetic phase would all give a small split.

**Standard practice.** A canting claim is usually backed by hysteresis, remanence or neutron data (P-9).

**Strongest reading.** There is weak irreversibility below about 5 K. The wording is tentative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset
- **Would settle it:** M(B) hysteresis loop with remanence at 2 K, or single-crystal neutron diffraction.
- **Summary:** A few-percent ZFC-FC split has other ordinary causes and none is tested.

### B-05: Maximum at Tt

**Claim (verbatim).** "Another anomaly, appearing as a weak maximum in χ(T ), is observed at Tt = 2.5 K." (Sec. 3.2, p. 6; Fig. 2a inset)

**Internal evidence.** Read from the inset at 300 dpi, the FC maximum is near 3.0 ± 0.3 K and the ZFC maximum near 3.5 ± 0.3 K; at 2.5 K both curves are still rising.

**Literature.** The paper links 2.5 K to the Néel temperature of polycrystals in Ref. [41], which could not be read [C-006].

**Alternatives.** A feature in dχ/dT could sit at 2.5 K; none is shown.

**Standard practice.** Show the derivative if a temperature is assigned from it.

**Strongest reading.** χ has a broad maximum near 3-3.5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a inset
- **Would settle it:** Plot dχ/dT, or state how Tt was defined.
- **Summary:** The inset maxima lie near 3.0 K (FC) and 3.5 K (ZFC), not 2.5 K.

### B-06: Metamagnetic inflection

**Claim (verbatim).** "The M (B) curve exhibits a slight inflection near B = 1.25 T" (Sec. 3.2, p. 8; Fig. 2b)

**Check.** The inset dM/dB rises from 1.7 to about 2.1 and peaks broadly at 1.0-1.5 T, so there is an inflection; 1.25 T is within that range. The arrow is drawn at 1.5 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** dM/dB has a broad maximum between about 1.0 and 1.5 T.

### B-07: Reduced saturation from CEF

**Claim (verbatim).** "This value is reduced compared to the saturation magnetic moment of a free Ho3+ ion, equal to 10 µB , primarily due to the CEF effects [42]." (Sec. 3.2, p. 8)

**Internal evidence.** M(7 T) ≈ 7.1 µB and still rising.

**Literature.** Ref. [42] was not reached [C-007].

**Alternatives.** Antiferromagnetic exchange and incomplete saturation at 7 T also lower M.

**Standard practice.** A CEF plus molecular-field calculation of M(B) would apportion it (P-9).

**Strongest reading.** CEF splitting is very likely a main cause; "primarily" is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-007
- **Would settle it:** CEF calculation of M(B ∥ [001]) at 2 K with the level scheme used in Fig. 2d.
- **Summary:** The reduced moment at 7 T is measured; how much is CEF rather than exchange or field limit is not calculated.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
