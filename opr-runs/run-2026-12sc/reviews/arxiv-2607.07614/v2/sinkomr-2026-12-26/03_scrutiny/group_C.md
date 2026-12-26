# Group C: SNTJ noise results

Values below are medians of the Fig. 3(a) trace pixels at 600 dpi, about ±0.2 quanta.

### C-01: added noise below 2 quanta over 1 GHz

**Claim (verbatim).** "adding noise of less than 2 quanta over a 1 GHz bandwidth." (Abstract)

**Internal evidence.** QARC excess is about 1.0 (median) from 6.3 to 7.5 GHz; with 0.5 quanta this is about 1.5 added. As plotted, the claim holds. The conversion carries the problems of B-02: with the plane factor (0.7-0.85) and the idler factor (about 2) both applied, excess would be about 1.4-1.7 and added noise about 1.9-2.2 quanta.

**Literature.** 1.1 quanta excess for a single KTWPA at its die [C-001] makes a value of this order plausible.

**Alternatives.** The curve also touches zero excess in places, lower than the semi-QARC at the same frequencies, which a chain with less follow-on gain should not do unless tunings or calibration differ.

**Strongest reading.** QARC added noise of about 1.5-2 quanta near 6.3-7.5 GHz, subject to the analysis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Eqs. (B1)-(B3); C-002
- **Would settle it:** Refit with signal and idler terms and one consistent eta.
- **Summary:** Plotted values comply, but the margin below 2 is within the unresolved analysis factors.

**Authors' best reply.** The plotted trace is well below 2, and [7] reports 1.1 quanta excess for one KTWPA. The reply holds for the order of magnitude; it does not show which gain and plane the 1.0 refers to.

### C-02: HEMT removed without degrading noise

**Claim (verbatim).** "provides sufficient gain that a cryogenic semiconductor follow-on amplifier can be eliminated without degradation of the system noise." (Abstract)

**Internal evidence.** Semi-QARC / QARC excess: 1.85 / 7.5 at 5.1 GHz, 1.3 / about 3 at 5.9, 2.2 / 0.9 at 6.5, 1.2 / 2.4 at 7.7, 0.75 / 5.9 at 8.5. The QARC is as good or better only from about 6.3 to 7.5 GHz. The two curves also use different tunings. Sec. III.C says the QARC has "reduced bandwidth, elevated ultimate noise" and Sec. V gives the narrower 1.2 GHz region, but the abstract sentence states no band.

**Authors' best reply.** The next abstract sentence limits the noise figure to "a 1 GHz bandwidth". That is the narrower statement established here; the sentence on removing the HEMT carries no such limit, so it needs one.

**Alternatives.** The lower QARC noise at 6.3-7.5 GHz may come from the tuning, not from removing the HEMT (P-6).

**Strongest reading.** At maximum gain, a band of about 1.2 GHz shows no penalty relative to the bandwidth-optimized semi-QARC.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); Sec. III.C
- **Would settle it:** QARC and semi-QARC at the same tuning, with and without the HEMT.
- **Summary:** True only over about 1.2 GHz; elsewhere the QARC is mostly 2-8 times noisier.

### C-03: QARC bandwidth below 5 quanta

**Check.** The QARC trace is below 5 quanta from about 5.45 to 8.35 GHz, wider than the "nearly 2 GHz" stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated bandwidth is met with margin, subject to B-02.

### C-04: semi-QARC bandwidth below 5 quanta

**Check.** The semi-QARC trace is below 5 quanta from about 4.45 to 9.35 GHz, 4.9 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches Fig. 3(a).

### C-05: semi-QARC below 2 quanta over nearly 5 GHz

**Claim (verbatim).** "we demonstrate nearly 5 GHz of bandwidth where the readout chain system excess noise is below 2 quanta." (Sec. V)

**Internal evidence.** Fig. 3(a) and Fig. 4(c) show the semi-QARC above 2 quanta from about 6.2 to 7.4 GHz (median 2.2-2.3 in 6.3-7.3 GHz; the centre of the trace is below 2 in only about 3 % of pixel columns there, although its noise spread reaches below 2). Below 2 quanta covers about 3 GHz in two pieces (about 5.0-6.1 and 7.3-9.25 GHz). Sec. III.C gives "nearly 5 GHz" for below 5 quanta.

**Authors' best reply.** The Fig. 3 caption says the semi-QARC tuning maximizes the bandwidth below 2 quanta, and the lower edge of the noisy trace dips under 2 across the band; the MR trace of Fig. 4(c) is also lower. The centre of the SNTJ trace in Figs. 3(a) and 4(c) is above 2 in mid-band, and the MR run, at another tuning, is below 2 over less than 4 GHz.

**Headline status.** Not headline: the title and abstract do not rest on the semi-QARC, which Sec. I.B calls "not the main product of this work".

**Strongest reading.** Below 5 quanta over about 4.9 GHz; below about 2.5 quanta over about 4.6 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); Fig. 4(c); Sec. III.C
- **Would settle it:** Correct the threshold or the bandwidth.
- **Summary:** The plotted trace exceeds 2 quanta across the middle of the band.

### C-06: first time

**Check.** Two web searches in this run found no earlier chain without a cryogenic semiconductor amplifier with comparable noise and bandwidth; the cascade of [C-005] keeps a HEMT. This is a limited search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** No counter-example found in a limited search.

### C-07: intrinsic limit value

**Claim (verbatim).** "the amplifier chain operates at the KTWPA added noise intrinsic limit of Nult sys,ex = 0.8 ± 0.7 quanta." (Sec. III.C)

**Internal evidence.** The central QARC trace is about 0.9-1.0, consistent with 0.8 ± 0.7. Sec. V gives "∼ 1.3 quanta" for the same limit and region. How ±0.7 was obtained is not said; Fig. 3(b) shows about 0.1-0.2 per point. B-02 applies.

**Strongest reading.** A central-band intercept near one quantum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C p. 6; Sec. V p. 8; Fig. 3(a,b)
- **Would settle it:** One value with its averaging band and uncertainty definition.
- **Summary:** Two values (0.8 ± 0.7 and about 1.3) for one limit.

### C-08: same ultimate level as semi-QARC

**Check.** In 6.3-7.5 GHz the semi-QARC is about 2.2 and the QARC about 0.95. They match only if the QARC there is compared with the semi-QARC minimum (0.75 near 8.4 GHz).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** State which frequencies are compared.
- **Summary:** At equal frequencies the two differ by about a factor of two.

### C-09: competitive over the 3 dB band

**Claim (verbatim).** "With this tuning the QARC achieves a competitive system excess noise with the semi-QARC over the QARC’s ∼2 GHz 3 dB bandwidth" (Sec. V)

**Internal evidence.** The paper gives no edges for the 3 dB band; the gain of Fig. 2(b) puts it at about 5-7 GHz. There the QARC is about 3-7 quanta below 6 GHz against 1.2-1.9 for the semi-QARC (5 against 1.2 at 5.5 GHz). It is equal or better in about 6.2-7.5 GHz.

**Authors' best reply.** "Competitive" allows a factor of two or so, and the QARC is below 2.5 quanta from about 6.1 to 7.9 GHz. That reply would hold for a 6-8 GHz band, but not for the gain band of Fig. 2(b), and the paper's own 1.2 GHz figure is the part established.

**Strongest reading.** Comparable within a factor of about 2-3 over about 2 GHz, and better over about 1.2 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. 3(a)
- **Would settle it:** A plot of the ratio QARC/semi-QARC with the 3 dB band marked.
- **Summary:** Holds for the central 1.2 GHz, not the edges of the 2 GHz.

### C-10: WAMP barely overcome

**Check.** G_sys in Fig. 3(c) and the V-shaped QARC noise follow the QARC gain, as the sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Figs. 2(b) and 3.

### C-11: cause of the semi-QARC ripple

**Claim (verbatim).** "we can conclude that the ripple in Nsys,ex for the semi-QARC is due to intermodulation distortion or spurious frequency conversion." (Sec. III.C)

**Internal evidence.** The inference assumes each stage's gain overwhelms the next stage's noise. In Fig. 2(a) KTWPA1 gives only about 7-9 dB at 6-7 GHz, where the semi-QARC noise has its broad maximum. A second-stage contribution of order 1 quantum / 6 would then be visible. No test of intermodulation is shown.

**Alternatives.** Insufficient first-stage gain; gain ripple; loss ripple; calibration ripple.

**Strongest reading.** The cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); Fig. 3(a)
- **Would settle it:** Noise against KTWPA1 gain at fixed KTWPA2 tuning.
- **Summary:** The premise of sufficient first-stage gain is doubtful where noise peaks.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
