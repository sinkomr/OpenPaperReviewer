# Phase 3: Group B, Detection and fits

### B-01: Chevrons down to 0.1 MHz

**Claim (verbatim).** "We detect Rabi chevrons at swap rates as low as 0.1 MHz" (Abstract)

**Internal evidence.** Fig. S1(b) shows raw data and fits for 2g/2π = 0.15 MHz. Figs. 4(a) and S3 have points at about 0.11–0.12 MHz (read from the raster, ± 0.005 MHz). The raw data for the lowest points are not shown.

**Literature.** No conflict.

**Alternatives.** A slow drift or the logarithmic sampling can produce low-frequency power (the paper notes this in S1). The narrow detuning extent in Fig. S1(b) argues for a real resonance.

**Standard practice.** A false-alarm estimate for the lowest-frequency cases is absent (P-8); it is taken up in B-03.

**Strongest reading.** Chevrons at 0.15 MHz shown, and fits down to about 0.11 MHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Fig. S1(b)
- **Summary:** A 0.15 MHz chevron is shown in raw data and fitted points reach about 0.11 MHz.

### B-02: An order of magnitude below earlier reports

**Claim (verbatim).** "We extend coherent detection to swap rates of ∼ 0.1 MHz, an order of magnitude lower than previously reported" (Conclusion (also Abstract))

**Internal evidence.** The comparison is to the 'literature' bar of Fig. 1(b), starting near 5 MHz.

**Literature.** Ref. [12]: 'coherent swap oscillations with frequencies g/2π = 150 - 520 kHz' [C-001]. Read literally, 2g/2π is 0.3–1.04 MHz. The trace plotted in its Fig. 4(c), however, oscillates at about 0.22 MHz (damped-sinusoid fit to the digitised curve), which is the quantity this paper calls 2g/2π; so the quoted numbers appear to be oscillation frequencies, with a lowest value of 0.15 MHz. Against 0.1 MHz the gain is about 2.2 from the plotted trace, 1.5 from the quoted 150 kHz, and 3 on the literal reading. Against [14], [18] and [39] alone it would exceed ten [C-002, C-003, C-004].

**Alternatives.** The authors could reply that [12] shows one trace without a fit, in about 3% of dips, and that its convention for g is unclear. The plotted oscillation settles the rate whatever the convention; no reading gives a factor of ten.

**Standard practice.** P-5.

**Strongest reading.** Coherent detection is extended modestly below the lowest earlier report, and, far more substantially, to a large sample (118 against a few percent of about 100 dips).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 4(a)
- **Would settle it:** Citing the [12] rates and restating the gain.
- **Summary:** Ref. [12] plots a swap oscillation near 0.22 MHz and quotes values from 150 kHz, so the gain in lowest rate is about two, not ten.

### B-03: 118 coherent TLSs described by the dressed-state picture

**Claim (verbatim).** "we characterized 118 coherent TLSs whose relaxation dynamics are described by the dressed-state picture" (Introduction, p. 1)

**Internal evidence.** One excellent on-resonance fit (Fig. 3, χ²/ν = 1.00). The acceptance rule requires only that each standard error be below its fitted value (S1), about 1σ. No comparison with a non-oscillatory model is reported; the BIC comparison in S1 is between two oscillatory models. How candidates were picked is not stated. The detuning dependence is shown for two chevrons, and departs from eq. S2 (B-05). Digitising Figs. 4(a) and S3, about 14 of 69 matched chevrons with a resolved Γv complete less than one oscillation in one Tosc (cycles = 2g/2π × Tosc; 13–18 depending on how markers are matched between figures, and 11 even if Γrelax is set to zero). S1 itself says that the Fig. S2(a) case does not complete a full cycle, but not how many others do not.

**Literature.** Ref. [19] gives the oscillating plus decaying form [C-008]; false-alarm testing for periodogram detections is standard [C-010].

**Alternatives.** A double exponential, a slowly drifting TLS frequency, or a two-TLS superposition could each be fitted by eq. S1 with its seven free parameters. S2(a) is a case with less than one cycle, where the oscillation is weakly constrained; nothing shown rules these out for the marginal cases.

**Standard practice.** A detection criterion with a stated false-positive rate, and the fraction of candidates rejected (P-7, P-8).

**Strongest reading.** Many TLSs show two-timescale decay with oscillation near resonance, well fitted by eq. S1 in the examples; how many of 118 are securely coherent is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S1; Fig. S1; Fig. S3
- **Would settle it:** ΔBIC (or a likelihood-ratio test calibrated on off-resonant traces) between eq. S1 and a non-oscillatory model for all 118.
- **Summary:** 118 two-component fits pass a 1σ-level filter; the dressed-state detuning dependence is shown for two, with deviations.

### B-04: Fit to the example chevron

**Check.** Fig. 3(a) shows the fit; 51 delays and 7 parameters give ν = 44. Fig. S1(a) gives the same ωosc and a Γosc of about 0.11 µs⁻¹ (Tosc ≈ 9 µs). The roughly nine long-delay points have identical residuals near −0.2σ (read from the figure), less scatter than their error bars suggest; this barely affects Trelax and is noted under methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Fit, residuals and degrees of freedom are consistent (51 − 7 = 44).

### B-05: Oscillation frequency follows the dispersion relation

**Claim (verbatim).** "The oscillation frequency obeys the dispersion relation" (S1, eq. S2)

**Internal evidence.** Digitised from Fig. S1 (MHz, data against eq. S2 with the paper's 2g). Panel (a), 2g = 0.323: δ = −0.2: 0.322 against 0.380 (error bar hidden by the marker, so at most about 0.015: 4σ or more); +0.2: 0.337 against 0.380 (3σ or more); +0.3: 0.378 against 0.441 (error ≈ 0.02, about 3σ); +0.4: 0.59 against 0.52. Panel (b), 2g = 0.151: +0.3: 0.28 against 0.34; +0.4: 0.182 ± 0.033 against 0.43 (about 7σ). The paper notes that four slices in (a) 'share the same ωosc within their fit errors', which eq. S2 does not allow for slices 0.3 MHz apart.

**Literature.** Eq. S2 is the textbook avoided-crossing frequency [C-008]; the question is only whether these data follow it.

**Alternatives.** Frequency drift during the sweep, a detuning axis whose steps are not 0.1 MHz, poorly constrained off-resonance fits, or a second coupled defect could each produce this; the paper does not test them. Damping shifts ωosc by only a few percent here.

**Standard practice.** A fit of eq. S2 with its χ² across slices (P-9).

**Strongest reading.** ωosc is lowest near the selected slice and rises outward in general; it does not follow eq. S2 within the quoted errors.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Would settle it:** Repeated fast sweeps of the two chevrons with time stamps, and a global fit of eq. S2 with its χ².
- **Summary:** Several off-resonance points lie well below or above the curve, by up to about seven error bars.

### B-06: Decay rates at resonance

**Check.** Γrelax behaves as stated. In Fig. S1(a) Γosc is about 0.078 and 0.083 µs⁻¹ at −0.1 and −0.2 MHz against 0.108 ± 0.035 µs⁻¹ at 0 (read from the figure), so the caption's statement that Γosc is minimal there is not shown for (a); it is for (b). The text words it as an expectation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1(a)
- **Would settle it:** Restating the caption for panel (a).
- **Summary:** Γrelax peaks at the selected slice; in panel (a) Γosc is lower at −0.1 and −0.2 MHz.

### B-07: Non-exponential decay at resonance only

**Check.** Fig. 3(a) shows oscillation plus tail on resonance; Figs. 1(c, d) and S2 show smooth decay away from it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); Fig. 1(c)
- **Summary:** The on-resonance trace is clearly not a single exponential.

### B-08: Oscillation needs coupling above TLS loss

**Check.** The formal condition for underdamped exchange is weaker (2g above about half the rate difference), so the stated one is a practical criterion. Digitised Fig. 4(a) points all satisfy it (minimum 2g·T1TLS ≈ 1.8, with 2g in rad/s). The paper states the resulting selection, which also applies to its median (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** Consistent with the data: the smallest 2g·T1TLS digitised is about 1.8.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04
- Registry changes made in this phase: none
