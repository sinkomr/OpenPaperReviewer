# Group B: Reactive channel

### B-01: Same capacitance curve for two chips

**Claim (verbatim).** "The fits give the same tip capacitance versus height for two different matching circuits (red and blue)." (Sec. III, Fig. 2d)

**Internal evidence.** Fig. 2d: both marker sets rise from 0 to about 60 aF with differences of a few aF.

**Literature.** None.

**Alternatives.** A shared systematic in the model would not be revealed by this comparison.

**Standard practice.** P-4: a useful cross-circuit check.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Extracted curves of the two chips agree to a few aF over a 61 aF range.

### B-02: Effective tip radius 100 nm

**Claim (verbatim).** "The model of Ref. [16], with Cstr = ε0 A/(L+d) and Cts = 2πε0 rtip ln (8rtip /d), reproduces this result for a tip with length L = 3.40 mm long and A = 201 mm2 with an effective radius rtip = 100 nm" (Sec. III, Fig. 2d; abstract)

**Internal evidence.** I refitted the markers extracted from the vector graphics of Fig. 2d (232 and 236 points) with dC(z) = s(200 - z) + k ln((200+z0)/(z+z0)), k = 2 pi eps0 r. With s fixed at eps0 A/L^2 = 0.154 aF/nm (the paper's A and L) the best fit is r = 96 nm (220 nH) and 102 nm (180 nH), which reproduces the paper. With s free the fit is somewhat better (rms 3.6 against 4.2 aF for 220 nH) and gives s = 0.09-0.12 aF/nm and r = 186 and 163 nm; values within 1.2 times the best rms span about 95-350 nm. At large z the data constrain only s (that is A/L^2), and the offset z0 is weakly determined.

**Literature.** The model is attributed to de Voogd et al. [16], not opened beyond its record [C-006].

**Alternatives.** Tip cone and shaft, sample-holder geometry and the unknown zero of z all change the logarithmic slope.

**Standard practice.** P-2: no uncertainty, no independent radius (SEM or other), origin of A and L not stated.

**Strongest reading.** The approach curve is consistent with an effective radius of order 100 nm, within a factor of a few.

**Defence check.** With A and L as stated, the fit does give 96-102 nm. The paper does not say how A and L were obtained, so they cannot be taken as independent constraints. The free-slope fit improves only modestly (3.6 against 4.2 aF rms at 220 nH, 4.1 against 4.3 at 180 nH), which is why the data do not choose between the radii.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** An independent radius (SEM of the tip) or a fit that floats A/L^2 and z0 with reported uncertainties.
- **Summary:** A 100 nm radius follows from the chosen stray term; letting that term float gives about 160-190 nm, range about 100-350 nm.

### B-03: Capacitance appears in phase

**Claim (verbatim).** "the capacitance predominantly shows up in the phase" (Abstract; Secs III, IV)

**Internal evidence.** Fig. 2e: phase change of about -3 mrad over 55 aF. Sec. IV: 3.6 aF moves the magnitude by at most 1.6e-4 dB.

**Literature.** None.

**Alternatives.** None relevant.

**Standard practice.** Magnitude against ΔCtip is not plotted; optional.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 2e, 3a
- **Summary:** Phase changes linearly with tip capacitance while the magnitude change on resonance is negligible.

### B-04: Model phase slopes

**Check.** Read from Fig. 2e, the lines reach about -2.9, -2.7 and -1.06 mrad near 50-55 aF, consistent with the three quoted slopes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted model lines have the quoted slopes.

### B-05: Measured slopes agree with model

**Claim (verbatim).** "The measurements on the two circuits without CM agree with this prediction (Fig. 2e). Hence, the replaceable circuits set the sensitivity to the reactive channel in a controlled way." (Sec. III, Fig. 2e)

**Internal evidence.** The data markers follow the model lines. The paper does not say how the x axis, ΔCtip, of the data points was obtained; no independent capacitance measurement is described. The CM circuit has a model line only.

**Literature.** None.

**Alternatives.** If ΔCtip is inverted from the same phase data with the same model, agreement is built in.

**Standard practice.** P-10.

**Strongest reading.** The two circuits give mutually consistent phase responses of different size; the third circuit's sensitivity is a model prediction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** State the source of ΔCtip, or plot the phase of both chips against z.
- **Summary:** The capacitance axis appears to come from the same fits, so this is a consistency check rather than an independent test.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
