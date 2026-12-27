# Group B: Zero-bias transient response and bandwidth

### B-01: Fast rise and exponential decay at zero bias

**Check.** Fig. 1b shows both normalised traces rising in 5 to 7 ps and decaying over tens of picoseconds, as described. Two qualifications that do not change the verdict: both traces sit at 0.05 to 0.15 before the pulse, and the MoSe2/Ag trace has a tail of 0.10 to 0.18 between 25 and 75 ps after its fast drop, so it is not a single exponential (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1b shows a rise of a few picoseconds and a decay over tens of picoseconds for both devices.

### B-02: Lifetimes of 48.5 ps and 14.2 ps

**Claim (verbatim).** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface and 14.2 ps for MoSe2/Ag." (Results, p. 4)

**Internal evidence.** Fig. 1b carries the two labels. Read from the crop, the MoS2/Au trace is 0.44 ± 0.03 at 50 ps and 0.22 ± 0.03 at 100 ps; after subtracting the level of about 0.10 seen before the pulse this is 0.34 to 0.12 in 50 ps, a time constant of 50 ps / ln(0.34/0.12) = 48 ps, with a reading uncertainty of roughly ± 10 ps. The MoSe2/Ag trace falls from 1 to about 0.2 within 20 ps, consistent with a fast constant near 14 ps, followed by a slower tail. So the plotted traces agree with the quoted values to the precision a reader can check.

What the paper does not give: an uncertainty on either value, the fit, the deconvolution procedure, the number of devices, or the flake thickness (P-3, P-8, P-19). Other MoS2/Au values in the paper are about 44.6 ps (Fig. 2c inset average), about 38 ps at the junction in the same inset, and 29 to 70 ps across thickness (Fig. 4c). The three quoted digits are therefore not supported as a material constant; the device-to-device and thickness spread is ± 40%.

**Literature.** No outside value is claimed for comparison.

**Alternatives.** Not applicable to the value; what sets it is treated under A-04 and D-02.

**Standard practice.** An uncertainty and the number of devices (P-3, P-19). These are a caveat: no conclusion of the paper depends on the third digit.

**Strongest reading.** One MoS2/Au device and one MoSe2/Ag device show zero-bias photocurrent decays with dominant time constants near 48 ps and 14 ps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** The traces in Fig. 1b are consistent with decay constants near 48 ps and 14 ps; no uncertainties or device counts are given.

### B-03: Intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz

**Claim (verbatim).** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively (Fig. 1c)." (Results, p. 4)

**Internal evidence.** Fig. 1c shows the two spectra crossing a dashed horizontal line at the labelled frequencies. Read from the crop, that line is at 0.50 ± 0.02 of the low-frequency amplitude of a quantity labelled "Current". Three checks.

1. Criterion. A fall of the current amplitude to 0.50 is −6 dB in electrical power (20 log₁₀ 0.5 = −6.0 dB); the usual electrical 3-dB point is where the current amplitude is 0.707. The paper does not state its criterion (P-27). Some detector work calls the half-current point the optical 3-dB point, so the label may follow that convention; check 2 holds under either.
2. Consistency with the lifetimes. For a single-exponential response with time constant τ, the amplitude is 1/√(1 + (2πfτ)²). It reaches 0.707 at f = 1/(2πτ) and 0.50 at f = √3/(2πτ). For τ = 48.5 ps: 3.28 GHz and 5.68 GHz. For τ = 14.2 ps: 11.2 GHz and 19.4 GHz. The reported 4.4 GHz lies between the two values for MoS2/Au. The reported 7.5 GHz is below both values for MoSe2/Ag, by factors of 1.5 and 2.6. The lifetimes differ by a factor 3.4, the bandwidths by 1.7. The abstract's "translating to" is therefore not a calculation that can be reproduced (P-16); the MoSe2/Ag spectrum is evidently governed by the slower tail of its trace (B-01), not by 14.2 ps.
3. Record length. The plotted points are about 0.7 GHz apart, which corresponds to a record of about 1/(0.7 GHz) = 1.4 ns, while Fig. 1b shows 165 ps (native spacing 6 GHz). The record length, any zero padding and the background subtracted are not stated (P-8).

No uncertainty is given, and "intrinsic" depends on A-04.

**Literature.** C-001 reports, for monolayer MoS2 metal-semiconductor detectors, response times of 3 to 5 ps and bandwidths of 200 to 300 GHz; the present values are lower, not beyond any limit (P-14).

**Alternatives.** Not applicable.

**Standard practice.** State the criterion and the processing; quote an uncertainty (P-4, P-27).

**Strongest reading.** The amplitude spectra of the two plotted transients fall to half their low-frequency value at about 4.4 GHz and 7.5 GHz. These are half-amplitude points under unstated processing; they are not derived from the quoted lifetimes and are not shown to be intrinsic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c (dashed line at 0.5; point spacing 0.7 GHz); Fig. 1b; Results p. 4
- **Would settle it:** the stated criterion, record length and background, and the bandwidth recomputed from the full fitted response with an uncertainty.
- **Summary:** Spectra cross half amplitude at the quoted frequencies, but that is −6 dB electrical, and 7.5 GHz does not follow from 14.2 ps (11 to 19 GHz expected).

### B-04: Cold-carrier diffusion time over a micrometre

**Claim (verbatim).** "conventional cold-carrier diffusion requires hundreds of picoseconds to extract charges across micron-scale distances" (Results, p. 4)

**Internal evidence.** No calculation is given. With the Einstein relation D = μkT/e at 300 K (kT/e = 0.0259 V): μ = 100 cm²V⁻¹s⁻¹ gives D = 2.6 cm²/s and a time L²/D = (10⁻⁴ cm)²/(2.6 cm²/s) = 3.9 ns for L = 1 µm; μ = 10 cm²V⁻¹s⁻¹ gives 39 ns. So the time is nanoseconds to tens of nanoseconds, ten to a hundred times longer than "hundreds of picoseconds". The direction of the statement holds, and the error favours the paper's contrast.

**Literature.** Textbook relations; none needed.

**Alternatives.** Not applicable.

**Standard practice.** P-16.

**Strongest reading.** Cold-carrier diffusion over 1 µm at these mobilities takes far longer than the observed decay; the paper's figure understates it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 4
- **Would settle it:** the calculation written out with the mobility and distance used.
- **Summary:** The qualitative point holds, but L²/D for 1 µm at 10 to 100 cm²/Vs is 4 to 39 ns, not hundreds of picoseconds.

### B-05: A multi-GHz response demonstrates hot-carrier transport

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport [14]." (Results, pp. 4-5)

**Internal evidence.** The evidence is the response time alone (Fig. 1b, 1c). The inference assumes that the decay of a photocurrent pulse is set by how fast carriers travel. It is not, in general: a photocurrent decays when the carriers that drive it recombine, are trapped or cool, whichever comes first, and carriers generated within the collection region at the contact need not cross the channel. A decay of 48 ps therefore needs a population lifetime of 48 ps, not transport faster than drift. The pump is focused at the contact edge, so no micrometre-scale transit is required.

**Literature.** C-001 (the paper's ref. [7], full text) measured metal-MoS2 junction photodetectors in the time domain (monolayer MoS2 there, multilayer flakes here) and concluded: "Given the relatively small carrier mobilities and diffusivities in MoS2, the fast carrier recombination times determine the speed in our metal-MoS2 detectors." That is the ordinary explanation, published for a closely related system, and the paper does not address it. Ref. [14], the only citation given, could not be found as cited (Phase 1; ref_14).

**Alternatives.** Lifetime-limited response (above); device RC (A-04). Neither is excluded by anything shown: no fluence, temperature or excitation-energy dependence is reported (P-23).

**Standard practice.** P-7, P-11: a tier-3 inference needs a measurement that separates it from the lifetime-limited case.

**Strongest reading.** The zero-bias response decays in tens of picoseconds, much faster than cold-carrier transit over a micrometre. That is compatible with hot-carrier transport and equally with a short carrier lifetime.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results pp. 4-5, Fig. 1b; C-001
- **Would settle it:** the decay time against pump fluence, temperature and photon energy, compared with the carrier lifetime from the pump-probe data under the same excitation.
- **Summary:** A fast decay shows a short-lived driving population, not fast transport; ref. [7] attributes such speed to recombination, and ref. [14] cannot be found.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (E-09), B-03 (F-05), B-05 (D-02)
- Registry changes made in this phase: none
