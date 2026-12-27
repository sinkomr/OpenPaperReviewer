# Group E: Dependence on Cr content (set A, 3 µm bars, 1.5 K)

### E-01: Bc increases linearly with Cr content

**Claim (verbatim).** "Figure. 6(b) shows Bc at base temperature plotted against the Cr content and reveals a linear increase." (Sec. III C, p. 8; Fig. 6b)

**Check.** Read values: Bc ≈ 12, 80, 125, 160 mT (±3) at x = 0.019, 0.032, 0.051, 0.06. A least-squares line gives 3.4 × 10³ mT per unit x with R² ≈ 0.97 and residuals up to 15 mT (calculation). So the increase is monotonic and close to linear within four points, with an x-intercept near 0.013. One device per composition; no fit is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Four points rise monotonically and fit a line with R² ≈ 0.97.

### E-02: Bc vanishes at lower T for lower x

**Claim (verbatim).** "It becomes clear that the coercive field becomes zero at lower temperatures for lower values of x." (Sec. III C, p. 8; Fig. 6a)

**Check.** Fig. 6a: Bc reaches zero at ≈ 3.5 K (x = 0.019), 7–9 K (0.032), ≈ 10 K (0.051), ≈ 12 K (0.06), from 5–10 temperatures per curve. The ordering is clear; the values have a spacing of a few kelvin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The temperature where Bc vanishes rises with x, as read from sparse points.

### E-03: Consistent with previous studies

**Claim (verbatim).** "The results given in Figs. 6(a) and (b) are expected from a classical ferromagnetism standpoint and consistent with previous studies on the same material" (Sec. III C, p. 8)

**Check.** A larger Cr content giving a larger Bc and a higher temperature of vanishing coercivity is the ordinary expectation. Of the cited works I opened only [40] (C-003): it reports Cr moments from XMCD at x = 0.05 and 0.15 (increasing with x), not coercive fields. [12]–[14] were not opened. This is a general-trend statement; the strength of the comparison could not be checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-003
- **Summary:** The trend is the ordinary one; most cited works were not opened.

### E-04: n2d increases with Cr content

**Claim (verbatim).** "In contrast, in Fig. 6(c) we find the opposite behaviour where n2d increases with increasing Cr content." (Sec. III C, p. 8; Fig. 6c)

**Check.** Read values: n2d ≈ 5.0, 7.9, 10.1, 10.5 × 10^13 cm⁻² at x = 0.019, 0.032, 0.051, 0.06 (±0.1). The trend is as stated. One device per composition, no uncertainty on n2d, and the fit window is not given (P-4, P-27). The slope used is small: ≈ 7–11 Ω/T against an AHE of 60–245 Ω, so a few percent error in the AHE background changes n2d noticeably. The Rxx values of the four bars are not monotonic in x (≈ 19.4, 29, 18.5, 30.5 kΩ, Fig. S2), which suggests sample-to-sample variation of unknown size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted n2d does rise with x, from single devices with no stated uncertainty.

### E-05: Charge-puddle explanation of the n2d trend

**Claim (verbatim).** "A possible explanation is the formation of charge puddles where similar to our study on conventionally MBE-grown CBST thin films the classical Hall analysis breaks down and gives misleading results due to the compensation of electrons and holes [15]." (Sec. III C, p. 8)

**Internal evidence.** No measurement in the paper tests it.

**Literature.** In [15] (C-001, opened) conventional films go from n- to p-type Hall sign with increasing Cr, "the carrier concentration ... seems more like a divergence before the sign is changed", and the authors explain this by puddles giving a vanishing Hall slope and apparent large density. Here the sign never changes and Cr (p-type) pushes an n-type film toward neutrality, so the direction is consistent, which makes the explanation reasonable but not demonstrated. Note the n2d here, 5–10 × 10^13 cm⁻², is several times larger than the |n2d| of ≈ 1–2.5 × 10^13 cm⁻² of the co-evaporated films in [15].

**Alternatives.** (i) A drift in Bi:Sb ("roughly 1:1") between samples, which sets the carrier type; (ii) more Te vacancies or antisites with Cr; (iii) the particles seen at x = 0.06 in Fig. S1 (secondary phase); (iv) thickness differences; (v) device-to-device variation (Rxx scatter above). Nothing in the paper excludes these.

**Standard practice.** Test by following the Hall sign and Rxx at fixed Bi:Sb through neutrality, and by gate-dependent Hall measurements (P-8, P-24).

**Strongest reading.** n2d from the Hall slope rises with x, opposite to the expected p-type trend; one possible cause is Hall analysis failing in a puddle regime, which was not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c, Fig. S1, Sec. II B p. 4; C-001
- **Would settle it:** A Cr series with the Bi:Sb ratio measured by RBS per sample, running through the Hall sign change, with gate-dependent Hall data.
- **Summary:** A hedged explanation with no test, in a regime where the Hall density is also used as a number in Fig. 7c.

### E-06: Bc and the vanishing temperature behave as expected with Cr

**Claim (verbatim).** "The coercive field and the transition temperature from ferromagnetic to paramagnetic transport signatures behave as expected if more Cr atoms are incorporated into the crystal." (Conclusion, p. 8)

**Internal evidence.** Fig. 6a and 6b (E-01, E-02), supported by the raw data of Fig. S2 where the hysteresis is already closed by ≈ 3.5 K at x = 0.019, and persists to higher temperature for larger x (curves were taken up to 35 K for x = 0.032 and 55 K for x = 0.06). The "transition temperature" in the paper is the temperature at which Bc vanishes and the text states that this is not identical with the ferromagnetic transition (C-04), so the claim is about transport signatures, as worded.

**Literature.** As E-03.

**Alternatives.** A Cr dependence of film quality and disorder acts in the same direction; with single devices these cannot be separated, but the claim does not assign a mechanism.

**Standard practice.** One device per composition is the usual scale for a materials trend in a short report (P-20).

**Strongest reading.** Both Bc(1.5 K) and the temperature at which Bc vanishes increase with Cr content over x = 0.019–0.06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, 6b; Fig. S2
- **Summary:** Both quantities rise with x in four devices, and the claim is worded for transport signatures.

### E-07: Cr as a p-type dopant

**Claim (verbatim).** "We found in our previous study [15] that Cr acts as a p … type dopant in Cr-doped (Biy Sb1−y )2 Te3 . The same result was also found by others [41]." (Sec. III C, p. 8)

**Check.** [15] (C-001, opened): "Cr is known to be a p-type dopant for the underlying ternary topological insulator", with the Hall sign going from n- to p-type as x increases. [41] Gultom et al. (C-004; abstract only): "The introduction of the Cr dopant induces a transition from n-type ((Bi0.4Sb0.6)2Te3) to p-type (Cr:(Bi0.4Sb0.6)2Te3) carriers". Both agree with the sentence; [41] was read at abstract level only. [15]'s own wording is that Cr "is known to be" p-type, so the observation there is of a sign change with x.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001, C-004
- **Summary:** [15] and the abstract of [41] both report a p-type effect of Cr.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05 (G-02, F-05)
- Registry changes made in this phase: none
