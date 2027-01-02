# 03 Scrutiny, group B: Current-voltage characteristics and critical current

### B-01: At the resolution of Fig. 2a the curves below 5 T lie on zero

**Check.** Fig. 2a shows the -3.5 to -4.5 T curves on Uy = 0 on a ±40 mV scale. The voltage noise floor is not stated (P-21); this is a note.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** At the resolution of Fig. 2a the curves below 5 T lie on zero; Fig. 4 shows sub-ohm signals just below 5 T.

### B-02: Fig. 3b and its fit give about 200 µA at 5 T, not 580 µA

**Claim (verbatim).** "In magnetic field B = 5 T, the critical current is jc = 580 μA" (Sec. 4, p. 6)

**Internal evidence.** The 1.7 K point at 5 T in Fig. 3b reads 200 ± 5 µA (log axis; 100 µA tick and the 57.8 µA point as calibration). The printed fit gives 6.095e6 × exp(-5/0.481) = 186 µA. The text says 580 µA, about the largest applied current (0.59 mA).

**Literature.** Not needed.

**Alternatives.** The text may mean the current at which a voltage first appears in Fig. 2a, a different criterion from that of Fig. 3; the paper does not say.

**Standard practice.** One definition of jc, stated (P-3, P-27).

**Strongest reading.** About 200 µA on the criterion of Fig. 3b.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** The definition of jc used for each number.
- **Summary:** Fig. 3b and its fit give about 200 µA at 5 T, not 580 µA.

### B-03: Fig. 4 shows finite resistance at 0.75 µA, far below jc

**Claim (verbatim).** "The finite voltage, corresponding to the transition to a resistive state caused by the motion of the Josephson vortex system (flux-flow resistive state), appears when the critical depinning current, jc(B∥), becomes less than the maximum applied external current." (Sec. 4, p. 6)

**Internal evidence.** Fig. 4, 1.7 K, 0.75 µA: R = 5.3, 17.7 and 33.7 Ω at 5.5, 6 and 6.5 T. Fig. 3b gives jc = 57.8, 25.8 and 20.7 µA at these fields. So there is a voltage at currents 77, 34 and 28 times below jc (for example 17.7 Ω × 0.75 µA = 13 µV at 6 T). At 6 T, R changes only from 17.7 Ω at 0.75 µA to 25.5 Ω at 190 µA, a factor 1.4 over a factor 250 in current (at 5.5 T the factor is about 2). Fig. 3a at -9 T also shows Uy ≈ ±0.2 mV at ±19 µA, close to the quoted jc of 17.4 µA.

**Literature.** Thermally activated flux flow gives ohmic response at small current; this is what the paper's own Eq. (4), which has no current in it, assumes.

**Alternatives.** The curve may bend gradually (nonlinear resistance), and a tangent extrapolated to zero voltage then returns a current that is not a threshold.

**Standard practice.** jc is defined by a voltage criterion where the response below it is zero within noise (P-27).

**Strongest reading.** Some current scale can be read from the bend of the curves; it does not mark the start of vortex motion.

**Objection tested.** "jc is where flux flow sets in; creep gives a voltage below it." The sentence says the finite voltage appears when jc falls below the applied current, and at 6 T the resistance at 0.75 µA is already 70 % of that at 190 µA, so what lies below jc is not a small remainder. The −9 T curve of Fig. 3a does bend (about 13 Ω at 19 µA, about 45 Ω above 100 µA), so a change of slope exists there, but from a finite slope, not from zero. Fig. 4 is the even part averaged over field and current directions; a nonzero average still requires a nonzero voltage for at least one direction.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, Fig. 3b, Fig. 3a
- **Would settle it:** Uy(j) on a fine current grid with the noise floor shown, at 5.5-6.5 T, from 1 µA upward.
- **Summary:** Fig. 4 shows finite resistance at 0.75 µA, far below the quoted jc at the same field, so jc is not a threshold for the onset of voltage.

### B-04: The plotted quantity is not shown to be a depinning current, and the e

**Claim (verbatim).** "An exponential dependence of critical depinning current jc(B) for Josephson vortices is established in contrast to the power law dependences for Abrikosov vortices." (Abstract; Conclusions)

**Internal evidence.** 1.7 K: the fit uses 5, 5.5 and 6 T (200, 57.8, 25.8 µA; successive ratios 3.5 and 2.2, so the three points curve on a log plot). The points at 6.5, 7 and 9 T level off at 20.7, 19.5 and 17.8 µA. 4.2 K: 154, 77, 38.6 and 19.3 µA at 3.5-5 T, then 19.3 µA at 9 T. These four values are 8, 4, 2 and 1 times 19.3 µA, which is also the spacing of the current points in Fig. 3a; the paper does not say how jc was extracted, so its uncertainty is unknown. No error bars.

**Literature.** Ref. [3] reports exp(-B/B0) for the c-axis critical current of Bi2212 mesas [C-004]; that is a different current direction.

**Alternatives.** A power law jc ∝ B^-n fits the three 1.7 K points at least as well (n ≈ 11; rms residual in ln jc 0.08 against 0.10 for the exponential). At 4.2 K the four points from 3.5 to 5 T do follow an exponential closely (B0 = 0.72 T; rms residual in ln jc below 0.001, against 0.04 for a power law), but they halve at each 0.5 T step, sit on multiples of the current spacing and span under one decade. No Abrikosov jc is measured here for the stated contrast.

**Standard practice.** A functional form is shown over at least a decade in field or current with uncertainties and compared with alternatives (P-18, P-20).

**Strongest reading.** The extracted current scale falls steeply between 3.5 and 5 T at 4.2 K and between 5 and 6 T at 1.7 K, then saturates near 18-20 µA.

**Severity.** Headline: the statement about a depinning current does not stand (B-03).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 3b, Fig. 3a, Fig. 4
- **Would settle it:** jc(B) from a stated voltage criterion, on a fine current and field grid, with uncertainties.
- **Summary:** The plotted quantity is not shown to be a depinning current, and the exponential covers 3-4 points over under one decade and fails above 6 T.

### B-05: The cited exponential is for c-axis current (vortices moving along the

**Claim (verbatim).** "jc(B) changes as exp(−B⁄B0) with B0 in the range of (0.5 – 0.7) T (Fig. 3b) in accordance with the expected behavior of Josephson vortices in the regime of pinning [2. 3]." (Sec. 4, p. 6)

**Internal evidence.** The paper itself quotes B0 ~ 2 T for ref. [3] (p. 7), so the agreement can only be in functional form. The paper's Introduction says refs. [2,3] measured Ux with current along c and lack intrinsic pinning effects.

**Literature.** Ref. [3] abstract [C-004]: Ic(B∥) varies as exp[-(B∥/B0)] with B0 ~ 2 T, for c-axis transport. That is 3-4 times the B0 here, in another compound and another direction of vortex motion. Ref. [2] could not be opened [C-014].

**Alternatives.** Many mechanisms give a steep fall of a critical-current-like quantity with field.

**Standard practice.** Compare like geometry, or give a model that predicts B0 for this one (P-3).

**Strongest reading.** Exponential field dependences have been reported for Josephson-vortex systems in a different geometry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; paper: p. 3
- **Would settle it:** A prediction of B0 for in-plane current and c-directed vortex motion, compared with the data.
- **Summary:** The cited exponential is for c-axis current (vortices moving along the planes) with B0 about 2 T, not for intrinsic pinning.

### B-06: The abstract of ref. [3] states both dependences

**Check.** Ref. [3] [C-004] reports 1/B^0.8-0.9 for B perpendicular and an exponential for B parallel to the planes. Ref. [2] could not be accessed [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The abstract of ref. [3] states both dependences; ref. [2] was not opened.

### B-07: 0.6 mA is the largest applied current, and the current flows in the pl

**Claim (verbatim).** "we see a tendency toward a transition to the main resistive branch of the system of intrinsic Josephson junctions in the Nd2-xCexCuO4/SrTiO3 films (critical transition current jc* ~ 0.6 mA)." (Sec. 4, p. 6)

**Internal evidence.** The arrow marks the end of the current range, where the curves show horizontal segments. The current density is 0.6 mA/(520 nm × 0.8 mm) = 1.4e6 A/m² (144 A/cm²), along the CuO2 planes (Fig. 1), whereas the quasiparticle branch of intrinsic junctions is reached with current along c.

**Literature.** Mesa studies of intrinsic junctions use c-axis current [C-011].

**Alternatives.** Current-source limit or end-of-sweep behaviour; contact heating. Not examined.

**Standard practice.** Sweep beyond the feature and in both directions.

**Strongest reading.** Something happens at the largest current used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2
- **Would settle it:** Sweeps to higher current, up and down.
- **Summary:** 0.6 mA is the largest applied current, and the current flows in the planes, not through the junctions.

### B-08: Irregular structure grows with field, but no repeat sweeps show that t

**Claim (verbatim).** "In the flux-flow regime, a series of current maxima (steps) appears on the CV characteristics in a constant magnetic field, the amplitude of which increases with increasing magnetic field" (Sec. 4, p. 7)

**Internal evidence.** Fig. 2 shows jagged, non-monotonic structure at |j| > 0.2-0.4 mA in the high-field curves, larger at higher |B|. Positions differ between the two current directions and are not listed.

**Literature.** Not needed.

**Alternatives.** Noise from flux motion, heating, or contact instability give similar jagged traces.

**Standard practice.** Overlay repeated sweeps and give maxima positions (P-20).

**Strongest reading.** The curves are structured at high field and current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Repeated up and down sweeps at one field.
- **Summary:** Irregular structure grows with field, but no repeat sweeps show that the maxima are reproducible.

### B-09: No voltage is compared with any prediction, the bias current is in-pla

**Claim (verbatim).** "Our observation of a series of current maxima in the j(Uy) dependences indicates the self-resonant features of intrinsic Josephson junctions in the Nd2-xCexCuO4 compound and their manifestation in the form of Fiske steps." (Sec. 4, p. 8)

**Internal evidence.** Eq. (1) is never evaluated. An order-of-magnitude estimate, assuming a mode velocity c0 = 3e5 m/s: the velocity-matching voltage per junction is B·s·c0 = 9 T × 0.6 nm × 3e5 m/s = 1.6 mV, while 0.8 mm of film holds 1.3e6 junctions and the whole voltage is about 20-30 mV. Matching Eq. (1) would need only about 20 active junctions, which is not argued. Fiske spacing instead depends on junction length, not B; the paper gives neither.

**Literature.** Fiske steps in Bi2212 were observed with c-axis bias current [C-011, C-012], with voltage positions analysed.

**Alternatives.** Flux-motion noise, heating instabilities, contact effects; none excluded.

**Standard practice.** Step voltages against mode index, field and junction length (P-29).

**Strongest reading.** Irregular current maxima are present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2, Eq. (1); C-011; C-012
- **Would settle it:** Step voltages extracted over several sweeps and compared with a stated mode velocity and junction length.
- **Summary:** No voltage is compared with any prediction, the bias current is in-plane, and no reproducible periodic steps are shown.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
