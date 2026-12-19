# Group E: Interference model and Ic(H) oscillations

Sources used in this group: C-003 (Rosenblatt 1974, abstract), C-004 (Raboutou, Peyral and Rosenblatt 1980, abstract), C-011 (authors' earlier paper [16], full text). The central figure (critical current versus field, with the fits) is absent from this PDF; its caption points to "Ref. [XX]". Recomputations are listed in 07_verification.md section 2.

### E-01: Oscillations attributed to quantum interference between coupled grains

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract; Sec III; Sec V)

**Internal evidence.** The oscillations themselves cannot be seen (C-07). The attribution rests on a model for the critical current of a loop of two junctions taken from [23] (Eqs 38-46) and on two separate arguments for the 24 Oe period. The first, Eq 48, is ζ = 2.7 (R/λc)/H1; with R/λc = 1.5 and H1 = 15 Oe it gives ζ = 0.27 and a period 2π/ζ = 23 Oe, but the paper prints ζ = 0.065, which implies 97 Oe (and needs H1 = 62 Oe), and with H1 = Hc1J = 99.93 Oe (Eq 19) the period would be 155 Oe. The second, Eqs 57-62, converts 24 Oe into a flux-quantum loop area and a diameter of 1.0474 μm, and calls it the grain spacing (E-05). Two derivations that do not agree are offered for the same period. No test separates interference from field-dependent noise, from averaging over many loops, from a periodic instrumental effect, or from vortex entry into grains: no variation of the current-sampling criterion, no sample-to-sample comparison, no check against the loop areas of the SEM (about 14-18 Oe for 1.2 μm and 4-5 Oe for 2.2 μm, for square or circular loops).

**Literature.** C-003 and C-004 (abstracts) describe critical-current peaks near zero field and quantum-interference effects in granular superconductors, so such an effect is a possible reading; neither abstract tests the present data.

**Alternatives.** Geometric flux averaging, vortex entry in grains, field-dependent voltage-criterion artefacts, and thermal effects on 0.2 A at 2-4 K.

**Standard practice.** Show Ic(H) with the extraction criterion, repeat across samples and temperatures, show the period scales as expected with loop area, rule out artefacts (P-8, P-12, P-13, P-27).

**Strongest reading.** A 24 Oe periodic modulation of Ic could be seen in the authors' earlier data [23]; its origin as interference between grains is a hypothesis consistent with the model, not shown here.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec III p31-32 (two different origins of the 24 Oe period; ordinary alternatives not tested)
- **Would settle it:** The Ic(H) data with the extraction criterion, repeated across samples, and a period-versus-structure test.

### E-02: Magnetic and transport results described by an effective-medium theory

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current" (Abstract; Sec III; Sec V)

**Internal evidence.** The theory is borrowed from [23] and enters as Eqs 38-46. Eq 44, the step that connects the field to the loop parameter, is blank in the PDF; Eqs 47 and 49 are also absent. The parameters are selected: R/λc = 1.5 ("typical"), H1 = 15 Oe taken from a hysteresis loop at 4 K and not Hc1J = 99.93 Oe (which would give a 155 Oe period); with H1 = 15 Oe the formula gives ζ = 0.27 (23 Oe), but the paper prints ζ = 0.065 (97 Oe), so the printed number and the stated inputs disagree. The exponent 1/2 of Eq 45 is replaced by 2 in Eq 55 (E-03). The figure that compares the model to data is not in the paper. The "correlation" of magnetic and transport results consists of reusing the 15 Oe field scale from a magnetisation loop in the transport model; no magnetic and transport observable are compared on one sample under the same conditions.

**Literature.** C-003 and C-004 (abstracts) show that effective-medium and interference treatments of granular superconductors exist; they do not validate this fit.

**Alternatives.** Other granular models would also produce a peak and tail.

**Standard practice.** Fix the parameters from independent measurements, show fit and residuals (P-2, P-4, P-11, P-21).

**Strongest reading.** An existing model is applied qualitatively with chosen parameters; its quantitative success cannot be judged from this PDF.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec III p29-32 (Eq 44 empty; H1 = 15 Oe versus Hc1J = 99.93 Oe; zeta = 0.065 versus 0.27; exponent 1/2 replaced by 2)
- **Would settle it:** The Ic(H) figure with the fit, parameters from independent data, and the missing equations.

### E-03: Eq. 55 follows the data

**Claim (verbatim).** "The adjustment performed through equation 55 satisfactorily follows the behavior of our experimental measures." (Sec III p32)

**Internal evidence.** Eq 55 differs from the model of Eq 45 by replacing the exponent 1/2 with 2 (the text says the larger exponent gives "greater amplitude" and "a clearer idea of the agreement"). The fit figure is absent. There is no fit statistic, no parameter uncertainty and no comparison with the unmodified form.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Report a fit statistic and the unmodified function (P-2, P-11, P-21, P-23).

**Strongest reading.** The authors consider a modified function to resemble the data; this is a visual judgement on a figure I cannot see.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec III p32, Eqs 54-55 (exponent 2 replaces Eq 45's exponent 1/2; no fit statistic)
- **Would settle it:** The figure with fit lines and residuals for both exponents.

### E-04: Period of 24 Oe

**Claim (verbatim).** "From this curve (dashed line for the exponent 2), we can estimate a period of oscillation in H ≈ 24 Oe" (Sec III p32, Eq 56; Abstract)

**Internal evidence.** The period is read from the dashed model curve. The printed parameter in Eq 48 (ζ = 0.065) implies 97 Oe; 24 Oe needs ζ about 0.26-0.27, which the stated inputs (H1 = 15 Oe) do give but the printed value does not. Either way the 24 Oe is a model output chosen through H1, not a measurement. The paper's own text for the data (Sec II.III) gives no period.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the period measured from data with an uncertainty (P-3, P-17).

**Strongest reading.** If ζ = 0.27 was intended (a typo in the printed ζ), the model period is 23-24 Oe.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec III p31-32 (Eq 48 versus Eq 56; the period is read from the dashed model curve)
- **Would settle it:** The period measured on the data with an uncertainty.

### E-05: Grain spacing agrees with the period

**Claim (verbatim).** "The value for the mean diameter of the joints separating the grains from Nb in Cu matrix ⟨ d ⟩ ≈ 1 . 0475 μm obtained in equation 62, it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments ⟨ d m ⟩ ≈ 1 . 20 μm." (Sec III p33, Eqs 57-62)

**Internal evidence.** With ΔH = 24 Oe the flux-quantum area is Φ0/24 Oe = 8.62e-9 cm^2; the circle of that area has radius 0.5237 μm and diameter 1.0474 μm, which is what Eq 62 prints (the printed Eq 61, 0.52368e-5 m, is 5.2 μm, with the square root missing and the exponent mistyped). The same number, 1.0475 μm, is the mean grain diameter ⟨Dm⟩ quoted from the SEM of [16] (C-011). The agreement with dm = 1.20 μm is a coincidence of the model with the grain diameter, which the paper then calls the spacing between grains; the paper does not explain why a loop must have the diameter of one grain and not the diameter of a ring of grains. A circular loop of 1.2 μm diameter gives 18 Oe and one of 2.2 μm gives 5.4 Oe (14.4 and 4.3 Oe for squares of that side), which do not agree with 24 Oe. Percentage difference of 1.0475 against 1.20 is 13%, called excellent without an uncertainty on either value.

**Literature.** C-011 (the authors' earlier paper [16]) gives the SEM mean diameter 1.0475 μm and a statistical range up to 2.2 μm.

**Alternatives.** None that rescue the comparison without defining the loop.

**Standard practice.** Define the loop geometry and give uncertainty (P-4, P-17, P-27).

**Strongest reading.** A single-loop area equal to the area of an average grain gives a 24 Oe period; this is a dimensional coincidence, not a test.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs 57-62 and Sec IV (<Dm> = 1.0475 um is the same number); recomputation in 07_verification.md
- **Would settle it:** SEM loop-area statistics with the matching period distribution.

### E-06: No change or adjustment

**Claim (verbatim).** "we can relate the inductive and magnetotransport measurements to explain our results without any change or mathematical adjustment" (Sec III p29)

**Check.** On the paper's own text, R/λc = 1.5 is chosen as "typical", H1 = 15 Oe is taken from a 4 K loop and not from Hc1J, and the exponent is changed from 1/2 to 2 to obtain greater amplitude (E-03). Each is an adjustment.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec III p31-32 (parameter choices; exponent changed from 1/2 to 2)
- **Would settle it:** Rewording to describe the choices as adjustments.

### E-07: Flux gradients randomise the phase

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations." (Abstract; Introduction; Sec IV)

**Internal evidence.** No measurement of the phase, of its correlation length, or of a field at which the oscillations disappear in this PDF; the suppression is stated for the absent figure. The paper tests no alternative: orderly averaging over loops of different area (which also washes out interference with no phase randomisation), vortex entry into the Nb grains (the paper's own Hc1J = 99.93 Oe and Hc1 scale), or reduction of the current criterion.

**Literature.** C-003 and C-004 (abstracts) concern interference and critical currents in granular superconductors and do not address this mechanism.

**Alternatives.** Geometric averaging; vortex entry; sampling.

**Standard practice.** Show a measurement that distinguishes dephasing from averaging, such as a field dependence of the amplitude with a stated functional form (P-8, P-12, P-13).

**Strongest reading.** The suppression of oscillations at higher field can reasonably be attributed to loss of coherence between grains; which mechanism is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec III (no measurement of phase; alternatives such as geometric averaging, vortex entry in grains and sampling not tested)
- **Would settle it:** Amplitude-versus-field data with a model that separates dephasing from averaging.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-07, F-03), C-07 (E-01 to E-07)
- Registry changes made in this phase: none
