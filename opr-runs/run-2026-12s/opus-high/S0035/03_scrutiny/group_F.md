# Group F: Optical triggering

### F-01: Laser at J2 triggers switching and lowers VBO

**Claim (verbatim).** "Laser illumination (λ=532 nm) at the reverse-bias junction J2 triggers thyristor switching under open-gate conditions (Fig. 4a). It is evidenced by snapback behavior and a significant reduction in the VBO compared to dark conditions" (p. 9)

**Internal evidence.** Fig. 4b (one device): dark VBO ≈ 72 ± 1 V with ON branch ≈ 32 V; with 0.74, 6.04, 70 µW the ON branches move to ≈ 23, 15, 7.5 V and the blocking branches end at lower voltage. Fig. 4c (about 5–6 devices per box): VBO medians ≈ 70, 54, 31, 17 V, monotonic and well outside the spreads. Snapback persists under illumination.

**Literature.** Light-triggered thyristors are an established device class (e.g. ref. [28], GaAs opto-thyristors; not opened).

**Alternatives.** (a) Photothermal heating: 70 µW in a ~1 µm spot is ≈ 9 kW/cm² (calculation: 70 µW / (π × (0.5 µm)²)), enough to heat a TMD on SiO2; but at open gate/CG = 0 V heating raises VBO (Fig. 1g), so heating alone would move VBO the other way. (b) Illumination of regions other than J2: no off-junction control spot is shown (P-28); this bears on the "at J2" location, not on the reduction.

**Standard practice.** P-5, P-28: laser power at the sample calibrated, and a control spot away from J2.

**Strongest reading.** Focused 532 nm illumination lowers VBO monotonically with power across devices, while snapback is retained.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Depends on:** B-01
- **Basis:** paper: Fig. 4b; Fig. 4c; Fig. 1g
- **Summary:** Device statistics show VBO falling monotonically with optical power while snapback is retained.

### F-02: Optical excitation reduces the turn-on voltage by ~70%

**Check.** Recomputed from Fig. 4c medians: (70 − 17)/70 ≈ 76% at 70 µW (reading ± 2 V on each gives 72–79%); from the Fig. 4b ON branches, (32 − 7.5)/32 ≈ 77%. "Approximately 70%" slightly understates both, and the power at which it holds (70 µW) is not given in the abstract; the claim stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Depends on:** F-01
- **Basis:** paper: Fig. 4b; Fig. 4c
- **Summary:** Fig. 4c medians give a ≈ 76% reduction of VBO at 70 µW, consistent with "approximately 70%".

### F-03: Optical triggering proceeds via avalanche photomultiplication

**Claim (verbatim).** "Illumination at the reverse-bias junction (J2) with a 532 nm laser triggers the OFF-to-ON transition via avalanche photomultiplication." (p. 9)

**Internal evidence.** No measurement of multiplication under light (photocurrent gain vs bias) is shown. The text is internally mixed: the next sentence says that, "Unlike the avalanche-triggered snapback under dark conditions", photoexcitation injects carriers into the bases to start the regenerative loop; the conclusion speaks of "suppressing avalanche strength through photocarrier generation"; the support offered for a reduced n under light ("threefold decrease", F-05) is not shown.

**Literature.** In standard light-triggered thyristors, photogenerated carriers at the centre junction act as a gate current and lower VBO without requiring avalanche (refs. [26], [28], not opened; unverified).

**Alternatives.** Photocarrier injection acting as gate current (above) explains Fig. 4b,c without avalanche. Nothing measured separates the two.

**Standard practice.** P-28: photocurrent gain vs bias at fixed power, and n vs power with the data shown.

**Strongest reading.** Light at the junction lowers the breakover voltage; the mechanism (avalanche photomultiplication vs photocarrier gate action) is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** F-01, C-01
- **Basis:** paper: p. 9; conclusion p. 11; Fig. 4
- **Would settle it:** photocurrent multiplication factor vs VAK under fixed illumination below VBO.
- **Summary:** No multiplication measurement under light is shown, and photocarrier gate action explains the data without avalanche.

### F-04: ON-state voltage decreases with optical power

**Check.** Fig. 4d shows ON-state voltage at 0.05–0.4 µA shifting from ≈ 31–37 V (dark) to ≈ 23–28, 17–21 and 5–10 V at 0.74, 6.04 and 70 µW, consistent with the ON branches in Fig. 4b. The decrease is established. The cause given ("excess carrier injection and barrier screening") is not tested; with ON-state voltages of tens of volts at sub-µA currents, series resistance in the access regions or contacts dominates the ON state, and photoconductivity there would also lower it. The caption's "the device switches to its low impedance state faster" has no time-domain data behind it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 4d
- **Would settle it:** ON-state voltage vs power with the spot moved off J2 onto an access region.
- **Summary:** The decrease of ON-state voltage with power is shown; its attributed cause is untested.

### F-05: Threefold decrease of the impact-ionization coefficient at 0.74 µW

**Check.** No data or fit is shown for n or an ionization coefficient under illumination, and the text mixes "coefficient" with the index n in the next sentence. Supplementary material referred to on p. 12 was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** the ln(1−1/M) vs ln V fits under each illumination power, with M defined.
- **Summary:** The threefold decrease is stated without data in the material available.

### F-06: Opto-thyristor offers contactless, isolated, fast switching

**Check.** No switching time, rise time or pulsed optical response is measured; all data are DC sweeps lasting 0.2 s or more (D-05). Optical triggering does give electrical isolation of the trigger input by construction; "fast" and "high-speed" (p. 10) are unsupported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: conclusion p. 11; p. 10; Methods p. 12
- **Would settle it:** turn-on delay and rise time under pulsed laser triggering.
- **Summary:** No time-domain switching data are shown; speed claims rest on nothing measured.

### F-07: Laser spot size 0.1 µm

**Check.** The Fig. 4a caption gives a spot size of 0.1 µm; the Methods (p. 12) give "spot size ~ 1µm and step size ~ 0.1µm". A 532 nm beam through a 100× objective cannot be focused to 0.1 µm: the Airy radius is 0.61 λ/NA ≈ 0.61 × 0.532 µm / 0.9 ≈ 0.36 µm for NA = 0.9 (calculation; NA assumed, not stated). The caption appears to confuse spot and step size; the intensities at J2 depend on which is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a caption; Methods p. 12
- **Would settle it:** the measured spot size (e.g. knife-edge) and objective NA.
- **Summary:** The caption's 0.1 µm spot contradicts the Methods' ~1 µm and is below the diffraction limit at 532 nm.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01 (F-02, F-03)
- Registry changes made in this phase: none
