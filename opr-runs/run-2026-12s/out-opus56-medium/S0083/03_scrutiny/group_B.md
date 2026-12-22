# Group B: Lifetimes and bandwidths

### B-01: Relaxation lifetimes

**Claim (verbatim).** "The devices achieve ultrafast relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag" (Abstract; Results, p. 4; Fig. 1b)

**Internal evidence.** The traces in Fig. 1b show decays of these sizes. MoS2/Au falls from 0.48 at 40 ps to 0.25 at 80–100 ps, a constant near 60–80 ps without a baseline and shorter once the 0.12 residual seen in Fig. 2b is removed: ln[(0.48 − 0.12)/(0.25 − 0.12)] = 1.02 over 50 ps gives 49 ps. MoSe2/Ag reaches 0.46 at 10 ps and 0.22 at 20 ps, consistent with 14 ps. Other MoS2 values in the paper (38–50 ps in Fig. 2c, 29–70 ps in Fig. 4c) show that the number belongs to a device and a thickness, not to the material.

**Literature.** Picosecond photocurrent decays in TMDC devices are known [C-001], [C-007].

**Alternatives.** The meaning of the lifetime is judged in groups C and D.

**Standard practice.** Fit uncertainties, fit function and device count are missing (P-3, P-15). Nothing in the abstract depends on the third digit.

**Strongest reading.** One MoS2/Au device and one MoSe2/Ag device have photocurrent decays of about 50 ps and 14 ps at zero bias.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 2b
- **Summary:** The decays in Fig. 1b have the stated sizes for the two devices shown; uncertainties and device count are missing.

### B-02: 3-dB bandwidths

**Claim (verbatim).** "reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively" (Results, p. 4; abstract; Fig. 1c)

**Internal evidence.** The dashed line that defines the bandwidth in Fig. 1c lies at a current amplitude of 0.50. Half current is −6 dB in electrical power. The usual electrical −3 dB point is 0.707, where the plotted curves cross at 3.2 ± 0.2 and 5.1 ± 0.3 GHz. Half current is −3 dB only if optical (current-proportional) decibels are meant, and the paper does not say which it uses.

The values also do not follow from the lifetimes. For a single exponential the half-amplitude frequency is √3/(2πτ): 5.7 GHz for 48.5 ps and 19.4 GHz for 14.2 ps. The lifetimes differ by a factor of 3.4 and the quoted bandwidths by 1.7. The slow tails of the traces cause this, so the bandwidth depends on how the tail and baseline are treated. The size of this effect can be estimated: over a 150 ps window, an offset of 10% of the peak moves the half-amplitude point of a 14.2 ps exponential from 19.4 to 4.2 GHz. The residual that lasts to 350 ps (Fig. 2b) is of that size, and the text says a background was subtracted without saying how. The record in Fig. 1b spans about 165 ps, yet the points in Fig. 1c are about 0.7 GHz apart, which needs padding or a record of about 1.4 ns; the paper does not say which.

**Literature.** Ref. 7 states its criterion beside its bandwidth ("8 dB") [C-001].

**Alternatives.** Window and background choices.

**Standard practice.** Criterion stated, a record several times longer than 1/f, and an uncertainty (P-3, P-7).

**Strongest reading.** Bandwidths of a few GHz, about 3 and 5 GHz at the electrical −3 dB point, for background-subtracted records.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Fig. 1b; Fig. 2b; p. 4
- **Would settle it:** The FFT of an unsubtracted record of at least 1 ns, with the decibel convention stated.
- **Summary:** The threshold is half current amplitude, and the values depend on an undescribed background subtraction and do not follow from the lifetimes; a few GHz is what stands.

### B-03: No slow tail

**Claim (verbatim).** "the Ohmic devices exhibit clean single-exponential decay profiles free of slow drift tails (Fig. 2b)" (Results, p. 6)

**Internal evidence.** Fig. 2b shows the MoS2/Au current levelling at 0.12 ± 0.01 of the peak from 175 to 350 ps. In Fig. 2c the 0 µm trace stays at 20–30 pA from 200 to 400 ps, and its fit line includes that plateau. Fig. 1b shows a fast drop to 0.80 within about 5 ps, then a slower decay. The MoSe2/Ag trace has a tail of 0.10–0.15 to 70 ps. Pre-pulse values in Fig. 2b scatter between 0.04 and 0.13, so part of the plateau may be a baseline offset; the paper does not say so.

**Literature.** Not needed.

**Alternatives.** Offset, accumulated signal between pulses 12.5 ns apart, or a real slow component at zero bias. Fig. 3f gives a slow component of zero at 0 V, so the paper has two answers.

**Standard practice.** Residuals of a single-exponential fit.

**Strongest reading.** The MoS2/Au transient is dominated by a ~50 ps decay, with a residual near 12% that lasts beyond 350 ps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Fig. 2c; Fig. 1b
- **Would settle it:** Fit residuals and a record to several nanoseconds with the baseline identified.
- **Summary:** Fig. 2b shows a 12% residual that persists to 350 ps, and Fig. 1b a second, faster drop.

### B-04: Multi-GHz response proves hot-carrier extraction

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits and is governed by non-equilibrium hot-carrier transport" (Results, p. 4)

**Internal evidence.** The preceding sentence says cold diffusion takes hundreds of picoseconds over micron distances. The argument then treats the decay of the current as the time to extract the charge. A photocurrent also decays when carriers recombine or are trapped before reaching the contact. A short lifetime with poor collection gives a fast detector with no fast extraction, and no collected charge or efficiency is reported.

**Literature.** Ref. 7 obtains a faster response in the same kind of device, 3 to 5 ps, and explains it by capture of carriers at defects through Auger scattering, at a cost in efficiency [C-001]. Ref. 14 could not be found as cited.

**Alternatives.** Defect recombination; density-driven Auger recombination (1 mW at 80 MHz is 12.5 pJ per pulse, about 0.6 mJ/cm² in a 1.7 µm spot, or roughly 10¹⁴ cm⁻² carriers for 5–10% absorption). Neither is tested. Also, carriers within about 0.1 µm of the edge can diffuse out cold in 45 ps: √(2Dt) = √(2 × 1.3 cm²/s × 45 ps) = 0.11 µm for μ = 50 cm²/Vs.

**Standard practice.** Responsivity, and lifetime against fluence (P-6).

**Strongest reading.** A zero-bias photocurrent with a GHz-range response exists in both devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 1b; C-001
- **Would settle it:** Collected charge per absorbed photon, and the decay against fluence over two decades.
- **Summary:** A fast current decay can come from recombination as well as extraction; no efficiency or fluence dependence separates them.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (B-02, B-04, D-08), B-02 (B-04, E-03)
- Registry changes made in this phase: none
