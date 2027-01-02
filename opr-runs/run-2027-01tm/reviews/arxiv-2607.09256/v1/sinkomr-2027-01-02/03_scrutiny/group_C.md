# Phase 3: Group C, Room-temperature observations

### C-01: JL2 negligible in sample #A

**Claim (verbatim).** "While in the sample #A at room temperature the current J c is dominated by the contributions proportional to the coefficients JcL1 and J0c in Eq. (3) and the current defined by the coefficient JL2c is negligible" (Sec. IV, p. 4)

**Internal evidence.** Refit of the Fig. 2(a) points: UG = 7 V: JL1 = 47.5 ± 1.1, JL2 = 13.8 ± 1.1 nA/W; UG = −8 V: JL1 = −124 ± 3, JL2 = −35 ± 3 nA/W. The plotted curves peak near 97°, not 90°. Fig. 3 reports no JL2.

**Literature.** Not applicable.

**Alternatives.** The same phase, 8°, at both gate voltages is what a constant offset in the zero of α would give. The paper states no calibration of α. If it is an offset, JL2 in #A is indeed small, but then every JL2 carries an uncertainty of up to about 0.28 JL1 unless the cw set-up zero is shown to differ.

**Standard practice.** The zero of α and the fit coefficients should be stated (P-2).

**Strongest reading.** JL2 is about a quarter of JL1 as plotted; whether it is intrinsic or an angle offset is open.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Tabulated fit coefficients and the measured zero of α.
- **Summary:** The plotted data of Fig. 2(a) give JL2/JL1 = 0.29 and 0.28, a roughly 8° phase shift far above the fit errors.

### C-02: Map of the polarisation-dependent current

**Claim (verbatim).** "The figure shows that, for all gate voltages, the polarization dependence of the current in sample #A is determined by the first term of Eq. (3)." (Sec. IV, Fig. 2(b))

**Internal evidence.** Fig. 2(a) at UG = −8 V has J − J0 ≈ −124 nA/W at α = 0, and Fig. 3(a) has JL1 negative for UG < 0 and positive (≈+160) near UG = 30 V. Fig. 2(b) is red (positive) at α = 0 for UG ≈ −10 V and blue (negative) for UG ≈ 30 V. Fig. 4 has JL1 positive at −13 V and negative at 37 V, against −306 and about +160 nA/W at 2.02 THz in Fig. 3(a). J0 signs in Fig. 4 agree with Fig. 3(b). The zero lines near α = 45° ± 8° also show a phase shift.

**Literature.** Not applicable.

**Alternatives.** A different sign convention or a 90° relabelling of α in Figs. 2(b) and 4 would reconcile them; none is stated.

**Standard practice.** One sign convention across figures (P-8).

**Strongest reading.** The dominant cos2α form and the change of sign with gate hold; the sign itself is inconsistent between figures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a),(b), Fig. 3(a), Fig. 4
- **Would settle it:** Replot Fig. 2(b) and Fig. 4 with one sign convention.
- **Summary:** The map is mostly cos2α, but its sign is opposite to Figs. 2(a) and 3(a); Fig. 4 also has JL1 signs opposite to Fig. 3(a).

### C-03: JL2 can dominate in sample #B

**Check.** Refit of Fig. 5(c): JL2 = 23.9 ± 0.9, JL1 = 8.6 ± 0.9 nA/W; Fig. 5(e): JL2 = −56 ± 3 against JL1 = −106 ± 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The refits of the plotted points confirm it.

### C-04: Fig. 5(f) against Fig. 5(a–e)

**Claim (verbatim).** "Panel (f): Current contributions JcL1, and JcL2 as a function of the effective gate voltage." (Fig. 5 caption, p. 6)

**Internal evidence.** Values (nA/W) from panels (a)–(e) by refit of the markers, and from the curves of panel (f):

| UG (V) | JL1 (a–e) | JL1 (f) | JL2 (a–e) | JL2 (f) |
|---|---|---|---|---|
| −11 | 56 | 71 | −2.6 | +18 |
| −2 | 34 | 32 | 10 | 8 |
| 4 | 9 | 4 | 24 | 15 |
| 10 | −51 | −96 | −1.3 | −27 |
| 16 | −106 | −161 | −56 | −90 |

The refits agree with the curves drawn in (a)–(e) themselves. Only the −2 V row agrees. The differences exceed the reading and fit uncertainty (a few nA/W; somewhat more where (f) is steep).

**Literature.** Not applicable.

**Alternatives.** (f) could come from a separate continuous gate sweep with different drift, hysteresis or normalisation. The paper does not say how (f) was obtained.

**Standard practice.** Derived curves need a stated procedure (P-5).

**Strongest reading.** Both versions show JL1 changing from positive to negative with rising gate voltage. The magnitudes, and the shape of JL2, are not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)–(f)
- **Would settle it:** The raw gate sweeps, the way Fig. 5(f) was extracted, and the individual fits on the same axes.
- **Summary:** Fig. 5(f) disagrees with the fits in panels (a)–(e) of the same figure: JL2 is −3 against +18 nA/W at −11 V and differs by up to about 35 nA/W elsewhere; JL1 differs up to about twofold.

### C-05: Currents along a and c

**Claim (verbatim).** "It is seen that the current magnitudes for these two directions are very close to each other." (Sec. IV, Figs. 6(a)–(c))

**Internal evidence.** Refit (J0, JL1, JL2, nA/W): c: (90, 56, −3), (−11, −52, −1), (−30, −106, −56); a: (−65, 60, 27), (134, 23, −75), (157, 10, −52) at −11, 10, 16 V. Overall sizes are comparable; individual terms are not close. The a-pair uses small side contacts, the c-pair full-width electrodes, and no current-density conversion or a-pair resistance is given. The a-axis data also raise the question in C-06.

**Literature.** Not applicable.

**Alternatives.** A different effective width or resistance for the a-pair would rescale J^a.

**Standard practice.** Comparison of anisotropy needs geometry normalisation (P-2).

**Strongest reading.** Both directions give currents of order 100 nA/W.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Current densities with the contact geometry and converting resistance stated for each direction.
- **Summary:** The two are of the same order, but J0 differs in sign and up to about twelvefold, and currents are compared without normalising for the different contact pairs.

### C-06: Provenance of the a-axis data

**Claim (verbatim).** "Dependencies of the normalized photocurrent J c /Ps (red circles) and J a /Ps (blue circles) on the azimuth angle α measured in sample #B." (Fig. 6 caption, p. 7)

**Internal evidence.** Marker positions from the vector graphics of Fig. 6(a),(b) were compared with Fig. 4(a),(e) of Ref. [23] (arXiv:2410.17888v1) [C-001] at equal α. Correlation is 0.9999 for both panels (46 points each), with residuals of 1–2% of the signal spread after one linear rescaling, so the noise is shared: these are the same data. Fig. 6(c) does not match as closely (r = 0.91 with the 16 V panel).

Ref. [23] labels them sample #A and describes devices with Ti/Au (20/80 nm) contacts, ≈20 nm flakes and 20 nm Al2O3. This paper says sample #B (the #A/#B labels are each paper’s own) and describes Ni contacts, ≈30 nm flakes and 15 nm Al2O3. Ref. [23] measures α from the x (a) axis; this paper from c. The vertical scales differ by a factor of about 2200 (J/Ps in nA/W against J/P in pA/W), where the stated spot and device areas imply roughly 400–600.

See figures/fig6_vs_ref23.png.

**Literature.** The paper cites Ref. [23] for symmetry, theory and helicity-sensitive currents, not as the source of these points.

**Alternatives.** The two papers may share a device and one description or label may be wrong. Which is right cannot be told from the documents.

**Standard practice.** Reused data are normally marked as such (P-8).

**Strongest reading.** The a-axis angle dependences are real measured data; their sample, fabrication description and angle reference are not secured.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-001
- **Would settle it:** A statement of which device, angle reference and normalisation the Fig. 6 a-axis points have, and of any reuse from Ref. [23].
- **Summary:** The a-axis points at −11 and 10 V coincide point for point with Fig. 4 of Ref. [23], where they are labelled sample #A with different contacts and angle reference.

### C-07: Growth at lower frequency

**Claim (verbatim).** "These figures show that the magnitude of both contributions increase with the frequency decrease." (Sec. IV, Fig. 3)

**Internal evidence.** At UG = −13 V, |JL1| rises from ≈310 to ≈1150 nA/W and |J0| from ≈150 to ≈1800 between 2.02 and 0.6 THz; at 27 V from 160 to 680 and 46 to 780. The two terms scale differently (roughly f^-1.2 and f^-2), so J0/JL1 itself changes about 3–4 times, independent of power calibration. The paper does not discuss this. Three frequencies come from pulsed lines with different powers and spots; no uncertainty on Ps is given. 2.54 THz data are from sample #B and another set-up.

**Literature.** Drude absorption gives a fall with frequency [C-002], but weaker than f^-2 at ωτ ≤ 1.

**Alternatives.** Power and spot calibration differences between laser lines can shift all values at one frequency together; they cannot change J0/JL1.

**Standard practice.** An uncertainty on Ps per line (P-2).

**Strongest reading.** In sample #A both terms grow as frequency falls from 2.02 to 0.6 THz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3 shows both terms larger at 0.6 than at 2.02 THz at large gate voltages, on one device, with unstated normalisation uncertainty.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
