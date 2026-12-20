# Group B: Zero-bias transients, lifetimes and bandwidths

Values marked "digitized" were read from the panels cropped at 400 dpi, as recorded in `00_extraction.md`.

### B-01: Pulse with a fast rise and a decay

**Check.** Fig. 1b shows what the sentence says for both devices: a rise within about 10 ps and a decay within the 150 ps window. "Exponential" holds for MoS2/Au once a constant level is allowed (see B-02) and only for the first 20 ps of the MoSe2/Ag trace (see B-03); those qualifications are judged there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1b shows a pulse with a rise of several picoseconds and a decay of tens of picoseconds for both devices.

### B-02: 48.5 ps for MoS2/Au

**Claim (verbatim).** "Deconvolution yields characteristic relaxation lifetimes of 48.5 ps for the MoS2/Au interface" (Results, p. 4; Abstract)

**Internal evidence.** Fig. 1b shows the trace with the label 48.5 ps. No fit curve, uncertainty, fit window or deconvolution kernel is given (P-3, P-8). Digitized, the trace falls to 1/e of its peak 65 ± 3 ps after the peak, and a single exponential through it gives 72 to 79 ps. The longer window of Fig. 2b shows why: the trace settles on a constant 0.117 ± 0.006 of the peak, equal to its level before the pulse (mean 0.12). A single exponential plus that constant gives τ = 54 ± 5 ps. So 48.5 ps is reproduced to within about 10%, on condition that a constant of about 0.11 is removed.

The same trace appears three times. The MoS2/Au trace of Fig. 2b repeats the fine structure of Fig. 1b, and the 0 µm trace of Fig. 2c, divided by its peak, follows it (0.74, 0.62, 0.48, 0.37, 0.26 at 20, 30, 50, 75, 100 ps on the Fig. 2c axis, against 0.77, 0.62, 0.49, 0.37, 0.25 at the matching delays in Fig. 2b). For that trace the paper gives 48.5 ps in Fig. 1b, and the inset of Fig. 2c gives 38 ± 2 ps at 0 µm, against a stated average of 44.6 ps. The value therefore moves by about 10 ps within the paper (P-15).

The flake thickness of this device is not stated, and Fig. 4c has the lifetime running from 29 to 70 ps with thickness. One device is shown (P-19).

**Literature.** A decay of tens of picoseconds at a metal-MoS2 contact is in line with earlier electrical measurements: a slow component of 80 to 110 ps [C-001] and one of about 100 ps at the contacts [C-003].

**Alternatives.** Not applicable to the number itself; what it means is judged in groups D and E.

**Standard practice.** An uncertainty, the fit shown on the data, the number of devices (P-3, P-19). The comparison in Fig. 4c depends on a precision of a few picoseconds, so the claim needs the uncertainty.

**Strongest reading.** One MoS2/Au device of unstated thickness gives a zero-bias decay time of roughly 40 to 55 ps after a constant level of about 0.11 of the peak is subtracted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; Fig. 2b; Fig. 2c inset; Fig. 4c
- **Would settle it:** the fit drawn on the raw trace with its window, baseline and uncertainty, for several devices of stated thickness.
- **Summary:** The trace supports a decay of about 40 to 55 ps after baseline removal; the paper itself gives 48.5 ps and 38 ps for the same trace, with no uncertainty and one device.

### B-03: 14.2 ps for MoSe2/Ag

**Claim (verbatim).** "Deconvolution yields characteristic relaxation lifetimes of … 14.2 ps for MoSe2/Ag." (Results, p. 4; Abstract)

**Internal evidence.** Fig. 1b, one trace. Digitized, it falls to 1/e of its peak 14 ± 1 ps after the peak, which agrees with the label. It is not a single exponential: it is at 0.17 at 30 ps, 0.14 at 50 ps and 0.10 at 65 ps, where exp(-t/14.2 ps) gives 0.12, 0.03 and 0.01. A single exponential fitted over the whole window gives 21 to 28 ps without a constant and 10 to 15 ps with one. About 15% of the amplitude therefore decays several times more slowly than 14.2 ps, or sits on a baseline that is not described. After about 90 ps the trace is drawn as a few straight segments. The rise takes 6 to 7 ps (A-03), about half the quoted lifetime, and the deconvolution is not described. The flake thickness is not stated; one device (P-19).

**Literature.** None needed for the number.

**Alternatives.** A lifetime this close to the apparent rise time may be shortened or lengthened by the deconvolution; without the response function this cannot be judged.

**Standard practice.** As B-02 (P-3, P-8, P-19, P-23). The claim needs the uncertainty and the thickness, because the material comparison (E-10) rests on the factor of 3.4 between this value and 48.5 ps.

**Strongest reading.** One MoSe2/Ag device of unstated thickness shows an initial 1/e decay of about 14 ps, followed by a slower tail of about 15% of the peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Would settle it:** the fit on the raw trace with a stated model (one or two exponentials, baseline), the instrument response, and repeats on devices of known thickness.
- **Summary:** The initial 1/e time is about 14 ps, but the trace has a slower tail of about 15% of the peak, a 6 to 7 ps rise, no uncertainty and one device.

### B-04: 3-dB bandwidths of 4.4 and 7.5 GHz

**Claim (verbatim).** "Fast Fourier transforms (FFT) of the background-subtracted transient pulses reveal intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively" (Results, p. 4; Abstract)

**Internal evidence.** Fig. 1c plots "Current (a.u.)" against frequency with a dashed line at 0.50 of the low-frequency value. Digitized, the curves cross 0.5 at 4.3 ± 0.2 and 7.4 ± 0.3 GHz, so the quoted numbers are what the panel shows. Three things limit what they mean.

1. Convention. For a current spectrum, -3 dB of electrical power is a current of 0.707, not 0.5. The curves cross 0.707 at 3.1 ± 0.2 and 5.1 ± 0.3 GHz. If the plotted quantity is a power spectrum, 0.5 is correct; the axis label says current (P-29). Half current is also the 3-dB point when the decibels refer to optical power, a convention used for some detectors (reviewer's recollection; no source opened). The paper states no convention.
2. Resolution. The traces of Fig. 1b span about 165 ps, whose reciprocal is 6.1 GHz. The plotted points are 0.73 GHz apart, which needs a record of about 1.4 ns, so the record was padded or extended in a way not described. The MoS2 curve has minima at 7.5, 13.8 and 18.8 GHz and maxima at 9.6, 16.0 and 21.3 GHz: a ripple with a period of about 6 GHz, the mark of a record about 165 ps long that has not decayed to zero at its end. The MoSe2 ripple period is about 12.5 GHz, matching the roughly 80 to 90 ps over which that trace is densely sampled. Padding would be harmless for a pulse that had returned to zero within the record; the ripple shows these had not, so the quoted bandwidths, at or below the reciprocal record length, are shaped by the truncation.
3. Baseline. "Background-subtracted" removes the constant level of about 0.12 of the peak (Fig. 2b). If that level is photocurrent that outlasts the 12.5 ns between pulses, it carries more charge per period than the pulse: 0.12 × 12,500 ps against roughly 1 × 50 ps, a ratio of about 30. The response of the device would then not be flat below the quoted bandwidth. The paper does not say what the level is.

**Literature.** Earlier electrical work on monolayer MoS2 junctions reports "bandwidths as wide as 300 GHz" [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A stated convention; a record long compared with 1/f; the window and padding stated (P-8, P-29); or a direct frequency-domain measurement. The claim needs the first two.

**Strongest reading.** The normalized spectrum of the truncated, baseline-subtracted pulse falls to half its low-frequency value at about 4.4 and 7.5 GHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 1c; Fig. 2b
- **Would settle it:** the spectrum computed from a record several nanoseconds long with the baseline kept, with the convention stated; or a small-signal modulation measurement.
- **Summary:** The panel shows half-amplitude at 4.4 and 7.5 GHz, but the -3 dB convention is unclear, the records resolve only about 6 and 12 GHz, and a baseline was removed.

### B-05: Lifetimes "translating to" the bandwidths

**Claim (verbatim).** "relaxation lifetimes of 48.5 ps in MoS2/Au and 14.2 ps in MoSe2/Ag, translating to intrinsic 3-dB bandwidths of 4.4 GHz and 7.5 GHz, respectively" (Abstract)

**Internal evidence.** The spectrum of exp(-t/τ) has magnitude 1/√(1 + (2πfτ)²). It reaches 0.707 at f = 1/(2πτ) and 0.5 at f = √3/(2πτ).

| | τ | f at 0.707 | f at 0.5 | Quoted |
|---|---|---|---|---|
| MoS2/Au | 48.5 ps | 3.28 GHz | 5.68 GHz | 4.4 GHz |
| MoSe2/Ag | 14.2 ps | 11.2 GHz | 19.4 GHz | 7.5 GHz |

Neither convention returns both quoted values. The lifetimes differ by a factor of 3.42 and the bandwidths by 1.70; for single exponentials the two factors are equal. For MoSe2/Ag the quoted bandwidth is 1.5 to 2.6 times lower than 14.2 ps gives; read backwards, 7.5 GHz corresponds to a time constant of 21 ps (at 0.707) or 37 ps (at 0.5). The digitized MoSe2 spectrum is at 0.50 at 7.5 GHz, where a 14.2 ps exponential would be at 0.83.

**Literature.** Not needed: this is arithmetic on the paper's numbers.

**Alternatives.** The bandwidths were read from the FFT, not computed from the lifetimes. Then the two numbers describe different things: for MoSe2/Ag the spectrum is governed by the slow tail and the record length (B-03, B-04), and 14.2 ps is not the time constant that sets the bandwidth.

**Standard practice.** Derived numbers that follow from their inputs (P-16).

**Strongest reading.** Each pair of numbers was obtained separately from the same traces; the lifetimes do not translate into the bandwidths.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; p. 4; Fig. 1b; Fig. 1c
- **Would settle it:** a statement of how each number was obtained, and a bandwidth and a decay model for MoSe2/Ag that agree with each other.
- **Summary:** A 14.2 ps exponential gives 11 to 19 GHz, not 7.5 GHz; the lifetime ratio is 3.4 and the bandwidth ratio 1.7, so the stated translation does not hold.

### B-06: Cold-carrier diffusion takes hundreds of picoseconds over a micron

**Claim (verbatim).** "In layered semiconductors with room-temperature mobilities below 100 cm²V⁻¹s⁻¹, conventional cold-carrier diffusion requires hundreds of picoseconds to extract charges across micron-scale distances." (Results, p. 4)

**Internal evidence.** Asserted; the reviewer's estimate confirms it as a lower bound. With the Einstein relation at 300 K, D = μkT/e = 100 cm²V⁻¹s⁻¹ × 0.0259 V = 2.6 cm²s⁻¹. The time to diffuse L = 1 µm is L²/(2D) = (10⁻⁴ cm)²/(5.2 cm²s⁻¹) = 1.9 ns; "hundreds of picoseconds" corresponds to 0.3 to 0.5 µm. For mobilities below 100 the times are longer still.

**Literature.** Calculated phonon-limited mobilities for monolayer MoS2 are higher than the stated range, about 410 cm²V⁻¹s⁻¹ [C-004] and 130 to 320 cm²V⁻¹s⁻¹ [C-005]; even at 410 the time for 1 µm is about 0.5 ns, so the statement stands.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; C-004; C-005
- **Summary:** The Einstein relation gives about 2 ns for 1 µm at 100 cm²/Vs, so "hundreds of picoseconds" is a safe lower bound.

### B-07: Extraction circumvents band-edge drift limits

**Claim (verbatim).** "The realization of a multi-GHz photoresponse at zero bias demonstrates that interfacial charge extraction completely circumvents band-edge drift limits" (Results, pp. 4-5)

**Internal evidence.** The inference runs from the duration of the pulse (B-02 to B-04) to the speed of transport. The paper shows the first and not the second. The decay of a photocurrent pulse is set by how long its driving population or gradient lasts; the distance carriers travel in that time is a separate quantity, and the paper reports no collected charge, responsivity or quantum efficiency from which it could be found. With D = 2.6 cm²s⁻¹ (B-06), cold carriers diffuse √(Dτ) = √(2.6 cm²s⁻¹ × 48.5 ps) = 0.11 µm in one lifetime. Carriers created within about 0.1 µm of the contact edge can therefore reach it by ordinary diffusion during the pulse, and a spot of 0.7 µm or more centred on the edge creates such carriers. Nothing in Fig. 1 requires transport faster than that. The premise that charge is extracted "across micron-scale distances" is not tested: Fig. 2d has the signal falling to 15% of its peak by 3 µm into the channel.

**Literature.** The sole reference, [14], could not be found (see `04_references/ref_14.md`). Earlier electrical measurements on metal-MoS2 junctions found faster pulses and explained them without fast transport: "Given the relatively small carrier mobilities and diffusivities in MoS2, the fast carrier recombination times determine the speed", at the price of "the small internal quantum efficiency" [C-001].

**Alternatives.** A lifetime-limited response: only carriers near the contact are collected, and the pulse ends when carriers recombine, are trapped or cool. This gives a fast pulse in a low-mobility material and is not excluded.

**Standard practice.** A transport claim needs a transport measurement: collected charge per absorbed photon, or the dependence of delay and amplitude on distance with a known spot (P-7, P-13).

**Strongest reading.** The zero-bias pulse is shorter than a micron-scale transit of cold carriers, so its duration is not set by channel transit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b-c; Fig. 2d; p. 4; C-001
- **Would settle it:** the charge collected per pulse against the number of absorbed photons, as a function of the distance of a calibrated spot from the contact.
- **Summary:** A short pulse shows the decay is not transit-limited; it does not show carriers outrun the mobility limit, since cold carriers within 0.1 µm of the contact suffice.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-05, E-07), B-03 (E-10), B-04 (F-04)
- Registry changes made in this phase: none
