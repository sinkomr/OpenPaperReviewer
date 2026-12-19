# Group D: Temperature dependence and the origin of the response (Fig. 4)

Citation ids: C-001 (Zalewski, arXiv:2607.08519), C-002 (ref 8, arXiv:2306.03852), C-004 (Merlin), C-013 (ref 44 record), C-014 (Chaudhary et al., arXiv:2306.11630, full text).

Readings, Fig. 4A (units 10^-3 THz, ±0.3 reading): Sample 1: 7.1 ± 1.4 (11 K), 3.8 ± 1.7 (20 K), 2.1 ± 1.9 (30 K), 0.5 ± 1.8 (50 K), 0.4 ± 2.3 (80 K). Sample 2: 5.0 ± 1.0 (14.5 K), 3.4 ± 1.1 (20 K), 3.0 ± 1.5 (30 K), 3.2 ± 1.3 (50 K), 1.7 ± 2.3 (80 K). Fig. 4B (µrad, no error bars): ≈52 (8 K), 51 (10 K), 47 (12 K), 43 (15.5 K), gap, 32 (20 K), 19 (24 K), 13 (26 K), 7 (30 K), 3 (31–33 K), and 24 (≈1.4 K).

### D-01: Zeeman splitting follows spin polarization

**Claim (verbatim).** "The strong inverse temperature dependence verifies that, for the ... mode, the many-body spin-lattice coupling dominates over the small electronic wavefunction contribution to the magnetic response" (p. 8; Fig. 4A)

**Internal evidence.** I fitted the readings above (10 points, two samples): a/T gives a = 75 ± 9 (×10^-3 THz·K) with χ² = 2.5 for 9 degrees of freedom; a constant gives χ² = 14.7 for 9; a/T plus a constant gives a constant of 0.5 ± 1.0 (×10^-3 THz), consistent with zero. So the data favour 1/T over a constant (Δχ² = 12) and leave a temperature-independent term smaller than ≈2 × 10^-3 THz, i.e. below ≈30% of the 11 K value. Two inconsistencies in the presentation: (i) the text says the splitting saturates at ΔΩ0 = 0.008 THz "when the electrons are fully spin-polarized" and gives a tanh dependence, but the solid curve in Fig. 4A is a ≈1/T form that rises through 0.009 THz at ≈8 K and so exceeds the stated saturation; (ii) the g-factor is not given. With g = 1 the tanh factor at 11 K and 7 T is 0.21 and a 0.008 THz saturation would give 0.0017 THz at 11 K, against the measured 0.0071 ± 0.0014; the data need a g-factor of several (g = 4.3, the J = 5/2 doublet maximum, gives 0.0058 THz at 11 K, within 1σ of the measured 0.0071 ± 0.0014; Phase 7 recomputed this with a tanh(gμBB/2kT) form, whose exact convention the paper does not give). I could not check the paper's g-factor (ref 56 was not opened). "Verifies" is also too strong for a temperature dependence that any paramagnetic-spin-mediated coupling would show; Merlin (C-004) states that the large field dependence of phonon frequencies in rare-earth compounds such as CeF3 follows the average magnetic moment of the rare-earth ions (an electron-mediated coupling), so a Curie-like dependence is expected for that mechanism too and the data identify the mechanism as spin-population-mediated, not as many-body rather than single-ion.

**Literature.** C-004; C-014 (ref 14) models the phonon magnetic moment from orbit-lattice coupling in 4f paramagnets, consistent with a spin-polarization-proportional splitting.

**Alternatives.** A constant electronic contribution below ≈30% of the 11 K value cannot be excluded.

**Standard practice.** State the fit function, the g value and the parameters (P-3, P-17).

**Strongest reading.** The 7 T splitting falls with temperature roughly as 1/T from 11 K to 80 K, as for a splitting proportional to paramagnetic spin polarization, within large error bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A, p. 8 (recomputed fits)
- **Would settle it:** the fit function with g and ΔΩ0 stated, and 7 T splitting at lower temperature.
- **Summary:** 1/T fits (χ² 2.5/9) against a constant (14.7/9), but the curve exceeds the stated saturation and g is not given.

### D-02: Quasi-static PIFE gives the right order of magnitude

**Check.** Fig. 4B: the red dashed 1/T curve lies off the top of the plot (>60 µrad) below ≈15 K, ≈47 µrad at 20 K and ≈37 µrad at 25 K (±3), against 43, 32 and 15 µrad measured: ratios ≈0.7 at 15–20 K and 0.4 at 25 K. How the curve is normalized is in Supplementary Sec. 6 (not supplied), and the paper states that its Verdet constant at low temperature is extrapolated and that Raman-tensor-based amplitudes can be off by an order of magnitude (p. 10). Agreement on "the correct order of magnitude" (p. 9) is then a weak test, and if the curve were scaled to the data it would be no test.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the normalization of the dashed curve (Supplementary Sec. 6).
- **Summary:** the model curve's normalization is in the supplement and the comparison is only to within a factor 2.5.

### D-03: Fast decrease above 25 K

**Check.** Fig. 4B: 19 µrad at 24 K to ≈3 µrad at 31–33 K, a fall of a factor 6 in 8 K against a factor 1.3 for a 1/T law over the same span. Single scan, no error bars; the point-to-point scatter (about ±1 µrad above 25 K) is much smaller than the trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the plotted signal falls by a factor ≈6 from 24 to 32 K, well beyond point scatter.

### D-04: "Consistent with the phonon inverse Faraday effect from many-body spin-phonon coupling"

**Claim (verbatim).** "consistent with the phonon inverse Faraday effect from many-body spin-phonon coupling" (Abstract; p. 9; Fig. 4)

**Internal evidence.** The temperature dependence of Fig. 4B has three regions: a plateau at 8–15 K (≈43–52 µrad), a steep fall above ≈20 K, and a drop to 24 µrad at 1.4 K. The paper's quasi-static PIFE curve (1/T) matches none of these in shape (D-02), and each departure gets a separate explanation: the high-temperature fall is attributed to a shorter phonon lifetime (D-05) and the low-temperature drop to "slower spin excitation" (D-06). Neither the phonon lifetime nor the spin lifetime is measured at any temperature other than 1.4 K; Fig. 4B is at a fixed delay of 350 ps, at which the signal is ∝ n(350 ps) × τs, so a change of either lifetime changes it (a drop of τph from 281 to ≈100 ps alone reduces exp(−350/τph) by a factor of 10). In ref 8 the spin lifetime already falls from 39 ps at 10 K to 2 ps at 150 K (C-002), so τs(T) is expected to change over this range. A rise of the local temperature by absorbed pump light is another possibility, since the cryostat temperature is stated to be unreliable between 2 and 8 K and the sample absorbs multiphoton light. The pump energy of Fig. 4B is not stated. Because these alternatives and PIFE with a particular τph(T) predict the same signal at a fixed delay, the observed decrease does not discriminate between them. "Consistent with" is a weak statement, but the abstract puts it forward as a result.

**Literature.** C-002: ref 8 reports spin and phonon lifetimes against temperature for the IR mode; no such measurement exists here.

**Alternatives.** (a) τs(T); (b) heating; (c) τph(T), the authors' reading; (d) a thermally excited crystal-field population (not discussed).

**Standard practice.** Fixing the delay and varying T needs n(T) and τs(T) measured at each T (P-13).

**Strongest reading.** The Faraday signal falls strongly with temperature above ≈20 K, as expected if the phonon lifetime shortens; it is also expected if the spin lifetime shortens, and neither was measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4B; pp. 8–9; C-002
- **Would settle it:** time-resolved Raman n(t) and Faraday decay at several temperatures, with pump energy fixed and stated.
- **Summary:** the fall above 20 K is shown but ascribed to PIFE through unmeasured lifetimes; τs(T) or heating would also produce it.

**Defence pass (Phase 7).** The authors’ best reply from the paper: the claim is worded "consistent with", and the Fig. 4 caption hedges ("is attributed to", "may be caused by"); p. 9 adds that the spin lifetime may depend on the Zeeman splitting, so the paper does not claim that the curve selects one mechanism. The review already answers part of this (D-04 body: "'Consistent with' is a weak statement"). What the reply does not cover is the sentence that opens the paragraph on p. 9, "Figure 4B further distinguishes the PIFE, OIFE, and mechanical Faraday mechanisms", and the abstract’s use of the fall as support for "many-body spin-phonon coupling": at a fixed delay the signal is ∝ n(350 ps) × τs, so it distinguishes nothing until τph(T) and τs(T) are measured (the 8–15 K plateau and the drop at 1.4 K are not 1/T either). Verdict (Partially Supported) and severity (Major, headline rule) unchanged.

### D-05: Phonon decay rate rises with temperature

**Claim (verbatim).** "because in PIFE the optical phonon decay rate increases with the acoustic phonon population (8, 44), in contrast to OIFE" (p. 9)

**Internal evidence.** The statement is true as physics (three-phonon decay into acoustic phonons speeds up with their population; C-002 shows τph shortening from 0.6 to 0.1 ps between 10 and 150 K for the IR mode), but nothing in the paper measures τph of this mode against temperature. The comparison "in contrast to OIFE" is not about decay rate. A rough estimate (calculation, assuming decay into two acoustic phonons of half the mode frequency, 1.17 THz, hν/kB = 56 K): the stimulated-decay factor is 1 + 2n with n = 1/(exp(56/T) − 1), which is 1.0 at 1.4 K, 1.4 at 30 K and 1.6 at 40 K. A fall of the signal at 350 ps by a factor ≈10 needs τph to shorten by a factor ≈2.8 (from 281 to ≈100 ps), so this single channel gives too little at 30 K by itself; other channels may exist. The estimate is not a result of the paper and has an unknown error, but it shows that the explanation needs a number. Ref 44 carries a publisher correction notice on its record (C-013, record only).

**Literature.** C-002; C-013 (not opened).

**Alternatives.** See D-04.

**Standard practice.** Measured τph(T) (P-27).

**Strongest reading.** A plausible but untested explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: p. 9 (no τph(T) shown); C-002
- **Would settle it:** time-resolved Raman at 10, 20 and 30 K.
- **Summary:** the temperature fall is explained by a lifetime that is not measured at any temperature other than 1.4 K.

**Severity re-rated in Phase 7 (Major to Minor); numbers rechecked.** Recomputed: hν/k = 56.4 K for 1.175 THz; 1 + 2n = 1.000, 1.360 and 1.646 at 1.4, 30 and 40 K; τph = 98.6 ps (a factor 2.85 shorter than 281 ps) gives exp(−350/τph) a tenfold drop; all as stated. The authors’ reply is that a decay rate that grows with temperature is the generic behaviour of optical phonons (refs 8 and 44 are given for it) and that the caption words the explanation as an attribution ("is attributed to a shorter phonon lifetime", Fig. 4 caption, p. 9). That is right as physics, and the review already says so; the review’s own estimate (one decay channel, unknown error) does not refute it. Judged on the rubric tests alone, a statement that offers an untested explanation for a fall that D-03 shows is real calls for a caveat; the conclusion that the fall is consistent with PIFE is carried by D-04, which keeps its Major rating. D-05 is therefore Minor; the verdict (Unsupported) stands because τph(T) is not shown.

### D-06: Fall below 10 K, "contradicts the mechanical Faraday picture"

**Claim (verbatim).** "also decreases below 10 K. The deviation indicates slower spin excitation by the effective magnetic field and contradicts the mechanical Faraday picture" (p. 9; Fig. 4B)

**Internal evidence.** The decrease rests on one point at ≈1.4 K (24 µrad) against 51–52 µrad at 8–10 K, with no error bar, a gap from 2 to 8 K (caption) and no stated pump energy. "Slower spin excitation" is asserted; the paper suggests a Zeeman-dependent spin lifetime as an alternative on the same page. The statement about the mechanical Faraday picture depends on a temperature dependence of that mechanism which is in the supplement.

**Literature.** C-002: a longer spin lifetime at lower temperature.

**Alternatives.** Heating or beam-power effects at the lowest temperature; a changed τph at 1.4 K.

**Standard practice.** A trend needs more than one point.

**Strongest reading.** One measured point at 1.4 K lies at half the 8–10 K value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Would settle it:** several temperatures between 1.4 and 8 K with error bars.
- **Summary:** a single unflagged point at 1.4 K carries the "decrease below 10 K" and its interpretation.

### D-07: Direct crystal-field excitation is ruled out

**Claim (verbatim).** "The sharp phonon resonance and its temperature dependence further rule out direct stimulated excitation of crystal electric field (CEF) transitions" (p. 3; pp. 8–9)

**Internal evidence.** The resonance is shown in the Raman response against centrifuge frequency (Fig. 2B), not in the Faraday response, which is measured at two frequencies only (C-01). The CEF transitions of CeF3 lie at ≈140 and ≈290 cm-1, i.e. 4.2 and 8.8 THz (C-001, full text), so a direct resonance is far from 2.35 THz; the paper does not state the CEF frequencies in the main text. The "temperature dependence" would not rule out a vibronic or crystal-field route either: a crystal-field route driven through the hybrid component of the phonon has the same resonance and a related T dependence, and the paper concedes the phonon "always contains a small CEF component" (p. 8). Its argument that the hybrid term matters little rests on the phonon Zeeman splitting being small, which is qualitative (D-08). C-001 shows in the same crystal that a helicity-dependent magnetization is driven by crystal-field transitions and that the 34 µm transition hybridizes with E1g Raman phonons.

**Literature.** C-001; C-004.

**Alternatives.** Vibronic route; off-resonant electronic OIFE (flat in frequency, so excluded by the off-resonance control only if the cancellation in C-08 holds).

**Standard practice.** A Faraday spectrum against centrifuge frequency across both the phonon and the crystal-field transitions (P-8).

**Strongest reading.** Direct resonant crystal-field excitation is spectrally far (≈1.9 THz) from the drive; the data do not exclude a route through the small crystal-field admixture of the phonon.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, 3A, pp. 3, 8; C-001
- **Would settle it:** Faraday rotation against centrifuge frequency from ≈1 to 5 THz at fixed energy.
- **Summary:** direct crystal-field excitation is far in frequency, but no Faraday spectrum excludes a vibronic route.

**Defence pass (Phase 7).** The authors’ best reply from the paper: p. 4–5 notes that the scan of 1–7 THz, which contains the lowest crystal-field transition, showed only the phonon resonance; p. 8 treats the three routes in turn (an off-resonant electronic OIFE has a flat spectrum and "can be ruled out easily"; an OIFE through the CEF admixture of the phonon is proportional to the instantaneous phonon field and matters only when phonon and CEF are nearly resonant, "which is not the case for E(1)g"; PIFE needs only phonon coherence and lasts long after the pulses); and the 1.96 THz null (Fig. 3A) is the flat-spectrum test. The review had not credited that the claim as worded concerns direct excitation, for which this is a good argument: a transition at 4.2 THz or above cannot be driven resonantly by a 2.35 THz difference frequency, and the coherent OIFE of the hybrid mode cannot persist to 300 ps (D-08). It also overstated what C-001 shows: its hybridization of Raman phonons with crystal-field states concerns modes near 3.2 and 8.8 THz, not 2.35 THz. What is not answered by the paper is the route through the CEF admixture of the phonon population itself, because the statement that the admixture is small rests on the phonon Zeeman splitting being small, which is qualitative, and the Raman scan does not measure spin response; "its temperature dependence" is also not shown to discriminate. The claim therefore stands only in the narrower form "direct resonant excitation is spectrally far and the 1.96 THz null excludes a flat electronic response; the CEF admixture route is not excluded by a measurement". Verdict (Partially Supported) and severity (Major, headline rule) unchanged; the text of the Internal evidence above is corrected as stated.

### D-08: OIFE needs electronic coherence, PIFE only phonon coherence

**Check.** The qualitative argument is sound for what it covers: any contribution proportional to a coherent electronic or phonon amplitude dephases quickly (the phonon coherence is ≥6 ps, B-05), so signals at ≥300 ps can only come from populations. It does not separate a spin population from a direct lattice gyrotropy proportional to the phonon population (C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the coherence argument correctly says that only population effects survive to 300 ps, and does not claim more.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04, D-07
- Registry changes made in this phase: none
