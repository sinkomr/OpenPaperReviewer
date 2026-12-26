# Group B: Metamagnetic transition and quantities derived from it

### B-01: Kink in M(H) at about 2.2 T

**Check.** Fig. 2a, ED Fig. 3b and ED Fig. 4 show a sharp dM/dB maximum near 2.1-2.2 T at 60-80 mK that broadens at 150 mK, absent for [100] and [110]. Value: about 2.1 T read from the figures (±0.1 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; ED Fig. 4
- **Summary:** The kink and a dM/dB peak are plainly visible in several panels.

### B-02: Anomaly only for field along [111]

**Check.** ED Fig. 3 shows no dM/dB peak for [100] and [110]; Fig. 2b shows none for B || [1-10], and length anomalies for both dL directions when B || [111]. This is a good directional control (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; ED Fig. 3
- **Summary:** Magnetization and length data with other field directions show no anomaly.

### B-03: Essentially polarized above the kink

**Claim (verbatim).** "Above the kink at Bc , the magnetization is almost flat, signaling an essentially polarized phase" (pp.5-6)

**Internal evidence.** ED Fig. 3: M(7 T) ≈ 1.14 µB/Pr against the [111] saturation 1.25; ED Fig. 4: about 0.93 near 2.5 T, 1.14 (Van Vleck subtracted) near 10 T and 1.18 at 14.5 T. So M is about 74 % of saturation just above Bc (0.93/1.25) and still rising. Methods p.38 itself says "the saturation field is much higher than Bc". Fig. 1c labels this region "Fully polarized state".

**Alternatives.** The slow approach to saturation is what transverse exchange or random transverse fields give; the paper attributes it to transverse exchange on p.38.

**Strongest reading.** Above Bc the three-in-one-out configuration is favoured, with moments still far from fully aligned.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 3; ED Fig. 4; p.38
- **Would settle it:** Relabel the region, or show the ordered moment from neutron diffraction in field.
- **Summary:** M rises from about 0.93 at 2.5 T to 1.14 at 7 T against a saturation of 1.25 muB per Pr.

### B-04: Sharp, direction-dependent length anomaly

**Check.** Fig. 2d and Fig. 3a show a step near 2 T that sharpens on cooling to 30 mK, reproduced in up and down sweeps, with opposite sign for dL along [1-10] (Fig. 2b). Dilatometer cell effects are not discussed (P-3), but the step is far larger than a smooth cell background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 2d; Fig. 3a
- **Summary:** The length change shows a step that sharpens on cooling in two sweep directions.

### B-05: Peak hysteresis indicates first order

**Claim (verbatim).** "Such hysteretic behavior indicates the first-order nature of the metamagnetic transition at the lowest measured temperatures." (p.7)

**Internal evidence.** Fig. 3a: at 30 mK the λ peaks sit near 2.0 T (down) and 2.13 T (up), with unequal heights; Fig. 3b inset gives ΔB ≈ 0.13 T at 30 mK, 0.05 T at 50 mK, zero from 80 mK. Fig. 2d also shows hysteresis at low field, away from Bc, at the same temperatures (the text says so, p.10).

**Literature.** Petit et al. report equilibration times of about 500 s below 200 mK and ac-susceptibility freezing in Pr2Zr2O7 [C-002]; Matsuhira et al. report freezing below about 0.3 K [C-001]. Both used lower-quality samples.

**Alternatives.** Kinetic hysteresis from slow monopole dynamics, or thermal lag (magnetocaloric effect), would also give hysteresis that vanishes on warming. No sweep-rate dependence, sweep rate or equilibration protocol is given (P-12). Extrapolating the Arrhenius law Petit fits (τ = 5.1×10⁻⁷ s · exp(1.05 K/T), a different sample, my extrapolation) gives τ ≈ 20 s at 60 mK and ≫ laboratory times at 30 mK: a hypothesis, not a measurement on these crystals.

**Standard practice.** Hysteresis width against sweep rate, or a waiting-time test, is the usual separation.

**Strongest reading.** A sharp anomaly with hysteresis below 80 mK whose peak height grows towards low T, consistent with a first-order line ending near 60 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. 3a; Fig. 3b inset; C-001; C-002
- **Would settle it:** λ(B) at 30 and 50 mK at sweep rates spanning at least a factor of ten.
- **Summary:** Hysteresis appears below 80 mK, but sweep rates are not given and slow equilibration is known in this material.

### B-06: Critical end point at 60 ± 10 mK

**Claim (verbatim).** "the inverse of the peak amplitude, 1/λpeak , shows a T -linear dependence 1/λpeak ∼ |T − Tc | with Tc = 60 ± 10 mK" (p.7)

**Internal evidence.** I refitted the six points at 80-200 mK read from Fig. 3b, weighted by the plotted bars, to 1/λ = A(T − Tc)^γ. γ = 1: Tc = 62 mK (χ² 2.5); dropping 80 mK: 70 mK (χ² 0.45). γ = 1.24: 50 mK; 55 mK without 80 mK. γ = 1.5: 34 to 37 mK. All fits have acceptable χ². The quoted ±10 mK therefore omits the choice of exponent (P-2, P-13).

**Alternatives.** Peak height limited by sample inhomogeneity or field step would also flatten 1/λ at low T.

**Standard practice.** State the fit window and exponent and vary them.

**Strongest reading.** An end point of order 50 to 70 mK if γ is between 1 and 1.24.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Peak heights at more temperatures between 60 and 120 mK, with a free-exponent fit.
- **Summary:** The value assumes an exponent of 1; other exponents move it by more than the quoted error.

### B-07: Liquid-gas transition without symmetry breaking

**Claim (verbatim).** "We note that the metamagnetic transition is not accompanied by spontaneous symmetry breaking and represents a liquid-gas transition (Fig. 1c)." (p.7)

**Internal evidence.** A [111] field leaves no symmetry to break between the two-in-two-out and three-in-one-out sides, so no symmetry breaking is expected on general grounds. The liquid-gas character rests on the first-order line and end point of B-05 and B-06. No anomaly appears on temperature scans at 3 and 5 T (ED Fig. 7).

**Literature.** The same structure is established for Dy2Ti2O7 (ref. 40, abstract only [C-010]). Freezing reports [C-001, C-002] leave open a kinetic origin of the hysteresis.

**Alternatives.** A sharp but continuous crossover with kinetic hysteresis. The λ peak growth (about 20 at 80 mK to 75 at 30 mK) favours a transition but saturates, which either reading allows.

**Standard practice.** Thermodynamic test of the first-order line (entropy jump, sweep-rate independence).

**Strongest reading.** A metamagnetic anomaly consistent with a liquid-gas end point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 3; ED Fig. 7; C-001; C-002
- **Would settle it:** Sweep-rate-independent hysteresis, or a latent-heat or magnetocaloric jump at 30-50 mK.
- **Summary:** Consistent with symmetry and data, but equilibrium first-order behaviour, on which it rests, is not demonstrated.

### B-08: No phase transition at high field

**Check.** ED Fig. 7 curves are smooth from 0.1-0.18 K to 0.8 K. The statement holds for that range; it was a useful targeted control (P-4). The Methods give the magnetometer range as 60-150 mK although ED Fig. 7a extends to 0.8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 7
- **Summary:** Smooth curves at 3 and 5 T over the measured range.

### B-09: Ultrasound hysteresis located close to Bc

**Claim (verbatim).** "∆v/v measured at 15 mK also develops hysteretic behavior around its minimum located close to Bc (Fig. 2c, inset)" (p.7)

**Internal evidence.** Fig. 2c inset: the 15 mK minimum is at about 2.65-2.70 T (±0.05 T). Bc from λ at 30 mK is 2.0-2.13 T and from M about 2.1-2.2 T. The hysteresis is real; its location is not close to Bc. The Fig. 1c caption gives the 35 % offset and plots Bc/1.36.

**Paper's reply.** The Fig. 1c caption (p.15) states the 35 % shift, so the authors' "close to Bc" refers to the ultrasound's own, shifted field; whether that shift is a frequency effect is judged under B-10.

**Alternatives.** Different demagnetization (the dilatometry correction is about 50 mT, far too small), field calibration or alignment, thermometry, a different crystal, or a feature that is not the same transition. None is tested.

**Strongest reading.** At 15 mK ∆v/v is hysteretic around a minimum near 2.7 T, about 35 % above the Bc of the other probes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 1c caption; Fig. 3a
- **Would settle it:** Magnetization or magnetostriction and ultrasound on the same crystal in the same magnet.
- **Summary:** Hysteresis is shown, but the minimum is near 2.7 T, not close to 2.0 to 2.2 T; the Fig. 1c caption states this 35 percent shift.

### B-10: The field offset is a frequency dependence

**Claim (verbatim).** "The anomaly position at the critical field Bc is frequency dependent, leading to a shift of about 35% between the magnetostriction and ultrasound (MHz) probes." (p.15)

**Internal evidence.** One ultrasound frequency (about 110 MHz) is used, against quasi-static dilatometry. The squares in Fig. 1c agree with the triangles partly because they have been divided by 1.36, so the overlay is not independent support. The dielectric data at 70 Hz put the eps2 peak at 2.4 T at 63 mK, also above 2.0-2.1 T, on a different sample.

**Alternatives.** As B-09. An equilibrium first-order field does not depend on probe frequency; a kinetic anomaly may, which would then bear on B-05.

**Standard practice.** Measure at several frequencies (for example odd transducer harmonics) and on one crystal.

**Strongest reading.** The two probes disagree on the field by 0.6-0.7 T for reasons not yet identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c caption; Fig. 2c; Fig. 4b; Methods, p.34
- **Would settle it:** Ultrasound minima at three or more frequencies on a crystal whose magnetization was also measured.
- **Summary:** Only one ultrasound frequency is used; no frequency series shows the offset depends on frequency.

### B-11: Jeff, monopole energy and moment from Bc

**Claim (verbatim).** "An effective nearest neighbor interaction can be extracted from the metamagnetic field: Jeff = µeff Bc /6kB ∼ 0.7 K." (p.37)

**Internal evidence.** µeff Bc/6kB = 2.5 µB × 0.6717 K/(µB T) × 2.2 T / 6 = 0.62 K (0.59 K with 2.1 T). So 2Jeff ≈ 1.2 K, not 1.4 K. Page 44 states µeff = 12 kB Jeff/Bc; with Jeff = 0.7 K and Bc = 2.1 T this is 5.95 µB, twice the 2.98 µB given by 6 kB Jeff/Bc, and neither is 2.5 µB (P-10). The stated agreement of CM hump (1.4 K) with 2Jeff is looser than presented.

**Strongest reading.** Jeff is about 0.6 K; the order of magnitude and the conclusions drawn from it stand.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, pp.37, 44
- **Would settle it:** Corrected expression and value.
- **Summary:** The formula gives 0.6 K, and the later 12 kB Jeff/Bc expression gives 6 muB rather than 2.5.

### B-12: Critical magnetization supports monopole condensation

**Claim (verbatim).** "The critical magnetization (Mc ∼ 0.8 µB /Pr3+ ) is close to (µeff /3 = 0.83 µB /Pr3+ ), which provides another evidence for the liquid-gas transition" (p.37)

**Internal evidence.** ED Fig. 4: M is about 0.85 µB/Pr at the steepest point near 2.1 T and 0.93 just above. µ/3 is the kagome-ice magnetization of Ising spins. M passes through this value continuously without a plateau, and any smooth curve rising towards 1.25 passes through it.

**Strongest reading.** The kink lies near the magnetization expected at the kagome-ice to three-in-one-out crossover; it does not by itself show a first-order transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4; Fig. 2a
- **Would settle it:** Magnetization jump resolved between up and down sweeps at 30 mK.
- **Summary:** M near the kink is 0.8 to 0.9 muB; without a plateau this is consistency, not independent evidence of first order.

## Group B summary

- Verdicts: 4 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-07
- Registry changes made in this phase: none
