# Phase 3: Group D, Sweep-rate comparison and model

### D-01: Follows from Eq. 1.

**Check.** With x = (kT/Q) ln(r0/r), H_TA = H_TA(0)(1 − x^(2/3))^2 falls as x rises, and dH_TA/dln r = (4/3) H_TA(0) (kT/Q) x^(-1/3) (1 − x^(2/3)), which goes to zero as T^(2/3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1
- **Summary:** Follows from Eq. 1.

### D-02: Ref. 19 reports these exponents as estimated for MFIMT; ref. 22 abstract confirms the model only.

**Check.** The abstract of ref. [22] [C-005] reports a Seeger-model fit of field hysteresis; the exponents are not in it. The preprint of ref. [19] [C-001] states p = 1/2, q = 3/2 were estimated by such a fit. The exponents enter no number in this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-001
- **Summary:** Ref. 19 reports these exponents as estimated for MFIMT; ref. 22 abstract confirms the model only.

### D-03: M to A agrees within 0.5 T, but A to M* is 3 T lower under STC.

**Claim (verbatim).** "These results provide no clear evidence of a substantial delay in the M → A and A → M* transformations." (p. 7)

**Internal evidence.** H↑ first: 38.5 (STC) and 39.0 T (ND). H↓ first: 13.8 and 16.8 T, 3 T lower under STC, the direction a delay would give. The preceding sentence calls the "first-application transformation fields" nearly identical, which holds for H↑ only.

**Literature.** Ref. [30] [C-004] finds delay at completion, not onset, at much lower fields and rates in Ni-Mn-In.

**Alternatives.** The 3 T is comparable to the bars (about ±2 T and ±1 T) and the temperatures differ.

**Strongest reading.** No delay larger than the roughly 3 T resolution is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 values; C-004
- **Would settle it:** both instruments on one specimen at one temperature, with stated field uncertainties.
- **Summary:** M to A agrees within 0.5 T, but A to M* is 3 T lower under STC.

### D-04: Temperature alone goes the wrong way, but the rate explanation needs r0 below about 2e9 T/s.

**Claim (verbatim).** "Therefore, the higher 𝜇0 𝐻↑,STC" (2nd) "cannot be explained by the temperature mismatch alone and is consistent with the reduced thermal activation during the faster field sweep." (p. 7)

**Internal evidence.** Within Eq. (1), warming lowers H_TA, so a higher field at 13 K than at 4.2 K is not a temperature effect. That half holds. The rate half needs x_STC < x_ND: 13 ln(r0/r_STC) < 4.2 ln(r0/r_ND). With r_STC = 3.5×10^7 and r_ND = 6×10^3 T/s (read from Fig. 1b, ±factor 2), this requires ln(r0/r_STC) < 4.14, that is r0 < about 2×10^9 T/s (range 0.8–4×10^9 over the rate reading). The condition is not stated and r0 is not estimated (calculation).

**Alternatives.** A different H_µ or H_0 from specimen form or M* microstructure (P-6); the paper raises microstructure but not specimen form.

**Strongest reading.** Thermal activation can produce the difference for a small enough r0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1; Fig. 1b
- **Would settle it:** fit r0 and Q0K from several rates and temperatures on one specimen.
- **Summary:** Temperature alone goes the wrong way, but the rate explanation needs r0 below about 2e9 T/s.

### D-05: The field differences are real in the plots, but attributing them to sweep rate is not isolated from specimen, temperature and microstructure differences.

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** STC minus ND: first application −0.5 T; second +5.7 T (text) or +7.8 T (Fig. 2b marker). The contrast survives B-06 and grows with the marker value. Against bar half-widths of about ±2.5 T (STC) and ±1.3 T (ND) the difference of differences is about 6 ± 4 T. It rests on one temperature per instrument and two rates.

**Literature.** Rate-dependent hysteresis is established in related alloys [C-003]. Ref. [19] [C-001] measured its samples on a different occasion, thermally contacted to a quartz block; it does not say they were powder in epoxy.

**Alternatives.** (1) Specimen form and strain: STC used re-annealed 45–63 µm powder in epoxy; the ND specimen is not described. (2) Temperature 13 K against 4.2 K. (3) Different M* produced by an 80 T bipolar ringing pulse (several field excursions) against a unipolar 60 T pulse: the paper raises this through H_µ. (4) H_0 difference, assumed zero. (5) Instrument field or baseline offsets; the agreement of the first-application H↑ argues against a large common offset. The paper states (1) nowhere and cannot separate (3) from a rate effect, so its own alternative explanation removes the need for a different sensitivity.

**Standard practice.** P-6, P-20: several rates on one specimen at one temperature.

**Authors' reply.** The paper says "suggests" and makes it conditional on H_0 and H_µ being the same in both set-ups (p. 7). That covers microstructure through H_µ, but not specimen form or mounting.

**Strongest reading.** The STC and ND second-application fields differ by more than the first-application fields do; a greater rate sensitivity of M* is one possible reason.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Experimental methods; C-001
- **Would settle it:** the same powder–epoxy specimen at the same initial temperature in both magnets, with the second pulse preceded by the same field history.
- **Summary:** The field differences are real in the plots, but attributing them to sweep rate is not isolated from specimen, temperature and microstructure differences.

### D-06: Follows from Eq. 1 with other parameters fixed.

**Check.** At fixed H_µ, H_TA(0) and r0, lowering Q0K raises x, lowers H_TA and raises dH_TA/dln r while x is small (formula in D-01; the derivative peaks near x = 0.2 and falls beyond). The next sentences state the temperature-dependence difficulty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1
- **Summary:** Follows from Eq. 1 with other parameters fixed.

### D-07: Offered as possibilities and stated as undecided by these data.

**Check.** Both are consistent with Eq. (1) and the paper says the data cannot separate them. The list is not exhaustive: specimen form and baseline differences between the instruments belong in it (D-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Summary:** Offered as possibilities and stated as undecided by these data.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
