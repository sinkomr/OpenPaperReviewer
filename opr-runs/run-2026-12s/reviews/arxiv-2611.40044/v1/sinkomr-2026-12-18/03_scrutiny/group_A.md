# Group A: Implementation, timing and instrument performance

### A-01: Time resolution implemented in ptychographic XMCD imaging at HERMES

**Claim (verbatim).** "We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL." (Abstract s.1)

**Internal evidence.** Sec. 2.1 and 2.3 describe the microscope, the camera, the timing reference and the electronics. Figs. 3a, 3b, 4, 5 and 6 show XMCD maps at several delays for four situations. In Fig. 3a the DW position changes in an ordered way from frame to frame over one period, which could not happen without phase-locked acquisition. The images show the XMCD contrast of wires (±15% in Figs. 3 and 4), so ptychographic reconstruction with polarization pairs works at each delay.

**Literature.** Time-resolved pump–probe soft X-ray ptychography already exists at another facility [C-002, abstract read], so the claim is about implementation at HERMES, and that is how the paper words it. Stroboscopic soft X-ray imaging is established [C-003].

**Alternatives.** Drift or an unlocked beam giving frame-to-frame changes would not give a smooth, periodic DW excursion in Fig. 3a.

**Standard practice.** An instrument-implementation report normally gives acquisition times, scan parameters, reproducibility and resolution figures (P-24, P-25, P-26); these are largely missing (Phase 0 list), but they do not alter that time-resolved images were obtained.

**Strongest reading.** As written: stroboscopic time-resolved XMCD ptychography was implemented at HERMES and produced images of magnetization dynamics.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3b, 4, 5, 6; C-002
- **Summary:** Time-resolved XMCD ptychography images at several delays are shown for four situations.

### A-02: Effective time resolution about 50 ps

**Claim (verbatim).** "The pulse-to-pulse arrival-time jitter is on the order of a few ps RMS, so the effective time resolution is essentially set by the pulse width itself, in total on the order of 50 ps." (Sec. 2.3, p. 9)

**Internal evidence.** Table 1 gives the bunch FWHM: 47 ps (full filling), 89 ps (8-bunch), 98 ps (single bunch). Only the full-filling value matches "about 50 ps". The two experiments that carry the DW and switching results in partial filling (Figs. 3b, 4) used 89 ps, and Sec. 3.5 says "limited to 50 ps at most". No measurement of the X-ray jitter, of the trigger jitter of the pulse generator or AWG, or of an instrument response is shown. The X-ray jitter is plausible as a facility figure, but no source is given.

**Literature.** The convention that time resolution is set by the bunch length is standard in stroboscopic X-ray microscopy [C-003 abstract is consistent but does not state it; unverified judgement].

**Alternatives.** Electrical-side jitter and the edge shape of the current (rise time slightly below 1 ns, Sec. 2.3) can add to or dominate the effective resolution of a switching event. Nothing in the paper excludes this.

**Standard practice.** An instrument response or a stated total jitter is normal in an instrument paper (P-26).

**Strongest reading.** The X-ray probe duration is 47 ps (full filling) or 89 ps (8-bunch), and the X-ray arrival-time jitter is a few ps (as stated, not measured here). The total effective resolution in each experiment is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Sec. 2.3; Sec. 3.5 p. 18
- **Would settle it:** a measured instrument response (for example a fast step in a reference sample) in each filling mode, with the trigger jitter of the electrical source.
- **Summary:** About 50 ps holds only for full filling; the 8-bunch value is 89 ps and electrical jitter is not given.

### A-03: Sub-100 ps resolution for DW dynamics and switching

**Claim (verbatim).** "We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100 ps resolution" (Abstract s.2)

**Internal evidence.** The probe duration in each mode used is below 100 ps (Table 1: 47 ps for Fig. 3a; 89 ps for Figs. 3b and 4). The images in Figs. 3b and 4 were sampled every 250 ps and 100 ps. In Fig. 4 the contrast at the modulation changes between the frames at 300 and 500 ps, so the data are not inconsistent with a sub-100 ps probe. The 89 ps value leaves 11% margin below 100 ps; adding an unmeasured electrical jitter of a few tens of ps in quadrature would reach 100 ps (calculation: sqrt(89² + 45²) = 99.7 ps).

**Literature.** Defining resolution by the probe pulse duration is the convention used for time-resolved STXM (the title of C-010 states "Sub-100ps"; record only, unverified).

**Alternatives.** The resolution of the switching measurement could be set by jitter or by the shape of the current edge; the paper does not separate these.

**Standard practice.** A resolution statement normally derives from probe duration and jitter, with the sampling step stated against it; the paper states both (Table 1, figure captions). An end-to-end measurement is good practice but is not needed for the claim in the sense in which the paper uses "resolution" (P-26: optional here).

**Strongest reading.** Monitoring of DW dynamics (Fig. 3) and of switching (Fig. 4) was carried out with an X-ray probe shorter than 100 ps FWHM.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; Figs. 3, 4
- **Summary:** Probe pulses of 47 ps and 89 ps FWHM are below 100 ps; end-to-end resolution is not measured.

### A-04: Ptychographic resolution of 10 nm "proven"

**Claim (verbatim).** "First, the spatial resolution has been proven to be 10 nm, and is expected to further improve thanks to higher coherence at fourth-generation synchrotrons, and cameras with a larger number of pixels." (Sec. 1.4, p. 5)

**Internal evidence.** No reference is attached and no resolution is measured in this paper.

**Literature.** A source not cited by the paper reports "sub-10 nm spatial resolution at a photon energy of 706 eV" in soft X-ray ptychography at the Swiss Light Source [C-001, abstract read]. That supports the statement as a statement about the technique.

**Alternatives.** None relevant to a statement about the technique's best performance. The statement does not say what resolution the HERMES setup reaches (see A-05).

**Standard practice.** A "has been proven" statement should carry a citation; the omission is a Minor reporting gap (P-24).

**Strongest reading.** Soft X-ray ptychography at the Fe L3 edge has reached about 10 nm resolution at another facility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Supported by a source the paper does not cite; no citation is given.

### A-05: Spin waves down to 25 nm detectable

**Claim (verbatim).** "First, it should allow to detect spin waves with wavelength down to 25 nm or so, which is comparable to that of SWs created by moving DWs in tubes in the so-called magnonic regime" (Sec. 3.4, p. 17)

**Internal evidence.** The paper gives no resolution measurement for the HERMES images, no detector distance or pixel size (Sec. 2.1), and the wavelength seen in Fig. 5 is 170 nm. Detecting a 25 nm wave needs spatial resolution well below about 12 nm (half the wavelength) and amplitude above the noise, and the contrast of the 170 nm wave is only about 1% (Fig. 5d).

**Literature.** A resolution near 10 nm has been reported elsewhere [C-001], which is borderline for 25 nm waves; contrast would fall further at that scale (modulation transfer, not estimated by the paper).

**Alternatives.** Not applicable: a prospect.

**Standard practice.** A prospective claim of this kind needs a resolution measurement and a signal-to-noise estimate for the setup at hand (P-24).

**Strongest reading.** Ptychography as a technique is not limited by lens resolution; whether the HERMES time-resolved setup can see 25 nm waves is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; Fig. 5d
- **Would settle it:** an FRC or PRTF resolution for the time-resolved data and the noise level of the dynamic contrast.
- **Summary:** A hedged prospect with no resolution or noise measurement for this setup.

### A-06: Forecast that the method will be very valuable

**Claim (verbatim).** "we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years" (Abstract s.3)

**Internal evidence.** A forecast, stated as a belief. It depends on A-04 and on the demonstrations in Groups B–E. Not headline: it states an expectation, and no title or result depends on it.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A forecast is acceptable as an opinion. It cannot be tested now. It would become testable as "uptake" (publications and beam time using it) or specific unsolved problems that it solves.

**Strongest reading.** The authors expect the method to be valuable; nothing is established about future value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract s.3
- **Would settle it:** a stated physical question that this method answers and others cannot, with data.
- **Summary:** A hedged forecast that cannot be tested from the paper.

### A-07: 30:1 advantage of 8-bunch mode

**Check.** The paper gives the flux ratio (500 mA / 100 mA = 5, Table 1) and a process of "less than 1 ns out of the ∼150 ns" (the 8-bunch interval is 147.64 ns). The ratio is 150/5 = 30, as stated. It assumes photons spread evenly over the excitation period, and it compares with a full-filling STXM-type scheme that samples the whole period ("such as implemented for STXM"); that scheme is, by the paper's own Sec. 1.4, not available with the 2D camera. The number is an idealized photon-budget ratio, and it is correct on those terms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 150/5 = 30 under stated assumptions; the comparison is with a scheme not usable with the present camera.

### A-08: RF period of 2.839 ns

**Check.** 1 / 352.202 MHz = 2.8393 ns, as stated. Table 1 gives the full-filling frequency as 252.202 MHz, a typing error against the text (the period in the table, 2.839 ns, is right).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 1/352.202 MHz = 2.839 ns; Table 1 frequency has a typo.

### A-09: Bunch FWHM and rms

**Check.** For a Gaussian bunch FWHM = 2.355 × rms: 18 ps rms gives 42 ps, 47 ps gives 20 ps. The two quoted values differ by 11%, which is possible for a non-Gaussian bunch or two separate measurements, and the paper gives no source. No conclusion depends on the difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 9
- **Would settle it:** the source of the two values.
- **Summary:** FWHM and rms disagree by 11% for a Gaussian; no conclusion depends on it.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-04
- Registry changes made in this phase: none
