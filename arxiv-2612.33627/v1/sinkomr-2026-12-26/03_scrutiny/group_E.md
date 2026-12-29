# Scrutiny: group E, Applications

### E-01: Shape recovery

**Claim (verbatim).** "Remarkably, we find that this perimeter closely matches the indenter shape, represented by the white shaded area." (p.8, Sec. 5.1)

**Internal evidence.** Recognisable circle, rectangle and triangle outlines; Sec. 5.1 states the corner and close-spacing errors. Corrected contour areas [C-001] against the drawn overlays (Fig. 9, 1 cm bar, ± 0.5 mm): cylinder 51 vs about 52 mm², square 112 vs 97, rectangle 107 vs 125, triangle 77 vs 86, far posts 22 and 13 vs 23. The overlays differ from the caption sizes: cylinder about 8 mm across (caption radius 10 mm), rectangle 8 × 15 mm (10 × 17), triangle base 9, height 18 mm (7, 17). No error metric is given.

**Alternatives.** The paper does not say how the overlays were positioned or sized, so their agreement with the contour cannot be checked independently.

**Standard practice.** Quantify boundary error against independently measured indenters (P-22).

**Strongest reading.** The corrected contour follows the drawn overlays to within about 1–2 mm for isolated shapes; absolute size recovery cannot be judged while captions and overlays disagree.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9; C-001
- **Would settle it:** Measured indenter dimensions and contour-to-shape distances.
- **Summary:** Contours follow the drawn overlays for isolated shapes, but overlay sizes disagree with the captions and no error is quantified.

### E-02: Contour correction

**Claim (verbatim).** "we therefore shift this contour inwards by a distance ℓeff = 1.77 mm, as determined in Section 3.2." (p.8, Sec. 5.1)

**Internal evidence.** Deposit headers: the half-height contour was moved inwards 'by the lateral spread of the model at half height (ell = 2.320 mm, xi = 0.598 mm, ell_eff = 1.722 mm)', 1.97–2.56 mm depending on local curvature [C-001]. Nearest distances between the deposited contours are 2.2–2.6 mm, median 2.3–2.5 mm.

**Alternatives.** The rule used follows from the paper's own model (Sec. 3, Eq. 7) and is not fitted to the indenter shapes, but readers cannot reproduce the figure from the text.

**Strongest reading.** The contour was shifted inward by about 2.3 mm using a model-based rule; stating that rule corrects the text and leaves Fig. 9 as it is.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Describe the rule used and show the contour shifted by 1.77 mm as stated.
- **Summary:** The plotted contours were shifted by about 2–2.6 mm with a curvature-dependent model rule, not by 1.77 mm as described.

### E-03: Squeeze-flow relaxation

**Check.** Deposited depth goes from 314 to 286 µm and width at half depth from 11.6 to 11.1 mm between 19.7 and 29.8 s; the rheometer force falls by about 9 % [C-001]. The force is an independent measurement, so the relaxation does not depend on the colour calibration. Its time axis was mapped to the camera's (E-05); the fall in magnitude does not depend on that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10a, c; C-001
- **Summary:** Profile depth and the independent rheometer force both fall after the plate stops.

### E-04: Gap comparison

**Claim (verbatim).** "In Fig. 10b we show the comparison between the apparent gap imposed by the rheometer and the maximum indentation |δ| measured by the pressure sensor." (p.9, Sec. 5.2; Fig. 10b)

**Internal evidence.** The legend and deposit give 'gap − |δ|', falling to −0.20 mm while the plate is at 0.115 mm [C-001]. The caption calls the black line 'maximum indentation δ'. The text says the apparent gap underestimates the actual gap, which means actual = gap + |δ(x)|, about 0.4 mm at the centre at the end. A negative gap is impossible.

**Alternatives.** If the plotted quantity were meant as something else, the paper does not say what.

**Strongest reading.** The indentation, about 0.3 mm, exceeds the final nominal gap of about 0.1 mm. The text of Sec. 5.2 states correctly that the apparent gap underestimates the actual one; the curve and caption need correcting, to gap + |δ|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10b, Sec. 5.2; C-001
- **Would settle it:** Replot gap + |δ| and correct the caption.
- **Summary:** Fig. 10b plots gap − |δ|, reaching −0.2 mm; the text's own statement implies gap + |δ|. A plotting correction.

### E-05: Spatially resolved pressure in squeeze flow

**Claim (verbatim).** "in Fig. 10c we compare the force measured by the rheometer and the spatially resolved pressure measured by our device." (p.9, Sec. 5.2)

**Internal evidence.** Deposit headers: P = 8/23 [0.8 (0.212923 H − 7.800909) + 5] − 1 kPa, a slope of 0.059 kPa per hue unit plus offsets against 0.073 in Fig. 7a (about 1 kPa lower at the top of the hue range). The rheometer force's time axis was aligned on the central-pressure peak and 'stretched by 1.601 around it' [C-001]. The paper states neither, and gives no integral of pressure to compare with force. Rest readings dip to −0.66 kPa.

**Alternatives.** A time mapping may correct a clock or sampling-rate difference between instruments; the paper does not say, and the coincidence of the peaks in Fig. 10c is then not an observation.

**Standard practice.** Use one stated calibration and check ∫P dA against Fn (P-19, P-21).

**Strongest reading.** Pressure rises and relaxes at four radii, decreasing outward, and the rheometer force also rises and then falls.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 10c, Sec. 4.3; C-001
- **Would settle it:** Pressures recomputed from a stated calibration, integrated and compared with Fn.
- **Summary:** Spatial and time patterns are shown, but the kPa relation is unstated and the force's time axis was stretched and aligned to the pressure peak.

### E-06: Self-similar curves

**Check.** All four deposited traces peak at 19.7 s and fall to 0.77–0.91 of the peak by the end [C-001]. A common linear hue conversion keeps this qualitative shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10c; C-001
- **Summary:** All four traces rise together, peak at 19.7 s and then decay.

### E-07: Yield-stress fluid

**Claim (verbatim).** "squeeze flow of a yield-stress fluid" (Abstract)

**Internal evidence.** Section 5.2 gives G' = 7500 Pa and G'' = 3200 Pa at 0.1–10 rad/s; no flow curve or yield stress.

**Alternatives.** G' > G'' over this band also fits a viscoelastic fluid with a long relaxation time.

**Strongest reading.** The fluid is viscoelastic and mainly elastic in the tested band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. 5.2
- **Would settle it:** A flow curve or stress sweep.
- **Summary:** No yield stress is measured or cited for the formulation.

### E-08: Trajectory repeatability

**Claim (verbatim).** "the sphere returns to the same position after each full revolution, maintaining a consistent trajectory over the entire duration of the experiment, confirming both the positional accuracy and the cycle-to-cycle repeatability of the sensor." (p.10, Sec. 5.3)

**Internal evidence.** The deposited trajectory spans 1.1–7.1 s, one 6 s revolution, with radius 12.05 ± 0.07 mm about a fitted centre [C-001]. The force trace repeats over about five periods. No independent position is compared.

**Alternatives.** A circular fit shows smoothness, not accuracy.

**Strongest reading.** The tracked path is a smooth circle and the signal repeats each revolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11; C-001
- **Would settle it:** Overlay all revolutions and compare with the set offset radius.
- **Summary:** The path is circular and the force periodic, but positions are shown for one revolution and accuracy has no reference.

### E-09: Normal force from the sensor

**Claim (verbatim).** "we obtain the normal force as a function of time, which agrees well with that measured simultaneously by the rheometer (Fig. 11)." (p.10, Sec. 5.3)

**Internal evidence.** Deposit headers: F_n = P_max A − 304.9 mN, a 'constant offset setting its mean to the mean of the rheometer force'; the rheometer time is 'shifted by +0.8 s' [C-001]. Before the offset the sensor mean is 579 mN against 274 mN, a factor of 2.1. After both adjustments the correlation is 0.86 and the rms difference 47 mN; without the time shift the correlation is 0.54.

**Alternatives.** Agreement of the mean is imposed, so only the fluctuation is compared; its alignment was also adjusted.

**Standard practice.** An absolute force from a stated calibration, with synchronisation fixed independently (P-7, P-12).

**Strongest reading.** Once offset and delayed, the sensor force follows the periodic variation of the rheometer force, with a similar amplitude (standard deviation 84 against 91 mN), for which no gain was adjusted in the header. The absolute force does not agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 11k
- **Would settle it:** Sensor force with no offset, using a synchronisation signal.
- **Summary:** The periodic variation agrees, but the mean was set equal to the rheometer's and the rheometer trace shifted in time, neither disclosed.

### E-10: Cause of extra fluctuations

**Claim (verbatim).** "with the pressure sensor we observe more pronounced fluctuations in the signal, which we attribute to the higher time resolution with which images were acquired" (p.10, Sec. 5.3)

**Internal evidence.** The sensor value is maximum pressure times area, which amplifies noise in a single hottest region; the plotted band is a fixed ± 100 mN [C-001].

**Alternatives.** Estimator noise, gel heterogeneity along the path, or thresholding of the area.

**Strongest reading.** The sensor trace is noisier than the rheometer trace.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11k
- **Would settle it:** A static-load noise measurement with the same estimator.
- **Summary:** No test separates real force variation from noise in the sensor estimate.

### E-11: Friction coefficient

**Claim (verbatim).** "the torque measured by the rheometer can be converted into a shear force, yielding a dynamic friction coefficient of µ = 1.5 ± 0.2." (p.10, Sec. 5.3)

**Internal evidence.** Deposit header: F_t = 0.6 × torque / radius [C-001]; the paper gives no 0.6. With it, the ratio of mean forces is 1.61, consistent with 1.5 ± 0.2 (mean of instantaneous ratios 1.86, spread 0.71). Without it the ratio of means would be 2.7. How ± 0.2 was obtained is not stated. The sensor supplies no tangential information.

**Alternatives.** The factor may correct a rheometer torque convention for off-axis tools, which would need stating. Ploughing of a sphere in a soft substrate also adds to the torque.

**Standard practice.** State the torque-to-force conversion and its calibration (P-4, P-18).

**Strongest reading.** The plotted forces give a friction ratio of about 1.6, if the 0.6 factor is right.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 11k
- **Would settle it:** Derivation and calibration of the factor.
- **Summary:** The value follows from the plotted forces only through an unstated factor 0.6; without it the ratio would be about 2.7.

### E-12: Friction benchmark

**Claim (verbatim).** "This value lies within the range reported for dry elastomer friction against rigid surfaces, µ ∼ 1, which depends on sliding velocity and surface roughness 47 ." (p.10, Sec. 5.3)

**Internal evidence.** No range is given in the paper.

**Literature.** Grosch's abstract reports that friction rises with sliding velocity to a maximum and falls; it gives no value [C-007]. The publisher host was not reachable.

**Alternatives.** Order-unity friction is common for rubber, but that is recollection.

**Strongest reading.** Friction of rubber depends on velocity, per the abstract.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** The full text of [47].
- **Summary:** The cited paper's abstract gives no friction magnitude and its full text could not be opened.

### E-13: Local friction information

**Claim (verbatim).** "providing local friction information that is inaccessible to conventional tribometers, which report only bulk, averaged friction." (p.11, Sec. 6)

**Internal evidence.** The shear force comes from torque on the plate. No map or position-resolved µ is shown, and the sensor normal force was offset to the rheometer mean (E-09).

**Alternatives.** A position-resolved ratio could be formed from torque against time and position, but it was not done and would need an absolute normal force.

**Strongest reading.** The sensor gives the contact position to which a global friction reading could be assigned.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.3, Fig. 11k; C-001
- **Would settle it:** A µ-against-position plot on a substrate with a known heterogeneity.
- **Summary:** The tangential force is the rheometer's single torque signal; the sensor measures no local shear.

### E-14: Finger tracking

**Check.** Six frames show the contact and path; the deposit holds the trajectory and contours [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12a–f; C-001
- **Summary:** Frames and a continuous deposited trajectory show the contact followed throughout.

### E-15: Contour level

**Claim (verbatim).** "the contact region, defined by the isopressure contour at P = 5 kPa, evolves in position, size, and shape over time" (p.10, Sec. 5.4; Fig. 12 caption)

**Internal evidence.** Caption: 118 µm. With Pgel = Eeff w/h, 19.9 kPa × 0.118/1.3 = 1.8 kPa, not 5 kPa. The contour does change with time.

**Strongest reading.** A fixed-threshold contour changes position, size and shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12 caption, Sec. 3.2
- **Would settle it:** One definition.
- **Summary:** The caption defines the contour as 118 µm indentation, about 1.8 kPa by the paper's own conversion.

### E-16: Finger pressure mapping

**Claim (verbatim).** "the sensor simultaneously resolves contact position, contact geometry, and normal pressure in two dimensions and in time" (p.10, Sec. 5.4; Abstract)

**Internal evidence.** Deposit header: P_M = 0.5780 (P − 9.020) kPa, with P = 0.212923 H − 7.800909, 'scaled from 0 (first point) to 8 kPa (maximum)'; the ± 1 kPa band is fixed [C-001]. At the same hue, the Fig. 7a relation gives 8.2 kPa at the maximum but 3.4 kPa where the trace shows 0 (indicative: Fig. 7a uses a disk mean). No applied force was measured.

**Alternatives.** The relative time variation follows hue and survives the rescaling; the kPa axis does not.

**Standard practice.** Apply the stated calibration without per-experiment scaling (P-19, P-20).

**Strongest reading.** Contact position, approximate outline and pressure variation are mapped in time; the top of the scale is close to the Fig. 7a relation, the lower part is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12g; C-001
- **Would settle it:** Finger sliding with an independent load cell and the Fig. 7a or Eeff calibration.
- **Summary:** Position and contour are resolved, but the pressure trace was rescaled to run from 0 to 8 kPa; its lower values depart from Fig. 7a.

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05, E-09, E-16
- Registry changes made in this phase: none
