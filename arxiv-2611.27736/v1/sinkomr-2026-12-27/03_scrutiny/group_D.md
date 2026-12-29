# Group D: Resonance imaging

### D-01: Ag sample brighter

**Check.** Fig. 5B, C, E, F show the Ag sample brighter at stated equal exposure and gain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible.

### D-02: Rim pattern differs between samples

**Check.** In the Fig. 5E inset the Ag clusters also show a bright outer rim with dimmer interior rims; the contrast difference from the HMM inset is one of degree at this resolution. No profiles are given for clusters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Both samples show brighter outer edges; 'similar brightness' for Ag is not evident.

### D-03: Differences between environments

**Check.** In Fig. 5G the three traces of each colour nearly overlap, consistent with differences of a few per cent; the method of the average is not stated. Each environment is one particle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the plotted traces.

### D-04: Instrument variability of 6 %

**Check.** The figure cited for it (S1E) is in the supplementary material, which was not supplied and is not among arXiv ancillary files.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Summary:** The evidence is in missing supplementary material.

### D-05: Scattering spread more uniformly

**Claim (verbatim).** "The intensity drop at the 144◦ LED relative to the adjacent LEDs for the HMMJP (18 %) is reduced" (Sec. 3, p. 8)

**Internal evidence.** The 18 % (HMM) and 43 % (Ag) dips at 144 deg agree with Fig. 5G (8.6 against about 10.5; 16.7 against about 29, in 10^3). The 39 % bare-particle value is in the missing supplement. One LED is selected: the HMM trace rises to 16.1 at 216 deg, max/min 1.9 against 2.1 for Ag. Coefficient of variation from the digitised traces is about 0.17 (HMM) and 0.19 (Ag).

**Literature.** None.

**Alternatives.** LED output, the path of each LED's light across a coated waveguide, and particle position change the angular pattern.

**Standard practice.** Normalise each LED to a reference particle on the same coating (P-17).

**Strongest reading.** One weak channel is less pronounced on the HMM sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5G
- **Would settle it:** LED-normalised angular profiles for many particles.
- **Summary:** One channel does not show more uniform scattering; overall spread is similar.

### D-06: 51 % lower intensity

**Claim (verbatim).** "the average intensity of light captured during RIM for an HMM-HMMJP is reduced by 51 ± 13 % compared to the Ag-AgJP for all three environments." (Sec. 3, p. 8)

**Internal evidence.** Recomputed from digitised Fig. 5G: means 24.1 and 11.7 (10^3), standard deviations 4.7 and 2.0; reduction 51 %. Adding the two spreads in quadrature gives +/-13 %. The arithmetic reproduces. That figure is LED-to-LED spread, not an uncertainty over particles or samples: LED factors are common to both samples, and channel-by-channel reductions range from 28 % to 69 %. 'All three environments' means three particles per sample, one per environment, on one waveguide each as far as stated.

**Literature.** None.

**Alternatives.** A systematic difference between the two waveguides (coating, thickness, placement, distance from the LEDs) applies to every particle on a slide and is invisible in this spread (see D-07).

**Standard practice.** Many particles, several waveguides, stated selection rule (P-4, P-12).

**Strongest reading.** For the six particles plotted, the HMM-sample hotspot is on average about half as bright.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5G
- **Would settle it:** Distributions over many particles on several independently coated waveguides, paired by LED.
- **Summary:** The number reproduces for six particles; the stated uncertainty does not describe the sample.

### D-07: Reduction attributed to the cap

**Claim (verbatim).** "The reduced scattering observed for the HMM-HMMJP case in Figure 5G can therefore be attributed to the modulation of evanescent wave light scattering by the HMM cap." (Sec. 3, p. 9)

**Internal evidence.** The paper coats the waveguide with the same film as the particle: 'both the particles and the substrate are coated' (p. 3), and Fig. 5 samples are on waveguides. Light from the LEDs must travel through a waveguide clad on one face with either 40 nm Ag or the multilayer before reaching a particle. No bare reference area, normalisation or comparison of the two waveguides is described.

**Literature.** The evanescent-scattering reference whose abstract was read treats spheres on a dielectric film [C-006]; it does not address a metal-clad guide. The other [C-007] was not read.

**Alternatives.** Waveguide loss. In the review's transfer-matrix estimate at 632 nm, from the glass side at 45-65 deg, the loss per reflection is 0.04-0.07 (s) and 0.15-0.23 (p) for Ag, against 0.12-0.21 and 0.30-0.47 for the multilayer (nominal and fitted layer thicknesses). For s light at 45 deg, four reflections give (0.79/0.93)^4 = 0.52, the size of the measured ratio. The geometry is not given, so the number of reflections is assumed, and the optical constants are from memory; the estimate indicates a possible size. The verdict rests on the design (different coatings on the guide, no normalisation), not on these numbers. The film also changes the field in the shadow region and the particle-film gap optics. None is excluded.

**Standard practice.** Equal illumination at the particle, e.g. identical substrate with only the cap differing: lift particles onto bare waveguides (P-17).

**Strongest reading.** The assembly (cap plus coated waveguide) with the multilayer scatters less than the Ag assembly.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2 p. 3; Sec. 3 p. 8; Fig. 5
- **Would settle it:** Transfer both kinds of capped particles to bare waveguides (or a film-free strip) and compare.
- **Summary:** The substrate film differs along the whole light path, so the cap cannot be isolated.

### D-08: Intrinsic to light propagation in the caps

**Claim (verbatim).** "provides fluorescence-independent evidence that the reduced light intensity observed for HMM-HMMJP clusters relative to Ag-AgJP clusters is intrinsic to light propagation within the HMM caps" (Sec. 3, p. 7)

**Internal evidence.** The argument is that RIM and fluorescence agree. Both compare samples in which the surrounding film differs as well as the cap: fluorescence excitation and collection pass the particle footprint in a film-coated slide, and RIM light travels along a film-coated guide.

**Literature.** None.

**Alternatives.** Waveguide loss (D-07), cap and film reflectance (B-02).

**Standard practice.** An experiment that changes the cap alone (P-9).

**Strongest reading.** Two methods find the HMM-coated samples dimmer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Sec. 3 p. 7
- **Would settle it:** The bare-substrate transfer experiment of D-07.
- **Summary:** Agreement of two methods does not remove a confound present in both.

### D-09: Speckled planar film indicates non-uniform transmission

**Claim (verbatim).** "the overall texture of the HMM planar film appears more speckled than that of the Ag planar film, suggesting spatial nonuniformity in the transmission of light through the waveguide" (Sec. 3, pp. 7-8)

**Internal evidence.** No image of the bare film regions at higher contrast, no roughness measurement and no speckle statistics are given; in Fig. 5E, F the background is near black at this reproduction.

**Literature.** [C-004] generates sub-diffraction near-field speckle on an HMM from interface roughness, resolved by computational reconstruction; [C-005] treats roughness scattering into modes inside multilayers. Neither shows that micrometre texture seen with a 0.35 NA objective has that origin (resolution about 0.61 x 632/0.35 = 1.1 um).

**Alternatives.** Camera noise at 35 dB gain, dust, or film grain.

**Standard practice.** Compare background statistics with a dark frame.

**Strongest reading.** Some texture is reported; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3 p. 7; C-004
- **Would settle it:** Background noise statistics for both films against a dark frame.
- **Summary:** The texture is neither quantified nor separated from noise.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
