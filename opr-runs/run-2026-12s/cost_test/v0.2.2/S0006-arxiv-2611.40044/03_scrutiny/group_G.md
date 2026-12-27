# Group G

### G-01: Relevance of partial filling modes for spintronics time scales

**Claim (verbatim).** "Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics." (Abstract, p. 2; Sec. 4.1, p. 18)

**Internal evidence.** The argument rests on three points: Joule heating needs rest times (Sec. 3.3, 4.1), micromagnetic time scales often exceed the RF period (p. 18), and the 8-bunch mode lets the sample cool between pulses at a fivefold flux cost (D-05, G-02). The paper estimates temperature from resistance (A-08) but reports no temperature. As scale (calculation, assumptions as in A-08), the adiabatic Joule rise is up to about 94 K for 7×10^11 A/m² over 5 ns (Fig. 3b) and about 15 K for 3.6×10^11 A/m² over 3 ns (Fig. 4); heat flow to the membrane lowers these. The paper states that a waiting time of 'ten(s) of nanoseconds is required for sample cooling' (p. 14), which is shorter than the 148 ns period of the 8-bunch mode and longer than the 2.84 ns period of full filling; no cooling time is measured. In the 8-bunch images of Figs. 3b and 4 DWs and modulations were driven back and forth with rest times, as the claim says.

**Literature.** Baumgartner et al. 2017 (C-005) treat Joule heating explicitly in time-resolved X-ray imaging with current pulses, and C-007 reports that apparent speeds at large current depend on the pulse duration.

**Alternatives.** The claim is qualitative ('relevant'); the ordinary alternative reading, that full filling would also work with a duty cycle chosen by the excitation, is addressed by the paper's own point that excitation harmonics of 352 MHz leave no rest time (p. 10).

**Standard practice.** A claim of relevance for heat management would be backed by a measured temperature rise and decay (P-28); the paper gives none, but the claim is a significance statement and the rest-time argument stands on arithmetic and physics.

**Strongest reading.** Partial filling modes provide rest times of 100 ns or more that matter for current-driven experiments with Joule heating; the amount of heating in the paper's own experiments is not reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 14, Sec. 4.1 pp. 18–19; Table 1; C-005
- **Summary:** A reasoned significance statement backed by the 8-bunch experiments and arithmetic; no temperature is reported.

### G-02: S/N reduction slightly above 2

**Check.** √5 = 2.24, assuming shot-noise-limited data; stated as 'slightly above 2'. The assumption is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed √5 = 2.24.

### G-03: Hybrid filling unsuitable for ptychography

**Check.** Finizio et al. 2026 (C-002) says that no 2D soft X-ray detector can separate neighbouring bunches, that gated detectors using only a camshaft bunch are 'challenging' with 'unfeasible acquisition times', and mentions an upcoming fast-gated detector. The paper's 'present inability' is consistent with that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the opened review, which allows future gated detectors.

### G-04: Brightness gain of multi-bend-achromat sources

**Claim (verbatim).** "Projections suggest that MBA designs can deliver a two to three order of magnitude increase in average spectral brightness over legacy sources" (Sec. 4.2, p. 19)

**Internal evidence.** A general statement with 'Projections suggest' and an immediately following caveat that practical gain depends on photon energy and optics. The cited sources for the paragraph are Borland 2014 and Hettel 2014.

**Literature.** Re-judged in Phase 7. The abstract of Borland et al. 2014 (C-024, read through its Crossref record) says that MBA lattices are 'promising two to three orders of magnitude higher brightness than is available in today's sources', the figure the paper quotes. The abstract of Hettel 2014 (C-025) supports the MBA and diffraction-limited-ring context but gives no figure. Neither full text was opened. Finizio et al. 2026 (C-002) speaks of a 'significant increase in the coherent photon flux' without a figure.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** A projected two-to-three-orders gain in brightness is what the cited design review reports; the paper itself caveats the practical gain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2 p. 19; C-024; C-025
- **Summary:** The two-to-three-orders figure is in the abstract of Borland et al. 2014, which the paper cites.

### G-05: SOLEIL II bunch length

**Claim (verbatim).** "The SOLEIL II reference design, for instance, targets a natural bunch length of roughly 9 ps RMS, translating to a Gaussian profile of about 21 ps FWHM under baseline operating conditions" (Sec. 4.2, p. 20)

**Internal evidence.** The conversion is correct: 9 ps × 2.355 = 21.2 ps. The source's value of 9 ps RMS could not be checked: the abstract of the record I matched (C-012) is about intrabeam scattering and a passive harmonic cavity and gives no bunch length, and the full text was not reachable from this environment. In Phase 7 the match itself proved doubtful: the paper's entry (Gubaidulin, Gamelin, Loulergue, Nagaoka, Schreiber; 2024; Proceedings of IPAC2024; no title) differs from that record (six authors, J. Phys.: Conf. Ser. 3094, 2025) in authors, year and venue, so the cited work is not identified.

**Literature.** C-012 (candidate record, abstract only; not shown to be the cited work).

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The arithmetic holds; the source's number is unverified and the source is not identified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 4.2 p. 20; C-012
- **Would settle it:** The IPAC2024 paper the entry refers to (its title and the 9 ps RMS design value).
- **Summary:** The 9 ps RMS could not be checked; 9 ps RMS gives 21 ps FWHM.

### G-06: EIGER-iLGAD down to 550 eV and Fe L3 ptychography

**Check.** Baruffaldi et al. 2025 (C-008, full text): detection of X-rays down to 550 eV, ptychographic imaging at the Fe L3 edge at 707 eV at MAX IV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by the opened source.

### G-07: Data rate of 67 Gbit/s

**Check.** Recomputed: 2048 × 2048 × 16 bit × 1000 s⁻¹ = 4.194×10⁶ × 16 × 10³ = 6.71×10¹⁰ bit/s = 67.1 Gbit/s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 67.1 Gbit/s.

### G-08: GigaFRoST streaming rate

**Claim (verbatim).** "pioneered continuous image acquisition and data streaming at rates up to 7.7 Gbit/s to a dedicated backend server" (Sec. 4.2, p. 21)

**Internal evidence.** The source's abstract states streaming 'continuously at 7.7 GB s −1', gigabytes per second (C-009). 7.7 GB/s × 8 = 61.6 Gbit/s. The paper writes 7.7 Gbit/s, an eightfold understatement. The correct figure is close to the 67 Gbit/s the paper computes in the same paragraph, so the correction supports the paper's point.

**Literature.** C-009 (abstract of the source; the unit is explicit).

**Alternatives.** A unit slip (B for b) is the ordinary explanation.

**Standard practice.** Not applicable.

**Strongest reading.** GigaFRoST streams at 7.7 GB/s (about 62 Gbit/s).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; paper: Sec. 4.2 p. 21
- **Would settle it:** Correct the unit to GB/s (about 62 Gbit/s).
- **Summary:** The source says 7.7 GB/s, the paper 7.7 Gbit/s: a factor 8.

### G-09: TEMPUS frame rate and time-stamping

**Check.** Correa et al. 2024 (C-010, abstract): full-frame readout up to 40 kfps, and an event-driven time-stamping mode with 'time resolution in the nanosecond regime'. The paper's 'nanosecond-precision' is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Confirmed by the abstract of the source.

### G-10: Forecast of value

**Claim (verbatim).** "we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years." (Abstract, p. 2)

**Internal evidence.** The sentence is an explicitly marked belief about the future ('we believe ... will prove'), resting on the capability statements B-03 and A-01. It cannot be tested now.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** An expression of the authors' expectation, grounded in the capability claims; not a result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract p. 2
- **Would settle it:** Time: later use of the method by independent groups.
- **Summary:** A marked forecast is not testable at present.

## Group G summary

- Verdicts: 7 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none (G-04 re-judged in Phase 7: Cannot Evaluate to Supported, see 07_verification.md)
