# Phase 3: Group F, Interface degradation, origin and significance

### F-01: Omitting bakeout enhances the response

**Claim (verbatim).** "when the post-stacking bakeout step is omitted4,9-11, the junctions exhibit a more pronounced apparent non-reciprocal response within a restricted magnetic-field window" (§3.6, p. 13, Fig. 6a-c)

**Internal evidence.** Fig. 6 shows one degraded device, R, beside D. The text says "junctions". No bakeout temperature or time appears in §2, and R's twist angle, Rn, area and images are not given, although §3.6 places it in the near-30° weak-coupling regime. There is no baked twin or before/after measurement.

**Literature.** Yabuki et al. made their NbSe2 junctions without any heat treatment and report high transparency (abstract) [C-011], so skipping heating need not degrade an interface.

**Alternatives.** Different twist, area, contact quality, or a weaker current with more noise or flux trapping.

**Standard practice.** Matched devices differing only in the step, several of each (P-7).

**Strongest reading.** One unbaked junction has a larger, irregular η at low field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2; Fig. 6
- **Would settle it:** Matched baked and unbaked series with TEM.
- **Summary:** One junction (R) shows a larger response; the cause is not isolated and the bakeout is never described.

### F-02: Efficiencies approaching 30%

**Claim (verbatim).** "Deliberate interface degradation further amplifies the apparent nonreciprocity, yielding diode efficiencies approaching 30% together with an irregular magnetic-field-strength dependence." (Abstract)

**Internal evidence.** Fig. 6c (400 dpi, ±1%): maximum +25% near +10 mT, minimum -15% near -10 mT; no point reaches 30%. The irregular field dependence is clear. §3.6 says "as high as ~30%"; "approaching 30%" is a generous but tolerable rounding of 25%.

**Literature.** Not applicable.

**Alternatives.** As F-01. R's η at zero field is about +7%.

**Standard practice.** Quote the measured maximum and the number of devices.

**Strongest reading.** One junction without bakeout shows |η| up to about 25% with irregular field dependence.

The narrower statement stands, so the headline rule gives Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Would settle it:** The data point reaching 30%, or a corrected number, and more degraded devices.
- **Summary:** The plotted maximum is about 25% in one junction; the link to degradation is not isolated.

### F-03: Irregular Ic(B) in degraded junction

**Check.** Fig. 6a,b shows a peaked, asymmetric, non-monotonic boundary for R within ±0.1 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a-c
- **Summary:** Fig. 6a,b shows a sharply structured boundary.

### F-04: No accompanying twist change or new state

**Claim (verbatim).** "this enhancement does not coincide with any systematic change in θtwist or with signatures of a distinct superconducting state" (§3.6, p. 13)

**Internal evidence.** No angle for R and no temperature data for R in arXiv v2.

**Literature.** Not applicable.

**Alternatives.** R may sit at a different angle.

**Standard practice.** Report R's parameters (P-14).

**Strongest reading.** None on the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.6; Fig. 6
- **Would settle it:** R's twist angle, Rn and Ic(T).
- **Summary:** R's twist angle and temperature dependence are not given.

### F-05: Current non-uniformity mimics diode

**Check.** Villani et al. report that disorder alone can give a Josephson diode effect in graphene junctions [C-012]. The sentence says "can"; that these mechanisms act in R or D is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-012; paper: §3.6
- **Summary:** As a statement of possibility it is consistent with known disorder-driven diode effects; it is not shown to act here.

### F-06: Enhanced responses only in disordered weak junctions

**Claim (verbatim).** "enhanced diode-like responses emerge only in weakly coupled junctions exhibiting interfacial disorder and reduced transparency" (Abstract; §1; §3.6)

**Internal evidence.** At |B| ≤ 0.5 T only D (±11%) and R (-15 to +25%) exceed about 2%. At 3 T, strongly coupled B reaches 8.4% (Fig. 2e). Disorder is shown for neither: D's TEM looks like the others, R has none. Two junctions.

**Literature.** Ma et al. report a large field-free diode effect in NbSe2/NbSe2 junctions, in overdamped and underdamped devices (abstract) [C-005].

**Alternatives.** Small Ic raises fractional noise; twist.

**Standard practice.** Independent disorder measure and more devices (P-8, P-12).

**Strongest reading.** Among these devices, the large low-field η values are in the two weak or degraded ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 5b, 6
- **Would settle it:** Disorder characterisation and replicate weak junctions.
- **Summary:** Large low-field η appears only in D and R; disorder is not measured for D, and B reaches comparable values at high field.

### F-07: Disorder is the dominant origin

**Claim (verbatim).** "Our findings identify interface disorder, rather than twist-angle-controlled momentum matching, as the dominant origin of the observed diode response" (Abstract; §4)

**Internal evidence.** The evidence is D and R. Of A to F only D is near 30°, so twist, weak coupling and any disorder are confounded; no measurement shows D is disordered. Its η has opposite signs at 0.07 T in Figs. 5b and 6f (field direction not stated). R was degraded but has no characterisation, stated angle or matched control.

**Authors' reply.** §3.6 puts R in the near-30° weak-coupling regime, so R against D compares degraded with baked at similar angle (Fig. 6), and five other angles give η ≈ 0. But this is one device each, R's angle and resistance are unreported, D's own disorder is assumed, and it cannot rank disorder against twist.

**Literature.** Ren et al. report the competing attribution (twist angle controls efficiency in NbSe2/NbSe2) [C-002]; Ma et al. report a large field-free effect in NbSe2/NbSe2 [C-005]. Villani et al. support that disorder can cause a diode effect in another system [C-012].

**Alternatives.** Noise on small currents; twist; flux trapping; contact or flake switching. Not excluded.

**Standard practice.** Vary disorder at fixed angle and angle at fixed disorder, with replicates (P-7, P-12).

**Strongest reading.** An apparent nonreciprocity can be large in a weak or degraded junction and need not be intrinsic. This shows a possibility, not which origin dominates.

The claim is one of dominance, which no narrower form of the data supports; hence Critical.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 1c, 5b, 6f; C-002
- **Would settle it:** A factorial series: several baked and unbaked junctions at 0° and 30°, with switching statistics.
- **Summary:** Disorder is not measured, the only twist-unconfounded test is absent, and D's response is not shown to be reproducible.

### F-08: Benchmark for reported diode effects

**Claim (verbatim).** "This provides a revised framework for interpreting previously reported large JDEs in similar van der Waals systems6-8" (§4, p. 15; Abstract)

**Internal evidence.** No reported result is reanalysed.

**Literature.** Of the works cited, Zhao et al. (2023) is on cuprate twist junctions with a stated time-reversal-breaking mechanism [C-015], and Ren et al. attribute NbSe2 results to twist [C-002]; neither is engaged with. Ma et al. [C-005] is not addressed either.

**Alternatives.** Their mechanisms may differ from those here.

**Standard practice.** Show the criterion applied to a published case.

**Strongest reading.** Reports of diode effects in vdW junctions should exclude disorder and noise artefacts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-07
- **Basis:** C-002; C-015; C-005
- **Would settle it:** Apply a stated criterion to a reproduced literature case.
- **Summary:** A caution to check interface quality is reasonable; no framework that reinterprets those results is shown.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
