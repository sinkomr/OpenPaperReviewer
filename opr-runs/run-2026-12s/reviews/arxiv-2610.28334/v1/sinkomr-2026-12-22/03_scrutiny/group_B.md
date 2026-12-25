# Group B

### B-01: Transmission only with the particle (90°)

**Claim (verbatim).** "While no transmission occurs in the absence of the magnetic particle (yellow line Fig. 2-(b)), we observed well-defined packets of oscillations reminiscent of spin-wave transduction." (p.2)

**Internal evidence.** Fig. 2(b): flat no-sphere trace and packets in S12 and S21 with |Re S| up to about 2e-3; Fig. 2(c): packets move with height.

**Literature.** Not needed.

**Alternatives.** Direct electromagnetic leakage would not move with particle height or vanish without it. Any background subtraction is not described (P-5).

**Standard practice.** A particle-absent control is shown (P-3).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,c)
- **Summary:** Control is flat and the signal tracks particle height.

### B-02: Frequency rises as the particle approaches

**Check.** Fig. 2(c) peak frequencies rise from about 0.62 GHz (130 µm) to 1.39 GHz (55 µm), as the Fig. 1(d) field increases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic trend over eight heights.

### B-03: Height and frequency range

**Check.** Fig. 2(c) gives about 0.72 GHz at 110 µm and 1.25 GHz at 62 µm, matching the quoted range. The same figure also shows packets at 55 µm (1.39 GHz) and 130 µm (0.62 GHz), so the quoted range understates it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct for the stated heights; the figure shows signal slightly beyond them.

### B-04: Peaks below the k0 expectation

**Check.** In Fig. 2(c) every diamond (peak) lies about 0.07 to 0.2 GHz below its cross (k0).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read directly from Fig. 2(c).

### B-05: Rotating wavevector about 0.2 rad/µm

**Claim (verbatim).** "we estimate the rotating wavevector kM (red diamond in Fig. 2-(c)) for each peak frequency as shown in the inset of Fig. 2-(c), and obtain values around kM ≃0.2 rad.µm−1" (p.2-3)

**Internal evidence.** Fig. 2(c) inset gives 0.14 to 0.30 rad/µm with error bars whose origin is not stated. The values are not measured wavevectors: they invert the DE relation at the peak frequency assuming the maximum in-plane field and propagation perpendicular to it.

**Literature.** The Damon-Eshbach and Kalinikos-Slavin dispersion relations are standard theory; the formula used for the recomputation below was applied from recollection [C-009].

**Alternatives.** The wave need not sit at the field maximum or move azimuthally; the paper's own simulation shows a more complex pattern (Fig. 4c).

**Standard practice.** Sensitivity (calculation, this review, µ0Ms = 0.176 T, d = 55 nm, B = 5.6 mT): df/dB ≈ 0.077 GHz/mT and vg/2π ≈ 0.35 GHz per rad/µm, so dk/dB ≈ −0.22 rad/µm per mT. A 5 µm error in z (≈0.7 to 0.8 mT near z = 80 µm, point-dipole estimate) moves kM by about 0.15 to 0.2 rad/µm. No z uncertainty is given (P-2).

**Strongest reading.** A model-dependent estimate of order 0.1 to 0.3 rad/µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c) inset
- **Would settle it:** Phase-resolved imaging, or wavevector from the S21 phase for two propagation distances, with the uncertainty on z propagated.
- **Summary:** An order-of-magnitude model estimate, very sensitive to the assumed field.

### B-06: Sign of the kM trend with height

**Claim (verbatim).** "we found that these estimated rotating wavevector appear to increase slightly with the microsphere's height." (p.3)

**Internal evidence.** The Fig. 2(c) inset shows kM rising with frequency, from about 0.15 rad/µm at 0.62 GHz (the 130 µm point, by its colour) to about 0.30 rad/µm at 1.40 GHz (55 µm). Higher frequency belongs to smaller height, so kM decreases as the height increases. The Fig. 3(c) inset shows the same sense (about 0.19 at 180 µm, 0.25 at 55 µm).

**Literature.** Not applicable.

**Alternatives.** A reading that 'height' means approach toward the film would reverse the sign, but the next sentence and Fig. 1(d) use height as distance from the film.

**Standard practice.** Text and figure should agree (P-9).

**Strongest reading.** kM increases as the particle approaches the film.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c) inset; Fig. 3(c) inset
- **Would settle it:** Correct the sentence, or label the inset points by height.
- **Summary:** The insets show kM falling, not rising, with sphere height.

### B-07: Wavelength scales with trajectory radius

**Claim (verbatim).** "This may suggest a correlation between the wavelength of the rotating spin waves and the radius of curvature of their trajectory defined by the location of the in-plane field maximum" (p.3)

**Internal evidence.** With the trend as plotted, λ = 2π/kM grows with height while the field-maximum radius (Fig. 1d) also grows, so the data go in the direction of the suggested correlation (the preceding sentence states the opposite sign, B-06).

**Literature.** Not applicable.

**Alternatives.** Both quantities are functions of height through the field model, so the correlation is partly built into how kM is derived (B-05).

**Standard practice.** No test varies radius at fixed field (P-4).

**Strongest reading.** The model-derived wavelength and the field-maximum radius both increase with height.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(d), 2(c)
- **Would settle it:** Wavevector measured independently of the field model at several heights.
- **Summary:** Trend is compatible but follows partly from the model used to get kM.

### B-08: Non-reciprocity from chiral excitation

**Claim (verbatim).** "We also notice a slight amplitude non-reciprocity, namely S21 > S12 , which we attribute to a mild chirality in the excitation between CW and CCW rotating spin-waves." (p.3)

**Internal evidence.** Fig. 2(b): S21 peaks near 2.3e-3 and S12 near 1.0e-3 at 80 µm, about a factor 2 (more than 'slight'). Fig. 2(d) shows the 1/4 arrival stronger in S21 and, at 62 to 80 µm, the 3/4 arrival stronger in S12, which is what one favoured rotation sense predicts.

**Literature.** Chiral excitation of surface spin waves is established; [14] uses it for unidirectional beams [C-003]. [18, 20, 25, 39] not opened.

**Alternatives.** Sphere offset or antenna asymmetry can change amplitudes but cannot by itself make S12 differ from S21 without time-reversal breaking by the magnetic order.

**Standard practice.** Reversing the particle's magnetization should swap S12 and S21; not done (P-4).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b,d), 4(a); C-003
- **Summary:** Direction and swap between short and long arrivals fit chiral excitation; no reversal test.

### B-09: Delays of the first two arrivals

**Claim (verbatim).** "a first peak (t1/4 ), whose delay slightly increases between 31 ns and 45 ns as the microsphere's is approached from 110 µm to 60 µm from the surface. We also notice a clear second peak (t3/4 ) varying from 103 ns to 130 ns" (p.3)

**Internal evidence.** Read from Fig. 2(d) (±3 ns): first peak ≈47, 45, 42, 36 and 32/40 ns (split) for 62, 68, 80, 93, 110 µm; second ≈132, 137, 120, 105, 100 ns. These match the quoted ranges to within about 7 ns; the second is not monotonic between 62 and 68 µm, and no 60 µm trace is shown.

**Literature.** The frequency-to-time method follows [41] [C-001].

**Alternatives.** Processing artefacts: parasitic coupling and window side lobes would appear near t = 0 and would not move with height.

**Standard practice.** Window, frequency step, span and background handling are not stated, though [41] treats them as needed choices (P-5, P-12).

**Strongest reading.** Two arrivals near 30 to 50 ns and 100 to 140 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-001
- **Summary:** Quoted delays agree with the plotted peaks within reading error.

### B-10: Arrivals are the 1/4 and 3/4 turns

**Claim (verbatim).** "We attribute these two peaks respectively to the 1/4-loop and the 3/4-loop propagation." (p.3)

**Internal evidence.** Ratios of second to first delay (Fig. 2d) are about 2.8 to 3.0 at four heights and about 2.5 to 3.1 at 110 µm, where the first peak is split; the 270°/90° path ratio is 3. The simulation shows region 4 at 46 ns and region 2 at 95 ns (Fig. 4a).

**Literature.** The time-of-flight conversion is established [C-001].

**Alternatives.** A triple-transit echo (two reflections at the antennas) also arrives at 3 times the first delay, and the paper does not discuss it. It would be expected stronger in the direction whose direct signal is stronger (S21), whereas at 62 to 80 µm the second peak is stronger in S12 (argument of this review); this and the simulation disfavour it.

**Standard practice.** An absorber placed on the long arc, or reversal of the particle, would test it directly (P-4, P-7).

**Strongest reading.** Two arrivals consistent with the short and long arcs between antennas at 90°.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 4(a)
- **Summary:** Delay ratio near 3, chirality pattern and simulation support both arcs.

### B-11: DE estimate of the quarter turn

**Claim (verbatim).** "we estimate from DE dispersion a time of flight for the 1/4-loop t1/4 = (π/2)(R/vg) =42 ns (k=0.17 rad.µm−1 , and vg =2.25 µm.ns−1 ), which is in good agreement with the measured one." (p.3)

**Internal evidence.** (π/2)(60 µm)/(2.25 µm/ns) = 41.9 ns; measured ≈42 ns at 80 µm. Recomputed here: vg ≈ 2.16 µm/ns at k = 0.17 rad/µm and 5.6 mT.

**Literature.** Standard DE kinematics.

**Alternatives.** Agreement depends on R, vg and k, themselves chosen from the field model; R from 50 to 70 µm would give 35 to 49 ns.

**Standard practice.** No uncertainty given (P-2); the estimate is made at one height, though the same scaling gives about 46 to 39 ns for 60 to 120 µm, in the range seen (calculation, this review).

**Strongest reading.** As written, as an estimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(d), 2(d)
- **Summary:** Arithmetic reproduces and matches the measured first arrival.

### B-12: Later peaks as further loops

**Claim (verbatim).** "one notices delayed peaks corresponding possibly to subsequent loops (e.g. 5/4, 7/4, ...), which suggests the possibility for the spin waves to loop several times around." (p.3)

**Internal evidence.** Weak features near 5/4 are visible at 80 to 93 µm (about 0.08 of the 1/4 peak at 80 µm). At 68 µm a feature labelled 9/4 (about 440 ns) is nearly half the 1/4 peak, where damping alone would give about 0.08. Labels extend to 23/4 (500 to 900 ns). In those traces intermediate orders are unlabelled or absent at 62, 80 and 93 µm, and late peaks are as high as or higher than mid-order ones. Noise level and peak-picking rule are not given.

**Literature.** Not applicable.

**Alternatives.** Noise, sampling or windowing artefacts and reflections from other structures; none is excluded. Using the paper's attenuation length of 300 µm and R = 60 µm (calculation, this review: amplitude ∝ exp(−path/300 µm)), the 19/4 arrival at path ≈1790 µm should be about 0.4 % of the 1/4 arrival; at 80 µm the labelled 19/4 peak is about 10 %, some 30 times larger. Matching that would need an attenuation length near 750 µm.

**Standard practice.** A noise floor, repeat sweeps and a criterion for a peak would be needed (P-6, P-13).

**Strongest reading.** The 90° traces may contain a faint third passage (5/4); the later labels are not distinguished from noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); p.3 attenuation length
- **Would settle it:** Repeated sweeps with a stated noise floor, showing arrivals at odd multiples of the quarter delay with monotonically decaying amplitude.
- **Summary:** Late labelled peaks are far stronger than the paper's own damping allows and are not separated from noise.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-09, B-10, B-12
- Registry changes made in this phase: none
