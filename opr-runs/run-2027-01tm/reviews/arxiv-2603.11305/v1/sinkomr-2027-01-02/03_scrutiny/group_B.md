# Phase 3: Group B, Magnetotransport

### B-01: Transport data processing

**Check.** Antisymmetrization is shown with raw data (Fig. S3), which is good practice. The linear background is said to be fitted "in the field range of 9-10T" but the measurement stops at 9 T (p. 6, Fig. S3). How hysteretic branches were paired is not stated. The hysteresis ΔR is insensitive to a linear background; the high-field anomalous amplitude is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3 caption; paper: p. 6
- **Would settle it:** State the actual fit window and vary it (for example 7-9 T vs 8-9 T).
- **Summary:** The stated 9-10 T background-fit window lies beyond the 9 T data.

### B-02: Even-odd AHE dependence

**Claim (verbatim).** "a striking even-odd layer dependence of the anomalous Hall effect is revealed" (Abstract, p. 1)

**Internal evidence.** |ΔR(0 T)| at 2 K is 127 and 87 Ω (5, 7 SL) vs 10 and 7 Ω (4, 6 SL). The field-swept Rxy,A of the 4 SL film is nevertheless large (±0.55 kΩ against ±0.95 kΩ for 5 SL, Figs. 3a,b, S3). One film per thickness; 5 SL and 4 SL differ in Hall slope.

**Literature.** Even-odd behaviour of one AH component was reported for MBE films [C-001]. A later paper summarizes earlier reports of reversed or absent parity dependence in exfoliated devices [C-008], and even-SL flakes can show hysteresis [C-006].

**Alternatives.** Film-to-film differences in disorder, doping or surface state; two-component cancellation. No thickness is repeated, but the contrast alternates over four consecutive thicknesses (two odd films large, two even films small), which is not what a single anomalous film would produce.

**Standard practice.** P-4, P-6, P-11: no replicate, no independent magnetization.

**Strongest reading.** As written, read with the next sentence of the abstract, which states the dependence as hysteresis: in these four films, zero-field Hall hysteresis is about 9-18 times larger in the 5 and 7 SL films than in the 4 and 6 SL films. The field-induced anomalous signal is judged under B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Fig. 4a-c; C-001
- **Summary:** Zero-field hysteresis alternates with parity over four films, matching a prior MBE report; one film per thickness.

### B-03: Odd layers: hysteresis up to TN

**Claim (verbatim).** "Odd-layer films exhibit a large hysteresis up to the Néel temperature (~25K)" (Abstract, p. 1)

**Internal evidence.** 5 SL |ΔR| is 127 Ω at 2 K, 55 Ω at 20 K, about 0 at 23 K; 7 SL 87, 18, 3 Ω. "Large" applies at low temperature.

**Literature.** MBE films show TN of about 21-24 K for 4-7 SL [C-001], so closure near 23 K is "up to TN".

**Alternatives.** TN is not measured independently (no R(T) kink or magnetometry shown).

**Standard practice.** P-8: an R(T) anomaly would fix TN per film.

**Strongest reading.** As written, reading "~25 K" as approximate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 4c
- **Summary:** Hysteresis persists to 20 K and closes by about 23 K, close to the expected thin-film TN.

### B-04: Even layers: minimal response (abstract)

**Claim (verbatim).** "while even-layer films show minimal response, as expected for an antiferromagnet." (Abstract, p. 1)

**Internal evidence.** Zero-field ΔR is ≤10 Ω (Fig. 4c) against 87-127 Ω in the odd films. The abstract sentence sets "minimal response" against the "large hysteresis" of odd films, so the response meant is hysteresis. The 4 SL anomalous Rxy does step by about 1.1 kΩ between ±9 T (Fig. 3a), as a canting antiferromagnet in a field can; that is judged under B-05.

**Literature.** Hysteresis in even-SL MnBi2Te4 has been seen and tied to disorder or surface asymmetry [C-006, C-007].

**Alternatives.** A small remanent signal may be cancellation of two opposite components (the 4 SL ΔR changes sign twice).

**Standard practice.** P-2, P-4.

**Strongest reading.** As written: even-layer films show little remanent (zero-field) hysteresis. Small, non-zero even-layer loops are also known from the literature [C-006, C-007].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; paper: Fig. 4c; C-001
- **Summary:** In context the minimal response is hysteresis, which is an order of magnitude smaller in the even-layer films.

### B-05: AHE nearly absent in even layers

**Claim (verbatim).** "the odd-SL samples show a large anomalous Hall effect whereas this effect is nearly absent in the even-SL samples." (Conclusion, p. 9)

**Internal evidence.** At 9 T, Fig. S3b,d give anomalous Rxy of 0.56 kΩ (4 SL) and 0.95 kΩ (5 SL); ratio 0.59 (±0.05 from reading). Fig. 3a,b agree. Only the hysteretic part is nearly absent.

**Literature.** A field-induced Hall nonlinearity at spin flop is expected for a canting antiferromagnet; it is not "nearly absent".

**Alternatives.** The step could partly be multi-carrier ordinary Hall effect; the paper calls it anomalous (p. 6), so on its own definition it is large.

**Standard practice.** P-2, P-4.

**Strongest reading.** Zero-field hysteresis in Rxy is about ten times smaller in the even films. The paper's analysis is about exactly this quantity (p. 7 "virtually no hysteresis"; p. 8 and p. 9 use ΔR(H=0T)), and Fig. 3a shows the field-induced step openly, so adding "spontaneous" or "zero-field" repairs the sentence. As a headline conclusion that must be narrowed it is rated Major, although the repair is small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b; paper: Fig. S3b,d
- **Would settle it:** Write "spontaneous (zero-field) anomalous Hall effect".
- **Summary:** The 4 SL Rxy,A reaches about 0.56 kΩ, 60% of 5 SL; only the zero-field part is nearly absent.

### B-06: 2 K hysteresis contrast

**Check.** Fig. 3b shows an open loop of about 0.1-0.13 kΩ; Fig. 3a inset about 0.01 kΩ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Loops plotted at 2 K show the stated contrast.

### B-07: Hysteresis vanishes at 23-26 K

**Check.** Fig. 3b: open loop at 20 K, none at 23 K; Fig. 4c: 5 SL ΔR ≈ 0 at 23 K (7 SL about -3 Ω).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 4c
- **Would settle it:** State "between 20 and 23 K".
- **Summary:** The 5 SL loop is already closed at 23 K; closure is between 20 and 23 K.

### B-08: MR peaks are spin-flop

**Check.** Peaks at about 3.5-3.7 T at 2 K; values are consistent with the spin-flop field of about 3.5-4 T reported for MBE films [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Summary:** MR anomalies at 3-4 T at low T follow the established spin-flop assignment.

### B-09: MR falls above spin flop

**Check.** Fig. 3d: 5 SL MR turns up above about 6 T at low T and increases monotonically above HSF from 14 K. The statement holds for 4 SL (Fig. 3c). The text itself notes a net positive high-field MR in 5 SL (p. 7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Restrict the sentence to 4 SL.
- **Summary:** In the 5 SL film MR rises with field above HSF at high field and at 14-23 K.

### B-10: Spin flop persists to 20-23 K

**Check.** 4 SL shows a peak to about 20 K. In 5 SL, Fig. 3d shows a shoulder to 17 K and no clear feature at 20 K, though Fig. 4d plots a value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Define how HSF is extracted and show derivatives.
- **Summary:** In 5 SL the peak is gone by about 14-20 K; only a weak kink remains.

### B-11: Paramagnetic MR shape

**Check.** Fig. 3d (20 and 23 K) rises from 0 to about +5% at 9 T. Fig. 3c (4 SL, 23 K) falls, as stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Restrict to 4 SL and explain the 5 SL positive MR.
- **Summary:** At 20-23 K the 5 SL MR increases monotonically with field, the opposite of the statement.

### B-12: MR difference from disorder

**Check.** No mobility, STEM or XRD comparison of the two films is offered. The authors state the difficulty, so this is Minor, though it bears on the parity comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Mobility and carrier density of both films.
- **Summary:** Disorder is proposed without a disorder measurement; the text calls the origin hard to deconvolute.

### B-13: Hysteresis near spin flop in 4 SL

**Check.** Fig. S3a shows split branches near ±1.5 T in 4 SL. Calling this "near the spin-flop transition" and attributing it to flopped domains is not supported by position.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Fig. S3a
- **Would settle it:** Plot the difference of MR branches versus field.
- **Summary:** The MR hysteresis sits around ±0.5-2 T, well below the 3.7 T spin flop.

### B-14: Four-sample hysteresis comparison

**Check.** ΔR(H) in Fig. 4b: large for 5 and 7 SL, near zero for 4 and 6 SL at 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** The four plotted films show the stated difference.

### B-15: 2 T closure and spin-flop onset

**Check.** Loop closure at about 2 T matches a kink in Fig. 3d, not the peak. Association with the AFM phase is plausible (two-component reports [C-001]) but not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 4b
- **Would settle it:** Decompose the loops and compare coercive fields with magnetometry.
- **Summary:** Loop closure near 2 T coincides with an MR slope change, well below the 3.5 T spin-flop peak.

### B-16: Wasp-waist: two components

**Check.** The depression near zero field is visible (Fig. 4b). Two AH components with different coercivity are reported for MBE MnBi2Te4 [C-001] and can arise from two regions or phases [C-005]; antisites versus QL intergrowth is not distinguished.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001; C-005
- **Would settle it:** Two-component fits with their temperature dependence.
- **Summary:** A two-coercivity shape is visible; its attribution to defects rests on literature.

### B-17: Two temperature scales

**Check.** Read from Fig. 3b, consistent with the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The depression is visible to 14 K and gone by 17 K; the main loop closes by about 23 K.

### B-18: Even/odd amplitude ratio

**Check.** 2 K values read: 4 SL 10, 5 SL 127, 6 SL 7, 7 SL 87 Ω (±2 Ω): ratios 8.7 to 18.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Say "about ten times".
- **Summary:** 7 SL over 4 SL at 2 K is about 9, slightly under an order of magnitude.

### B-19: All HSF vanish near 23 K

**Check.** Fig. 4d plots HSF of 1.3-2.2 T at 23 K and zero only at about 25 K, so HSF disappears between 23 and 25 K. The paper itself says on p. 8 that the spin-flop field "vanishes near the bulk Neel temperature around 25 K", so "near 23 K" is a loose value rather than a contrary one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; paper: p. 8
- **Would settle it:** Data at 24-26 K and a defined extraction of HSF.
- **Summary:** HSF varies little with thickness but is still 1.3-2.2 T at 23 K; it vanishes between 23 and 25 K.

### B-20: Spin-flop data source

**Check.** The 6 and 7 SL MR data are not shown anywhere, and the zero values near 25 K match no measured temperature in Fig. 3 (23 and 26 K). The source and error bars of these points are not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4d
- **Would settle it:** Show 6 and 7 SL MR and say how the 25 K points were obtained.
- **Summary:** Fig. 3 holds only 4 and 5 SL and no 25 K curve, yet Fig. 4d plots 6 and 7 SL and points at 25 K.

## Group B summary

- Verdicts: 7 Supported, 10 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
