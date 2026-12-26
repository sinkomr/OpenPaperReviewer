# Scrutiny, group E: motivation, projections and significance

### E-01: prior magnetic optics limit

**Claim (verbatim).** "the switching speed of previously demonstrated miniaturized magnetic electron optics was limited to 100 MHz [18], mostly due to the high inductance of their magnetic pole pieces" (Sec. I)

**Internal evidence.** The sentence motivates the present design.

**Literature.** Huber et al. give about 100 MHz as the cut-off of 'the whole assembly (cabling, holder, and µMCPO)' and say it can be raised by improving the electrical configuration [C-001]. They present reduced inductance as an advantage of miniaturization, although they quote it as of order uH, which is not negligible at 100 MHz. They do not say that pole-piece inductance set the limit.

**Alternatives.** Coil inductance may well contribute to the assembly cut-off; the cited paper does not separate it from cabling and holder.

**Standard practice.** Check attribution (P-19).

**Strongest reading.** The earlier micro-optics assembly reached about 100 MHz; the cause given for this is the present paper's inference, not the cited work's finding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Quoting the cited paper's stated limiting factor.
- **Summary:** The 100 MHz figure holds, but the cited paper gives it for the whole assembly and does not attribute it to pole-piece inductance.

### E-02: striplines and cavities limited

**Claim (verbatim).** "they still offer limited time resolution, are technically complex, and require substantial modifications of the TEM column" (Sec. I)

**Internal evidence.** The present demonstration has about 6 ns resolution.

**Literature.** Cavity pulses of about 1 ps [C-004], an instrument response of 0.7 ps FWHM [C-006], stripline probes of 10 ps [C-005].

**Alternatives.** 'Limited' relative to femtosecond laser sources would be true.

**Standard practice.** Compare like numbers (P-19).

**Strongest reading.** These systems are complex and need column changes; their time resolution is above that of laser-driven sources.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005; C-006
- **Would settle it:** Stating the time resolution of the compared methods.
- **Summary:** Cavity and stripline choppers reach about 0.7-10 ps, far better than shown here; complexity and column changes are fair points.

### E-03: abstract: sub-ns time resolution

**Claim (verbatim).** "we present an approach to achieve sub-nanosecond time resolution in UTEM using a µm-sized magnetic deflector" (Abstract)

**Internal evidence.** The paper states the achieved resolution is limited by the setup without chopping aperture (about 6 ns). The abstract's next sentences present the vortex experiment as demonstrating 'the capabilities of the approach', which it does at 50 MHz only. The device is several hundred um, not um-sized (A-02).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate or call it a projection (P-14).

**Strongest reading.** A compact deflector with GHz response that could give sub-ns pulses with a chopping aperture; about 6 ns is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II C, Appendix S2
- **Would settle it:** A stroboscopic measurement with a measured pulse shorter than 1 ns.
- **Summary:** The demonstrated time window is about 6 ns; sub-ns resolution is a projection for a setup not built.

### E-04: picosecond outlook

**Claim (verbatim).** "In improved electron-optical setups (see Supplementary Information), the time resolution can reach the picosecond range at high pulse repetition rates in the GHz regime" (Sec. III; Appendix S2)

**Internal evidence.** Reviewer's estimate: a sinusoid of peak-to-peak displacement D at frequency f crosses a centred slit w in t = asin(w/D)/(pi f). With 104 urad x 80 nm/urad = 8.3 um, f = 3 GHz, w = 5 um: 69 ps; w = 250 nm: 3.2 ps. A finite spot adds to w. The paper gives no spot size, current or jitter.

**Literature.** The 80 nm per urad lever arm follows from 250 nm per 3 urad in [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Projection needs an error budget (P-14).

**Strongest reading.** Pulses of tens of ps are plausible; single ps is not yet shown to be reachable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Appendix S2; Fig. 2(b); C-007
- **Would settle it:** An electron-optics budget (spot size at C3, emittance, current, jitter, ellipse width) and a measured pulse with a chopping aperture.
- **Summary:** Slit geometry gives about 70 ps at 5 um and 3 ps at 250 nm; spot size, current and jitter for the latter are not analysed.

### E-05: 65 ps estimate

**Claim (verbatim).** "Considering an experimentally feasible deflection angle of 220 µrad at 80 keV (≈ 130 µrad at 300 keV) and 3 GHz" (Appendix S2)

**Internal evidence.** Fig. 2(b): 161 urad at 3.0 GHz; about 230 at 2.75 and 236 at 3.25 GHz. Magnetic deflection scales as 1/p: pc(80 keV) = sqrt(80^2 + 2*80*511) = 296.9 keV, pc(300 keV) = 629.8 keV, ratio 0.471, so 220 urad gives 104 urad. With the paper's 130 urad the slit formula of E-04 gives 53 ps, with 104 urad 69 ps, with the measured 3 GHz value (76 urad at 300 keV) about 100 ps; the paper says 65 ps. Also a 250 nm aperture would give about 3 ps, not 2 ps, by linear scaling from 65 ps.

**Literature.** None.

**Alternatives.** If 3 GHz is shorthand for the 2.75-3.25 GHz peaks, 220-236 urad is available there.

**Standard practice.** Recompute derived numbers (P-17).

**Strongest reading.** Pulses of order 50-100 ps with a 5 um aperture.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); Appendix S2
- **Would settle it:** Recomputing with the measured 3 GHz value or quoting 2.75 or 3.25 GHz.
- **Summary:** Fig. 2(b) shows about 161 urad at 3.0 GHz, and 220 urad at 80 keV scales to about 104 urad at 300 keV, not 130.

### E-06: quadrupole route

**Check.** Huber et al. ran a micro-quadrupole as a two-axis deflector up to about 100 MHz [C-001]. The sentence is worded as an outlook; GHz operation of such a device is untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Micro-quadrupoles used as 2D deflectors exist, so the outlook is reasonable.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
