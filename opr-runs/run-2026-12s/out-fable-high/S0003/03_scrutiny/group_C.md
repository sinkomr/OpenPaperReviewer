# Group C: Quantum yield of the IX emission

### C-01: IX band stronger and broader than the MoSe2 exciton lines

**Check.** Fig. 2a shows both spectra from one device at 4.47 μW. From the vector curves, the IX band peaks at 1891 counts with a FWHM of 148 meV, and the MoSe2 X0 line at 795 counts with a FWHM of 18 meV. Integrated over the plotted curves, the IX band holds 11.8 times the counts of the MoSe2 XA lines (15.4 times if the integration is over wavelength), under the same incident power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a shows the IX band with 12–15 times the integrated counts of the MoSe2 exciton lines at the same incident power, and eight times the width.

### C-02: Monolayer MoSe2 yield below 1 %

**Claim (verbatim).** "The PLQY of monolayer MoSe2 is below 1%, consistent with the previous reports21,22." (p. 4; Fig. 2c)

**Internal evidence.** Fig. 2c plots XA yields of 0.53–0.75 % over 0.63–139 μW for one flake, and Fig. 2f gives 0.06–1.63 % for 15 flakes with a mean of 0.60 %; two of the 15 are above 1 %. How a count rate is turned into a yield is in Supplementary Note 2, which I do not have, and no uncertainty is given.

**Literature.** The abstract of [22] reports "the PL quantum yield of 10−2 to 10−3" for monolayer MoS2, MoSe2, WS2 and WSe2, measured "at room temperature" [C-008]. The abstract of [21] concerns MoS2, "reported to have a maximum QY of 0.6%" before treatment, and frames it as a room-temperature quantity [C-007]. The present values are at 77 K. The cited work therefore supports the order of magnitude, for a different temperature and, in [21], a different material.

**Alternatives.** Not applicable to a value.

**Standard practice.** A stated calibration and uncertainty (P-3, P-5, P-23).

**Strongest reading.** The values plotted are below 1 % for most flakes and fall in the range reported at room temperature. That is the one outside check available on the absolute scale of the PLQY measurement, and it applies to MoSe2 lying directly on SiO2/Si, not to the heterostructure stack.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2f; paper: p. 4 (method only in Supplementary Note 2, not available); C-007; C-008
- **Would settle it:** Supplementary Note 2, with the calibration and its uncertainty.
- **Summary:** Plotted values are 0.06–1.6 % and match the room-temperature range of ref. 22, but the method is only in Supplementary Note 2.

### C-03: IX yield of about 38 % at low power

**Claim (verbatim).** "In contrast, the PLQY of IX emission is much higher, reaching ~38% at low excitation power." (p. 4; Fig. 2c)

**Internal evidence.** The lowest-power marker of Fig. 2c is at 37.7 % (0.63 μW), so the text matches the figure. The value falls steadily with power, to 8.1 % at 139 μW. Nothing in the main text says how it was computed: the fraction of the 633 nm light absorbed in MoSe2 on the perovskite flake, the collection efficiency and the spectral response at 1.2–1.5 eV are all in Supplementary Note 2. No uncertainty is given. The check that can be made from the paper is this: at 4.47 μW the IX band has 11.8–15.4 times the integrated counts of XA (Fig. 2a), while the PLQY ratio at that power is 23.1 / 0.64 = 36 (Fig. 2c). A factor of 2.3–3.1 of the reported advantage therefore comes from corrections that are not shown.

**Literature.** Substrate interference alone can change the PL of a monolayer by a large factor: "a ∼30 times increase in the photoluminescence (PL) intensity" for WSe2 [C-015].

**Alternatives.** See C-05, where the size of the stack correction is estimated.

**Standard practice.** As for C-05 (P-3, P-4, P-5, P-8, P-22, P-23).

**Strongest reading.** Under the same incident power the IX band is 12–15 times brighter in detected counts than the MoSe2 exciton. The absolute figure of 38 % cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2a, 2c; paper: p. 4 (method only in Supplementary Note 2, not available); C-015
- **Would settle it:** Supplementary Note 2: absorbed fraction, collection efficiency and spectral response for each stack, with uncertainties.
- **Summary:** The figure shows 37.7 % at 0.63 μW, but the conversion from counts is only in Supplementary Note 2; raw counts give a 12–15-fold advantage, the PLQYs a 36-fold one.

### C-04: Faster fall of the IX yield with power, assigned to exciton–exciton annihilation

**Claim (verbatim).** "the PLQY of IX emission decreases faster than that of intralayer exciton with increasing excitation power, which can be readily understood by considering the much longer lifetime of IXs, making them more susceptible to high-density accumulation that induces nonradiative processes such as exciton–exciton annihilation in a 2D confined system23" (p. 4; Fig. 2c)

**Internal evidence.** The observation is shown: over 0.63–139 μW the IX yield falls by a factor of 4.7 (37.7 to 8.1 %) and the XA yield by 1.4 (0.72 to 0.53 %). The IX intensity therefore grows as about P^0.71. The explanation is offered without a test: no lifetime against power, and no fit of the yield to an annihilation law.

**Literature.** For broadband emission in layered perovskites, the power law is itself used as a diagnostic: "Emission involving defects, in contrast, should show sublinear behavior if the limited number of defect states become saturated" [C-017]. [23] was not opened.

**Alternatives.** Saturation of a finite number of emitting states (defect, interface or tail states) gives the same sublinear growth and falling yield. Annihilation predicts a decay that speeds up with power; saturation predicts a decay that does not. The paper shows one TRPL trace at an unstated power.

**Standard practice.** Power-dependent TRPL alongside the power-dependent yield (P-7, P-25). The longer lifetime does make annihilation plausible, and the densities estimated in A-07 are high enough for it.

**Strongest reading.** The IX yield falls faster with power than the XA yield. Annihilation is a reasonable cause; saturation of a finite density of emitters is not excluded, and the difference matters for E-10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-017
- **Would settle it:** TRPL of the IX band at each power of Fig. 2c.
- **Summary:** The faster fall (4.7-fold against 1.4-fold) is shown; annihilation is asserted without power-dependent lifetimes, and saturation of finite emitting states gives the same trend.

### C-05: Average IX quantum yield of 35.2 %

**Claim (verbatim).** "We find that the average PLQY of IX emission in MoSe2/PEA heterostructures reaches 35.2%" (p. 5; Fig. 2f; abstract)

**Internal evidence.** The statistics are internally sound. Fig. 2f holds 34 markers for MoSe2/PEA; read from the vector data they average 35.2 %, with a median of 35.4 % and a range of 10.0–65.4 %. The text, the printed label and the figure agree. What the number means cannot be checked, because every step from counts to yield is in Supplementary Note 2, which was not supplied and is not on the arXiv record. The main text gives no absorbed fraction, no value for the collection efficiency (the author-contribution statement says only that it was measured), no spectral response and no uncertainty.

Three points in the paper show how much rests on those steps. (1) In detected counts the IX band exceeds the MoSe2 exciton 12–15-fold at equal incident power (Fig. 2a); the reported yields differ 36-fold at that power (Fig. 2c). (2) The MoSe2 that feeds the IX lies on a ~65 nm perovskite flake on 300 nm SiO2/Si, and the reference MoSe2 lies directly on the oxide (p. 3). A normal-incidence thin-film estimate, with an ordinary index of 2.05 for the perovskite at 633 nm [C-016], gives a pump intensity at the MoSe2 on the 65 nm flake of about 0.17 times that on the bare oxide, and between 1.08 and 0.06 times for flakes of 20–80 nm; the out-coupling of the emission changes by a further factor of 0.6–2.2. The estimate ignores the numerical aperture and uses room-temperature film indices, so it gives the scale only: the absorbed power, the denominator of the yield, can differ between the stacks and between devices by up to an order of magnitude. The thickness is given for one device. (3) The yield is a function of power, falling from 37.7 to 8.1 % in Fig. 2c; 35.2 % is its value at ~1 μW (about 90 W cm⁻² for a 1.2 μm spot) and 77 K (p. 8). The abstract gives neither condition.

**Literature.** Interference in the substrate stack changes absorption and emission of a monolayer strongly: "the interference caused by substrate can significantly enhance the light absorption and emission of WSe2" [C-015]. The monolayer value agrees in order of magnitude with room-temperature reports (C-02).

**Alternatives.** An error in the absorbed fraction for the heterostructure stack would scale every IX yield without touching the monolayer values, in either direction: if the low pump field on the flake was not accounted for, the yields would be too low, not too high.

**Standard practice.** A yield far above earlier values for this class of emitter calls for a stated calibration, the absorption of each stack per device, an uncertainty budget and an independent check (P-3, P-4, P-5, P-8, P-11, P-13, P-22, P-23). The standard absolute method, an integrating sphere [C-013], is impractical for micrometre flakes, so the collection model matters more.

**Strongest reading.** The IX band of MoSe2/PEA is reproducibly bright at 77 K: in all 34 devices, and in the one device where raw spectra are shown, more than ten times brighter in detected counts than the MoSe2 exciton. The absolute value of 35.2 % is not something the available material lets a reader check.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2c, 2f; paper: pp. 4–5 and p. 8 (method only in Supplementary Note 2, not available); C-015; C-016
- **Would settle it:** Supplementary Note 2 with, for each device, the perovskite thickness, the measured or modelled 633 nm absorption of the MoSe2 in that stack, the collection efficiency and spectral response at the emission energy, and the resulting uncertainty.
- **Summary:** The mean of the 34 plotted values is 35.2 %, but the counts-to-yield conversion is only in Supplementary Note 2; stack-dependent absorption alone can shift it several-fold in either direction.

### C-06: More than 50 times the monolayer yield

**Claim (verbatim).** "The quantum yield of IX emission reaches 35.2% on average, over 50 times higher than that of the corresponding constituent TMD monolayer" (abstract; p. 3; Fig. 2c, 2f)

**Internal evidence.** The arithmetic holds for the device means at ~1 μW: 35.2 / 0.60 = 59 (Fig. 2f). In the single device of Fig. 2c the ratio depends on power: 52 at 0.63 μW, 43 at 1.07 μW, 36 at 4.47 μW and 15 at 139 μW, so "over 50 times" holds at the lowest power only. Both yields come from the same unseen procedure, but the ratio is not immune to it: the numerator and denominator are measured on different stacks and at different emission energies, so the stack and spectral corrections do not cancel (C-05). In detected counts the ratio is 12–15 at 4.47 μW (Fig. 2a).

**Literature.** As C-02 and C-05.

**Alternatives.** As C-05.

**Standard practice.** A ratio of yields across two stacks needs the absorption of each (P-4, P-22), and the condition at which it holds stated with it (P-13).

**Strongest reading.** At 77 K and equal incident power the IX band gives 12–15 times the detected counts of the MoSe2 exciton lines. The reported yields put the ratio at 59 for the device means at ~1 μW, falling to 15 at 139 μW; that step depends on Supplementary Note 2.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2a, 2c, 2f; paper: p. 4 (method only in Supplementary Note 2, not available)
- **Would settle it:** as C-05, plus the ratio stated with its power and temperature.
- **Summary:** The plotted means give a ratio of 59 at ~1 μW and 77 K, falling to 15 at 139 μW; raw counts give 12–15, and the rest depends on corrections in Supplementary Note 2.

### C-07: Thirteen devices above 40 %, the best at 65.3 %

**Claim (verbatim).** "among the 34 MoSe2/PEA heterostructures measured, 13 devices exhibit PLQYs exceeding 40%, with the highest value reaching 65.3%" (p. 5; Fig. 2f; abstract)

**Internal evidence.** The counts match the figure: 13 of the 34 markers lie above 40 %, and the highest is at 65.4 % (65.3 % in the text, within reading precision). One device lies above 60 %; the next is at 59.1 %. The abstract's "highest value exceeding 60%" therefore rests on a single device, with no uncertainty, and its spectrum is in Fig. S11, which I do not have. The values inherit everything said under C-05.

**Literature.** None specific.

**Alternatives.** With the device-dependent absorption of C-05, the top of the distribution is where an over-correction for a thick or thin flake would show first. Thickness is not reported per device, so this cannot be tested.

**Standard practice.** An extreme value quoted in an abstract normally carries its uncertainty and conditions (P-3, P-19).

**Strongest reading.** The distribution in Fig. 2f is as described. Whether its top value is a 65 % quantum yield depends on Supplementary Note 2.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2f; paper: p. 5 (Supplementary Note 2 and Fig. S11 not available)
- **Would settle it:** as C-05, for the highest-yield device in particular, with its perovskite thickness and Fig. S11.
- **Summary:** The marker counts match (13 above 40 %, one at 65.4 %), but the values rest on the unseen PLQY procedure and the abstract's ">60 %" on one device.

### C-08: "Approximately two orders of magnitude" over the two references

**Claim (verbatim).** "representing an enhancement of approximately two orders of magnitude compared to IXs in WSe2/MoSe2 (~0.5%) and intralayer XA emission in monolayer MoSe2 (~0.6%)" (p. 5; Fig. 2f)

**Internal evidence.** From the paper's own numbers the ratios are 35.2 / 0.49 = 72 and 35.2 / 0.60 = 59, that is 1.85 and 1.77 decades. The abstract describes the second ratio as "over 50 times". The WSe2/MoSe2 mean is over the nine emitting devices of 27 (C-09), so against all 27 the ratio would be larger, by an amount that depends on the detection limit.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** The ratio quoted as computed (P-16).

**Strongest reading.** The reported means differ by factors of about 60 and 70.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f; paper: abstract
- **Would settle it:** stating the ratios as 59 and 72.
- **Summary:** The paper's own means give ratios of 59 and 72, which the abstract calls "over 50 times" and this sentence rounds up to two orders of magnitude.

### C-09: The WSe2/MoSe2 mean is over the nine emitting devices

**Check.** The disclosure is clear and matches the figure: Fig. 2f has nine WSe2/MoSe2 markers, with a mean of 0.49 %. Eighteen of 27 devices are therefore left out of the mean as undetectable, which the text says. The detection limit is not given (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The text states, and Fig. 2f shows, that the 0.5 % mean is over the nine of 27 WSe2/MoSe2 devices with detectable emission.

### C-10: Narrower device-to-device spread than the monolayer

**Check.** From the markers of Fig. 2f, the standard deviation of log10(PLQY) is 0.19 for the 34 MoSe2/PEA devices and 0.39 for the 15 monolayer MoSe2 flakes; the ranges are a factor of 6.5 and a factor of 27. The text says the statistics cover "all fabricated devices" (p. 5). The spread of the reported values is as described. If the absorbed fraction varies with perovskite thickness as estimated under C-05, a narrow spread also requires either similar thicknesses or a per-device correction; the paper does not say which (P-21).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted distributions have log-scale standard deviations of 0.19 (34 heterostructures) and 0.39 (15 monolayers), as the text says.

### C-11: The best yield attributed to a clean interface and robust coupling

**Claim (verbatim).** "Such a high PLQY likely arises from the combined effects of a clean heterointerface and robust interfacial coupling." (p. 5)

**Internal evidence.** None is offered. No measurement of interface cleanliness (topography, cross-section) or of coupling strength is reported for the best device or any other, and no correlation between such a measure and the yield is shown.

**Literature.** None cited.

**Alternatives.** The spread of yields could equally follow from differences in perovskite thickness acting through absorption and out-coupling (C-05), from flake quality, or from measurement position.

**Standard practice.** A cause proposed for a spread across devices is tested by measuring the proposed variable across them.

**Strongest reading.** A hedged conjecture. To become testable it needs a stated measure of interface quality reported for each device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 (asserted without evidence)
- **Would settle it:** an interface measure (for example AFM roughness or bubble density) and the perovskite thickness for each of the 34 devices, plotted against yield.
- **Summary:** No measurement of interface cleanliness or coupling is reported; the sentence is a conjecture, and thickness-dependent optics is an untested alternative.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: C-05 (D-05, F-02, F-04, G-04, E-10)
- Registry changes made in this phase: none
