# Phase 3: Group B, TDTR measurement

### B-01: transducer conductivity

**Check.** A standard procedure, taken as described. The value obtained, the film thickness and how it was measured are not reported (P-2), which is a note rather than a fault in the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Results, p. 7
- **Summary:** A routine step; the measured value is not reported, so it cannot be reproduced.

### B-02: two TDTR configurations

**Claim (verbatim).** "Both two-color and two-tint setup TDTR configurations were used to check the consistency of the extracted thermal conductivity." (Results, p. 7)

**Internal evidence.** No point in Fig. 3b is assigned to a setup and no comparison is stated. The acknowledgements mention another laboratory's TDTR used "for spot verification".

**Alternatives.** Some pairs of points at one spot size may be the two setups; the paper does not say.

**Standard practice.** Both values side by side.

**Strongest reading.** Two configurations were used; their agreement is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; paper: Fig. 3b; paper: Acknowledgements
- **Would settle it:** A table of κ and uncertainty for each setup, spot and frequency.
- **Summary:** No figure or number says which data came from which setup or how well they agree.

### B-03: citation for the heat-diffusion model

**Claim (verbatim).** "was analyzed using a multilayer heat diffusion model.17" (Results, p. 7)

**Internal evidence.** Fig. 3a shows a model fit.

**Literature.** Ref. 17 (Behr et al.) is a micro-Raman and photoluminescence study of 13C diamond films [C-007]. The paper's Ref. 19 (Cahill 2004) is the likely intended source (judgement from its title).

**Alternatives.** A numbering slip.

**Standard practice.** Cite the model actually used.

**Strongest reading.** A multilayer model was fitted; the citation is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Correct the reference number.
- **Summary:** A multilayer fit is shown, but Ref. 17 is a Raman study of 13C films, not the model.

### B-04: TDTR probes the enriched layer

**Check.** **Internal evidence.** sqrt(3100/(π × 1.75×10^6 × 5.02×10^6)) = 1.06×10^-5 m, as stated. At 2.4 MHz, the lowest frequency in Fig. 3b, d_p is 15.3 µm, close to the 17 µm layer, and the paper does not discuss it.

**Alternatives.** Substrate influence at 2.4 MHz. A one-dimensional estimate: thermal effusivities scale as sqrt(κ) at equal heat capacity, so for a substrate at 2200 the reflection coefficient is about 0.09, times exp(-2×17/15.3) ≈ 0.11, about 1%. The small spot reduces the depth further. This does not materially affect κ.

**Standard practice.** A layer-thickness sensitivity (P-20) would show this directly.

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); paper: Fig. 1a
- **Summary:** The estimate recomputes, and the layer-substrate contrast is small enough that lower frequencies change little.

### B-05: model captures the heat flow

**Check.** Fig. 3a shows data and fit overlapping over the whole range. Agreement does not by itself fix parameter uniqueness, and no residuals or fitted-parameter list are given (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The fit follows the data from 100 ps to 4 ns.

### B-06: sensitivity to conductivity

**Check.** The ±10% curves separate clearly below about 500 ps and nearly merge with the data at long delays. The legend labels both "10%" without signs. Sensitivity to the interface conductance and Al thickness is not shown (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The ±10% curves separate clearly at short delays.

### B-07: room-temperature conductivity

**Claim (verbatim).** "The extracted room-temperature κ of the sample is ~3100 W m-1 K-1." (Results, p. 8; Abstract; Summary)

**Internal evidence.** Read from Fig. 3b: 3090, 3160, 3070, 2840, 2800, 3050 (±30 reading), bars about ±250. Their mean is about 3000; the three larger-spot points average about 3100. The paper does not say how 3100 was formed, what the bars contain, or how many positions were measured. Fig. 4's bar is about ±250.

**Literature.** TDTR uncertainty of about 8–10% is typical, dominated by transducer heat capacity and spot size [C-013].

**Alternatives.** A systematic scale error from Al thickness, spot size or heat capacity would move all points together; no reference diamond is reported to exclude it (P-7).

**Standard practice.** An itemized uncertainty budget and a reference measurement; the sample's own substrate or a natural diamond would serve.

**Strongest reading.** κ is about 3000–3100 with an uncertainty of at least about ±8%. That supports "~3100", but not fine comparisons (see C-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-013
- **Summary:** Six fits give about 2800–3150 with roughly ±8% bars, consistent with an approximate 3100.

### B-08: no frequency dependence

**Check.** At 6 µm, values at 4.7, 5.0 and 8.8 MHz differ by at most about 250, within the bars; the 2.4 MHz point agrees with the 7.5 µm points. Spot and frequency are not varied fully independently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Points from 2.4 to 8.8 MHz agree within their bars.

### B-09: spot-size dependence

**Claim (verbatim).** "a weak spot-size dependence is observed, with slightly lower apparent κ obtained at smaller laser spot sizes." (Results, p. 8, Fig. 3b; Summary)

**Internal evidence.** 6 µm: 2840, 2800, 3050; 7.5 µm: 3160, 3070; 13.9 µm: 3090. A difference of 300 against bars of about ±250 each is below the combined uncertainty (about 350), if the bars are independent.

**Alternatives.** Scatter; spot-size measurement error; a correlated fit with interface conductance.

**Standard practice.** A wider spot range down to a few µm, with repeats (P-20).

**Strongest reading.** The data allow a reduction of up to about 10% at 6 µm but do not resolve one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Repeated measurements at radii from about 2 to 15 µm.
- **Summary:** Two 6 µm points lie about 300 low, within combined bars; the third does not.

### B-10: quasi-ballistic origin

**Claim (verbatim).** "This is due to the quasi-ballistic phonon transport effect, in which phonons with mean free paths longer than the spot size are not involved in the thermal transport." (Results, p. 8; Summary)

**Internal evidence.** Rests on B-09.

**Literature.** Wilson and Cahill find all their crystals, diamond included, follow Fourier theory at a 12 µm radius and deviate clearly below 2 µm [C-012]. A small effect at 6 µm is plausible from this but is not quantified there.

**Alternatives.** As B-09. "Not involved" also overstates the effect: long-mean-free-path phonons contribute less, not nothing.

**Standard practice.** A trend over several small radii.

**Strongest reading.** If the trend is real, quasi-ballistic transport is a plausible cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 3b; C-012
- **Would settle it:** The spot-size series of B-09 compared with a quasi-ballistic model.
- **Summary:** Quasi-ballistic reduction is known in diamond at small spots, but this trend is not resolved.

### B-11: interface conductance and surface quality

**Claim (verbatim).** "The blue symbols in Fig.3b represent thermal boundary conductance (TBC) of Al-12C ultrapure diamond interface, indicating the high quality of the sample surface and Al transducer." (Results, pp. 8–9, Fig. 3b)

**Internal evidence.** Fig. 3b gives about 110–135, printed as W m^-2 K^-1. Metal–diamond conductances are of order 10^7–10^8 W m^-2 K^-1 (recalled), so MW m^-2 K^-1 must be meant. The 13.9 µm point (about 110) differs from the others (about 125–135), although an interface property should not depend on spot size.

**Alternatives.** Fit correlation between κ and interface conductance.

**Standard practice.** A reference value for the same surface preparation (P-19). To be testable, the claim would need a stated criterion.

**Strongest reading.** The fitted conductances are positive, finite and of similar size at all conditions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** State the comparison value and surface termination, and correct the unit.
- **Summary:** "High quality" has no stated criterion; the axis unit is also wrong by a factor of a million.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
