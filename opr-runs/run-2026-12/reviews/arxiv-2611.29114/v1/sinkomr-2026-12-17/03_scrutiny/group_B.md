# Group B: Timing and neutron acquisition

### B-01: TTL synchronisation with the neutron pulses

**Check.** The trigger line is drawn in Fig. 1, and Fig. 2D shows a response that evolves in frame-sized steps after each laser cycle, which would not be seen without a stable relation between laser and neutron frames. A laser-neutron synchronisation by TTL at the SNS 60 Hz pulse is also reported for the HYSPEC setup of Hua et al. [C-004, C-001]. No delay or jitter is measured for this platform, and the laser pulse length and its position within the 8-frame cycle are not stated (taken up under C-06 and D-01). The claim as written (triggering and synchronisation) is routine and consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine TTL synchronisation, consistent with the frame-resolved response in Fig. 2D and with a comparable setup [C-004].

### B-02: Event-mode time stamps referenced to the laser pulse

**Check.** Per-neutron time stamps at SNS are standard, and the HYSPEC laser-pump setup of Hua et al. says the laser timing is recorded alongside the neutron events and used to filter them [C-004]. The cited [5] (Peterson et al. 2015) could only be checked at record level in this run [C-007]; its title is about event-based processing of neutron data, and nothing was read in it about laser pulses. The reference supports the general capability; that the particular referencing to laser pulses is in [5] is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Event-mode time stamping is an established facility capability; the cited paper's text was not opened.

### B-03: Time resolution similar to the neutron pulse width

**Internal evidence.** The paper gives "20~50 microseconds" without a source or an instrument setting, and shows no stroboscopic delay scan: the only time-resolved data (Fig. 2D) have 16 ms steps, about 300 to 800 times coarser than the stated pulse width.

**Literature.** The Hua et al. HYSPEC papers report a neutron pulse width of about 60 microseconds, "depending on the instrument setting" [C-004], and about 60 microseconds in the 2026 paper's Fig. 1 caption [C-001]. The paper's range sits below that value; it can be right for another setting or instrument (the pulse width depends on incident energy and moderator), but no basis is given.

**Alternatives.** Not applicable.

**Standard practice.** A resolution value is normally tied to the instrument setting used (P-25).

**Strongest reading.** The time resolution of the method is limited by the neutron pulse width, which is of order tens of microseconds on HYSPEC; the specific 20~50 microsecond figure is not established, and 16 ms resolution is what was shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 2, Fig. 2D; C-004; C-001
- **Would settle it:** the neutron pulse-width for the incident energy and instrument used, and one delay-scan dataset at sub-millisecond steps.
- **Summary:** The pulse-width limit is right in kind, but the quoted range is unsourced and differs from the roughly 60 microseconds reported for HYSPEC.

### B-04: Continuous resampling at HFIR

**Internal evidence.** The statement is about what HFIR measurements permit; the paper shows no time-resolved HFIR data, only the photograph of the platform on WAND2 (Fig. 2A). Resampling of a time-stamped event stream is possible in principle; "arbitrarily" is too strong, because the resolution is limited by the time-stamp resolution, the sample response and counting statistics, and because the laser timing must be recorded in the event stream. None of this is shown for HFIR.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A capability claim at a second facility is normally backed by a sample dataset (P-12).

**Strongest reading.** Time-resolved analysis of continuous-beam event data is possible where laser timing is logged with the events; not shown here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 2; Fig. 2A (photograph only)
- **Would settle it:** one time-resolved WAND2 dataset with the laser timing logged, and the minimum usable bin.
- **Summary:** Plausible in principle, but unshown at HFIR and "arbitrarily" overstates what counting statistics allow.

### B-05: Time-sliced spectral maps

**Internal evidence.** The claim is that HYSPEC data "can be time-sliced to produce spectral maps at various time delays". Fig. 2B, C are static S(Q,E) maps; Fig. 2D is time-sliced but integrated along the wave vector, so no momentum-resolved map at a time delay is shown. The capability is plausible for event-mode data, and the study by Hua et al. shows a laser-on, time-integrated I(Q,E) map and frame-reduced spectra on the same instrument [C-001], but the combination the paper claims (a map at each delay) is not shown for this platform. Ref. [3] was read at abstract level [C-006] and covers HYSPEC's polarised and unpolarised inelastic capability, not laser timing.

**Literature.** [3] (HYSPEC, abstract level), [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A momentum-resolved time-slice (P-9, P-17).

**Strongest reading.** HYSPEC data can be time-sliced; energy-resolved spectra at time delays, integrated over the wave vector, are shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 2; Fig. 2B-D
- **Would settle it:** one E-versus-L map for a single frame after laser excitation, in the same format as Fig. 2B, C.
- **Summary:** Time-slicing is shown only after integration over the wave vector, so a time-sliced momentum-resolved map is not shown.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05 (C-06, F-01, F-02), B-03 (none)
- Registry changes made in this phase: none
