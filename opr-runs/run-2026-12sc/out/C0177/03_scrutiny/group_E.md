# Phase 3: Group E, performance outlook and significance

### E-01: Noise penalty of 15 percent

**Claim (verbatim).** "the 34 pA/√Hz level measured in Section III would increase the total noise-equivalent power of a modern low-threshold athermal phonon TES dark matter detector by 15%" (Sec. V, p. 4)

**Internal evidence.** Only the footnote gives the assumption; no frequency or noise spectrum.

**Literature.** [16] [C-012], left channel: 1.075 Ω, 4.18 fW. Calculation: I = (4.18 fW / 0.1075 Ω)^1/2 = 0.197 µA; readout NEP = 34 pA/√Hz × I × (R − R_L) = 6.5e-19 to 7.2e-19 W/√Hz for R_L = 10 to 0 mΩ (R_L assumed). Total noise read from Fig. 6 of [16] (±20% in power): about 1.4e-36, 1.0e-36 and 6e-37 W²/Hz at 0.1, 1 and 5 kHz. The quadrature increase (1 + NEP_ro²/S)^1/2 − 1 is then about 14-17%, 19-23% and 31-37%. The readout noise was converted with the DC responsivity; the electrothermal response of these sensors is about 100 µs (C-012), so above about 1 kHz these percentages are lower bounds. Against the modelled TES noise (about 3e-38 W²/Hz at low frequency) the total rises about four-fold.

**Alternatives.** The total noise in [16] includes excess shot and correlated noise that future detectors aim to remove.

**Standard practice.** State the frequency band, or give the optimum-filter resolution with and without readout noise (P-12).

**Authors' reply (defence pass).** Sec. V introduces the figure by calling the readout noise "somewhat high" and "an open problem", footnote 5 names the device and bias point, and no conclusion of the paper rests on the 15%. This answers the severity, not the number: with the frequency band stated, the paragraph's conclusion stands.

**Strongest reading.** About 15% around 100 Hz for that detector with its present excess noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-012; paper: Sec. V footnote 5
- **Would settle it:** Baseline energy resolution computed with and without the readout noise over the full band.
- **Summary:** Reproduced near 100 Hz against noise dominated by excess events; larger at higher frequency and several-fold against modelled TES noise.

### E-02: Routes to lower noise in reference 18

**Check.** Searching the full text of [18] v1 [C-013] finds stronger input coupling and parametric amplifiers, but no tone tracking with overcoupled SQUIDs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-013
- **Would settle it:** A source for the tone-tracking option.
- **Summary:** Reference 18 v1 discusses input coupling and parametric amplifiers; no tone tracking with overcoupled SQUIDs was found.

### E-03: Chips with greater bandwidth exist

**Check.** [7] [C-007] states a 1 MHz resonator bandwidth, ten times the 100 kHz design value of [9]. [17] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** Reference 7 gives 1 MHz resonators against the 100 kHz of the present chip family.

### E-04: Direct scaling to 1000 TESs per cable

**Claim (verbatim).** "it could be directly scaled to ≳1000 TESs per coaxial cable by daisy-chaining multiplexer chips to fill out the full 4–8 GHz octave" (Sec. V, p. 4)

**Internal evidence.** 65 channels in 150 MHz scales to about 1700 in 4 GHz (calculation). Sec. II gives the chip bands as about 200 MHz wide, Sec. V as 150 MHz.

**Literature.** [6] [C-006] demonstrates 1820 channels in 4-8 GHz with resonators of this family, for bolometers. [7] [C-007] uses 1 MHz resonators spaced about 7.5 MHz: 4000 / 7.5 ≈ 530 channels (calculation). [18] [C-013] discusses 1000-1300 tones per 4 GHz for slow calorimeters.

**Alternatives.** The same Sec. V says 7 kHz sampling is slow and that future work moves to chips with 3-10 times the bandwidth. With the 1 MHz resonators of [7] (ten times) the octave holds about 530 channels. Three times wider resonators, spaced at the same 7.5 linewidths as [7], would still give about 1800; kept at the present chip family's spacing of 18 linewidths ([9]), about 570-170 for 3-10 times (calculation). The paper does not say which factor is needed or what spacing it would use.

**Authors' reply (defence pass).** "It" is the demonstration as built, whose resonator family reaches 1820 channels ([6]); wider chips are future work. The same Sec. V, however, calls the present sample rate too slow for the target experiments, and its closing projection does not say that the upgrade can lower the count.

**Standard practice.** A channel budget at the required bandwidth; loading and noise with many tones on (P-10, P-5).

**Strongest reading.** About 1000 or more channels per cable at the present resonator bandwidth (possibly also at three times it), if loading and noise do not grow with tone count, which is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-009; paper: Sec. V
- **Would settle it:** A channel plan and loading measurement at the resonator bandwidth that pulse timing requires.
- **Summary:** Holds for the present narrow resonators; with the ten-times-wider ones cited for faster sampling the octave holds about 530 channels.

### E-05: Compatibility with fW-scale TESs

**Claim (verbatim).** "we have established basic compatibility between µmux readout and ≳fW Psat TESs" (Sec. V, p. 4)

**Internal evidence.** The lowest transition in Fig. 4 sits near 10 fW; one device shows none. Sec. IV puts the total background load at 10-100 fW, most of it not attributed. Readout tone loading is bounded at about 1 fW (D-05).

**Literature.** The paper's own example detector in [16] [C-012] is biased at about 4 fW, below that background.

**Alternatives.** 'Compatibility' could mean only that the probe tone does not load such devices; no device with few-fW saturation power was shown working.

**Standard practice.** Show a few-fW device in transition (P-5).

**Authors' reply (defence pass).** Compatibility concerns what the readout does: probe-tone loading is consistent with zero at about 1 fW (Fig. 5), devices operate (Fig. 4), and Sec. IV puts part of the background down to vibration and EMI, with the qualifier "≳" and "basic". The paper does not show that the rest of the 10-100 fW is unrelated to the readout, and tone loading of 1 fW is not small for a device of a few fW.

**Strongest reading.** Compatibility shown for devices biased at about 10 fW and above; probe-tone loading does not exclude fW-scale devices at the ~1 fW level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 left; Sec. IV; C-012
- **Would settle it:** A device with few-fW design power held in transition with the µmux readout.
- **Summary:** Devices operated at about 10 fW and above; the 10-100 fW background would saturate a few-fW device.

### E-06: Topology plausible for sub-GeV searches

**Check.** The wording claims plausibility only, and Sec. V lists sample rate, noise and wiring impedance as open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Secs. II-V
- **Summary:** A hedged statement, with the open problems listed beside it.

### E-07: Practical solutions to key challenges

**Claim (verbatim).** "These results demonstrate practical solutions to several of the key challenges that must be solved before a next-generation athermal phonon detector at scale is realized." (Abstract, p. 1)

**Internal evidence.** Shown: separated enclosures with working transitions (A-02, C-01), coincident pulses (C-05) and a sweep limiting tone loading (D-04). Not shown: a filter in circuit (A-08), a channel plan at adequate bandwidth (E-04), acceptable noise (E-01, which the paper calls open).

**Alternatives.** The claim is for "several" of the challenges, not all of them.

**Standard practice.** State which challenges are solved.

**Authors' reply (defence pass).** Separated sensor and multiplexer boxes (Sec. II, Fig. 1; Fig. 4 left), multiplexed coincident pulses (Sec. IV, Fig. 4 right) and a tone-power loading test (Sec. IV, Fig. 5) are three demonstrated answers to named challenges, and Sec. V lists sample rate, noise and wiring impedance as open. This is enough for "several". The limits of the loading bound and the channel count are findings on D-05 and E-04 and are not counted again here.

**Strongest reading.** As claimed, for wiring separation, basic multiplexed readout and a first test of tone loading; filtering, noise, sample rate and scaling are not among the demonstrated items.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Secs. II, IV, V; Figs. 1, 4, 5
- **Summary:** Wiring separation, multiplexed pulse readout and a tone-loading test are shown, which covers "several" challenges; the rest is named as open.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
