# Group E: High-field analysis and derived quantities

### E-01: Hysteresis gone above 25 K

**Check.** Fig. 5(a): wide loops at 1.8–15 K, a very narrow one at 25 K, none at 35 K. Ref. [22] reports the same temperature [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a); C-001
- **Summary:** The 35 K curve is a closed straight line and the 25 K loop is barely open.

### E-02: Second crystal resembles the first

**Check.** Fig. 5(a) is dominated by a diamagnetic slope that Fig. 2 lacks, and no common temperature other than 5 K exists. The second crystal has no nitrogen or Raman data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), 5(a)
- **Would settle it:** Measure one crystal on both instruments over the common ±7 T range.
- **Summary:** Both show hysteresis, but shapes and the diamagnetic slope differ visibly.

### E-03: Penetration field 2.6 T

**Claim (verbatim).** "a well-defined penetration field Hp ≈ 2.6 T" (Abstract, p. 1)

**Internal evidence.** Fig. 5(b) has three branches with different minima at positive field (about −0.35e-3, −1.0e-3 near 2.5 T and −1.8e-3 near 2 T), and the arrow picks the middle one without saying which branch is the virgin curve. The text defines Hp as intergranular and then uses it as the field of an isolated grain (E-07). The first crystal's fitted Bp is 1.5–2.15 T at 5–8 K, while the Fig. 5(c) curve gives about 2.4–2.6 T.

**Literature.** No source is needed; Ref. [36] on granular superconductors was checked as a record only.

**Alternatives.** The minimum depends on the subtracted paramagnetic function: a saturating term of 1e-3 emu size with a different knee moves it.

**Standard practice.** The subtraction procedure and its uncertainty are in an SI that was not available.

**Strongest reading.** The subtracted loop has an extremum between about 2 and 2.5 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); pp. 10–11; Fig. 8(c) inset
- **Would settle it:** Show the subtraction, label virgin and loop branches, and show the minimum for several reasonable subtraction choices.
- **Summary:** A minimum near 2.5 T exists on one branch of the subtracted data, but its identity as a penetration field is not established.

### E-04: Critical field 10.6 T

**Claim (verbatim).** "and a critical field Hc2 ≈ 10.6 T" (Abstract, p. 1)

**Internal evidence.** The branches of mg narrow gradually and merge near 11–12 T, before the 14 T turning point. Merged, they sit at about −0.25e-3 emu (+0.25e-3 at negative field), so the subtraction leaves a residual comparable to the hysteresis analysed. The 10.6 T value is the crossing of two hand-placed straight lines; the origin of its error bar is not stated.

**Authors' best reply.** The loop closes near 11 T whatever constant offset remains (p. 7), and Hc2(T) extrapolates to a Tc near the temperature where the anomalies end (Fig. 5(c)). But where hysteresis closes is where irreversibility ends; in a superconductor that lies at or below Hc2, and in a magnetic system it says nothing about Hc2. Fig. 5(c) uses three points of the same construction.

**Literature.** Comparison values from boron-doped films are resistive Hc2 [C-005], a different observable.

**Alternatives.** An irreversibility field, or a smooth fall of loop width with field from another hysteretic process.

**Standard practice.** Hc2 is normally taken from a transition that separates it from the irreversibility line.

**Strongest reading.** The hysteresis of the second crystal at 1.8 K becomes very small above about 10–11 T. That is not a critical field.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** A resistive or ac-susceptibility transition in field.
- **Summary:** The closing of a hysteresis loop, read from two tangents on subtracted data with an unexplained residual, does not measure an upper critical field.

### E-05: Critical temperature 26 K

**Check.** The fit has three points per curve, none above 15 K, with a chosen form H(0)[1−(T/Tc)^2]; the points inherit E-03 and E-04. The temperature near 25 K at which the anomalies vanish is observed; that it is a superconducting Tc is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c)
- **Would settle it:** Measure the transition directly near 20–30 K.
- **Summary:** Three temperatures up to 15 K and an assumed law give an extrapolation; 25 K does coincide with where hysteresis ends.

### E-06: Coherence length 5.6 nm

**Check.** Recomputed: sqrt(2.07e-15/(2π × 10.6)) = 5.6 nm. Ekimov et al. estimate about 10 nm for boron-doped diamond [C-013].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: p. 10; C-013
- **Would settle it:** As for E-04.
- **Summary:** The arithmetic is right, but it inherits an unestablished Hc2.

### E-07: Grain radius 99 nm

**Claim (verbatim).** "corresponding to a grain diameter of approximately 198 nm" (p. 12)

**Internal evidence.** 2.5 T / (1.2566e-6 H/m × 2e10 A/m2) = 2.5 / 2.51e4 m = 9.95e-5 m. The radius is about 99 µm and the diameter about 199 µm, not 198 nm. Conversely 99 nm with Jc = 5.84e9 A/m2 gives μ0JcR = 0.7 mT, not 2.5 T. A 0.2 mm grain contradicts the picture of small dispersed regions; also Hp was defined as intergranular.

**Literature.** The input Jc from Ref. [37] could not be checked [C-016]; the error is independent of it.

**Alternatives.** A unit slip (µm for nm) is the likely reply. It would mean grains about 0.2 mm across, against the small dispersed regions of p. 16, and a loop-derived Jc near 6e6 A/m2 against the 2e10 assumed.

**Standard practice.** The geometry factor and which Hp is meant need stating.

**Strongest reading.** With the paper's own inputs, a critical-state interpretation of 2.5 T requires either a ~100 µm length or a Jc near 2e13 A/m2 for a 99 nm radius.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: printed expression p. 11
- **Would settle it:** Recompute Rg and Jc and say whether a 200 µm superconducting grain is compatible with the data.
- **Summary:** The printed expression evaluates to 99 µm, a factor of 1000 larger than stated.

### E-08: Critical current density 5.84e9 A/m2

**Claim (verbatim).** "We obtain Jc = 5.84 × 109 A/m2" (p. 12)

**Internal evidence.** Rg was obtained by assuming Jc = 2e10 A/m2 and is then used to derive a different Jc (3.4 times smaller). With Rg = 99 µm instead of 99 nm the same relation gives about 6e6 A/m2. The printed formula sets a moment difference equal to Jc R (units of magnetization), and dividing by the total sample volume assumes the whole crystal is one grain population filling it.

**Literature.** Bean critical-state relations connect Jc to magnetization per volume and specimen size [C-020].

**Alternatives.** The SI, not available, may define the normalisation; it cannot remove the dependence on Rg. A volume-normalised loop width of order 1e-3 emu over 3.4 mm3 gives the printed value only with R = 99 nm.

**Standard practice.** An independent size or fraction is needed.

**Strongest reading.** No usable Jc is obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: p. 11
- **Would settle it:** Give the hysteresis per superconducting volume, the superconducting fraction and the grain size from an independent measurement.
- **Summary:** It rests on the wrong grain radius, a circular use of an assumed Jc and a formula printed with moment on one side.

### E-09: One order below Buga

**Check.** The ratio is 3.4. The values are not independent (E-08).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** State the ratio.
- **Summary:** 2e10 / 5.84e9 = 3.4, about half an order of magnitude.

### E-10: Values match boron-doped films

**Claim (verbatim).** "Kumar et al. reported values of µ0 Hc2 ≈ 11.9 T, ξGL = 7.2 nm, and Jc ≈ 1011 A/m2" (p. 12)

**Internal evidence.** The paper offers this agreement as further support for granular superconductivity.

**Literature.** Table 1 of Ref. [40] lists Hc2(0) = 6.3, 7.2, 7.3 T, the paramagnetic limit HcP = 9.0, 10.9, 11.9 T and ξ = 7.2, 6.7, 6.7 nm for films with Tc 5.3–7.2 K; self-field Jc is of order 1e10 to 3e11 A/m2 [C-005].

**Alternatives.** The general comparison survives: 6–7 T and 10.6 T are the same order, and p. 11 also cites Refs. [24, 25] for comparability (not opened here). So this is a correction to the quoted numbers.

**Standard practice.** Comparisons should use the same observable.

**Strongest reading.** The boron-doped films have Hc2(0) near 6–7 T and ξ near 7 nm; order-of-magnitude similarity of ξ does not test superconductivity here.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Quote Hc2 from the source's Table 1 and revisit the claimed consistency.
- **Summary:** In the source 11.9 T is a Pauli limit; measured Hc2(0) is 6.3–7.3 T, and 7.2 nm belongs to the 6.3 T film.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
