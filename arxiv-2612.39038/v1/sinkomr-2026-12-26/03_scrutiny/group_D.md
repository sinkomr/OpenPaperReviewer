# Group D: Ratiometric thermometry

### D-01: LIR3 and LIR4 definitions

**Claim (verbatim).** "Accordingly, the LIRs were defined as follows:" (p. 19, Eqs. 4 to 6)

**Internal evidence.** Eq. 4 is Cr(660-690)/Cr(735-755). In Fig. 4a (ZnAlGaO4) the 660-690 nm signal grows from 93 K to 473 K while the 735-755 nm signal changes little, so this ratio must rise; a trace of the two curves gives about 0.65 at 93 K and 2.3 at 473 K. Fig. 4b shows that sample falling from about 1.3 to 0.4: the reciprocal (about 1.5 to 0.44 from the trace). Eq. 5 is Cr(735-755)/Ni(1230-1250). In Fig. 4a at 93 K the Cr3+ signal near 745 nm is about one fifth of the Ni2+ signal near 1240 nm, yet Fig. 4c gives LIR3 of about 4.2 for that sample: the reciprocal. Eq. 6 is Ni(1230-1250)/Ni(1110-1130), which must exceed 1; Fig. 4d gives 0.01-0.8, again the reciprocal (about 0.08 at 93 K for ZnAlGaO4, as Fig. 4a shows).

**Literature.** None needed.

**Alternatives.** A different normalization could rescale a ratio but cannot reverse its direction with temperature (Eq. 4) or make LIR4 fall below 1 with the windows drawn in Fig. 4a.

**Standard practice.** A calibration curve must match its stated definition to be used. (P-11, P-12)

**Strongest reading.** SR is unchanged by inversion, since |d ln(1/X)/dT| = |d ln X/dT|, so the sensitivity values are not affected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 4-6, Fig. 4a-d
- **Would settle it:** Correct the equations or the plots
- **Summary:** Plotted LIR2, LIR3 and LIR4 are the reciprocals of Eqs. 4, 5 and 6

### D-02: SR2 of MgGa2O4

**Claim (verbatim).** "Among the investigated compositions, MgGa2O4 exhibits the highest SR2, reaching 1.13% K-1 at 218 K" (Abstract; p. 20, Fig. 4e)

**Internal evidence.** Fig. 4b: LIR2 falls smoothly from about 20 to 1.2; Fig. 4e peaks at about 1.13 %/K near 210-225 K. Cross-check: ln(18.8/1.21)/380 K = 0.72 %/K mean, compatible with that peak.

**Literature.** Ref 7, the closest Cr3+ ratio study, could not be read [C-010].

**Alternatives.** The 660-690 nm signal is small at 93 K (the plotted ratio, 735-755 over 660-690, is 18.8 there), so a baseline offset would change SR at the cold end more than at 218 K.

**Standard practice.** No uncertainty, temperature resolution or repeat run is given. (P-3, P-13, P-15)

**Strongest reading.** The ratio of these windows in this batch has a maximum relative slope of about 1.1 %/K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,e
- **Summary:** Follows from a large, smooth change of the ratio

### D-03: Host trend for SR2

**Check.** Fig. 4e: gallates 1.13 and 0.78 (ZnGa2O4 0.24) against aluminates 0.16-0.40; mixed 0.55-0.68.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Summary:** Figure shows the ordering

### D-04: LIR3 shapes

**Check.** Fig. 4c shows maxima between about 140 and 190 K, with MgGa2O4 near 270 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** Visible in Fig. 4c

### D-05: Dual-ion sensitivity near 2 %/K

**Claim (verbatim).** "The highest SR3 values were obtained for Zn-containing spinels, reaching approximately 2.0% K-1 at 350 K for ZnAl2O4 and 1.87% K-1 at approximately 440 K for ZnAlGaO4." (Abstract; p. 20, Fig. 4f)

**Internal evidence.** Fig. 4f shows the values. The ZnAl2O4 curve ends at about 353 K while still rising, so 2.0 %/K is the last point kept. In Fig. 3c the integrated Ni2+ signal there is below about 0.1 of its 93 K value (ZnAlGaO4 at 440 K: a few percent), and traces elsewhere in that panel reach -0.04.

**Literature.** Earlier Cr3+/Ni2+ ratio thermometers report larger SR [C-004, C-005].

**Alternatives.** A constant offset b in the weak Ni2+ signal I gives an apparent SR = SR_true × I/(I+b) for that factor, so an offset comparable to I changes SR by a factor of two or more. No baseline procedure is described. The narrow Ni window carries less signal than the integral in Fig. 3c.

**Standard practice.** A sensitivity alone does not fix performance: a weak or narrow window raises the temperature uncertainty [C-009]. Neither signal level nor uncertainty is given, and no reason is given for where curves stop. (P-3, P-8, P-14, P-15, P-16)

**Authors' best reply.** The curves are smooth, ZnAlGaO4 turns over near 440 K, and the abstract says only "approximately 2%". Smoothness limits random noise but not a constant offset, and the paper states no baseline procedure, so the reply does not answer the finding. ZnGa2O4 (about 1.6-1.7 %/K near 350-400 K, with more Ni2+ signal left at 350 K) suggests that a somewhat lower value is less exposed.

**Strongest reading.** The plotted ratios have relative slopes near 2 %/K at those temperatures. That these are reproducible, usable sensitivities is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 4c,f
- **Would settle it:** Signal-to-noise, baseline uncertainty and repeated-run temperature uncertainty at 350 and 440 K
- **Summary:** Both values sit where the Ni signal is close to the baseline error

### D-06: Ni-only sensitivity 2.5 %/K

**Claim (verbatim).** "with Mg0.5Zn0.5Ga2O4 exhibiting a maximum of approximately 2.5% K-1 at 130 K" (Abstract; p. 21, Fig. 4g)

**Internal evidence.** In Fig. 4g the Mg0.5Zn0.5Ga2O4 curve begins at about 133 K with 2.5 %/K; the next points are about 1.93 and 1.62. LIR4 is plotted from 93 K (Fig. 4d), but SR4 below 133 K is missing without explanation. At 133 K the ratio is only a few hundredths.

**Literature.** No comparison cited.

**Alternatives.** Where the 1110-1130 nm signal is near zero, a small offset or noise dominates d ln X/dT. The next four points extrapolate to roughly 2.3-2.4 %/K at 133 K (reviewer's estimate, assuming SR varies as 1/T^2), so the first point is within about 10% of the trend and is not by itself an outlier; MgGa2O4 has the same steep shape.

**Standard practice.** The excluded range and the temperature uncertainty would normally be stated; a weak window raises the latter [C-009]. (P-3, P-8, P-14, P-15, P-16)

**Authors' best reply.** The curve follows the trend of its neighbours, the paper says Ni2+ sensitivity is highest at low temperature, and values below 133 K would be higher still. That supports a steep slope but not its reliability: the ratio is a few hundredths, so a small offset moves SR4 a lot. ZnGa2O4 (about 2.0 %/K at 93 K) has the same exposure.

**Strongest reading.** The Ni2+ ratio of this sample has a relative slope of roughly 2 %/K near 130-150 K, rising toward low temperature. 2.5 %/K is the largest plotted value, not a shown maximum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,g
- **Would settle it:** SR4 from 93 K with uncertainties from repeated runs, and the baseline procedure
- **Summary:** First plotted point, at a ratio near zero; not a demonstrated maximum

### D-07: Complementary ranges

**Check.** Below 150 K the gallate SR4 values (about 1.6-2 %/K) exceed SR2 and SR3; above 300 K SR3 is largest. The following sentence in the paper says LIR3 where it means LIR2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e-g
- **Summary:** Ordering is clear in Fig. 4

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
