# Phase 3: Group B, Stacking and thickness

### B-01: ABCABC registry in a six-layer region

**Claim (verbatim).** "In the representative six-layer region in Fig. 2a, the layer offsets follow an ABCABC sequence." (p. 2, Fig. 2a)

**Internal evidence.** Circles are drawn on the fringes; atomic columns are hard to see by eye in the graphene. In the published raster the reviewer finds a weak lateral period of 0.213 nm (signal-to-noise about 2–5 per layer). The measured layer-to-layer phase steps are +0.27, +0.10, +0.28, +0.18 and −0.44 of a period (±0.05). ABC predicts a constant 0.33 (either sign); Bernal predicts alternating +0.33 and −0.33. Reading the last step as +0.56 (phase is modulo 1), the data fit a same-sense shift better than alternation (r.m.s. residual about 0.16 against at least 0.28 periods), but several steps miss 0.33 by several standard errors. The top layer position, zone axis, drift correction and measured column positions are not given.

**Literature.** ABC stacking on SiC(0001) seen by HRTEM has been reported [C-005], and five-layer ABC sequences on 3C-SiC(111) grown on 2° off-axis 6H-SiC [C-004], so the result is plausible.

**Alternatives.** Scan drift or specimen tilt shifts the apparent offsets; stacking faults would give a mixed sequence; the region may be chosen from many. None is addressed.

**Standard practice.** Quantified column positions with uncertainties, several regions and several cross sections, with the counting rule stated (P-20, P-23).

**Strongest reading.** One six-layer region shows offsets favouring a same-sense, ABC-like shift over Bernal alternation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-005
- **Would settle it:** Fitted column positions per layer from drift-corrected images of many regions.
- **Summary:** One noisy region favours ABC over Bernal but not uniform third-period shifts.

### B-02: FFT distinguishes ABC from Bernal

**Claim (verbatim).** "The observed registry and the stacking-sensitive diffraction features agree with the rhombohedral model and distinguish it from the mirror-symmetric Bernal sequence." (p. 2–3, Fig. 2b,g)

**Internal evidence.** Only an ABC simulation is shown (Fig. 2g), none for Bernal. In Fig. 2b the four circled features are a few pixels each. In a 300 dpi rendering the reviewer finds them near the ABC positions (within about 0.3 nm⁻¹, about one FFT pixel, after a 2.4° tilt taken from the SiC spots). Their grey levels (about 255 and 165 of 255) exceed other maxima at the same in-plane wavevector, but the strongest of those reach about 130 (out-of-plane about ±1.2 nm⁻¹) and 105 (near 0), not far below the weaker circled pair. The registry of Fig. 2a (B-01) does favour a same-sense shift over Bernal alternation.

**Literature.** [C-005] reports ABC on SiC from HRTEM; that does not validate this FFT.

**Alternatives.** Noise peaks; mixed or faulted stacking; Bernal domains along the beam.

**Standard practice.** Simulations of both stackings with noise, and a larger-area FFT showing ABC spots above background (P-24).

**Strongest reading.** Registry and FFT are compatible with ABC and lean against Bernal in one region (p. 3 limits the assignment to local signatures); without a Bernal simulation the diffraction does not demonstrate the distinction.

Marked not headline: the headline is the registry claim B-01; this is the diffraction argument offered for it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,g
- **Would settle it:** Bernal simulation and a background-referenced FFT line profile.
- **Summary:** Compatible with ABC and leans against Bernal; no Bernal simulation, and the spots stand only modestly above noise.

### B-03: Supplementary FFT analysis

**Claim (verbatim).** "Additional fast Fourier transform (FFT) and inverse-FFT analyses provide consistent real- and reciprocal-space signatures" (p. 3, Supplementary Fig. S2)

**Internal evidence.** Fig. S2 is not supplied.

**Literature.** None.

**Alternatives.** Inverse-FFT filtering can impose periodicity from the chosen mask.

**Standard practice.** Show mask and unfiltered data.

**Strongest reading.** Nothing can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Supply Fig. S2 with masks.
- **Summary:** Supplementary figure not supplied.

### B-04: Layer counts in the shown images

**Claim (verbatim).** "Representative cross-sectional STEM images show graphene thicknesses of 2 and 3 layers at 900 and 1000 ◦C, respectively, increasing to 17 and 22 layers at 1200 and 1270 ◦C" (p. 2, Fig. 2c–f)

**Internal evidence.** Arrow counts are 2, 3, 17 and 22 graphene layers plus a red-marked lowest layer, at about 0.34–0.36 nm spacing on the scale bars. Contrast in the 22-layer image is weak.

**Literature.** In UHV on Si-face 6H-SiC, [C-001] sees the buffer structure at 1150 °C, a single graphene layer only at 1250–1300 °C, and about 6 layers after prolonged annealing above 1450 °C. The values here, with 2 layers at 900 °C, lie far outside that, if the face is the same (unstated).

**Alternatives.** The nominal temperature may be far from the surface temperature (pyrometer emissivity, doping-dependent resistive heating); C-face growth is thicker.

**Standard practice.** Temperature calibration and polar face stated (P-25). By a reviewer estimate, 17 layers consume about 13 nm of SiC.

**Strongest reading.** The images show the stated numbers of layers; the temperature labels are unverified nominal values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–f; C-001
- **Summary:** Layer counts are visible; the temperature scale is a separate concern (B-05).

### B-05: Thickness controlled by temperature alone

**Claim (verbatim).** "The thickness is tuned from bilayer to more than twenty layers by varying single parameter, the annealing temperature." (Abstract; p. 3; Conclusion)

**Internal evidence.** Five temperatures, one representative location each. No number of samples, cross sections or locations, no spread, no anneal time or repeat count in the main text. Fig. 3 uses a sixth temperature (1050 °C, five layers) absent from Fig. 2.

**Literature.** UHV decomposition of SiC is not self-limiting and gives coexisting thicknesses [C-002], so one location does not fix a film's thickness. The temperature–thickness relation differs widely from [C-001] (2 layers at 900 °C here; one layer only at 1250–1300 °C there). A 4° off-axis Si-face study obtained trilayer at 1550 °C in argon [C-003].

**Alternatives.** Thickness varying across the sample, with the imaged spot unrepresentative; anneal time or flash count co-varying; surface temperature unlike the reading.

**Standard practice.** Area-averaged thickness (XPS, ARPES subband count, LEEM) on replicate samples, with calibrated temperature (P-25, P-26).

The paper words the p. 3 statement as "representative local thickness", and the ARPES series (C-01) independently shows a monotonic change with temperature; neither gives layer numbers over an area, and the Abstract drops the qualifier.

**Strongest reading.** Local cross sections of samples annealed at higher nominal temperature show more layers, from 2 to 22.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, p. 3–5; C-001; C-002; C-003
- **Would settle it:** Replicate samples with area-averaged thickness and calibrated pyrometry.
- **Summary:** A local trend is shown; reproducible control by temperature alone is not.

### B-06: Layer-number statistics

**Claim (verbatim).** "The temperature-dependent layer-number statistics are summarized in Fig. 2h." (p. 3, Fig. 2h)

**Internal evidence.** The caption says 'Mean layer number'. Fig. 2h has five points equal to the integers of the representative images (2, 3, 6, 17, 22), with no error bars and no n. No averaging is described.

**Literature.** Coexisting thicknesses are expected [C-002].

**Alternatives.** The points are single counts, not means.

**Standard practice.** n, spread and sampling rule (P-20).

**Strongest reading.** One layer count per temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h and caption
- **Would settle it:** The underlying counts and their distribution.
- **Summary:** No statistics are shown or described.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
