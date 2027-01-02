# Group D: Elastoresistivity

### D-01: Linear resistive response

**Check.** Traces at 80, 90 and 96 K are close to linear; the c-axis traces show small hysteresis. Only three temperatures of the range in Fig. 4 are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 5, Fig. 3
- **Summary:** Fig. 3 is close to linear at the three temperatures shown.

### D-02: Opposite signs of the two responses

**Check.** Fig. 3(a) has positive slope against signed in-plane strain and Fig. 3(c) positive slope against compression, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 5, Fig. 3
- **Summary:** Compression lowers ρ along a and raises it along c.

### D-03: Peak in plane, onset along c

**Claim (verbatim).** "While the in-plane mA1g displays a sharply peaked enhancement consistent with previous reports, the c-axis response m′A1g clearly exhibits an order-parameter-like onset" (Sec. IV, p. 6, Fig. 4(a,b))

**Internal evidence.** mA1g jumps from about 9 to 41 at 92 K and falls to 26; -m'A1g rises continuously from about 0 near 94 K to 10 at 80 K. The legend of Fig. 4(b) defines -m' as d[sum]/d(2εzz) while the text defines m' = ζ/εzz, so one sign is wrong. The c-axis slopes in Fig. 3(c,d) do not match Fig. 4(b) near the transition (see D-08).

**Literature.** The in-plane peak agrees with Frachet et al. [C-001] and Liu et al. [C-003].

**Alternatives.** Different crystals and mounting could smear a c-axis peak through strain inhomogeneity.

**Standard practice.** Error bars and a second crystal.

**Strongest reading.** As claimed, qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b); C-001; C-003
- **Summary:** The two temperature dependences are clearly different in Fig. 4(a,b).

### D-04: Strain-insensitive residual resistivity

**Claim (verbatim).** "this low-temperature behavior is largely a normalization artifact arising from the strain-insensitive residual resistivity, ρ0" (Sec. IV, p. 6)

**Internal evidence.** In Fig. 2(a,b) the compressed curves reach 1.02 to 1.11 at 6 K, although the axis is labelled ρ/ρ(6K), so they are evidently divided by a common (zero-strain) value. At 6 K, using the fit of Fig. 4(c), AT^2 ≈ 4.8e-4·36 = 0.017 µΩm, under 4% of ρ0 = 0.45 µΩm. A 10% rise is therefore mostly a change of ρ0, unless A roughly triples. d ln ρ(6K)/d(-εzz) ≈ 0.10/0.0032 ≈ 30, larger than the response at 80 K (about 10). Fig. 4(c) does not show ρ0 under strain.

**Literature.** Frachet et al. introduce the normalisation by R - R0 [C-001] for their geometry; they do not establish that ρ0 is insensitive to c-axis compression.

**Alternatives.** A strain-dependent contact or geometry factor in the Montgomery conversion could raise the apparent ρ(6K); this would be a systematic error in the same data.

**Standard practice.** Fit ρ0 at each strain and show it.

**Reply from the paper.** The 6 K difference could be a geometry or contact factor, not ρ0. A factor common to all temperatures would also shift ρ at 75 K by about 10%, but Fig. 2(c,d) shows about 3% there at 0.45%. Superconducting fluctuations would lower ρ(6 K) as Tc rises, not raise it.

**Strongest reading.** ρ0 subtraction is a reasonable construction if ρ0 does not depend on strain; the figures indicate it does here.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b), Fig. 4(c)
- **Would settle it:** ρ0 fitted at each compression, or ρ(T) from 2 to 50 K at several strains.
- **Summary:** Fig. 2(a,b) shows the 6 K resistance rising by about 10% under 0.32% compression.

### D-05: Continuous increase below 60 K

**Claim (verbatim).** "the ρ0 -subtracted coefficients ([1/(ρ−ρ0 )]dρ/dε) diverge from the raw data, revealing a massive, continuous increase at temperatures below 60 K" (Sec. IV, p. 6, Fig. 4(a,b))

**Internal evidence.** The quantity is (dρ/dε)/(ρ-ρ0) = [dρ0/dε + d(ρ-ρ0)/dε]/(ρ-ρ0). The first term diverges as ρ-ρ0 falls. Estimate at 30 K: ρ-ρ0 ≈ 4.8e-4·900 = 0.43 µΩm and dρ0/d(-εzz) ≈ 30·0.45 = 14 µΩm, giving about 30, against -m' ≈ 43 plotted. Assumes the 6 K change is linear in strain and is all ρ0; ±50% in that slope moves the estimate between 16 and 47. No separate raw-data symbols can be distinguished in Fig. 4(a,b).

**Literature.** Frachet et al. show raw and subtracted coefficients side by side [C-001].

**Alternatives.** A real increase of the temperature-dependent part.

**Reply from the paper.** The increase is "consistent with previous studies [21]" (Sec. IV, p. 6). Frachet et al. do find an in-plane enhancement after subtracting R0 [C-001], so the objection is to the c-axis coefficient of Fig. 4(b), where Fig. 2(a,b) shows ρ0 moving; nothing opened supports that one.

**Standard practice.** Show raw values and propagate ρ0 uncertainty.

**Strongest reading.** The subtracted coefficients grow on cooling; how much of that is intrinsic is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b), Fig. 4(b,c); C-001
- **Would settle it:** d(ρ-ρ0)/dε with ρ0 determined at each strain.
- **Summary:** If ρ0 depends on strain, dividing by ρ-ρ0 produces a divergence by construction; raw values are not shown for comparison.

### D-06: m13 comparable and opposite

**Claim (verbatim).** "the out-of-plane cross-coupling coefficient (m13 ) is comparable in magnitude but opposite in sign to the in-plane response (m11 +m12 )" (Abstract; Conclusions; Fig. 4(e,f))

**Internal evidence.** Fig. 4(f) plots -m13: about +12 (65 K), +7.5 (80 K), then -0.8 (90 K), -3.8 (92 K), -1.6 (94 K). So m13 is positive from about 90 K up, while m11+m12 is 11-44 and positive. The ratio |m13|/(m11+m12) is about 0.56 at 65 K, 0.34 at 80 K, 0.1 at 92 K and 0.15 above TCDW. The abstract gives no temperature range. Correcting the strain relation changes the values at 80 K only mildly (m11+m12 22 to 20, m13 -7.5 to -7.7).

**Literature.** Frachet et al. infer a much larger c-axis than in-plane pressure response [C-001].

**Alternatives.** The positive values near TCDW follow from m13 = m' + 0.10(m11+m12) when m' is near zero, so they depend on ν31.

**Standard practice.** State the temperature range and uncertainties.

**Reply from the paper.** Sec. IV, p. 6 calls both responses small and featureless above TCDW, so the sign statement is about the ordered state. That covers 94 K and above, not the points at 90 and 92 K, and the abstract gives no range; the claim is narrowed, not lost.

**Strongest reading.** Well below TCDW (65-88 K), m13 is negative with 0.1-0.6 of the size of m11+m12.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(e,f)
- **Would settle it:** Uncertainties on m13 and a stated temperature range.
- **Summary:** Opposite signs hold only below about 90 K; at 90-94 K and above, Fig. 4(f) gives m13 the same sign as m11+m12.

### D-07: Piezo experiments overestimate the in-plane response

**Claim (verbatim).** "conventional in-plane piezo experiments inherently overestimate the pure in-plane symmetric response" (Sec. IV, p. 6)

**Internal evidence.** m11+m12 < mA1g requires m13 < 0. At 92 K, Fig. 4(e) gives 44 and Fig. 4(a) 41; above TCDW 11 against 8-10. The word "inherently" is also not supported: the size and sign of the admixture depend on the stack and sample Poisson ratios.

**Literature.** Liu et al. give the same mixing formula [C-003].

**Alternatives.** None.

**Standard practice.** Restrict to the temperatures where m13 < 0.

**Reply from the paper.** The sentence follows "because m13 is negative" (Sec. IV, p. 6), which holds at the Fig. 4(f) points from 65 to 88 K, and it is not repeated in the Abstract or Conclusions, which stand without it.

**Strongest reading.** Below about 88 K, on this platform, the effective coefficient exceeds m11+m12 by about 30%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,e), Eq. (1); C-003
- **Would settle it:** Restricting the statement.
- **Summary:** The paper's own points at 92 K and above TCDW show the opposite ordering.

### D-08: Order-parameter-like onset of m13

**Claim (verbatim).** "m13 exhibits a distinct, order-parameter-like onset across T CDW , fundamentally different from the strongly enhanced, peaked behavior observed in standard in-plane measurements" (Conclusions; Abstract; Fig. 4(f))

**Internal evidence.** Fig. 4(f) dips to -m13 = -3.8 at 92 K, 2 units below the fitted baseline, exactly where m11+m12 peaks, so part of the dip is the subtraction of 0.10(m11+m12). The mean of the two c-axis slopes in Fig. 3(c,d) gives -m' ≈ 1.0 at 96 K, 4.6 at 90 K and 10.5 at 80 K; Fig. 4(b,d) show about -0.3, 2.7 and 9.7 (reading uncertainty ±0.5). In-plane, Figs. 3(a,b) and 4(a) agree. The symmetry-forbidden difference channel in Fig. 4(b) is about -1 rather than 0, the size of the discrepancies.

**Literature.** Nothing opened measures m13 by this route.

**Alternatives.** A baseline or offset in the c-axis analysis; strain inhomogeneity.

**Standard practice.** Agreement between raw sweeps and extracted coefficients; uncertainties.

**Reply from the paper.** The measured -m' (Fig. 4(d)) rises monotonically with no peak, and so do the Fig. 3(c,d) means, so growth below about 88 K is secure. The dip is in the derived m13, the quantity the claim names.

**Strongest reading.** m13 has a broad monotonic growth below about 88 K, unlike the in-plane peak; its behaviour at the transition is uncertain by several units.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,d), Fig. 4(b,d,f)
- **Would settle it:** Fig. 3-type sweeps and fitted slopes at 88-96 K, with the baseline treatment stated.
- **Summary:** m13 grows below about 90 K, but it dips and changes sign at 90-94 K and Fig. 3 disagrees with Fig. 4 there.

### D-09: Mean-field exponent and coupling

**Claim (verbatim).** "A mean-field fit to the pure m13 data further corroborates the β ≈ 0.5 critical exponent, unambiguously demonstrating that the CDW order parameter in CsV3 Sb5 is intimately and fundamentally coupled to out-of-plane symmetric lattice distortions" (Conclusions; Sec. IV; Fig. 4(d,f))

**Internal evidence.** The fits have four free parameters, give TCDW = 92.11 K (m') and 90.06 K (m13) against 94 K in Fig. 4(a,b), and use reduced temperatures out to 0.3. A least-squares refit by the review of points read from Fig. 4(d,f) gives β = 0.42-0.47 with TCDW free, but 0.64 (m') and 0.70 (m13) with TCDW = 94 K, and 0.56 and 0.54 at 92 K. The fit is worse at 94 K than with TCDW free, so the data themselves favour a transition near 90-92 K, and the dρ/dT peak of this geometry is at 87 K (Fig. 2(e,f)); the exponent depends on a temperature that is not fixed independently. The m13 fit is also not independent of the m' fit: m13 is computed from it.

**Literature.** Frachet et al. find a clearly first-order transition with fluctuations [C-001]; Mu et al. find the same by NMR/NQR [C-007]. A continuous mean-field exponent does not describe a first-order jump, and a resistivity coefficient is not itself the order parameter.

**Alternatives.** Any monotonic concave onset fits a power law with a free transition temperature.

**Standard practice.** Fix TCDW independently, give the fit window and errors, and state what power of the order parameter the measured quantity should follow.

**Strongest reading.** The c-axis coefficient rises steeply just below the transition and flattens on cooling, so it follows the onset of CDW order; the exponent and the word unambiguously are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,f); C-001; C-007
- **Would settle it:** Fits with TCDW fixed from the same crystal, with uncertainties, and a model linking m13 to the order parameter.
- **Summary:** The exponent runs from 0.4 to 0.7 with the assumed TCDW, and the transition is first order.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
