# Group C: Switching current and depairing

### C-01: No dose dependence at 4.2 K

**Claim (verbatim).** "The switching current densities of 4.9–6.2 MA/cm2 at 4.2 K show no systematic dependence on the plasma dose." (Abstract)

**Internal evidence.** Recomputed from 354, 290, 378, 351 uA and the XRR thicknesses: 6.2, 4.9, 5.9, 5.4. Non-monotonic. In current rather than density, C is 7% above A. One wire per dose; effects up to about 20% could not be resolved, which the paper treats as a common uncertainty.

**Literature.** Not cited.

**Alternatives.** A trend hidden by device scatter; the sentence claims only that none is seen.

**Standard practice.** Replicates (P-7).

**Strongest reading.** As written, for this four-wire series.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); paper: p. 5
- **Summary:** Values are non-monotonic in dose.

### C-02: Follows KL temperature dependence

**Claim (verbatim).** "Their temperature dependence follows the dirty-limit depairing current of Kupriyanov and Lukichev" (Abstract; Fig. 3)

**Internal evidence.** Read from a 400 dpi crop of Fig. 3(a) (about 0.05 MA/cm2): A_0s data/fit are 3.18/2.97 at 9 K, 2.51/2.17 at 10 K, 1.74/1.41 at 11 K, excesses of 7, 16 and 23%, and 3% low at 5 K. B_20s is 12% high at 10 K and 4% low at 6 K. C and D lie on their curves. The deviations are smooth, not noise. R2 is insensitive to them.

**Literature.** Eq. (3) prefactor and the 0.386 limit agree with [32] (C-002). The authors' earlier study found only 100 nm bridges well fitted by KL, wider ones not (C-001).

**Alternatives.** Vortex-assisted switching or inhomogeneity gives a different shape in 500 nm wires, which exceed several coherence lengths; A_0s Tcfit (about 13.7 K) is set by a few points near 13 K.

**Reply from the paper.** R2 = 0.987-0.999 and, in Fig. 3(b), deviations within 1.2 standard deviations of the extrapolation uncertainty. Neither answers the smooth excess of A_0s at 9-11 K, which also shows in Fig. 3(b) near t = 0.65-0.85.

**Standard practice.** Residuals and a free-Tc comparison.

**Strongest reading.** The KL form with a fitted Tc describes C_40s and D_60s closely and A_0s and B_20s only approximately (deviations up to about 20%).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-001
- **Would settle it:** Plot of residuals against temperature for all four wires.
- **Summary:** The untreated wire departs systematically from its fit by up to about 23%.

### C-03: Depairing efficiency 39-46%

**Claim (verbatim).** "the extrapolated switching currents reach 39–46% of the depairing current calculated from the optical resistivity and the diffusion coefficient" (Abstract; Table II)

**Internal evidence.** Recomputed: Isw(0)/Idep = 0.403, 0.390, 0.446, 0.464, correct. No uncertainty. One D (0.53 cm2/s) from another film for all wires; beta0 assumed 2.0; nominal width; optical resistivity averaged over the oxide. eta rises from 0.40 to 0.46 with dose because the calculated ceiling falls. Appendix A compares the D spread with a "systematic band considered in Sec. IV" that is not there.

**Literature.** Prefactor 0.74 agrees with [32] (C-002). Ref. [8], same group and process family, reports D = 0.32 cm2/s at 10 nm on sapphire (C-001); with it eta would be 0.30-0.36, since Idep scales as 1/sqrt(D).

**Reply from the paper.** D was measured on an untreated film of the same recipe, thickness and substrate stack as A_0s (Appendix A), which is closer to these wires than the sapphire film of [8]. Sec. IV C says the treated efficiencies are upper bounds. The claim is worded as calculated from these inputs, and it recomputes.

**Alternatives.** D differing between films; nominal width differing from actual width.

**Standard practice.** Uncertainty budget (P-2, P-11).

**Strongest reading.** As written. A missing uncertainty is a note: with the D of [8] (other substrate) eta would be 0.30-0.36.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II; paper: Appendix A; C-001
- **Would settle it:** D on each wire's own film, measured widths, and a propagated uncertainty.
- **Summary:** Recomputes from inputs measured on a matched film; no uncertainty is given.

### C-04: Agreement with width dependence

**Claim (verbatim).** "in agreement with the width dependence reported for nanowires from the same process" (Abstract; Sec. IV C)

**Internal evidence.** The paper interpolates about 0.43 at 500 nm from 0.55 at 100 nm and 0.2 at 10 um.

**Literature.** [37] could not be reached (C-013). Fig. 3 of [8], 10 nm ALD bridges, shows about 0.56 at 100 nm, 0.45 at 400 nm, 0.36 at 700 nm and 0.23 at 10 um (C-001), giving roughly 0.4 at 500 nm.

**Alternatives.** Agreement depends on both studies using comparable Idep inputs; [8] used a different D, beta0 and substrate.

**Standard practice.** State the inputs used in the comparison source.

**Strongest reading.** The efficiencies fall in the range reported earlier for this width.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. IV C
- **Summary:** The earlier published ratios near 500 nm agree.

### C-05: Supercurrent endpoint

**Claim (verbatim).** "where the supercurrent of the treated wires vanishes at least 0.5 K earlier than that of the untreated wire" (Abstract; Sec. III B 2)

**Internal evidence.** Fig. 3(a): treated data end at 12.3-12.5 K; A_0s still carries 0.2 MA/cm2 at 13.0 K. The difference is at least 0.5 K for these four devices.

**Literature.** Not cited.

**Alternatives.** Whether oxygen causes it is judged under C-06.

**Standard practice.** One device per dose (P-7).

**Strongest reading.** As written, for the four measured wires.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); paper: p. 6
- **Summary:** Visible in the data for these wires.

### C-06: Oxygen signature near Tc

**Claim (verbatim).** "The oxygen signature is confined to temperatures near Tc" (Abstract; Sec. III B 2)

**Internal evidence.** Treated wires are already below A_0s at 4.2 K (ratios 0.79, 0.95, 0.87 for B, C, D; Sec. III B 2 treats this as not resolved against scatter) and fall further by 10 K (0.53, 0.68, 0.60; reviewer reading of Fig. 3a). The attribution to oxygen rests on one untreated wire. That wire also had a much shorter CF4 etch (49 s against 80, 72, 70 s), and its curve is the one that departs from KL (C-02). The three treated endpoints do not order with dose.

**Literature.** [36] describes damaged, oxidised etched edges that change the temperature dependence of the critical current (C-003).

**Alternatives.** Etch history and edge damage; chip-to-chip variation (Hall bar 11.55 K against A_0s 12.13 K); an unusual A_0s device; oxygen. Nothing in the paper separates these.

**Reply from the paper.** The constant ρdc/ρopt ratio argues that edge damage did not vary between chips (Sec. IV B). That ratio bounds the net average resistance (B-04), not weak edge regions that limit supercurrent. The longer etches may themselves follow from the surface oxide, since the etch was stopped by eye on reflectometry (reviewer inference); edge exposure would then differ because of the treatment, without showing that a surface layer acts.

**Standard practice.** Several untreated wires etched alongside the treated ones (P-3, P-12).

**Strongest reading.** In this series the one untreated wire keeps a supercurrent to higher temperature than the three treated wires, with a relative gap that grows with temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II A etch times; paper: Fig. 3(a); C-003
- **Would settle it:** Untreated and treated bridges on one chip, etched together, several of each.
- **Summary:** Attribution to oxygen is confounded with etch time and rests on one control wire.

### C-07: Collapse agreement

**Claim (verbatim).** "A_0s and C_40s follow the dirty-limit prediction and agree with it within 4%. B_20s lies 9% below it, and D_60s lies 5% above it." (Sec. III B 2; Fig. 3(b))

**Internal evidence.** Fig. 3(b) shows A and C close to the KL curve, B below and D above by about these amounts at the lowest temperatures.

**Literature.** Saturation value agrees with [32] (C-002).

**Range check.** The 4% holds for the low-temperature end. Read from Fig. 3(b), A_0s lies about 7-11% above the KL curve in the plotted coordinate near t = 0.7-0.85.

**Alternatives.** The collapse depends on Tcfit from 4-5 points.

**Standard practice.** Uncertainty of 1.2 sigma is quoted but the sigma is not.

**Strongest reading.** The low-temperature saturation of A_0s and C_40s agrees within 4%; A_0s does not follow the curve that closely at intermediate temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** Holds at the low-temperature end, not for A_0s at intermediate temperatures.

### C-08: Largest deviation

**Claim (verbatim).** "The deviation is largest for D_60s, the sample with the largest plasma dose." (Sec. III B 2)

**Internal evidence.** The preceding sentences give B_20s 9% below and D_60s 5% above, so B_20s has the larger deviation. Only among positive deviations is D the largest, and it is then the only one.

**Literature.** Not cited.

**Alternatives.** The sentence may mean deviation above the curve.

**Standard practice.** Word it as the only positive deviation.

**Strongest reading.** D_60s is the only wire above the prediction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B 2; paper: Fig. 3(b)
- **Would settle it:** Reword.
- **Summary:** B_20s deviates more (9%) than D_60s (5%).

### C-09: Tcfit offset

**Claim (verbatim).** "Tcfit exceeds the resistive midpoint by 0.6–1.6 K. A comparable offset between the supercurrent and resistive temperature scales has been reported for disordered NbTiN wires" (Sec. III B 2)

**Internal evidence.** Fit zero crossings near 12.7-13.7 K against midpoints 11.77-12.19 K are consistent.

**Literature.** [38] reports a KL-fit Tc of 11.1 K against 9.5 K from R(T) (C-004).

**Alternatives.** Not needed.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The cited source reports such an offset.

### C-10: Dose lowers current density

**Claim (verbatim).** "However, the current density is decreased with increasing oxygen dose, mainly in the vicinity of Tc" (Sec. V)

**Internal evidence.** At every temperature the ordering of treated wires is C above D above B: the 20 s wire is lowest, the 40 s highest. The current density does not decrease with increasing dose. The abstract states no systematic dose dependence.

**Literature.** Not cited.

**Alternatives.** The sentence may mean treated against untreated.

**Reply from the paper.** The same sentence goes on to compare the treated wires with the untreated one (Sec. V), and the abstract states no systematic dose dependence. With the words "with increasing oxygen dose" replaced, every other conclusion stands.

**Standard practice.** Restate as treated against untreated (P-6).

**Strongest reading.** The three treated wires carry less than the one untreated wire, most markedly near Tc.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); paper: p. 5; paper: Abstract
- **Would settle it:** Reword the conclusion.
- **Summary:** The treated wires do not order with dose.

### C-11: Film-to-film variation of D is small

**Claim (verbatim).** "The film-to-film variation of D is thus small compared with the systematic band considered in Sec. IV." (Appendix A)

**Internal evidence.** Sec. IV contains no systematic band. The comparison values are for other films, mostly sputtered.

**Literature.** [36] used D = 0.56 cm2/s for a sputtered film (C-003). Ref. [8] gives 0.32 cm2/s for a 10 nm film from the authors' own process family on sapphire (C-001), 40% below.

**Reply from the paper.** D comes from a film matched to A_0s in recipe, thickness and substrate stack (Appendix A), so the efficiencies do not rest on this sentence.

**Alternatives.** Substrate and growth differences explain it, which is itself film-to-film variation.

**Standard practice.** Measure D per dose.

**Strongest reading.** D = 0.53 cm2/s is measured for one untreated film of the same recipe; its spread across films is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix A; C-001
- **Would settle it:** Bc2(T) on treated and untreated films.
- **Summary:** The band referred to is absent and an earlier D differs by 40%.

### C-12: D measured from Bc2

**Claim (verbatim).** "The slope of −2.07 T/K yields D = 0.53 cm2 /s" (Appendix A, Fig. 4)

**Internal evidence.** 4kB/(pi e 2.07) = 5.3e-5 m2/s. Correct.

**Literature.** Standard dirty-limit relation [49].

**Alternatives.** Midpoint criterion choice.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Appendix A
- **Summary:** Recomputes.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
