# Group A: Imaging and data

### A-01: real-space resolution of vortex fringes, dislocations and walls

**Claim (verbatim).** "Here we use real-space ultrafast electron microscopy to resolve 10-nm polar-vortex pairs, isolated topological dislocations and orthogonal domain walls in freestanding PbTiO3/SrTiO3 superlattice membranes." (Abstract)

**Internal evidence.** Fig. 1b,c shows fringes and a sharp FFT peak at about 0.10 nm^-1; Fig. 2a–c shows a terminating fringe and two orthogonal variants that are visible without filtering. The membranes are Si3N4-supported (p. 13); that wording point is taken up in F-02.

**Literature.** A 9–10 nm vortex periodicity in PbTiO3/SrTiO3 is reported in ref. 1 [C-009].

**Alternatives.** Moiré or instrumental fringes are disfavoured by the two variants, the match with thermionic TEM (Fig. 1d) and the known period.

**Standard practice.** Adequate for an observation (P-5).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b,c, 2a–c; C-009
- **Summary:** Fringes, a terminating pair and two orthogonal variants are visible in the images.

### A-02: second harmonic as diffraction contrast

**Check.** ED Fig. 1c, e, f and the five tests of SI Note 2 are consistent with a nonlinear bright-field response. The quadratic term is modest (p = 0.019 weighted) and the trough result comes from one transect, but the claim is worded as "consistent with".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 1; SI Note 2
- **Summary:** The harmonic behaves as expected for nonlinear diffraction contrast.

### A-03: UEM against thermionic TEM

**Claim (verbatim).** "confirms comparable fringe signal-to-noise ratios (SNRs) and multi-hundred-nanometer stripe coherence, verifying that picosecond photoelectron packets preserve native vortex contrast" (p. 3)

**Internal evidence.** SI Note 1: linear Bragg SNR 1,709 (UEM) against 3,172 (TEM) at q1 and 41.7 against 199.1 at 2q1; on the raw 32-bit UEM frames 69.7 and 10.4. Coherence scales 189 and 264 nm. The two images are from different windows and orientations, with 10 min against 4 s exposures.

**Literature.** None needed.

**Alternatives.** The agreement in filter-band CNR (35.0 against 38.4) depends on the 16-bit stack; on raw frames it is 4.95 (see A-05).

**Standard practice.** A like-for-like comparison would use the same area and processing (P-8).

**Strongest reading.** Pulsed imaging shows the same 10 nm fringes with coherence over more than 100 nm; its SNR is lower than TEM by factors of about 2 to 5 at the Bragg peaks in the authors' own numbers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 1
- **Would settle it:** the same area imaged in both modes and processed from raw frames by one pipeline.
- **Summary:** Fringes are preserved, but the reported SNRs are not comparable to within a factor of two or better.

### A-04: 6.7 nm resolution

**Claim (verbatim).** "Split-image Fourier ring correlation confirms an isotropic spatial resolution of 6.7 nm" (p. 4)

**Internal evidence.** ED Fig. 2d: correlation between interleaved superpixels of one 90 s frame. SI Note 1 puts the area with CNR ≥ 5 at 6.78%. The curve has a strong maximum at the periodic signal (0.73 at q1) and falls to the half-bit level near 0.149 nm^-1.

**Literature.** Single-image FRC exists, but this run did not open a source that validates this variant for correlated detector noise.

**Alternatives.** A crossing can be set by the scintillator point spread (about 3 raw pixels, stated in Note 1), by fixed-pattern terms common to both sub-images, or by the Bragg peak itself, rather than by an isotropic resolution. 1-FRC measures reproducible frequency content, which is not the same as point resolution.

**Standard practice.** Two independent exposures, or a test object (P-5).

**Strongest reading.** Periodic signal at 10 nm is reproducible between sub-images of one frame.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2d; SI Note 1
- **Would settle it:** FRC between two independent exposures of the same area.
- **Summary:** One frame split into sub-lattices does not establish an isotropic 6.7 nm resolution.

### A-05: the 16-bit stacks as lossless data

**Claim (verbatim).** "all analyses use lossless un-denoised 16-bit stacks (Fig. 1b, Fig. 2, Fig. 3 and Extended Data Figs. 1 and 3, cross-validated directly against the un-filtered 32-bit raw detector stack" (p. 13)

**Internal evidence.** SI Note 1 gives, for the same 10 kHz acquisition, linear Bragg SNR 1,709 (16-bit) against 69.7 (raw mean) at q1, a factor of 25; 41.7 against 10.4 at 2q1; filter-band CNR 35.0 against 4.95. It names "ImageJ 16-bit stack pre-conditioning" as a reason for the unusual 16-bit autocorrelation statistic and does not say what that step is. The word "un-filtered" for the raw stack implies the 16-bit one differs by some filtering. The cross-checks on raw data cover the period, the harmonic ratio (0.101 against 0.080) and the winding number (core moved by 3.8 nm), not the strain lobes or the wall width.

**Defence.** The Methods (p. 13) say the stacks are un-denoised and name raw cross-checks for Fig. 1b, Fig. 2d and ED Fig. 1, and pp. 14 and 26 describe CMOS levelling, despiking and axial clamping applied to raw frames, which may account for much of the difference. The paper does not say that these make up the 16-bit step, and the strain maps and wall profile that carry B-02, B-03 and B-08 are not shown from raw frames.

**Literature.** None needed.

**Alternatives.** A display or background-flattening step would raise the SNR without harming lateral positions; a smoothing or band-pass step would change the strain and wall profiles. The paper does not allow these to be told apart.

**Standard practice.** Every step between detector and figure is described (P-5).

**Strongest reading.** No neural-network denoising was used, and the q1 period, harmonic ratio and winding survive on raw data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Note 1; Methods p. 13
- **Would settle it:** description of the pre-conditioning, and Figs. 2 and ED 3 recomputed from the raw frames.
- **Summary:** The 16-bit stack behind the defect results differs greatly in SNR from the raw frames, through a step that is not described.

### A-06: electrons per packet at 10 kHz

**Claim (verbatim).** "~130 e− per packet on the detector (0.125 e− per pixel per 40 s frame) at 10 kHz in Fig. 1b" (p. 13)

**Internal evidence.** Calculation: 0.125 e−/pixel × 4096² pixels = 2.10 × 10^6 e− per frame; a 40 s frame at 10^4 s^-1 has 4 × 10^5 packets; 2.10 × 10^6 / 4 × 10^5 = 5.2 e− per packet. The same method reproduces the 20 kHz value (1.70 × 4096² / 1.8 × 10^6 = 15.8). The raw mean in SI Note 1 (6.82 ADU × 0.01837 e−/ADU = 0.125) confirms the per-pixel figure, so the per-packet figure is about 25 times too high.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 13; SI Note 1
- **Would settle it:** a corrected count in the caption of Fig. 1 and the Methods.
- **Summary:** The stated per-pixel dose gives about 5 electrons per packet, not 130.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
