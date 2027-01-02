# Group C: Diode effect and parity alternation

### C-01: Residual current

**Check.** Fig. 2c shows average Ic/Ic(0) up to about 0.025 (nv = ±2) at 0.25 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Shown in Fig. 2.

### C-02: Origin of residual current

**Check.** A uniform circle gives zero (B-01), so a finite value needs broken symmetry; inhomogeneity (including leads) is the ordinary source. The role of thermal fluctuations is stated, not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2), Fig. 4
- **Summary:** Symmetry requires an inhomogeneity of some kind.

### C-03: Inversion symmetry broken

**Check.** A non-zero Ic+ − |Ic−| requires broken inversion symmetry; the graphene and linear devices also show it, so a non-topological source exists.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,d
- **Summary:** Diode effect implies broken inversion symmetry.

### C-04: Parity-alternating diode polarity (circle)

**Claim (verbatim).** "Its η systematically alternates in sign, being positive (negative) for even (odd) nv > 0." (p. 4, Fig. 2e)

**Internal evidence.** Read from the Fig. 2e raster, the 0.25 K signs for nv = +1…+8 are −,+,−,+,−,+,−,+ with |η| ≈ 0.05–0.2, and each plateau has several field points, each a separate field cool, that agree. ED Fig. 3a gives standard deviations within plateaus for nv = 1–6, all clear of zero at 0.25 K. ED Fig. 3d gives |ΔIc| ≈ 3–14 nA for nv = 1–4 in steps of 0.5 nA.

**Literature.** Huang and Wang [C-001] take the observation as given and do not dispute it.

**Alternatives.** Instrumental offsets or remanent field would not alternate with nv. Random inhomogeneity would have to give the same alternating pattern over eight vortex numbers (and again in the square device); independent random signs would do so with probability of order 1%, a rough estimate that assumes independence. A structured inhomogeneity can do it [C-001]; that concerns the cause (F-01), not the observation.

**Standard practice.** The Ic criterion, current step, sweep rate and switching statistics are not stated (P-23), and the AC excitation (1–10 nA) is comparable to ΔIc (P-24). The field-cool reproducibility makes these unlikely to produce the alternation; they limit the precision of |η|. One device of this geometry is shown.

**Strongest reading.** As claimed, for this device at 0.25 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, ED Fig. 3a,d
- **Summary:** Alternation is clear over several independent field cools per vortex number.

### C-05: Antisymmetry

**Check.** In Fig. 2e at 0.25 K, η ≈ 0 across nv = 0 and the signs for −1…−8 mirror those for +1…+8, as time-reversal symmetry requires; this also checks the measurement. Near nv = 0 the average Ic is so large that a small ΔIc would not show in η.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d,e
- **Summary:** Seen in Fig. 2e.

### C-06: Range of the alternation

**Claim (verbatim).** "This even-odd oscillation is highly robust, persisting up to large vortex numbers (−8 ≤ nv ≤ 8) and at temperatures as high as T ≤ 0.55 K" (p. 4, Fig. 2e, ED Fig. 3)

**Internal evidence.** At 0.25 K the pattern holds for 1 ≤ |nv| ≤ 8 and breaks beyond. At 0.55 K ED Fig. 3a shows nv = 1–6 keeping their signs, with |η| of some only 0.03–0.04; for |nv| = 5–8 individual 0.55 K points in Fig. 2e scatter to zero and occasionally across it, while plateau averages keep the expected sign as read by eye. No uncertainties are given for |nv| = 7, 8 or negative nv.

**Alternatives.** As for C-04.

**Standard practice.** Plateau means with spreads for all nv would show this directly.

**Strongest reading.** As claimed, on plateau averages; individual points at 0.55 K are noisy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, ED Fig. 3a
- **Summary:** Holds on plateau averages over the stated range.

### C-07: Alternation in the square junction

**Claim (verbatim).** "The even-odd sign reversal in the square junction remains distinct for −4 ≤ nv ≤ 5." (p. 4, Fig. 2g,h)

**Internal evidence.** Fig. 2g (0.25 K) and ED Fig. 3g,h show ΔIc < 0 at nv = +1, > 0 at +2 and +4, and the mirrored signs at negative nv; at |nv| = 3 ΔIc is very small (about 0–4 nA) with the expected sign. ED Fig. 3b gives η at 0.25 K of −0.17, +0.22, −0.08, +0.14, −0.13 for nv = 1–5. Fig. 2h as labelled shows the opposite sign (C-08); Figs. 2g, 3b and 3h agree with each other.

**Alternatives.** As for C-04. The square probes different harmonics at different nv, which the paper states.

**Strongest reading.** As claimed, with nv = ±3 weak.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, ED Fig. 3b,g,h
- **Summary:** ΔIc and the Extended Data show the alternation; Fig. 2h labelling is a separate problem.

### C-08: Fig. 2h sign

**Claim (verbatim).** "e, Diode efficiency η(B) = ∆Ic (B)/2Icavg (B). f –h, Same as c–e for the square junction." (Fig. 2 caption, panel h)

**Internal evidence.** η = ΔIc/2Icavg with Icavg > 0, so η and ΔIc share a sign. At nv = +2 (B ≈ 3 mT), Fig. 2g has ΔIc/Ic(0) ≈ +0.012 and Fig. 2f has Icavg/Ic(0) ≈ 0.028, giving η ≈ +0.2. The η axis of Fig. 2h is labelled −0.2 above zero and +0.2 below, and its points there lie above zero, so they read η ≈ −0.2 to −0.3 (0.25 K). The same reversal holds at nv = +1. ED Fig. 3h, with an upright axis, gives negative η at nv = 1 and positive at nv = 2, matching Fig. 2g.

**Alternatives.** A deliberately reversed axis plotting −η is not stated in caption or text.

**Strongest reading.** The plotted points of panel h follow panel g point for point in direction and shape, so the data are plotted correctly and the tick labels of the η axis are inverted. As labelled, the panel contradicts the formula in its caption. Graded Minor, not Cosmetic, because it reverses the displayed sign of the headline quantity. See figures/fig2gh.png.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f,g,h; ED Fig. 3b,h
- **Would settle it:** Correct the tick labels of panel h.
- **Summary:** Panel h's axis labels are inverted relative to panels f, g and ED Fig. 3.

### C-09: Why the alternation stops

**Claim (verbatim).** "Beyond these sign-alternating regimes, η for both junctions exhibits irregular B- and T -dependence. We attribute this to a steeper phase gradient along the junction at larger nv" (p. 4)

**Internal evidence.** At large |nv| and high T many η values are exactly zero or repeated values such as ±0.2 and ±0.33 (Fig. 2e,h), the ratios that arise when Ic+ and Ic− are a few current steps. For the square at nv = ±6, ±7, Icavg/Ic(0) ≈ 0.002, about 5 nA, against 0.5 nA steps seen in ED Fig. 3d.

**Alternatives.** Limited current resolution and switching noise at nA-scale Ic; the paper does not address them.

**Strongest reading.** The alternation is not resolved at these nv; disorder is one possible reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,h; ED Fig. 3d
- **Would settle it:** Remeasure high-nv points with finer current steps and repeated switching statistics.
- **Summary:** Current quantization at nA-scale Ic is not excluded as the cause of the irregularity.

### C-10: Two geometries

**Check.** One circular and one square device show the same parity-to-sign assignment, which is meaningful replication for "our" devices. The number of fabricated devices and cool-downs is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Two devices agree in sign pattern.

## Group C summary

- Verdicts: 8 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
