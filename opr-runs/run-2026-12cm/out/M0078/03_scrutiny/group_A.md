# Phase 3: Group A, platform and imaging

### A-01: The integrated platform

**Claim (verbatim).** "An integrated platform for high-speed volumetric mechanical field measurement in transparent soft solids is presented." (Abstract, Conclusions)

**Internal evidence.** Figs. 1-3 and 9 show the hardware, Fig. 4 the timing, Figs. 6 and 8 data from it. The claim is that the platform is presented, which it is.

**Literature.** The optics follow [34] and OpenSPIM [50]; [34] used a quasi-static, stepwise version of the same kind of scan [C-001].

**Alternatives.** Nothing ordinary competes with a description of hardware.

**Standard practice.** Lateral pixel size, field of view and sheet thickness are missing (P-3); they matter for reuse, not for this claim.

**Strongest reading.** An integrated scanning light-sheet and tensile platform was built and used.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The apparatus is shown, with stacks, force and gauge signals and a fracture sequence.

### A-02: Volume rate beyond conventional imaging

**Claim (verbatim).** "Volumetric imaging rates beyond conventional three-dimensional imaging methods are demonstrated." (Abstract, Conclusions)

**Internal evidence.** The only rate evidence is the set-up arithmetic of Sec. 2.4 (50 volumes per second). No table or sentence gives the rate of any other method, and no figure carries time stamps (Fig. 8).

**Literature.** The paper's introduction says confocal and tomography are typically slow [17, 18] and itself cites faster light-sheet systems [19-22]. [34] is a quasi-static version of the same approach [C-001].

**Alternatives.** A rate is easy to raise by shrinking field of view or slice count; voxel size and field of view are not given, so throughput cannot be compared.

**Standard practice.** A rate comparison normally states voxel rate, field of view and resolution for both sides (P-3, P-15).

**Authors' reply.** 20 ms per volume (Sec. 2.4) is plainly faster than the confocal and tomography the introduction calls slow. As a design rate this is accepted; 'demonstrated' needs a timed sequence.

**Strongest reading.** The platform is designed to record 80-slice volumes every 20 ms, which is faster than point-scanning confocal stacks of the kind the introduction has in mind.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4; Fig. 8 has no times; C-001
- **Would settle it:** A time-stamped dynamic sequence with field of view and voxel size, set against named methods.
- **Summary:** 20 ms volumes are stated, but no comparison, field of view or time-stamped sequence shows the advance.

### A-03: 80 slices per 20 ms volume

**Check.** 4000 / 50 = 80 slices and 80 x 4 um = 320 um, if flyback takes no frames.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 4000 / 50 = 80 slices and 80 x 4 um = 320 um, if flyback takes no frames.

### A-04: Two contrast channels

**Check.** Figs. 3 and 8 show both the gel boundary and the tracked particles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 3 and 8 show both the gel boundary and the tracked particles.

### A-05: Resolution from the PSF

**Claim (verbatim).** "A 3D PSF is shown in the inset of Fig. 11, providing a direct estimate of the xy and z resolution." (App. C, p. 14)

**Internal evidence.** The inset is a rendered blob on a 5 um grid. Neither the text nor the caption gives a width in x, y or z, and the caption places the inset in panel (b) while it is in panel (c).

**Literature.** [34] quotes a sheet of about 8 um for its version of the set-up [C-001]; the wavelength differs, so it does not transfer.

**Alternatives.** Not an interpretive claim.

**Standard practice.** A PSF calibration reports widths with uncertainty (P-3).

**Strongest reading.** A particle image from which a reader could roughly gauge the resolution is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. C, Fig. 11
- **Would settle it:** FWHM in x, y, z of sub-resolution beads at the magnification used.
- **Summary:** No resolution value, profile or sheet thickness is given.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
