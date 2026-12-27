# Group D: Field dependence and energy scaling

### D-01: Cooling towards the QCP lowers g and width

**Claim (verbatim).** "when cooling down at a field directly towards the quantum critical point, both g factor and linewidth continuously decrease" (Abstract)

**Internal evidence.** At 2.65 GHz g falls monotonically from about 3.3 to 2.86 between 0.7 K and 43 mK (vector points) and the width from 4.7 to 3.35 mT below 0.2 K. The field is not fixed: it rises from about 57 to 66 mT as g falls, so the path ends just above the 60 mT critical field.

**Literature.** None.

**Alternatives.** Fit-model effects; the line here is narrow and well resolved.

**Standard practice.** Error bars are shown for selected points.

**Strongest reading.** As written, with 'at a field' meaning fixed frequency near the critical field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a-c); Fig. 4(d)
- **Summary:** The 2.65 GHz data fall monotonically on cooling near the critical field.

### D-02: Logarithmic g(T) over two decades

**Claim (verbatim).** "the 2.65 GHz data track the T dependence in the NFL regime over two orders of magnitude. The continuous evolution in the g factor evidences a logarithmic behavior in a wide temperature range." (p. 4)

**Internal evidence.** The vector points of the 2.65 GHz curve run from 43 mK to about 1.5 K, 1.55 decades. The slope per decade is 0.34 (below 0.1 K), 0.46 (0.1-0.5 K) and 0.26 (above 0.5 K), so a single logarithm holds only approximately.

**Literature.** [C-012] (abstract) reports ESR of this compound; the logarithm claim there was not checked.

**Alternatives.** A broad crossover looks logarithmic over a limited range.

**Standard practice.** A fit with range and residuals.

**Strongest reading.** g rises monotonically with log T, roughly logarithmically, over about 1.5 decades.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** A logarithmic fit with stated range.
- **Summary:** About 1.5 decades, not two, and the logarithmic slope changes by almost a factor of two.

### D-03: Same g(T) behaviour at other frequencies

**Check.** All curves in Fig. 3(a) rise in a similar way above the Fermi-liquid region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3(a).

### D-04: Field dependence strengthens on cooling

**Check.** g(B) is flat at 500 mK and rises from 2.89 to 3.26 at 53 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain in Fig. 4(a).

### D-05: g rises logarithmically with field at 53 mK

**Check.** The 17 points (vector, 65-293 mT) are fitted by a straight line in log B with rms 0.016; the last points suggest a slight saturation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A logarithm describes the 53 mK data within their scatter.

### D-06: Relaxation time rises towards the critical field

**Claim (verbatim).** "the ESR relaxation time τeff increases strongly when approaching the quantum-critical field" (p. 5)

**Internal evidence.** At 53 mK tau_eff rises from about 4 ns at 0.27-0.3 T to about 6.9 ns at 0.14 T, then stays at 6.4-6.9 ns down to 0.065 T; the point at 0.05 T is 4.5 ns.

**Literature.** None.

**Alternatives.** Field-dependent inhomogeneous width; fit background.

**Standard practice.** Error bars are absent from Fig. 4(b).

**Strongest reading.** tau_eff is larger below about 0.14 T than above 0.2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Would settle it:** More points between 60 and 100 mT with error bars.
- **Summary:** Rises from high field to 0.14 T, then is flat towards the critical field.

### D-07: Rise of tau_eff is a signature of a(B)

**Claim (verbatim).** "This is a signature of the coefficient a(B) shown in Fig. 3(d), and reflects the field dependence of the quasiparticle scattering cross section" (p. 5)

**Internal evidence.** The aT^2 term at 53 mK is 23 x 0.053^2 = 0.065 mT at 0.10 T and about 3 x 0.053^2 = 0.008 mT at 0.29 T. From tau_eff the width is h/(g muB tau) = 71.45/(g tau[ns]) mT: 3.5 mT at 0.1 T and about 5-6 mT at 0.27 T. The observed change of about 2 mT is some 30 times the change in aT^2 (0.057 mT), and has the opposite sign: a larger a near the critical field would broaden the line there and shorten tau_eff.

**Literature.** Ref. [44] reports that at 1.8 K tau_eff rises towards low field like the cross section A [C-008]; the dc resistivity data themselves are Ref. [17] [C-010].

**Alternatives.** The field dependence sits in the temperature-independent part of the width. The authors can reply that "signature" means a shared mass enhancement: tau_eff, a and A are all larger at low field. That resemblance is loose (tau_eff is flat below 0.14 T, D-06) and no link is shown.

**Standard practice.** The decomposition const(B) + a(B)T^2 should be checked against tau_eff.

**Strongest reading.** tau_eff, a and A are larger at low than at high field; the 53 mK rise is in the residual width, not in aT^2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); Fig. 4(b); C-008
- **Would settle it:** Plot const(B) and a(B)T^2 at 53 mK against the measured width.
- **Summary:** aT^2 at 53 mK is about 30 times too small and of the wrong sign; no other link to a(B) is shown.

### D-08: Consistent with fermionic critical slowing down

**Claim (verbatim).** "This picture is consistent with the scenario of a fermionic critical slowing down near a magnetic quantum phase transition [51]." (p. 5)

**Internal evidence.** The picture referred to is D-07, which the paper's numbers do not establish.

**Literature.** [C-009] concerns a THz quasiparticle excitation rate.

**Alternatives.** Narrowing by correlations in the residual width.

**Standard practice.** A quantitative prediction for the ESR width.

**Strongest reading.** The residual width is smaller near the critical field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: p. 5; C-009
- **Would settle it:** A prediction of the residual ESR width from the slowing-down scenario.
- **Summary:** Rests on D-07, and no quantitative link is given.

### D-09: Field and temperature tuning of g match

**Claim (verbatim).** "we observe a very good matching of the g factor behavior upon field-tuning and temperature-tuning towards the quantum-critical point" (Abstract)

**Internal evidence.** Vector points from Fig. 4(d): 49 g(T) at 2.65 GHz and 17 g(nu) at 53 mK, placed with hnu = kB T and nu origin 1.68 GHz. The two agree in shape, but the g(nu) points lie on average 0.02 below (rms 0.029, on a span of 0.4), mostly above 0.15 K equivalent. Both curves contain the same 2.65 GHz, 53 mK spectrum: it is the first field point and lies at the low end of the temperature curve, so agreement there is built in. A free origin and slope give a better overlap (rms 0.013) at origin 1.1-1.2 GHz and hnu = 0.8 kB T (origin 0.8-1.5 GHz, slope 0.74-0.86 within 20% of the best rms). Even with no shift, a slope of 0.65 gives rms 0.026, slightly below the value at the paper's choice.

**Literature.** None.

**Alternatives.** Two smooth, monotonic, saturating curves can be overlaid with two free parameters (origin and scale) whatever their physics.

**Standard practice.** Uncertainties on both sets and a fit of offset and scale (P-20, P-21).

**Strongest reading.** g(T) at 2.65 GHz and g(B) at 53 mK have similar saturating shapes that can be overlaid by choosing the frequency origin and scale.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Fit offset and scale with errors, using independent data sets, and test the same relation at other temperatures and frequencies.
- **Summary:** Similar shapes, but the overlap depends on a chosen origin and scale and is not best at those chosen.

### D-10: Intrinsic relation between field and temperature dependence

**Claim (verbatim).** "suggests an intrinsic relation between the frequency/field dependence in the PFL regime and the temperature dependence in the quantum critical regime" (p. 5)

**Internal evidence.** The only evidence is the overlay of D-09.

**Literature.** None.

**Alternatives.** Coincidence of two smooth crossovers after adjusting origin and scale.

**Standard practice.** The same relation at other points, or a theory that fixes origin and scale in advance.

**Strongest reading.** The two dependences look alike.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** A prediction of offset and scale tested on new data.
- **Summary:** One overlay with adjusted parameters does not establish an intrinsic relation.

### D-11: Origin must be shifted by 1.68 GHz

**Claim (verbatim).** "the origin of the frequency axis has to be shifted by 1.68 GHz" (p. 5)

**Internal evidence.** 1.68 GHz is h nu = 2 muB x 60 mT (recomputed: 1.679 GHz). Using g = 2 assumes the value the paper then infers. The measured g at 60-66 mT is about 2.9, giving about 2.4 GHz. With slope fixed at hnu = kB T the rms falls steadily with origin from 0.087 (0 GHz) to 0.029 (1.68 GHz) and, leaving out the shared first point, about 0.028 (2 GHz), with no minimum at 1.68; with free slope the best origin is 1.1-1.2 GHz.

**Literature.** None.

**Alternatives.** With a free scale no particular shift is required: origin 0 with slope 0.65 gives rms 0.026, against 0.029 for the paper's choice.

**Standard practice.** An origin obtained by fitting, with uncertainty.

**Strongest reading.** If hnu = kB T is imposed, a shift of roughly this size is needed; that scale is itself a choice.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d); p. 5
- **Would settle it:** Fit the origin with its uncertainty.
- **Summary:** The data do not require 1.68 GHz; it follows from assuming g = 2.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-11
- Registry changes made in this phase: none
