# Group B: Hydrogen imaging in TiHx

### B-01: Lattice expansion of 5.4%

**Claim (verbatim).** "the H injection leads to a lattice expansion by ~5.4%" (p. 6)

**Internal evidence.** Read from Fig. 2b at 300 dpi (±0.01 nm^-1): (210) 3.72 → 3.67 nm^-1, so the spacing grows 1.4%; (020) 4.14 → 4.18 nm^-1, so the spacing shrinks 1.0%. Neither is 5.4%, and no volume calculation is given. The dS and dL changes (+6 and +7 pm, s.d. ≈ 5 pm) are about 1.3 standard deviations. The indexing is "tetragonal" although α-Ti is hexagonal, and (210) does not lie in the [10-1] zone of Fig. S4b.

**Alternatives.** The 5.4% may refer to another direction or a volume including c.

**Standard practice.** P-2, P-6.

**Strongest reading.** Small, anisotropic spacing changes between the two diffraction data sets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; p. 7
- **Would settle it:** Indexed lattice parameters for both phases with uncertainties and the formula for 5.4%.
- **Summary:** The plotted reflections move by +1.4% and -1.0% in spacing; no calculation yields 5.4%.

### B-02: Hydrogen content x ≈ 0.6

**Claim (verbatim).** "the relationship between plasmon peak shift and H content yields that x ≈ 0.6 in our sample" (p. 7)

**Internal evidence.** Fig. S4d maxima are broad and noisy; by eye they sit near 18 and 19.5-20 eV, against the stated 17.6 and 19.0 eV. The interpolation in S4e has a slope of about 2 eV per H near x = 0.6, so ±0.5 eV in peak position is roughly ±0.3 in x (my estimate).

**Alternatives.** The spectrum is from a near-edge region (caption); other regions may differ.

**Standard practice.** Fitted peak positions with uncertainty (P-2).

**Strongest reading.** The specimen region measured has taken up a substantial, roughly known amount of hydrogen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4d,e
- **Would settle it:** Fitted plasmon energies with errors from several regions, including those imaged.
- **Summary:** A plasmon blue shift supports hydrogen uptake; the value of x has an unstated and probably large uncertainty.

### B-03: Hydrogen contrast observed in TiHx images

**Claim (verbatim).** "one clearly observes hydrogen-atom contrast in structural images of TiHx, either more in between adjacent Ti rows (HT site), or less in between adjacent Ti columns (HB site)" (p. 7)

**Internal evidence.** Fig. 2e circles many weak maxima in the gaps between Ti rows, at varying positions rather than on a lattice of HT or HB sites. No criterion for choosing them is given. Fig. 2d (H-free Ti) also has structure between the rows, and the same procedure is not reported on it. The paper's own multislice simulations give H a width of about 104-112 pm, against a measured mode of 37 pm (Fig. 3a, S3f; S3 was run at Cs = df = 0, not at the imaging conditions); the paper resolves this by changing the physics (group C), which does not hold. S11 (hybrid simulation) shows H at 0.5 H per cell as barely or not visible below about 5 nm, while specimen thickness is not reported.

**Reply for the paper.** Uptake is shown (B-02), the TiHx inter-row intensity is higher than in Ti (Fig. 2d,e), and Table 1 shows H markers in ABF, DPC and ptychography images of TiHx. Uptake does not locate atoms; one image pair with unstated thickness does not give a null; the ptychography markers lie on a regular lattice, the Cs-TEM circles do not.

**Literature.** Published ptychography of TiHx [C-002] places H at tetrahedral sites with a weak column signal. Room-temperature FIB is reported to form hydrides in Ti [C-007].

**Alternatives.** (1) Noise maxima of roughly the width of the image's own noise grain; (2) surface contamination, oxide or FIB damage; (3) residual-aberration or filtering fringes around strong Ti columns. None is excluded.

**Standard practice.** Null test on H-free data and on simulated noisy images (P-3), stated processing and selection (P-4), thickness, and site statistics against the crystal structure. None is given. All are needed for this claim.

**Strongest reading.** The TiHx specimen contains hydrogen (EELS), and its images show weak local maxima between Ti columns whose origin is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d,e, 3a, S11; Methods pp. 19-21
- **Would settle it:** Run the identical picking procedure blind on Ti, TiHx and noisy H-free simulations at the same dose, and compare detection rates and site distributions.
- **Summary:** No selection criterion or null test separates the circled maxima from noise, and they do not sit on defined interstitial sites.

### B-04: Effective H contrast of 23.6 ± 6.8%

**Claim (verbatim).** "the effective H contrast ... is as high as RH/Ti = 23.6 ± 6.8%" (p. 7)

**Internal evidence.** S14d shows four profiles with a small maximum or shoulder beside Ti; Table 1 gives 0.24 ± 0.06. Sample size, choice of the H-free reference level and the ± definition are not stated. ABF and DPC give the same 0.21-0.22 with larger scatter.

**Alternatives.** Contrast of maxima selected because they are visible is biased upward; noise peaks give a similar value in any data set.

**Standard practice.** P-2, P-3, P-7.

**Strongest reading.** The selected maxima have about a quarter of the Ti column contrast.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Table 1; Fig. S14
- **Would settle it:** The contrast at all crystallographic H sites, unselected, and at equivalent sites in H-free Ti.
- **Summary:** The number is measured on maxima assumed to be hydrogen, and selection bias is not addressed.

### B-05: Five times the ptychography contrast in TiH2

**Claim (verbatim).** "which is ~ 5 times of the H contrast in TiH2 obtained by electron ptychography25" (p. 7)

**Internal evidence.** 23.6% / 5 ≈ 4.7%.

**Literature.** The published ref. 25 [C-002] reports for TiHx a relative phase of (7.4 ± 1.9)% at 1.77 ± 0.45 H/M. The 3.0% and 4.8% values in that paper are for a TiZrHfMoNb alloy hydride. Calculation: 23.6 / 7.4 = 3.2, at different H content (0.6 versus 1.77) and between different quantities (image intensity versus reconstructed phase).

**Alternatives.** A value in the supplement of ref. 25, not read, could differ.

**Standard practice.** Compare detectability (contrast-to-noise at matched dose), not raw contrast (P-2).

**Strongest reading.** The number is larger than a ptychographic phase ratio; this says nothing about which detects H better.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** C-002; paper: p. 7
- **Would settle it:** Both methods on one region at matched dose, compared by detection statistics.
- **Summary:** Ref. 25 gives 7.4% for TiHx, not about 5%; the quantities and H contents are not comparable.

### B-06: H-H dimers at 20.8-26.3 pm

**Claim (verbatim).** "Alongside observation of H-H dimers with dH-H = 20.8 ~ 26.3 pm" (p. 7)

**Internal evidence.** Fig. 2f shows two very shallow ripples on the flank of a Ti peak. Calculation: with the modal H width w = 37.3 pm, two equal Gaussians give two maxima only if d > 0.849 w = 31.7 pm; at 20.8-26.3 pm their sum has one maximum. The diffractogram limit is 55.7 pm. Zero-point motion alone (estimate: ħω = 0.14 eV gives 12 pm rms per axis) blurs each H nucleus to 29 pm FWHM.

**Alternatives.** Noise ripple (most ordinary); two columns much narrower than typical. Two maxima need w < d/0.849, about 25-31 pm for both; the histogram (21-59 pm) has such widths only in its lower tail (first two bins, about 27 of about 125 counts).

**Standard practice.** P-3, P-8: noise level on the profiles and a one- versus two-peak test.

**Strongest reading.** The profiles have small fluctuations spaced 20-30 pm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2f,g; p. 7
- **Would settle it:** Repeated frames of the same column showing the double maximum above the measured noise.
- **Summary:** Separations of 21-26 pm are below what two 37 pm-wide peaks can show as two maxima.

### B-07: Random separations do not appear in diffractograms

**Claim (verbatim).** "only regular and periodic atomic arrangements can be manifested in a diffractogram. When such atomic separations adopt random orientation, finer structural motifs (e.g., dH-H ≈ 20 pm) cannot be reflected in the diffractogram." (p. 7)

**Internal evidence.** Asserted.

**Literature.** Not needed: the diffractogram is the squared Fourier transform of the whole image. Non-periodic detail gives diffuse, not spot-like, power at the corresponding frequencies; it is not absent. An image whose transform is cut off at |q| ≈ 18-22 nm^-1 cannot contain structure much finer than about 1/q_max (incoherent-disk estimate of the two-point limit: 0.94/q_max = 43-52 pm).

**Alternatives.** Diffuse power may lie below the noise; then it is also not measurable in the image.

**Standard practice.** P-8: radially averaged power spectrum compared with a noise estimate.

**Strongest reading.** Weak diffuse signal is harder to see than Bragg spots.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. 2c
- **Would settle it:** Showing transferred signal above noise beyond 40 nm^-1, which a 25 pm feature would need.
- **Summary:** This is the paper's direct answer to resolution below the information limit, and non-periodic detail does appear in a Fourier transform.

### B-08: Light atoms raise the information limit

**Claim (verbatim).** "which confirm the pivotal contribution of light atoms in enhancing the information limit and the dinfo < dYF relationship" (p. 4)

**Internal evidence.** One diffractogram each: Ti 15.13 and TiHx 17.96 nm^-1; LaAlO3 19.31 and H-LaAlO3 21.85 nm^-1, each set by the outermost visible spot. Calculation: 1/21.85 nm^-1 = 45.8 pm, printed as 44.8 pm (p. 11).

**Alternatives.** Differences in thickness, focus, drift, tilt, surface layer or dose; new reflections from hydrogen-induced distortion of the heavy lattice. None is excluded.

**Standard practice.** Matched thickness and conditions, several images, quoted spread (P-7, P-8).

**Strongest reading.** In these single images the hydrogenated specimens show reflections further out.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 4a
- **Would settle it:** Repeated measurements on hydrogenated and pristine regions of matched thickness.
- **Summary:** A single uncontrolled image pair per material cannot attribute the outermost spot to light atoms.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
