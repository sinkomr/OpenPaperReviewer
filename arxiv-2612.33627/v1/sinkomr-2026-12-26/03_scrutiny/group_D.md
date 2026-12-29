# Scrutiny: group D, Sensor properties

### D-01: Pressure range

**Claim (verbatim).** "It has an active area of 5 × 5 cm2 , a pressure range of 1–8 kPa" (Abstract)

**Internal evidence.** Fig. 7a spans 1.3–7.4 kPa (points) with a = 7.5 mm; the text gives 0.9 to 7.8 kPa. P is Fn/(πa²), which includes load the membrane passes outside the punch (see D-03). By the paper's model the gel under the punch carries ϕ = 0.56 of it, a gel range of about 0.6–4.5 kPa for 1–8 kPa applied. PM = 8.2 kPa follows from Eq. 10 and the assumed wM.

**Alternatives.** By Eq. 10 the upper limit changes with contact radius: PM = 4.6 kPa × (1 + √2 × 1.77/a)², about 4.6 kPa for a wide contact and about 18 kPa for a = 2.5 mm (outside the a ≫ ℓ assumption). So '1–8 kPa' is not a device constant.

**Standard practice.** State the geometry with the range, and calibrate at least a second punch size (P-20).

**Strongest reading.** For a flat 15 mm punch, mean applied pressures of about 1–8 kPa change the hue monotonically.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, Sec. 4.3; C-001
- **Would settle it:** Calibration curves for several contact sizes, up to saturation.
- **Summary:** Shown only as mean applied pressure under one 15 mm flat punch; 7.8 kPa was the highest load applied.

### D-02: Linear pressure calibration

**Check.** Deposit: P = 0.07274 × hue − 2.318 kPa over 335 frames, R² = 0.9949 [C-001]; the six points agree with the Fig. 4a forces divided by πa². The plotted hue axis is shifted by +13.57 units from the measured hue, which changes the intercept and not the slope. It is one run; the ± 0.001 is a fit error on correlated frames.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; C-001
- **Summary:** The deposited fit reproduces the slope and R² for one loading run with a flat punch.

### D-03: Definition of calibrated pressure

**Claim (verbatim).** "Pressure carried by the gel under the indenter, P = ϕ Fn /A0 , versus the hue averaged over the same area" (p.7, Fig. 7 caption)

**Internal evidence.** The deposit header reads 'P = F_n/A_0' [C-001]. The first and last points (1.3122 and 7.4018 kPa) times A0 = 176.7 mm² give 231.9 and 1308.0 mN, exactly two rheometer forces of the Fig. 4a data. With ϕ = 0.56 they would be 0.74 and 4.2 kPa. The body text (Sec. 4.3) says P = Fn/A0.

**Alternatives.** None: the arithmetic is exact.

**Strongest reading.** Fig. 7a calibrates hue against mean applied pressure, as Sec. 4.3 states (P = Fn/A0); the caption's ϕ should be removed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 4a, Fig. 7a
- **Would settle it:** Correct the caption.
- **Summary:** The plotted values are Fn/A0, as Sec. 4.3 says, not ϕFn/A0 as the Fig. 7 caption says; a caption correction.

### D-04: Lower detection limit

**Claim (verbatim).** "the mean hue under the indenter exceeds its unloaded value by two standard deviations at P ≈ 0.9 kPa, which sets the lower detection limit." (p.7, Sec. 4.3)

**Internal evidence.** The unloaded standard deviation and frames are not given. The linear fit puts the unloaded colour at 0.4 kPa rather than zero. The section compares 0.9 kPa with the predicted 1.4 kPa and calls them consistent, although they differ by a factor of 1.6.

**Alternatives.** The value depends on the averaging disk (15 mm), so smaller contacts will have a higher limit.

**Strongest reading.** For a 15 mm disk average the detection limit is around 1 kPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; C-001
- **Would settle it:** Noise of the unloaded hue against averaging area.
- **Summary:** The criterion is stated, but the unloaded mean, its standard deviation and the data are not shown.

### D-05: Agreement of limits

**Claim (verbatim).** "These experimentally determined pressure limits are consistent with the accessible pressure range predicted in Section 4.2, from Pmin ≈ 1.4 kPa to PM ≈ 8.2 kPa." (p.7, Sec. 4.3)

**Internal evidence.** The text says 7.8 kPa is 'the highest applied pressure reached in the experiment', and the calibration is still linear there. The lower values are 0.9 and 1.4 kPa. The predictions also use the assumed wM = 300 µm and wm = 50 µm (B-05).

**Alternatives.** Saturation could lie well above 8 kPa; nothing shows where.

**Strongest reading.** No saturation is seen up to 7.8 kPa, and Sec. 4.3 says this was the highest load applied, so the measured range stands as a lower bound; 'consistent with' the predicted limit is not a test of it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.3, Fig. 7a
- **Would settle it:** Load past hue saturation.
- **Summary:** The upper experimental 'limit' is just the largest load applied, so it cannot test the predicted saturation.

### D-06: Fixed dynamic range

**Claim (verbatim).** "The dynamic range PM /Pmin = δM /δm ≈ 6 is therefore fixed by the optical response of the gel and is independent of the the mechanical properties of both the membrane and the gel." (p.7, Sec. 4.2)

**Internal evidence.** Both limits scale with the same factor in Eq. 10, so their ratio is wM/wm = 6. This assumes a linear gel and membrane, and limits that do not depend on contact size or averaging (B-05).

**Alternatives.** Gel stiffening at 23 % strain, which earlier work reports at large deformation [C-002], would change the ratio.

**Strongest reading.** In the linear model the ratio equals the ratio of displacement limits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 10
- **Would settle it:** Measure two devices with different gels or membranes.
- **Summary:** It follows within a linear model with fixed displacement limits; the limits are not measured and nonlinearity is ignored.

### D-07: Design rules

**Claim (verbatim).** "A simple elastic model rationalises the response of the device and provides design rules for tuning the spatial resolution and the accessible range of applied pressures through the mechanical properties of the two elastic layers." (Abstract)

**Internal evidence.** Model against FEM is shown across membrane moduli and thicknesses. No experiment varies either layer. The experimental comparison for the one device uses rescaled profiles (C-05) and a fitted modulus (C-07). Ratios of FEM to model ℓeff span 0.81–1.06 and of PM 0.85–1.53 [C-001].

**Alternatives.** Friction and confinement change Eeff with geometry, which the rules hold fixed.

**Standard practice.** Build at least one other membrane thickness and check range and spread (P-9).

**Strongest reading.** A plate-on-foundation model gives design trends confirmed by FEM for moderate stiffness ratios, and consistent in shape with one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; C-001
- **Would settle it:** Measurements on devices with two or three membrane thicknesses.
- **Summary:** The rules agree with FEM in part of parameter space, but only one membrane and gel were built and tested.

### D-08: Lateral resolution

**Claim (verbatim).** "a millimetric lateral resolution, and a temporal bandwidth of at least 100 Hz." (Abstract (lateral resolution part))

**Internal evidence.** The figure of merit is the modelled ℓeff ≈ 1.7 mm. In Fig. 9e (centres 10 mm apart, radius 2.5 mm) both contours, half-height and corrected, are single closed curves; the deposited yellow contour is about 13 × 19 mm [C-001]. In Fig. 9f (20 mm) they separate.

**Alternatives.** A lower threshold level or a deconvolution might separate the posts; neither is shown, and the dip between them is not plotted.

**Standard practice.** A two-point or edge test giving the smallest separable distance (P-22).

**Strongest reading.** Load spreads over a few millimetres; features separated by about a centimetre or more are distinguished.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9e, Secs. 4.1, 5.1; C-001
- **Would settle it:** Posts at decreasing separation, or an edge-spread profile.
- **Summary:** No resolution test is made; two 5 mm posts with a 5 mm gap give one merged half-height contour.

### D-09: Bandwidth

**Claim (verbatim).** "demonstrating that the optical response of the sensor can resolve loading oscillations at least up to 100 Hz." (p.8, Sec. 4.4; Abstract and Conclusions)

**Internal evidence.** The indenter is driven deep enough that the contact turns black and only the pixel count, normalised between its minimum and maximum, is fitted [C-001]. This shows the colour switches at 100 Hz. The amplitude transfer and lag relative to the drive are not given, nor is the drive amplitude or camera model. The 1 kHz sampling is inferred from the deposited time step.

**Literature.** Yue et al. report reversible high-frequency colour switching of the parent layered gel (abstract only) [C-004].

**Alternatives.** A thresholded count can stay periodic while its amplitude is strongly attenuated by poroelasticity or membrane dynamics.

**Standard practice.** Amplitude and phase of displacement or pressure against frequency (P-23).

**Strongest reading.** The optical signal can follow a 100 Hz periodic contact.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b; C-001; C-004
- **Would settle it:** A frequency sweep with calibrated amplitude and phase.
- **Summary:** A saturated black-pixel count follows a 100 Hz drive; no pressure, amplitude or phase is measured at that rate.

### D-10: 100 Hz fit value

**Claim (verbatim).** "A sinusoidal fit returns a frequency of 100.1 ± 0.1 Hz" (p.8, Sec. 4.4)

**Internal evidence.** Text: 100.1 ± 0.1 Hz. Caption: 100.1 ± 0.2 Hz. Deposit header: 99.969 Hz; a refit of the 0.2 s of deposited points gives 99.98 Hz [C-001]. All agree with a 100 Hz drive.

**Strongest reading.** The signal frequency is 100 Hz within a few tenths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b caption; C-001
- **Would settle it:** One value.
- **Summary:** The caption gives ± 0.2 Hz and the deposited fit is 99.97 Hz.

### D-11: 1 Hz reversibility

**Claim (verbatim).** "both signals remain stationary over many cycles, confirming that the deformation is fully reversible in both the z-direction (layer spacing) and the xy-plane (contact area)." (p.8, Sec. 4.4)

**Internal evidence.** Periodic traces over 10 s are shown. The header gives P = 0.368 × (calibration) with the factor 'set so that the maximum plotted pressure is 8.1 kPa' [C-001]; neither caption nor text says so. The contact never unloads (area 114–204 mm²), so full recovery is not tested.

**Alternatives.** A constant residual deformation would not show in a periodic signal.

**Strongest reading.** The response to 1 Hz cycling is periodic without visible drift over ten cycles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a; C-001
- **Would settle it:** Rest-state colour before and after cycling.
- **Summary:** Stationary over ten cycles, but the pressure trace was rescaled to peak at 8.1 kPa and no unloaded state is shown.

### D-12: Step repeatability

**Claim (verbatim).** "Both quantities reproduce identically across all cycles, with no measurable drift in the response." (p.8, Sec. 4.4)

**Internal evidence.** In the deposit, 97 % of loaded pressure samples equal exactly 8.100 kPa, the value the trace was scaled to, so drift of the loaded pressure cannot be seen. Unloaded readings are 4.1 ± 0.2 kPa although no load is applied, with cycle means of 3.9–4.2 kPa. Loaded area is 261 mm² in all five cycles [C-001].

**Alternatives.** A hue ceiling would give a flat trace whatever the gel does; the maximum hue recovered here (144) is also the maximum in Fig. 12g.

**Standard practice.** Load below saturation, and subtract or explain the unloaded offset (P-7, P-14).

**Strongest reading.** Contact area and the unloaded reading repeat over five cycles without visible drift, which supports the elastic description; the loaded pressure is uninformative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8c–d; C-001
- **Would settle it:** Repeat at a depth inside the calibrated range, with the Fig. 7a calibration.
- **Summary:** Area and unloaded baseline repeat; the loaded pressure sits at the scaled maximum and cannot show drift.

### D-13: Longer contact

**Claim (verbatim).** "The same behavior is observed when the contact duration is doubled to 20 s." (p.8, Sec. 4.4)

**Internal evidence.** No figure or number; the deposit holds only the 10 s runs [C-001].

**Strongest reading.** Not assessable beyond the 10 s runs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.4
- **Would settle it:** Show the 20 s traces.
- **Summary:** No 20 s data are shown.

## Group D summary

- Verdicts: 1 Supported, 9 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
