# Group D: Transport measurements and the sheet-resistance model

### D-01: Tc of Film A

**Claim (verbatim).** "For Film A, Tc decreases from 5.3 K, with the reduction becoming weaker at higher fluences and approaches a saturation value around 3.8 K." (Sec. III B, p. 4; Fig. 4a)

Fig. 4a: 5.26, 5.03, 4.17, 3.78, 3.76 K (+/-0.02 reading, bars about 0.04 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** 5.26 K to 3.76 K, flat between 1000 and 2000.

### D-02: Tc of Film B

**Claim (verbatim).** "Film B shows a similar decreasing trend from 6.3 K to 3.9 K but no saturating behavior is observed." (Sec. III B, p. 4; Fig. 4a)

Fig. 4a: 6.30, 5.98, 5.45, 4.74, 3.92 K. The steps are still large at the highest fluence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** 6.30 K to 3.92 K over five fluences.

### D-03: Size of the Tc reduction

**Claim (verbatim).** "The critical temperature Tc is reduced by approximately 30 % to 40 %" (Sec. IV, p. 8; Abstract, sentence 4)

(5.26 - 3.76)/5.26 = 29 % and (6.30 - 3.92)/6.30 = 38 %, at 2000 ions/nm2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** 29 % for Film A and 38 % for Film B.

### D-04: Sheet resistance rises about 5 %

**Claim (verbatim).** "whereas the room-temperature sheet resistance increases by only about 5 %" (Sec. IV, p. 8; Abstract, sentence 4; Fig. 4b)

Film A: 329 to 344 Ohm/sq (4.5 %); Film B: 284 to 301 (6.0 %). Each point has a bar of about 6 Ohm/sq, so each film's change is about 1.7 to 2.3 combined bars; the two films and the monotonic points together make a mild increase convincing. The Film B point at 1000 is excluded (D-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** 4.5 % and 6 % between the end points.

### D-05: Excluded Film B point

**Claim (verbatim).** "The data point of Film B at 1000 ions/nm2 is most likely an outlier due to a defect in one of the CL arms" (Sec. III B, p. 4)

The point (about 344 Ohm/sq, some 17 % above the neighbouring trend) clearly deviates, but no micrograph, arm-by-arm resistances or second structure is reported to show a defect. The Tc of the same structure at 1000 ions/nm2 is kept. The 5 % statement does not depend on this point.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B, Fig. 4b
- **Would settle it:** A micrograph or the individual van der Pauw configurations of that structure.
- **Summary:** No inspection or repeat measurement is shown.

### D-06: Diffusivity barely changes

**Claim (verbatim).** "Quasiparticle diffusivity of Film A and B only decreases very slightly with F" (Fig. 9 caption, p. 9)

Fig. 9: Film A has values only at 0 (0.442) and 500 (0.464 cm^2/s); it goes up. Film B goes 0.455, 0.451, 0.446, 0.428. All differences are within the bars, so D taken as constant is established; a slight decrease is seen for Film B only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Film A points at the other fluences.
- **Summary:** Film A has two points and rises; only Film B falls.

### D-07: Parameters of the resistance fit

**Claim (verbatim).** "The fit yields an initial internal defect fraction nD,0 vD = 0.99 ± 0.02 for Film A and nD,0 vD = 0.97 ± 0.02 for Film B." (Sec. III B, p. 5; Table I)

Eq. 1 [C-002] has four free parameters (a/v, nD,0 v, eta v^(2/3), rr) when d0 is fixed. Film B has four points after the exclusion (0, 100, 500, 2000), so the fit has no degrees of freedom. Film A has five, and Table I gives eta v^(2/3) = 1 exactly: exp(-F) is then negligible at every measured F > 0, so eta is not determined by the data (it looks like a bound or start value, which the paper does not say). Uncertainties 'below 2 %' on such parameters cannot be read as experimental. Rs(0) = 1644.49 x 0.9936/d0 = 326.8 Ohm/sq and Rs(2000) = 1644.49/(d0 - 0.214) = 343.6 match the plotted curve only for d0 = 5.0 nm; Film B's curve also needs d0 = 5.0 nm. The films are stated to be 4.9 and 5.1 nm. Table I also has the units of eta v^(2/3) and rr interchanged.

**Strongest reading.** The defect fraction near 1 says that the data need little saturating term; it is not an independent measure of the initial disorder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 4b, Eq. 1; C-002
- **Would settle it:** The covariance of the fit, the value of d0 used, and more fluences below 500 ions/nm2.
- **Summary:** Fit is barely or not constrained; quoted precision is not meaningful.

### D-08: Resistance rise is a thickness effect

**Claim (verbatim).** "the irradiation-induced resistance increase is dominated by the contribution associated with the effective film thickness" (Sec. III B, p. 5)

In the fit the slope at large F is carried by rr: rr x 2000 = 0.21 nm (A) and 0.18 nm (B) of 5 nm, about 4 %. Table I gives rr a 48 % uncertainty. A term linear in F in the resistivity would fit the same four or five points equally well, because Eq. 1 has only one slowly varying term. Film B's exponential term is up to about 2 % of its 6 %. The paper itself later says Si incorporation raises Rs in MoSi, which the fit would absorb into 'thickness'. No XRR, TEM or other thickness measurement after irradiation is given.

**Strongest reading.** Within Eq. 1, most of the small Rs rise is assigned to the linear term; its physical origin is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. III B; C-002
- **Would settle it:** Thickness and composition of irradiated films by XRR or cross-sectional TEM with EDX or EELS.
- **Summary:** Only the fit assigns it to thickness; thickness was not measured.

### D-09: Tc is affected much more than Rs

**Claim (verbatim).** "He-ion irradiation affects Tc of MoSi considerably stronger than Rs." (Sec. III B, p. 5)

Follows directly from Fig. 4a and 4b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** 29 to 38 % against 4.5 to 6 %.

### D-10: Agreement with Kohopaa et al.

**Claim (verbatim).** "our observation is in agreement with the reported increases in Rs" (Sec. III B, p. 4)

Ref. 34 reports that Ar or Ga irradiation raised sheet resistance in all its films, MoSi included, and raised Tc in MoSi through mixing of separate layers [C-007]. The paper states both and says the initial films differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-007
- **Summary:** Ref. 34 reports higher sheet resistance after irradiation.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
