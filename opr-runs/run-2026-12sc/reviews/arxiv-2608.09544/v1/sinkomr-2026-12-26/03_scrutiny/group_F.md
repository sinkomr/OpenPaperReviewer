# Phase 3: Group F, Interpretation of the collector comparison

### F-01: Noise conditions differ

**Check.** Fig. 5 shows the Al/Au noise below the other two by one to three orders of magnitude over much of the band. The caption gives eV²/Hz and the axis V²/Hz, which should be reconciled (Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 shows very different noise spectra.

### F-02: Cu noise slightly worse

**Claim (verbatim).** "the Cu configuration achieves superior baseline resolution despite operating under slightly worse noise conditions" (§4.2, p. 9)

**Internal evidence.** Read from Fig. 5 (±30 %): Cu/Au noise power about 1.7 at 4 Hz, 1.4 at 10 Hz, 2.6 at 30 Hz, about 40 at 1 kHz and 250 at 10 kHz. The templates rise over several milliseconds and decay over tens to hundreds of milliseconds, so most of their signal lies at low frequency. An optimal-filter estimate (caption units) with the same pulse shape and only the noise exchanged makes σ 1.5 to 1.7 times worse with the Cu spectrum.

**Literature.** None.

**Authors' reply considered.** 'Slightly worse' refers to the signal band. There it is a fair description within a factor of a few (Fig. 5, both panels), though not of the plotted band as a whole. In V²/Hz (axis label) the levels cannot be compared without each detector's signal per keV, which is not given.

**Alternatives.** The plotted spectra may not be those used for the resolutions: the same estimate does not reproduce the reported Au/Cu ratio (methods Topic 1; judged under F-04).

**Standard practice.** Noise spectra in calibrated units, from the data used for the resolution (P-19).

**Strongest reading.** Cu resolved better than Au although its plotted noise is higher: moderately so below about 30 Hz, far higher above 1 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Give signal height per keV for each detector, the noise spectra actually used and their units.
- **Summary:** Cu noise is higher as plotted, but only moderately (1.4 to 3 times in power) below about 30 Hz; it is 40 to 250 times higher from 1 to 10 kHz.

### F-03: Cu gain due to collector

**Claim (verbatim).** "indicating an improvement due to the phonon collector." (§4.2, p. 9)

**Internal evidence.** Au 267 eV and Cu 95 eV come from one assembly each. The paper's own cited best Au-collector result is 89 eV (§4.1), and [9] gives 87.8 eV (C-001), both at or below the Cu value. So this Au detector is not representative of what Au collectors reach.

**Literature.** C-001.

**Alternatives.** Operating point, TES chip, bond, interface quality or run noise of this particular Au assembly.

**Standard practice.** Replicates and matched conditions (P-5, P-17).

**Strongest reading.** This Cu assembly performed better than this Au assembly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4.1, §4.2, Table 1; C-001
- **Would settle it:** Several Au and Cu devices measured at matched operating points, or the same chip swapped between them.
- **Summary:** One device each, unequal conditions, and an Au reference three times worse than earlier Au-collector results that already beat this Cu value.

### F-04: Collector choice matters

**Claim (verbatim).** "These results show that the choice of phonon collector material plays a significant role in the signal transmission and, consequently, in improving overall remoTES detector performance." (§4.2, p. 10)

**Internal evidence.** Templates differ clearly in shape (D-03), which shows the collector assembly affects signal formation. Resolution differences are confounded with noise (F-01, F-02), with area, thickness and layout (D-01), and with one device per design. An optimal-filter estimate from Fig. 5 in the caption's units gives Al/Au about 26 times better than Au from noise and templates combined, more than the reported 12, and exchanging only the noise spectrum at fixed pulse shape changes σ by a factor of about 20 (Au to Al/Au).

The same estimate gives Au better than Cu (σ ratio Au/Cu 0.75), against 2.82 from Table 1. With the axis unit (V²/Hz) none of these ratios can be tested.

**Authors' reply considered.** The paper says noise differs and a direct quantitative comparison is complicated (p. 9), and the templates do differ. The pulse-shape part therefore stands; the sentence still draws the performance conclusion that the stated limitation does not permit.

**Literature.** None.

**Alternatives.** Noise environment, operating point and electronics.

**Standard practice.** A comparison at matched noise, or a measured collection efficiency (P-7).

**Strongest reading.** Collector design changes the pulse shape; the Al/Au assembly gave the best resolution under its own conditions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, Table 1, p. 9
- **Would settle it:** Collection efficiency (signal energy per deposited energy) for each collector at matched operating points.
- **Summary:** Pulse shapes differ between collectors; a material effect on resolution is not separated from geometry, noise and device variation.

### F-05: Mechanisms behind the improvement

**Claim (verbatim).** "This improvement is consistent with the much lower heat capacity of the Al/Au remoTES detector, its higher electron-phonon coupling, and the efficient Cooper-pair-breaking phonon absorption." (§5, p. 11)

**Internal evidence.** Heat capacity: Cu has about twice Au's value yet resolves 2.8 times better, so heat capacity does not set the ordering here. Electron-phonon coupling: the λ of normal Al does not describe superconducting Al, where the paper's own channel is pair breaking. Pair-breaking efficiency is not measured. The one identified difference that is measured, noise, is not listed.

**Authors' reply considered.** 'Consistent with' is a weak wording, and the Al/Au collector does have the lowest heat capacity (Table 1), which is in the right direction. No signal height, collection efficiency or thermal estimate shows that any of the three accounts for the gain, so the sentence stays unestablished as an explanation.

**Literature.** C-002 for λ.

**Alternatives.** Lower noise in the Al/Au run.

**Standard practice.** Pulse heights per keV and a thermal model (P-7).

**Strongest reading.** Lower collector heat capacity is in the right direction for Al/Au.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, §4.2
- **Would settle it:** Signal height per keV and collection efficiency for each detector with noise matched or divided out.
- **Summary:** No estimate or measurement ties the gain to any of the three; heat capacity does not even order Au against Cu.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
