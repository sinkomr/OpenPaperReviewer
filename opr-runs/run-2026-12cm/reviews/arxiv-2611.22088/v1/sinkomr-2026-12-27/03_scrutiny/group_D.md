# Group D: Bulk harmonic measurements

### D-01: second harmonic generated

**Claim (verbatim).** "A consequence of quadratic flexoelectricity is that an oscillatory deformation can now generate a second-harmonic signal" (p.9, Fig. 3C, S9, S10)

**Internal evidence.** S10 spectrum: 55 µC/m2 at 1 Hz and 175 µC/m2 at 2 Hz for G0 = 1.43 m-1; my digitization of the trace gives 55 and 170. The displacement trace has under 1% 2f content. S12 shows it disappears above the Curie point.

**Literature.** Not needed.

**Alternatives.** The origin of the harmonic is judged separately (A-04, B-03).

**Standard practice.** Unpoled control would help.

**Strongest reading.** Poled ferroelectric beams in this rig emit charge at twice the drive frequency.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3C; paper: Fig. S10
- **Summary:** A strong 2f component is plainly present in the charge signal of poled samples.

### D-02: low gradients are linear

**Claim (verbatim).** "for low strain gradients (G < G’) the linear (first harmonic) signal dominates (Fig. 3B), but bigger strain gradients (G ~ G’) generate a comparable electrical signal at double the vibration frequency" (p.9-10)

**Internal evidence.** At G0 = 0.14 m-1 the trace is sinusoidal. Fig. 3C is at 1.43 m-1, about 5 G', not G ~ G', and there 2f/1f = 3.2. With ΔP = µG + wG² and G = G0 sin ωt the 2f amplitude is wG0²/2, so 2f equals 1f at G0 = 2G' = µ/w.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** State the amplitude convention.

**Strongest reading.** The harmonic is negligible at small drive and dominant at large drive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B; paper: Fig. S10
- **Would settle it:** Quote 1f and 2f amplitudes at G0 near G'.
- **Summary:** Qualitatively right, but at five times G prime the second harmonic is three times the first, not comparable.

### D-03: common linear coefficient

**Claim (verbatim).** "The first-harmonic as a function of strain gradient is plotted in Fig. 3D and shows the same trend for all the samples, with µeff ~ 35 µC/m" (p.9-10, Fig. 3D)

**Internal evidence.** The dashed line reaches about 155 µC/m2 at 3.0 m-1: 52 µC/m; even the lower edge of the shaded band is about 38. Slopes read from points: h = 1.5 mm 64-75; h = 0.7 mm 41 at 0.56 and 63 at 2.23; h = 0.5 mm 38-48 near 0.8-1.7 and 65 at 2.50; h = 1 mm about 38-43. A first harmonic of µG + wG² under sinusoidal drive is exactly µG0, so upward bending needs a cubic term. Thickness order is not monotonic.

**Literature.** Ceramic BaTiO3 values of about 10 µC/m at room temperature are reported by Ma and Cross (abstract) [C-006].

**Alternatives.** Poling-dependent piezoelectric contribution [C-001]; S12 shows the 1f signal falling to about 4-5 µC/m2 at 130 °C and 0.9 m-1 (about 5 µC/m), although permittivity is higher there.

**Standard practice.** State fit range, value and uncertainty per thickness.

**Strongest reading.** The first harmonic is of order 40-65 µC/m in the poled ceramics, without a clear thickness trend. The common order of magnitude and the thickness independence (Fig. 3D, p.9) survive a corrected value, and no conclusion depends on 35 rather than 50.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Would settle it:** Per-sample fits with uncertainties and the raw amplitudes.
- **Summary:** The plotted fit line has slope near 52 µC/m, series slopes range about 38 to 65, and some series bend upward.

### D-04: quadratic coefficient proportional to thickness squared

**Claim (verbatim).** "Meanwhile, the second harmonic (Fig. 3E, see also Fig. S11 and values in Table S1) is proportional to t2" (p.10, Fig. 3E)

**Internal evidence.** Dots of Fig. S11 re-digitized (±2 µC/m2): log-log slopes against G are about 3.0 (0.5 mm, six points), 2.7 (0.7 mm, seven), 2.8 (1 mm, five) and 3.0 (1.5 mm, two). Amplitude/G² runs 9-26, 18-47, 46-86 and 73-96 µC against Table S1 values 16, 30, 62, 140; the 140 exceeds both 1.5 mm points. A pure G² fit misses points by up to 18 µC/m2. The paper's own dashed curves are not pure parabolas: traced, they follow about G^2.7 (0.5-1 mm), or a parabola with a large negative linear term whose G² coefficient (about 40, 70, 135) is roughly twice Table S1. The rule giving w is not stated, and a 2f amplitude of wG² under sine drive is wG0²/2, a further factor of two.

**Literature.** Not needed.

**Alternatives.** A plotting or unit error; S10, S16 and Fig. 4E agree with the large-drive values.

**Standard practice.** Power-law test and fit residuals (P-20).

**Strongest reading.** At a given gradient the harmonic is larger in thicker beams, rising roughly as h^2 to h^2.7 among four specimens (from the S11 dots), so that narrower trend stands. A quadratic coefficient proportional to h² is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S11; paper: Table S1
- **Would settle it:** Raw harmonic amplitudes per sample, the fit used, and the fitted exponent.
- **Summary:** The harmonic grows nearly as G cubed, so the tabulated quadratic coefficients are undefined; only a steep rise with thickness stands.

### D-05: A agrees with theory

**Claim (verbatim).** "Fitting the parabola with Eq. 3, we obtain A  60 C/m², in excellent agreement with the theoretical prediction" (p.10)

**Internal evidence.** The fit uses the Table S1 values (D-04). The prediction depends on an unstated ν and χ (factor of two or more) and on a term that almost vanishes with D continuity (B-02).

**Literature.** None.

**Alternatives.** Numerical coincidence within broad input ranges.

**Standard practice.** Uncertainty on both numbers.

**Strongest reading.** Two numbers of similar size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04, B-02
- **Basis:** paper: Fig. S11; paper: Eq. 1; paper: Fig. S2
- **Would settle it:** Resolve D-04 and B-02.
- **Summary:** The fitted w values are not supported by the data and the predicted term nearly cancels under electrostatics.

### D-06: thicker samples stronger

**Claim (verbatim).** "thicker samples show a stronger second-harmonic effect at much smaller gradients" (p.10)

**Internal evidence.** At about 0.56 m-1: 1.5 mm 31, 1 mm about 13 (interpolated), 0.7 mm 5.5 µC/m2. One specimen per thickness appears to be used, so the trend is not replicated.

**Literature.** Not needed.

**Alternatives.** Sample-to-sample poling differences.

**Standard practice.** Replicates.

**Strongest reading.** As stated for these four specimens.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S11
- **Summary:** At fixed gradient the harmonic rises with thickness in all four series.

### D-07: Fig. 1C construction

**Claim (verbatim).** "The curves are constructed from the values of the linear (eff) and quadratic (weff) coefficients measured by harmonic analysis of the charge generated by oscillatory bending" (Fig. 1 caption)

**Internal evidence.** From curve ordinates at G = ±1.5 and ±1.8 m-1: µ = 35 ±1 µC/m for all four and w = -24, -43, -80, -160 ±2 µC.

**Literature.** Not needed.

**Alternatives.** None found.

**Standard practice.** Replot from the table.

**Strongest reading.** The curves are schematic parabolas with µ = 35 µC/m.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1C; paper: Table S1; paper: Fig. 3D
- **Would settle it:** Replot, or state the coefficients used.
- **Summary:** The curves correspond to w of about 24, 43, 80 and 160, not the tabulated 16, 30, 62 and 140.

### D-08: vanishes above Curie temperature

**Check.** Fig. 3F and S12 show this. The dielectric peak in S2 is near 132 °C against the drop at about 124 °C, probably a thermometry or heating-rate difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3F; paper: Fig. S12
- **Summary:** w drops to zero from about 125 °C and the 130 °C trace has no harmonic.

### D-09: exists only because of ferroelectricity

**Claim (verbatim).** "This quadratic effect only exists because of ferroelectricity" (p.10)

**Internal evidence.** Loss above Tc shows dependence on remanent polarization.

**Literature.** Not needed.

**Alternatives.** Clamp stretch times d31 and domain-wall contributions also vanish above Tc.

**Standard practice.** Unpoled control below Tc.

**Strongest reading.** The harmonic requires the poled state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3F; paper: Fig. S12
- **Would settle it:** An unpoled specimen and re-poling in the opposite direction.
- **Summary:** It requires the poled ferroelectric state; that also holds for any piezoelectrically mediated artefact.

### D-10: effective coefficient sign

**Claim (verbatim).** "an empirically measured flexoelectric coefficient may be positive, negative, or zero, depending on thickness, polarity, and bending magnitude, which can account for enormous discrepancies between measurements" (p.6)

**Internal evidence.** The sign change of dP/dG follows from any parabola. No literature data, thickness or drive amplitudes are analysed.

**Literature.** Surface and asymmetric piezoelectricity are established competing explanations [C-001] [C-005].

**Alternatives.** Extrinsic piezoelectricity.

**Standard practice.** Reanalyse at least one discrepant data set.

**Strongest reading.** A parabolic response would give an amplitude-dependent local slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6
- **Would settle it:** A quantitative account of two conflicting published values.
- **Summary:** No published measurement is compared, so the explanatory part is not tested.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
