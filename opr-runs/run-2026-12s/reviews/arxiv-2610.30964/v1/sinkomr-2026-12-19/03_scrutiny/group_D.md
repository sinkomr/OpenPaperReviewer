# Group D: Transient absorption

### D-01: Fast component t1

**Check.** SI Table 2 gives t1 = 0.18 ± 0.07, 0.16 ± 0.03, 0.21 ± 0.03, 0.20 ± 0.02, 0.17 ± 0.02 ps for 76.4 to 254.7 GW/cm², consistent with a constant value (about 0.16–0.21 ps) within the stated uncertainties. The assignment to hot-electron relaxation is asserted. The pump duration is 100 fs and the probe is a chirped white-light continuum, and the fits in Fig. 4a start at about 1 ps, after the region where t1 matters; a time constant of 0.2 ps is close to the instrument response and its assignment is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** t1 is constant within uncertainties near 0.2 ps; its assignment is asserted and the value is near the resolution limit.

### D-02: t2 rises across I_P

**Claim (verbatim).** "the slow component (with a time constant t2 ) exhibits a pronounced increase from a few tens of picoseconds to several hundreds of picoseconds as the pump intensity is tuned across IP" (p. 11–12)

**Internal evidence.** SI Table 2: t2 = 18.96 ± 3.33, 34.65 ± 6.59 ps at 76.4 and 95.5 GW/cm², then 500.0 ± 71.2, 343.1 ± 12.7, 427.6 ± 13.0 ps at 127.3, 190.9, 254.7 GW/cm². The jump lies between 95.5 and 127.3 GW/cm²; two points lie below and three above, and none in between. The second amplitude A2 changes sign between those intensities (D-06), and the paper mentions a third, "> 1 ns" component that is not in Table 2 (p. 12). With opposite-sign amplitudes and a missing component, t2 and A2 can trade off against each other. The value 500.0 ± 71.2 ps at 127.3 GW/cm² is the largest, and exactly round, whereas the higher intensities give smaller values, so a fit bound may be involved. The delay range runs to 7 ns, so a few hundred ps are inside it.

**Alternatives.** The longer component could be a different process turning on (heating of the lattice, a shift of the exciton line, trap filling), not a lengthening of one lifetime; see D-05.

**Strongest reading.** In a two-exponential model, the fitted slow time constant is about 20–35 ps at 76–96 GW/cm² and about 340–500 ps at 127–255 GW/cm² (TA-defined intensities).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: Fig. 4b; SI Table 2
- **Would settle it:** TA traces at additional intensities between 95 and 127 GW/cm², fitted with a stated number of components and fit bounds.
- **Summary:** fitted t2 rises about fourteen-fold (34.65 to 500.0 ps) between 95.5 and 127.3 GW/cm² on five points, in a model with a sign-changing amplitude.

### D-03: Peak |ΔA| is linear in intensity

**Check.** Fig. 4a inset: the five points read about 2.2, 2.9, 3.6, 6.6, 9.2 (±0.3) for 76.4 to 254.7 GW/cm². A weighted log–log fit of the read values gives an exponent of 1.19 ± 0.07 (reading and plotted errors; the stated uncertainty is mine and approximate). The signal is approximately linear in intensity, slightly superlinear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** peak |ΔA| grows roughly as I^1.2 over a 3.3-fold range in intensity.

### D-04: Linear scaling "corroborates third-order nonlinearity"

**Claim (verbatim).** "the linear dependence further corroborates third-order nonlinearity and a very high two-photon absorption coefficient" (p. 12)

**Internal evidence.** The sentence's own premise is that "the carrier generation itself arises from a nonlinear two-photon absorption process". The pair density from 2PA grows as I² when unsaturated, and the bleach amplitude ∝ density. From 76.4 to 254.7 GW/cm² (a factor 3.3) a quadratic law gives a factor 11; the inset shows 4.2 (D-03, exponent 1.2). A linear dependence is therefore what the paper's premise does not predict. It could come from saturation of the bleach (phase-space filling), a different generation process, or a different amplitude definition; none of these is evidence of a third-order process or of the size of a 2PA coefficient. The Z-scan side (C-05) shows a different "linear" statement, for n2.

**Verification note (Phase 7).** The first version rated this Contradicted and Major. The authors' strongest reply is that the paper itself allows saturation: p. 8 ("saturation of two-photon absorption leads to an SA-type response") and p. 10 ("phase-space filling further suppresses the excitonic oscillator strength"). With saturation, I^1.2 is not inconsistent with two-photon generation, so the data do not contradict the claim; they simply do not corroborate it, because a linear law is equally what saturated or non-2PA processes give. The verdict is therefore Unsupported. The severity is Minor: the evidence for the size of the two-photon coefficient is the open-aperture Z-scan, rated under B-06, and this finding removes only a secondary line of support. Note also that most of the TA series (127–255 GW/cm²) lies above I_P, where the paper itself assigns three-photon absorption (I³), so the stated premise is not self-consistent either.

**Strongest reading.** The bleach amplitude grows sub-quadratically with pump intensity; the scaling does not discriminate between two-photon generation with saturation and other processes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a inset; p. 8; p. 10; p. 12
- **Would settle it:** the intensity dependence of the bleach amplitude over a wider range, with a power-law fit and a test for saturation.
- **Summary:** a roughly linear bleach (I^1.2) does not show a third-order process or a high 2PA coefficient; saturation or other processes give the same.

### D-05: Longer t2 from suppressed non-radiative recombination

**Claim (verbatim).** "This would lead to a suppression of the non-radiative recombination channels, leading to a long-lived population of free charge carriers with an increased t2 ." (p. 12)

**Internal evidence.** Asserted. No density is calculated, no PL lifetime is shown (the author-contribution statement says it was measured), and no spectral evidence that the long-lived signal comes from free carriers is given. The usual expectation (textbook, not checked against a source in this run) is that recombination of electron–hole pairs becomes faster at higher density through bimolecular and Auger channels, so a more than ten-fold longer lifetime in a denser plasma runs against it and needs a test. SI Fig. S4a shows that at 190.9 and 254.7 GW/cm² the TA spectrum around 515 nm has a negative band with positive wings at about 525–530 nm and 490–500 nm, a shape that can come from a shift or broadening of the exciton line (for instance by heating), which has its own, slow, thermal recovery.

**Alternatives.** Lattice heating at 1 kHz, trap filling, a different species with a long lifetime, a surface or grain effect.

**Strongest reading.** At the highest pump intensities there is a long-lived TA signal with a fitted lifetime of several hundred ps; its origin is unidentified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 12; Fig. 4b; SI Fig. S4a
- **Would settle it:** time-resolved PL or a pump-fluence series of TA decays with the carrier density determined, plus TA spectra at 100–500 ps showing whether the signal is that of a shifted exciton line or of free carriers.
- **Summary:** the mechanism for the longer t2 is asserted; no density, PL or spectral test is shown and it runs against the usual density dependence.

### D-06: A2 changes sign

**Check.** SI Table 2: A2 = +0.55 ± 0.027, +0.39 ± 0.02, −0.47 ± 0.01, −3.78 ± 0.09, −6.91 ± 0.13 (× 10⁻³ arb. u.) at 76.4 to 254.7 GW/cm². The sign change between 95.5 and 127.3 GW/cm² is large against the fit uncertainties, though it is the result of a two-component model without the >1 ns component. The Fig. 4c caption says A2 changes sign "below I_P"; the data change sign above 95.5 GW/cm² (a wording error).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the fitted A2 is positive at 76–96 GW/cm² and negative at 127–255 GW/cm², with small fit uncertainties.

### D-07: A2 "corroborates" the n2 variation

**Claim (verbatim).** "corroborating the variation of n2 in Figure 3b" (p. 12)

**Internal evidence.** Two sign changes in two experiments are matched: n2 in Z-scan at about 90 GW/cm², A2 in TA between 95.5 and 127.3 GW/cm². The paper also says that "the on-axis phase shift ... associated with absorption at 1030 nm is correlated with the sign of the excitonic absorption amplitude". No mechanism connects the sign of a fitted amplitude of a slow component at 515 nm to the sign of a nonlinear refractive index at 1030 nm, and no quantitative relation is shown. The two experiments differ in intensity definition (D-08), and A2's sign is model-dependent (D-02).

**Strongest reading.** A fitted amplitude and a Z-scan quantity both change sign in the 90–127 GW/cm² range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: Fig. 3b; Fig. 4c; SI Table 2
- **Would settle it:** a pump-probe measurement of the probe-refractive-index change (or transient reflectivity) at 1030 nm as a function of pump intensity.
- **Summary:** a coincidence of two sign changes, with no mechanism or quantitative link.

### D-08: "The same excitation intensities"

**Claim (verbatim).** "intensity-dependent transient absorption spectroscopy was performed under the same excitation intensities" (Abstract)

**Internal evidence.** The two sets of intensities differ: Z-scan 18, 36, 54, 72, 81, 90, 95, 100, 108, 125 GW/cm² (p. 7; SI Table 1); TA 76.4, 95.5, 127.3, 190.9, 254.7 GW/cm² (SI Table 2). None of them coincide, and two TA values (190.9 and 254.7) exceed the largest Z-scan intensity. The two experiments differ in pulse width (370 fs against 100 fs), repetition rate (100 kHz against 1 kHz), and focusing. The TA pump spot size, pulse energy and the definition of "intensity" are not given. The TA values scale as 0.80 : 1 : 1.33 : 2.00 : 2.67, which suggests a series set by pump power, and an intensity defined as pulse energy over area and pulse width (not the on-axis Gaussian peak used in the Z-scan, which is a factor of two higher for the same energy; an inference, not stated). For two-photon generation the pair density scales as I²τ, so at equal peak intensity 100 fs pulses give about 0.27 of the density of 370 fs pulses (assuming unsaturated 2PA and equal beam profiles). The identification of the TA crossover (95.5 to 127.3) with I_P = 90 GW/cm² of the Z-scan relies on equating these scales.

**Standard practice.** A cross-technique comparison needs the carrier density in each experiment (P-28), from the absorbed fluence and thickness (as Price et al. [C-009] do for their TA), or the same instrument.

**Strongest reading.** Both experiments span overlapping nominal intensities (about 76–125 GW/cm²) at the same wavelength; the equality of the intensity scales is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 19; SI Table 1–2; C-009
- **Would settle it:** the TA pump spot size and energy, and the carrier density in each experiment from the absorbed fluence.
- **Summary:** the intensity sets differ and the TA definition is unstated; pulse width and repetition rate differ.

### D-09: 1.2 THz oscillation as a lattice mode

**Check.** SI Fig. S4b–c: oscillations at 190.9 GW/cm² for about 4 to 5 ps in the delay range 1–5 ps, with an FFT peak at 1.0–1.5 THz in three probe wavelengths (frequency resolution about 0.25 THz for a 4 ps window; the stated "1.2 THz" has no uncertainty). The assignment to a Pb–I–Pb vibration has no citation or comparison with a measured mode. It does not enter any headline claim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Summary:** an oscillation near 1.2 THz is shown; the lattice-mode assignment is not referenced or compared.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06, D-08 (E-03, E-04)
- Registry changes made in this phase: none
