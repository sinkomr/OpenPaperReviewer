# Group C: Dependence on pump fluence and the Mott picture

### C-01: Maximum of the excitonic THG at 12.4 uJ/cm2, monotonic plasma THG

**Claim (verbatim).** "The maximum excitonic THG is reached around Iop = 12.4 µJ/cm2, which is followed by a continuous decrease towards the highest fluences. In contrast, the plasma THG increases monotonically and tends to saturate above about Iop = 100 µJ/cm2." (pp. 3 to 4, Fig. 3b)

**Internal evidence.** Fig. 3b at t_pd = 38.7 ps, read from the 300 dpi crop: the excitonic integral rises from 0 to 1.0 at 12 +-1 uJ/cm2, is 0.36 +-0.03 at 38, about 0.05 at 75 and about 0.01 above 100. The plasma integral rises to about 0.2 at 100 and 0.22 at 150, with point-to-point scatter of about +-0.03 above 100. Fig. 4, a separate set of delays (69.4 ps), shows the same shape: a maximum of about 0.18 at 7.5 to 12 uJ/cm2 and a fall to about 0.015 at 75. Fig. 3a traces agree with Fig. 3b. One scan, no error bars; the maximum is set by one point on a linear axis with about five points below it.

**Literature.** Ref. [22] (C-001) reports the same shape for Cu2O at 4 K (rise, maximum, fall for (3f)_E; monotonic (3f)_P), so the observation is not new to this setup.

**Alternatives.** The shape is an observation; its cause is judged in C-05.

**Standard practice.** Repeat scans and error bars would be usual (P-19, P-22); a stated integration window for the two components (P-8, P-10). The shape is large (a factor of 100 in the exciton component), so scatter of 10 to 20% does not affect it.

**Strongest reading.** At t_pd = 38.7 ps and 65 kV/cm, the drive-locked component peaks near 12 uJ/cm2 and falls by about two orders of magnitude by 120 uJ/cm2, while the pump-timed component rises and saturates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4
- **Summary:** Figs. 3b and 4 show the maximum near 12 uJ/cm2 and the fall; the plasma component rises and saturates.

### C-02: Different fluence dependence at different delays

**Check.** Fig. 4: at 16.0 ps the integral rises from about 0.01 (2.5 uJ/cm2) to about 0.57 (150) and flattens; at 30.7 ps a plateau of 0.15 to 0.2 at 7.5 to 25 uJ/cm2 then a rise to 1.0 at 174; at 69.4 ps a maximum near 0.18 followed by a fall to about 0. The three curves are plainly different, and Fig. 1c-e traces agree (for example the 69.4 ps trace is the largest at 12.4 and the smallest at 174 uJ/cm2). Fig. 4 and Fig. 3b are different delays (69.4 and 38.7 ps), so they are not the same data (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 and Fig. 1c-e show three different fluence dependences at three delays.

### C-03: Photoexcited density n = 3.3e16 cm^-3 at 12.4 uJ/cm2 (n >= 3e17 at 120)

**Check.** Photon fluence: 12.4e-6 J/cm2 / (1.55 x 1.602e-19 J) = 5.0e13 cm^-2. With a reflectivity of about 0.33 and an absorption coefficient of 850 to 1000 cm^-1 at 800 nm (both from my recollection of silicon's room-temperature values, not from an opened source), the surface density is 2.8 to 3.4e16 cm^-3, which reproduces the paper's 3.3e16. Scaling gives 3.2e17 at 120 uJ/cm2, matching "n >= 3e17". So the numbers are internally consistent and of the right size, but the paper states no inputs (reflectivity, absorption coefficient, spot size) and no uncertainty, and the number is a surface density: the penetration depth (about 10 um) is far less than the 0.5 mm thickness, so the density falls by a factor of e within about 10 um and the THz field and the 3f emission sample the whole profile. Residual carriers from earlier pulses (B-08) are not included. By contrast [17] (C-002) used a 22 um sample so that density "was distributed almost uniformly" and states how n was determined (P-3, P-4, P-26).

**Strongest reading.** The peak surface density at 12.4 uJ/cm2 is of order 3e16 cm^-3 with an uncertainty of at least tens of percent (fluence and optical constants); the density at depth is lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the stated conversion (reflectivity, absorption coefficient, spot sizes and their uncertainties) and a depth-averaged density.
- **Summary:** The surface density is reproduced to about 10% from my estimate, but inputs, uncertainty and the depth profile are missing.

### C-04: Mott density 4.4e17 cm^-3 at room temperature "not much greater"

**Check.** The number is attributed to "assuming extrapolation of the known theoretical results [31, 32] to room temperature"; no formula, input or temperature scaling is shown. [31] and [32] were reached at abstract level only (C-005, C-009; no density in either abstract). The opened source [17] (C-002) quotes the RPA Mott density at 30 K as r_s = 3.0; with an exciton Bohr radius of 4 to 5 nm (an assumed value) that is about 0.7 to 1.4e17 cm^-3, so a rise by a factor of 3 to 6 from 30 K to room temperature is implied but not shown in the paper. "Not much greater" is true of 3e17 (where the exciton signal has vanished) but not of 3.3e16, where it peaks: 4.4e17 / 3.3e16 = 13. The paper calls this comparison "just for comparison" (P-14, P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the extrapolation written out (formula, inputs) with its uncertainty, and a theory curve of the threshold density against temperature.
- **Basis:** paper: p. 4; C-005
- **Summary:** The room-temperature Mott density is an unshown extrapolation, and the exciton maximum lies 13 times below it.

### C-05: Dissociation of excitons by screening above a critical density (Mott crossover)

**Claim (verbatim).** "Above a critical charge density, dissociation of excitons occurs due to screening mediated by the enhanced Coulomb interaction." (p. 4); "featuring a Mott crossover behavior" (Conclusion)

**Internal evidence.** The evidence is the nonmonotonic THG of Figs. 3b and 4 (C-01) and the comparison with n_Mott (C-04). No model of the THG as a function of density is given, and no measurement of the exciton fraction. The exciton THG begins to fall at 3.3e16 cm^-3, 13 times below the paper's n_Mott, and by the opened source [17] (C-002) excitonic correlation "remains intact across the Mott density", so a decline of an excitonic signal at a tenth of the Mott density is not what the cited work would lead one to expect.

**Literature.** [17] and [30] are cited for "a Mott phase". [17] (30 K, quasi-equilibrium, 22 um uniform sample) reports a smooth crossover with excitons persisting above the Mott density; it supports a crossover, not the sentence "excitons cannot be formed" above it. [22] (C-001) uses the same reading for Cu2O but also shows that the drive-frequency peak "drops concomitantly" with pump fluence.

**Alternatives.** (a) The drive field in the photoexcited layer falls as the layer becomes conducting. My order-of-magnitude estimate: at 3.3e16 cm^-3 with mobilities of about 1400 (electrons) and 450 (holes) cm2/Vs (recollection; Phase 3 had used 1400 for the sum) the conductivity is about 10 S/cm (7 S/cm with 1400 for the sum); for an exponential layer of 1/alpha = 10 um the sheet conductance is about 1e-2 S; with Z_0 = 377 ohm and a substrate index of 3.4, the field in the layer is about 4.4/(4.4 + 3.7) = 0.55 of its bare value (0.6 with the lower conductivity) (if the pumped face is the THz-incident face, which is not stated), and about 0.12 to 0.15 at 3e17. An exciton intensity that goes as the sixth power of the field changes by a factor of about 20 to 35 at the first density and by 1e5 to 4e5 at the second: enough to give a decrease of the size observed. The saturation of (3f)_P above 100 uJ/cm2 is what this screened-layer picture also gives for a response linear in the drive (emission proportional to the sheet conductance divided by 1 + n_s + Z_0 times the sheet conductance), so the monotonic plasma curve in Fig. 3b does not exclude it. Fig. 4 does not exclude it either: at t_pd = 16.0 ps the signal still rises while at 69.4 ps it falls, but the pump-timed transient is made when the pump arrives and is not screened by the layer it creates, whereas the drive-locked signal is generated afterwards in the screened layer (reasoning, not a measurement) (b) The plasma frequency of the e-h plasma at 3.3e16 cm^-3 is about 0.9 to 1.2 THz (electron or electron-plus-hole masses, eps = 11.7, recollection), close to the 3f frequency of 1.05 THz, so reflection or absorption of the emitted 3f radiation changes sharply near the observed maximum. (c) Density-dependent cooling and recombination change the carrier state at 38.7 ps. The paper rules out none of these: the 65 kV/cm is the incident field, and no transmitted fundamental or field in the layer is shown.

**Standard practice.** The drive transmission at each fluence, THG normalised to the field in the layer, and a uniform-density (thin) sample, as in [17] (P-24, P-26, P-7).

**Strongest reading.** The drive-locked 3f component is nonmonotonic in pump density with a maximum near 3e16 cm^-3, which is compatible with exciton dissociation but also with fluence-dependent drive screening and 3f absorption; the Mott crossover is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Figs. 3b and 4, p. 4 (n_Mott 13 times above the maximum); C-001; C-002
- **Would settle it:** the drive-field transmission and the generated 3f transmission vs pump fluence (reference (3f)_E to the field in the layer), repeated on a thin, uniformly excited sample.
- **Summary:** The nonmonotonic density dependence is real, but its assignment to Mott dissociation is not shown against drive screening and 3f absorption.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-01, C-05), C-03 and C-04 (C-05)
- Registry changes made in this phase: none
