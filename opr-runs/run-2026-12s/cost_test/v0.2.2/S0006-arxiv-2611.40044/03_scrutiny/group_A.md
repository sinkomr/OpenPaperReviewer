# Group A

### A-01: Time resolution implemented at HERMES

**Claim (verbatim).** "We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL." (Abstract, p. 2)

**Internal evidence.** Fig. 3a shows twelve XMCD ptychographic frames, 236 ps apart (2.839 ns / 12 = 237 ps), of a DW following a 352.202 MHz ac current. Fig. 3b (8-bunch mode, 250 ps steps), Fig. 4 (8-bunch, 100 ps steps), Fig. 5 (1056.61 MHz, T/6 steps) and Fig. 6 (704.404 and 2817.616 MHz) show dynamic contrast at several excitation frequencies and filling modes. Sec. 2.3 and Fig. 2 describe the timing chain (ring reference signal, pulse generator or AWG, delay steps of 10 ps). Contrast changes with delay at fixed polarization and position, and the sequences are ordered and repeat the expected symmetry (DWs moving in opposite directions for opposite pulses, Fig. 3b). Time zero and the shape of the current edge at the sample are not reported.

**Literature.** Butcher et al. 2025b (C-001) already reports pump-probe soft X-ray ptychography with XMCD at the Swiss Light Source with the same locked scheme; the paper does not claim a first, only the implementation at HERMES, which C-001 does not contradict. The Finizio review (C-002) confirms that this locked scheme is the only one available for ptychography with present 2D soft X-ray detectors.

**Alternatives.** A static artefact or detector drift would not produce delay-ordered, excitation-locked changes; the opposite motion of DWs for opposite pulses (Fig. 3b) and the reversal of the black-white contrast with half-period delay (Fig. 6) are not what an artefact of the scan or of the reconstruction would give. No pump-off control is shown (P-6).

**Standard practice.** A careful instrument paper shows a time-resolved result, states the delay calibration and the excitation amplitude at the sample, and shows the raw (single-polarization) data for one case. It does the first; the others are partly missing (P-5, P-10, P-25). The claim is the existence of the implementation, not its performance.

**Strongest reading.** Time-resolved XMCD ptychography with stroboscopic excitation locked to the ring frequency and its harmonics, in full and 8-bunch fillings, was implemented and produced delay-resolved magnetization images of nanowires. This is the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4, 5, 6; Sec. 2.3; C-001; C-002
- **Summary:** Delay-ordered, excitation-locked XMCD contrast changes in Figs. 3–6 show the implementation works.

### A-02: Wire resistivity

**Check.** A resistivity of 15 µΩ·cm is a plausible value for permalloy-like wires (the Py parameters used in the companion paper C-007 are the usual ones; bulk Py is about 16–20 µΩ·cm from recall, unverified). It is stated as measured; no measurement is shown. It implies R ≈ 64–80 Ω for the 245 nm wires and 210–260 Ω for the 135 nm wires over 20–25 µm (calculation: R = ρL/(π d²/4)); Fig. 2c shows a sample of 5 Ω, which is not one of these (see A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine material value with no sign of a problem; the 5 Ω in Fig. 2c is treated under A-07.

### A-03: Bunch length in full filling

**Check.** Table 1 gives 47 ps FWHM; the text gives 47 ps and 18 ps RMS. For a Gaussian, 47 ps FWHM corresponds to 20 ps RMS (47/2.355), and 18 ps RMS to 42 ps FWHM, a 10 % difference that a non-Gaussian bunch shape can explain. Table 1 prints 252.202 MHz for the full-filling frequency while the text gives 352.202 MHz; 1/2.839 ns = 352.2 MHz, so the table entry is a typographical error. Table 1 is also inconsistent with itself by 0.1 % (found in Phase 7): the 8-bunch row (6.7731 MHz, 147.64 ns) implies a revolution frequency of 6.7731/8 = 0.8466 MHz and a period of 1181.1 ns (also 416 × 2.839 ns = 1181.0 ns), while the single-bunch row prints 0.8476 MHz and 1179.8 ns. These are facility parameters, not measured in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A facility figure, internally consistent to 10 %; the table frequency is a typo (Cosmetic).

### A-04: Effective time resolution of about 50 ps

**Claim (verbatim).** "The pulse-to-pulse arrival-time jitter is on the order of a few ps RMS, so the effective time resolution is essentially set by the pulse width itself, in total on the order of 50 ps." (Sec. 2.3, p. 9)

**Internal evidence.** Sec. 2.3 gives the X-ray bunch length (47 ps FWHM, full filling) and a pulse-to-pulse arrival jitter of a few ps RMS, and concludes about 50 ps. Nothing in the paper measures the electrical side: the pulse generator's jitter relative to the ring clock, the edge shape at the sample (the generator's rise and fall time are 'slightly below a nanosecond', p. 8), or the delay stability. The 50 ps applies to full filling; Table 1 gives 89 ps (8-bunch) and 98 ps (single bunch) for the modes of Figs. 3b and 4.

**Literature.** Butcher et al. 2025b (C-001) states that the time resolution is 'limited to the x-ray bunch length' (about 70 ps at the SLS) without a separate measurement, so equating the probe pulse width with the resolution is the common practice. Finizio et al. 2026 (C-002) notes that in locked excitation the bunch phase shifts along the filling pattern worsen the effective resolution (up to about 250 ps at the SLS for filling patterns with a gap); the paper does not discuss this effect, whether this applies to SOLEIL's 416-bunch filling is not shown by the sources opened.

**Alternatives.** Electrical timing jitter or drift between the generator and the ring clock and bunch-to-bunch phase differences would each broaden the effective resolution beyond the bunch length; none is measured. The finite edge speed does not broaden the probe, but it shapes the stimulus and has to be known to interpret switching times (D-02).

**Standard practice.** Standard practice in the cited literature is to take the bunch length as the resolution; a stronger demonstration would measure the response to a known fast event (P-25). The missing measurement is a note for a probe-limited claim.

**Strongest reading.** In full filling the probe pulse is 47 ps FWHM, so the probe-limited resolution is about 50 ps; the total including electrical timing is not measured, and in partial filling modes the probe pulse is 89–98 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, Table 1; C-001; C-002
- **Would settle it:** A measurement of the pump-probe response to a step or a known fast process (or of the electrical delay jitter against the ring clock) in the filling mode used.
- **Summary:** The 50 ps is the probe pulse in full filling; electrical timing is not measured and the 8-bunch mode is 89 ps.

### A-05: Sub-100 ps resolution for DW dynamics and switching

**Claim (verbatim).** "We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100 ps resolution" (Abstract, p. 2; Sec. 3.2, 3.3; Table 1)

**Internal evidence.** The abstract's sub-100 ps applies to the modes of Figs. 3 and 4: full filling (47 ps FWHM) and 8-bunch (89 ps FWHM, Table 1). The sub-100 ps figure is met by the probe pulse width alone in both modes; the single-bunch mode (98 ps) is not used for these figures. The 8-bunch value leaves little margin (11 %), and the total with electrical timing is not given (A-04). The frame spacings are 236 ps (Fig. 3a), 250 ps (Fig. 3b) and 100 ps (Fig. 4); Fig. 4 changes strongly between 400 and 500 ps, consistent with resolution near the frame spacing.

**Literature.** Same practice as C-001 (resolution equated to the bunch length) and C-005 (100 ps temporal resolution reported for a time-resolved STXM measurement with 150 ps pulse rise time).

**Alternatives.** If electrical jitter or bunch phase shifts added tens of ps, 8-bunch data could be near or above 100 ps; the paper gives no sign of this, and the facility values are what the community reports.

**Standard practice.** A probe-limited resolution is stated as the facility pulse length by the sources opened. The fuller practice is in A-04.

**Strongest reading.** As a statement of probe-limited resolution, sub-100 ps holds for the modes used (47 ps and 89 ps FWHM). A margin of 11 % in 8-bunch mode and an unmeasured electrical contribution are caveats.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1, Sec. 2.3, Figs. 3, 4; C-001; C-005
- **Summary:** The probe pulse widths of the modes used (47 and 89 ps) are below 100 ps, which is the usual definition of resolution here.

### A-06: Electrical losses

**Check.** Fig. 2c shows incident, reflected and transmitted voltage for one 3.5 ns pulse; the 'few percent' figure is plausible from the plotted levels (not read quantitatively) but is a generic statement over 'in general'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine electrical characterization with one example trace.

### A-07: Current monitoring through the transmitted signal

**Claim (verbatim).** "The voltage of the transmitted signal, converted through the 50 Ω input of the oscilloscope, is used as a probe of the current flowing in the wire during an experiment." (Sec. 2.3, p. 9; Eq. (1))

**Internal evidence.** Eq. (1) and Fig. 2 describe the use of the transmitted voltage across 50 Ω as a current monitor, and Fig. 2c shows the plateaus for a ns pulse. Two gaps: (i) the sample in Fig. 2c has 5 Ω (caption), whereas Sec. 2.2's 15 µΩ·cm and 20–25 µm contact spacing give 64–80 Ω (245 nm wires) or 210–260 Ω (135 nm wires), so Fig. 2c does not show one of the wires of Figs. 3–6 and the sample is not identified; (ii) at the frequencies of Sec. 3.5 the current 'decreased by about 30 % at 2 GHz ... and could not be quantified at higher frequencies' (p. 17), so the monitor is not available for the GHz measurements of Figs. 5 and 6. For the ns pulses of Figs. 3b and 4 the method applies.

**Literature.** Baumgartner et al. 2017 (C-005) reports the pulse rise time at the sample and treats Joule heating; the reviewed paper reports neither for its own pulses.

**Alternatives.** A different sample or a test structure in Fig. 2c would explain the 5 Ω; nothing in the paper says so.

**Standard practice.** A careful experiment states the current at the sample for each frequency used (P-5, P-28); it does so for the ns pulses, not for the GHz data.

**Strongest reading.** The transmitted-voltage monitor is described and applies to the ns-pulse experiments; for the ac excitation above about 2 GHz the current at the wire is not known, and Fig. 2c's sample is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 2c caption, Sec. 2.2, Sec. 3.5 p. 17; C-005
- **Would settle it:** The measured current versus frequency for the wires of Figs. 5 and 6, and the identity and resistance of the sample of Fig. 2c.
- **Summary:** The monitor works for ns pulses; it was not available above 2 GHz and Fig. 2c shows a 5 Ω sample that is not one of the wires.

### A-08: Temperature estimate from resistance

**Check.** The statement says the method 'allows to estimate' a temperature rise from the resistance change; this is standard (resistance thermometry) and a capability, not a result. No temperature values are reported anywhere, which matters for G-01 and for the dynamics (see Phase 5). For scale, the adiabatic Joule heating is ΔT ≈ ρJ²t/C_v: for 7×10^11 A/m² over 5 ns, ρ = 15 µΩ·cm and C_v ≈ 3.9 MJ/m³K (assumed handbook-type value for permalloy), 94 K; for 3.6×10^11 A/m² over 3 ns, 15 K; both are upper bounds that ignore heat flow to the membrane.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine method stated as a capability; no values are reported.

### A-09: Vortex state in the 245 nm wires

**Check.** Fig. 1a and Fig. 5a show the black-white contrast across the wire width that an azimuthal tilt gives at normal incidence, and a DW between regions of opposite contrast, as the claim describes. The companion paper (C-007) describes the same wires as vortex-like with azimuthal peripheral magnetization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1a, Fig. 5a and the cited companion paper agree with the statement.

### A-10: Photon energy below the Fe L3 edge

**Check.** The choice is a stated operating point with a reason; Neethirajan et al. 2024 (C-011, abstract only) establishes pre-edge soft X-ray magnetic imaging of thick samples but through the phase signal, whereas Sec. 2.1 converts amplitude to optical density. The exact 1 eV offset is not justified by data in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine operating-point choice consistent with the cited pre-edge approach (abstract-level).

### A-11: Probe overlap of 30–50 %

**Check.** The claim reports the scan overlap and says overlap is essential for reliable reconstruction. The second part is established in the ptychography literature (the work that the paper cites for reconstruction, Bunk et al. 2008, is titled on overlap and convergence, but I could not open it, C-020). The reconstructions shown are clean enough to read DW contrast and spin-wave patterns. The definition of 'overlap' (area or linear), the probe size and step are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** The reconstructions evidently worked; the overlap definition and the reference were not available to check.

### A-12: 2D detector excludes register-based fast counting

**Check.** Finizio et al. 2026 (C-002) states that no 2D soft X-ray detector can measure the photon arrival time or separate neighbouring bunches, so ptychography needs excitation locked to an integer multiple of the master clock; Butcher et al. 2025b (C-001) says the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Confirmed by two opened sources.

### A-13: Prior time-resolved ptychography

**Check.** Butcher et al. 2025b (C-001) reports time-resolved pump-probe soft X-ray ptychography with XMCD.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by the opened source.

## Group A summary

- Verdicts: 11 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04, A-05, A-07
- Registry changes made in this phase: none
