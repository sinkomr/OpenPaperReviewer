# Group D: Longitudinal-field µSR and Redfield analysis of Ba3HoRu2O9

Constants used: γµ = 2π × 0.013554 MHz/G = 0.08516 µs⁻¹/G. Figure numbers are those of the captions: amplitudes against field are in Fig. 6, rates against field in Fig. 7, and the 2000 G temperature scan in Fig. 8. The text on pp. 5–7 cites these as Figs. 5, 6 and 7.

### D-01: Decoupling incomplete up to the highest field

**Check.** Fig. 7: at 3000 G, the highest field, λ2 is about 0.05–0.14 µs⁻¹ and λ1 about 0.4–2.2 µs⁻¹ at all five temperatures, so both stay finite. Fig. 5a: at 5 K and 3000 G the spectrum still relaxes from about 9 % to about 3–4 %. Fig. 6a gives A1 + A2 ≈ 9.7 % at 5 K and 3000 G, against 20–21 % in the paramagnet, so less than half of the asymmetry is recovered. "Several kG" is 3 kG at most.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 5–7 show finite rates and less than half of the asymmetry recovered at 3000 G and 5 K.

### D-02: Dynamic fluctuations survive in the ordered phase

**Claim (verbatim).** "The remaining relaxation, therefore, shows that dynamic magnetic fluctuations survive deep inside the ordered phase." (Sec. III, p. 5)

**Internal evidence.** Below TN2 the residual signal is the longitudinal part of a powder average (B-03); static fields cannot relax it, so its relaxation in zero field (λ2 ≈ 0.4–0.6 µs⁻¹, λ1 ≈ 2–4 µs⁻¹ at 2–8 K, Fig. 3b) is itself evidence of dynamics. The field dependence of λ2 at 5 K (0.61 → 0.25 → 0.05 µs⁻¹ at low field, 1000 G and 3000 G, Fig. 7a) is what fluctuating fields with a correlation time of order 10 ns give. The 2000 G scan shows relaxation down to 2 K (Fig. 8). "Deep inside" means 2–5 K, a factor of two to five below TN2; no data exist below 2 K.

**Literature.** Longitudinal field separates static broadening from fluctuations [C-003].

**Alternatives.** Relaxation of the tail by a small static misalignment is not possible in zero field for a static powder; muon diffusion is unlikely at 2–5 K in an oxide. Incomplete recovery of the amplitude at 3000 G is not by itself evidence of dynamics, since 3000 G is at most a few times the calculated internal fields (D-03), but the relaxation of the residual signal is.

**Standard practice.** Met for this claim (P-22, P-25).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The residual signal below TN2 relaxes in zero field and its rate is suppressed by field, which static fields alone cannot produce.

### D-03: Static and fluctuating regions coexist: an inhomogeneous ground state

**Claim (verbatim).** "This means that the low-temperature state of Ba3HoRu2O9 is not uniformly static. Instead, static and fluctuating magnetic regions coexist, giving rise to an inhomogeneous magnetic ground state." (Sec. III, p. 5)

**Internal evidence.** The data show static fields (lost asymmetry, B-03) and dynamic relaxation of the residual signal (D-02). They do not show that these belong to different regions. In a uniform ordered magnet every muon sees a static field, which removes two thirds of the signal, and fluctuations, which relax the rest. The observed loss of 73–79 % means that essentially every muon sees a static field, so there is no sizeable non-magnetic or purely fluctuating volume. The premise on p. 5, "In a fully homogeneous static magnetic state, nearly complete decoupling would normally be expected at sufficiently high field", needs the field to be much larger than the internal field: for a powder with one internal field Bint, the longitudinal fraction at applied field BL is the angular average of cos² of the angle between the total field and the initial spin, which is 0.81 for BL/Bint = 1.79 and 0.96 for 3.86 (3000 G against the paper's calculated 1678 G and 777 G). The observed value at 5 K and 3000 G is 9.7/20.5 = 0.47. Recovery is thus weaker than the calculated fields predict; the paper does not analyse it.

**Literature.** [18] reports coexisting K1 and K2 magnetic phases below TN2, with a shorter correlation length for K2 [C-001]. That is diffraction evidence, not a µSR result of this paper. Expressions for the powder case in applied field exist [C-005, abstract only].

**Alternatives.** A homogeneous ordered state with persistent spin dynamics; nothing in the µSR data excludes it.

**Standard practice.** Spatial coexistence is shown by volume fractions, for example from weak transverse field (P-7, P-11, P-22). None is reported.

**Strongest reading.** Below TN2 static internal fields and spin dynamics are both present at the muon sites. Whether they are in the same or in different regions is not determined by these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a (asymmetry loss of 73–79 %); Figs. 5a, 6a (recovery at 3000 G); p. 5 (premise); p. 9 (calculated fields)
- **Would settle it:** A weak-transverse-field temperature scan giving the magnetic volume fraction, and LF scans to fields well above 3 kG.
- **Summary:** Static fields and dynamics are both seen, but nothing shows they occupy different regions; a uniform magnet with fluctuating moments gives the same signal.

### D-04: Hloc of 1488 G, 1412 G and 1102 G from the Redfield fits

**Claim (verbatim).** "the local field Hloc remains quite large at low temperatures, with values of about 1488 G at 5 K, 1412 G at 10 K, and 1102 G at 30 K" (Sec. III, p. 7; Table I; Eq. 4; Fig. 7)

**Internal evidence.** Eq. 4 gives λ(0) = 2γµ²Hloc²τc at zero field. With the Table I values:

| T (K) | Hloc (G) | τc (µs) | λ(0) from Eq. 4 and Table I (µs⁻¹) | λ2 plateau plotted in Fig. 7 (µs⁻¹) | Hloc that reproduces the plot (G) | γµHlocτc from Table I |
|---|---|---|---|---|---|---|
| 5 | 1488.2 | 0.0215 | 691 | 0.61 | 44 | 2.72 |
| 10 | 1412.5 | 0.0125 | 362 | 0.84 | 68 | 1.50 |
| 30 | 1102.4 | 0.0061 | 107 | 0.385 | 66 | 0.57 |
| 50 | 842.1 | 0.0055 | 57 | 0.31 | 62 | 0.39 |
| 60 | 781.4 | 0.0053 | 47 | 0.275 | 60 | 0.35 |

Example, 5 K: γµHloc = 0.08516 × 1488.2 = 126.7 µs⁻¹; λ(0) = 2 × 126.7² × 0.0215 = 691 µs⁻¹. The plotted curves and data sit near 0.3–0.8 µs⁻¹ (reading uncertainty ± 0.02). The tabulated Hloc therefore overshoot the plotted relaxation rates by factors of about 170 to 1100; the Hloc that Eq. 4 needs for the plotted curves are 44–68 G, lower by factors of 13 to 34. The mismatch is not one constant factor, so a single unit conversion does not remove it. The Redfield form also requires γµHlocτc < 1; the tabulated pairs give 2.7 and 1.5 at 5 K and 10 K. Table I carries no uncertainties.

**Literature.** [36], cited for Eq. 4, was not opened; the check uses only the paper's own equation.

**Alternatives.** A different formula or definition of Hloc may have been used; the paper states only Eq. 4.

**Standard practice.** Tabulated parameters must reproduce the plotted fit, with uncertainties (P-3, P-16, P-25).

**Strongest reading.** λ2 falls with field on a scale of 0.5–2 kG; through Eq. 4 that corresponds to a fluctuating-field amplitude of order 50 G, not 1–1.5 kG.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4 (p. 7); Table I (p. 7); Fig. 7 (p. 8)
- **Would settle it:** The fit function actually used, with its parameters, uncertainties and units, such that the tabulated values regenerate the curves in Fig. 7.
- **Summary:** Inserted in the paper's Eq. 4, the tabulated Hloc and τc give zero-field rates of 47–691 µs⁻¹, against 0.3–0.8 µs⁻¹ plotted in Fig. 7; the plot corresponds to 44–68 G.

### D-05: Correlation time from 0.0215 µs at 5 K to 0.0053 µs at 60 K

**Claim (verbatim).** "the correlation time τc decreases steadily with increasing temperature, decreasing from about 0.0215 µs at 5 K to about 0.0053 µs at 60 K" (Sec. III, p. 7; Table I)

**Internal evidence.** In Eq. 4, τc sets the field at which λ halves: H½ = 1/(γµτc) = 546, 939, 1925, 2135 and 2216 G for the five temperatures. The plotted curves in Fig. 7 halve near 800 G (5 K), 1000 G (10 K) and 2000–3000 G (30–60 K), so the tabulated τc agree with the plotted curves to within about 50 %, unlike Hloc (D-04). The values ν = 1/τc in Table I recompute to within rounding (46.5, 80.0, 163.9, 181.8, 188.7 MHz; the table prints 188.6). At 5 K and 10 K the drop of λ2 is carried by three points (500, 1000, 3000 G). At 30, 50 and 60 K all points up to 1000 G lie on the plateau and the drop appears only at 3000 G: one point fixes τc. At that field the fitted amplitudes exchange (A1 rises from 4–5 % to 14–16.5 %, A2 falls from 16 % to 5.8–7.5 %, Fig. 6c–e), so the component called λ2 at 3000 G may not be the component followed at lower fields. No uncertainties are given.

**Literature.** None needed.

**Alternatives.** At 30–60 K the single low point may reflect relabelling of the two components, not decoupling.

**Standard practice.** Uncertainties, and more than one point in the region that fixes the parameter (P-3, P-4, P-20).

**Strongest reading.** The fluctuation time is of order 10–20 ns at 5–10 K and shorter, of order 5 ns or less, at 30–60 K, the latter resting on one field point per temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 7; Fig. 6c–e
- **Would settle it:** Additional fields between 1000 G and 3000 G and above, with the two amplitudes held fixed across field, and uncertainties on τc.
- **Summary:** The τc values are consistent with the plotted curves, but carry no uncertainties, and at 30–60 K each rests on the single 3000 G point where the fitted amplitudes swap.

### D-06: Sizeable Hloc at 50–60 K taken as short-range correlations

**Claim (verbatim).** "Even at 50 and 60 K, the extracted values remain sizeable, around 842 G and 781 G, respectively. This clearly demonstrates that short-range magnetic correlations survive far above the long-range ordering temperature." (Sec. III, p. 7)

**Internal evidence.** The values are those of Table I, which do not reproduce Fig. 7 (D-04). Apart from that, in Eq. 4 Hloc is the amplitude of the fluctuating field at the muon. In a paramagnet made of large moments that amplitude is set by the size of the individual moments and their distance from the muon; it is non-zero, and of the same order as in the ordered state, whether or not the moments are correlated. A sizeable Hloc above the transition is therefore what uncorrelated paramagnetic Ho3+ moments give. Table I itself shows Hloc changing by less than a factor of two between 5 K and 60 K while the state changes from ordered to "Paramagnetic". 60 K is 1.2–1.3 times TN1, not "far above".

**Literature.** None cited for the inference.

**Alternatives.** Ordinary single-ion paramagnetic fluctuations. Nothing excludes it; no measurement of a correlation length or of a non-magnetic reference is shown.

**Standard practice.** A comparison in which the effect should be absent (P-6): the same analysis at 100 K or higher, where correlations are gone, would have to give a much smaller Hloc for the inference to hold.

**Strongest reading.** Field-dependent relaxation is still present at 50–60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Table I; Eq. 4; Fig. 7d,e
- **Would settle it:** The same LF analysis at 100–200 K; a fluctuating-field amplitude that stays the same there would show it is a single-ion property.
- **Summary:** A non-zero fluctuating-field amplitude above the transition is expected for uncorrelated paramagnetic moments, and the quoted values do not reproduce the plotted fits.

### D-07: Redfield analysis demonstrates strong local fields and distributed timescales, confirming inhomogeneity

**Claim (verbatim).** "Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity." (Abstract; Sec. III, p. 7; Sec. IV)

**Internal evidence.** The claim has three parts, and each was checked against Eq. 4, Table I and Fig. 7. (i) "Strong local magnetic fields": the tabulated 781–1488 G do not reproduce the plotted rates through Eq. 4; the plotted rates correspond to 44–68 G (D-04). (ii) "Distributed spin fluctuation timescales": Eq. 4 has a single correlation time, and one τc per temperature is what Table I reports. A distribution of timescales would show as a field dependence that departs from the single-Lorentzian form (for example a power law), and no such test is made. Only λ2 is analysed; λ1 is set aside because it "cannot be fitted reliably" (p. 7), which is not evidence of a distribution. The change of τc with temperature is a temperature dependence, not a distribution. (iii) "Confirming the presence of magnetic inhomogeneity": the text reasons that strong fields together with finite dynamics are "inconsistent with a homogeneous magnetic state" (p. 7). A homogeneous ordered magnet, or a homogeneous paramagnet of large moments, has both; the same Hloc and a finite τc are reported at 50–60 K in the state the table calls paramagnetic (D-06).

**Literature.** [36] is cited for the formula and was not opened. The Redfield form assumes fast fluctuation, γµHlocτc < 1; the tabulated values at 5 K and 10 K give 2.7 and 1.5.

**Alternatives.** At 5 K and 10 K the sample is in or at the edge of the ordered state. The field dependence of the residual signal then mixes the recovery of the longitudinal fraction of a powder (which changes the amplitudes, Fig. 6a,b) with the suppression of dynamic relaxation; a single-component Redfield fit does not separate the two [C-005, abstract only].

**Standard practice.** Fit parameters that regenerate the plotted curves; a test of the single-τc form against a distributed one; use of the formula inside its range of validity (P-16, P-25); conclusions no stronger than the result (P-13).

**Strongest reading.** λ2 is reduced by longitudinal fields of 0.5–3 kG at every temperature measured, consistent with fluctuations on a 5–20 ns scale. That is a statement about dynamics. It contains none of the three things claimed: not strong local fields, not a distribution of timescales, not inhomogeneity. The claim is in the abstract and conclusion and is treated as headline; since no narrower form of what it asserts is supported, the rubric's headline rule makes it Critical.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Eq. 4 and Table I (p. 7) against Fig. 7 (p. 8); p. 7 (λ1 not fitted; one τc per temperature)
- **Would settle it:** A refit with stated function, parameters and uncertainties that regenerate Fig. 7, compared against a distributed-τc model, with the same analysis at a temperature well into the paramagnet as a control.
- **Summary:** The tabulated fields do not reproduce the plotted fits (they imply rates 170–1100 times larger), a single-τc fit cannot show distributed timescales, and neither result implies inhomogeneity.

### D-08: Rate maxima at 5–8 K in the 2000 G scan

**Check.** Fig. 8c (cited in the text as Fig. 7c): λ1 peaks at about 5.5 µs⁻¹ at 4 K and λ2 at about 1.04 µs⁻¹ at 8 K, both falling toward 60 K. The maxima lie slightly below the zero-field ones (10–11 K, B-05). Reading them as slowing of fluctuations near the ordering region is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 8c shows both rates peaking between 4 K and 8 K at 2000 G.

### D-09: Covariance of A1 and A2 does not affect the interpretation

**Claim (verbatim).** "the partial covariance between A1 and A2 does not affect the interpretation of the magnetic behavior discussed in this work" (Sec. III, p. 8)

**Internal evidence.** The paper raises the anti-correlation itself and argues that its conclusions rest on "the temperature dependence of the relaxation rates and local field distributions". For the conclusions that do rest on the rates near 10 K (B-03, B-05, D-08) the statement holds. It does not hold for the parts of the argument that use the amplitudes directly: the A1/A2 ratio in Fig. 4, offered as confirmation of phase coexistence (C-06); the "redistribution of spectral weight" in Figs. 6 and 8b; and the 46 K feature, where the rates jump at the one temperature at which the amplitudes swap (B-07). No correlation coefficient, χ² surface or constrained fit is shown. In the 2000 G scan the same swap occurs at 52–60 K with error bars of ± 3 % (Fig. 8b).

**Literature.** [37] and [38] are cited for similar behaviour elsewhere; they were not opened, and what happens in other materials does not show that the conclusions here are unaffected.

**Alternatives.** Not applicable.

**Standard practice.** Show that the conclusions survive a fit with the amplitudes constrained (P-10, P-20, P-21).

**Strongest reading.** The conclusions drawn from the rate maxima and the asymmetry loss near 10 K are unaffected by the covariance; those drawn from A1/A2 and from the 46 K point are not shown to be.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 3a,b (46 K point); Fig. 4; Fig. 8b
- **Would settle it:** Fits with the amplitude ratio fixed, and the parameter correlation matrix.
- **Summary:** True for conclusions resting on the rates near 10 K; not shown for the arguments that use the amplitude ratio or the 46 K point, which are affected directly.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (E-05), D-02 and D-03 (F-01), D-07 (F-01)
- Registry changes made in this phase: none
