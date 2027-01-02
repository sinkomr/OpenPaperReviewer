# Group D: Higher-temperature operation

### D-01: plateau at 1.0 K

**Check.** Fig. 5a shows plateaus from about 450 to 650 µA and a background upturn only near the end. 'Subtracted' is not defined (P-4), and background counts of order 10^3 (attributed to blackbody light in Methods) sit under the plateau.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plateau and late dark-count upturn are visible.

### D-02: plateau collapses at 1.625 K

**Check.** At 0 mA the background turns up near 368 µA and data end near 378 µA, against about 650 µA at 1.0 K. The device Tc behind '∼0.5Tc' is not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Upturn moves to about 368 µA and the plateau shrinks to about 10 µA.

### D-03: rail restores a plateau

**Claim (verbatim).** "By applying an active rail current, we mitigate localized current crowding at the edges where these premature vortices preferentially enter, systematically shifting the onset of the DCR to higher bias currents and restoring a viable detection plateau at 1.625 K." (p. 11, Fig. 5b)

**Internal evidence.** Read values (±3 µA): normalized PCR at or above 0.95 over 369–378 µA at 0 mA and 389–414 µA at 14.46 mA; background upturn from about 368 to 400 µA. The photon onset also moves up (half-rise 355 to 370 µA), so the net gain is smaller than the dark-count shift alone. The crowding mechanism is the theoretical reading, not measured here.

**Literature.** Ref. 14 reports the same behaviour at about 900 mK [C-001]; Gurevich predicts it [C-002].

**Alternatives.** Rail heating would act the opposite way. A rail-induced shift of both curves without net gain is excluded by the larger dark-count shift.

**Standard practice.** Repeat runs would be good to have.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-001
- **Summary:** The plateau widens from about 9 to 25 µA and the dark-count onset moves up with rail current.

### D-04: extends operating temperature

**Claim (verbatim).** "mitigates thermally activated intrinsic dark counts, extending the device's ability to operate at higher temperatures." (abstract)

**Internal evidence.** Fig. 5b shows a wider plateau with rail at 1.625 K. It is one elevated temperature; the gain in maximum operating temperature is not quantified, and the 0 mA plateau is narrow but not absent. The sentence claims no number.

**Literature.** Consistent with refs. 14 and 24 [C-001] [C-002].

**Alternatives.** See D-03.

**Standard practice.** A plateau width against temperature would quantify the gain.

**Strongest reading.** As written, qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** At 1.625 K the rail clearly widens the usable bias range.

### D-05: rail heating within budget

**Claim (verbatim).** "The localized heating introduced by the active rail remains well within the thermal budget of the cryogenic stage" (p. 11)

**Internal evidence.** No thermometry, dissipation estimate or wiring description.

**Literature.** Ref. 14 measured a rise of about 120 mK when biasing rails at about 10 mA, attributed to resistive coaxial cabling [C-001]. Currents here reach 14.46 mA.

**Alternatives.** Heating would oppose the dark-count improvement, so D-03 is not inflated by it; timing and temperature labels could still be affected.

**Standard practice.** Report the measured rise (P-12).

**Strongest reading.** The dark-count benefit outweighs whatever heating occurs at 1.625 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11; C-001
- **Would settle it:** Stage temperature logged against rail current.
- **Summary:** No temperature or power data for the rail.

### D-06: pathway to higher-Tc materials

**Claim (verbatim).** "also establishes a clear pathway for operating higher-Tc materials, such as NbTiN, at elevated temperatures accessible by compact 4 K cryocoolers." (p. 3; repeated p. 12)

**Internal evidence.** Only WSi at 1.0 and 1.625 K.

**Literature.** Ref. 24's mechanism is material-general in principle [C-002], but required rail currents and heating are not.

**Alternatives.** Higher sheet current densities and shorter Pearl lengths in NbTiN may change the rail current needed.

**Standard practice.** Word as a prospect.

**Strongest reading.** The result motivates trying rails on higher-Tc strips.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 5
- **Would settle it:** A rail measurement on a NbTiN strip near 4 K.
- **Summary:** No data or estimate for NbTiN; it is a prospect.

### D-07: no loss of timing tuning at high temperature

**Claim (verbatim).** "without sacrificing the spatiotemporal tuning enabled by the rail." (p. 11)

**Internal evidence.** Fig. 5 has count rates only; Fig. 3 temperature is not stated.

**Literature.** None.

**Alternatives.** Latency and jitter depend on temperature and on the lower usable bias current at 1.625 K (about 400 against 645 µA).

**Standard practice.** Measure it.

**Strongest reading.** None from the data shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5
- **Would settle it:** Fig. 3 repeated at 1.625 K.
- **Summary:** No timing data at elevated temperature are shown.

## Group D summary

- Verdicts: 4 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
