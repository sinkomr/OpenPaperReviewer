# Group D: SNVM of single flakes

Fig. 4d shows six images of one 55-nm flake (the flake of Fig. 4a) at 10 K, each about 5.6 μm wide with about 75 nm pixels, taken at −1, −0.1, 0.1, 0.3, 0.5 and 1 T. Per-pixel noise is large: background pixels off the flake range across the whole colour scale. In the three middle panels the flake edge forms a bright rim about 0.5 to 1 μm wide with a dimmer interior.

### D-01: Spatial resolution better than 100 nm

**Check.** Asserted without a calibration: no tip-sample distance, NV depth, edge response or line profile is given. The scan pixels are about 75 nm (a sampling interval, not a resolution), and the features in Fig. 4d are micron-sized (rim width of 0.5 to 1 μm). For a scanning NV tip, the resolution is set by the stand-off distance, which for a flake under an h-BN cap is commonly of order 100 nm; I could not confirm a number for this instrument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4d (no resolution data)
- **Would settle it:** the stand-off distance, or an edge-response profile from the images.
- **Summary:** A resolution is stated with no measurement, and the imaged features are microns across.

### D-02: What iso-B contrast shows

**Check.** The sentence states that iso-B contrast follows contours of the NV-axis projection of the field and is not a quantitative map. That is the accepted meaning of the mode, and it is a limitation the authors state against their own images. The two citations given for it, refs. 50 and 51, have abstracts about parity-time symmetry in a single NV spin [C-013] and about BN-nanotube spin defects [C-014], and neither abstract mentions iso-B imaging; the citation could not be checked. A review of NV magnetometry describes the physical principles of field detection with NV centres [C-011], and Thiel et al. use the technique on a 2D magnet [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct as a statement of the mode; the two references cited for it could not be matched to it from their abstracts.

### D-03: Spatially varying magnetic contrast at 0.1 T (Fig. 4b,c)

**Claim (verbatim).** "At 10 K under a perpendicular field of 0.1 T, the image reveals spatially varying magnetic contrast across a h-BN-encapsulated FeCA flake (Figure 4b,c)" (p. 5)

**Internal evidence.** Fig. 4c is captioned "SNVM photoluminescence map of the region marked in (b)" with a colour scale of 0.942 to 1.028, covers about 2.7 μm (500 nm scale bar), and shows a pixel-to-pixel scatter of about ±3 % that is as large as the large-scale variation. A weak gradient may be present (more yellow at upper left and lower right), but it is not distinguishable from noise by eye, there is no off-flake reference, and the red box marks a small part (about 3 μm) of a flake about 40 μm across. The paper does not use this image again. The image that shows contrast across a flake at 0.1 T is Fig. 4d, which is the flake of Fig. 4a.

**Alternatives.** Noise, PL variations of the flake surface, and the h-BN cap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** a larger map of flake (b) with an off-flake reference and a noise estimate.
- **Summary:** The panel cited is a noisy PL map with no demonstrated magnetic contrast.

### D-04: Uniform at −1 T, largely unchanged at −0.1 T

**Check.** In Fig. 4d the −1 T and −0.1 T panels both show the flake bright over most of its area, with some patchiness; the −0.1 T panel has a slightly dimmer patch in the lower right. "Largely unchanged" is a fair description. The saturation field it rests on (Fig. S8) was not supplied; the SQUID loops (Fig. 2c) saturate near 0.7 T for H ∥ c, consistent with 1 T being above saturation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two panels look alike; the saturation field is in the missing Fig. S8.

### D-05: Edge-bright pattern at +0.1 T

**Check.** At +0.1 T (Fig. 4d) the interior is cyan to green and the right and upper edges are red and yellow. The observation holds for one image with large per-pixel noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the 0.1 T panel, with the noise as a caveat.

### D-06: The pattern persists to 0.5 T and is uniform at +1 T

**Check.** The 0.3 and 0.5 T panels show the same rim and a cyan interior; at +1 T the flake is bright and patchy. The outline of the flake at +1 T sits about 1 μm to the right and lower than at −1 T, so the images are not registered (drift not corrected or stated). "Consistent with completion of magnetic reversal" is an interpretation that depends on how brightness maps to magnetization (D-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sequence of panels is as described; the image shift and the brightness mapping are caveats for D-07.

### D-07: SNVM resolves inhomogeneous magnetization reversal at the nanoscale

**Claim (verbatim).** "Scanning nitrogen-vacancy microscopy (SNVM) further resolves spatially inhomogeneous magnetization reversal at the nanoscale" (Abstract)

**Internal evidence.** What Fig. 4d shows: between 0.1 and 0.5 T the flake has a bright rim and a dim interior; at ±1 T it is bright throughout. The single field sweep (−1 to +1 T) and the single flake give no repeat; the sweep in the other direction and the full loop are not shown. The paper says only that the images were taken "at a fixed microwave frequency"; it does not give the value or say whether it is the same for all six images, although the field range is 2 T and the NV resonance shifts by up to about 28 GHz per tesla of field along the NV axis (a calculation from the NV gyromagnetic ratio, 28 GHz/T). Equal contrast at −1 T and +1 T is what an off-resonance, uniformly bright state would give, so that point is plausible but not stated; how the iso-B condition was kept for the 0.1 to 0.5 T images is not explained. Contrast in iso-B mode is not a magnetization map, as the authors say (D-02), and no brightness-to-magnetization mapping or stray-field model is shown. Features are micron-sized and the pixel noise is large.

**Literature.** NV microscopy of domains in a 2D magnet has been done quantitatively [C-012]; here the authors say the images are not quantitative.

**Alternatives.** (a) Stray field: a uniformly magnetized platelet produces its field mostly at the edges, so an edge-bright pattern can appear without any difference in local magnetization. (b) An edge that is thinner, oxidised or damaged. (c) Image drift of about 1 μm (D-06) and tip height changes over the sweep. (d) Because the same dim-interior pattern needs a mapping from brightness to magnetization direction, the same pictures could also be read as the edges reversing first, which would give the opposite conclusion for coercivity; the paper does not exclude this.

**Standard practice.** Forward-model the stray field of the assumed magnetization and compare with the images, show the microwave frequency per image, and repeat in the other sweep direction (P-30, P-31, P-32).

**Strongest reading.** In one 55 nm flake at 10 K, a field-dependent iso-B contrast pattern develops between 0.1 and 0.5 T with different behaviour of rim and interior on a scale of about 0.5 to 1 μm, which is compatible with non-uniform magnetization reversal; it is not shown to be reversal, and it is not nanoscale-resolved beyond the micron-sized features.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-012
- **Would settle it:** a stray-field forward model of the images with the microwave frequency per image, repeated in the opposite sweep direction and on a second flake.
- **Summary:** Field-dependent rim and interior contrast is shown, but the iso-B images are not shown to be local reversal and the features are micron-sized.

### D-08: Enhanced coercivity near the flake edges

**Claim (verbatim).** "suggesting enhanced coercivity near the flake edges" (Abstract)

**Internal evidence.** The inference rests on the rim keeping its contrast at 0.1, 0.3 and 0.5 T while the interior differs, with the whole flake uniform at 1 T. This puts the edge switching field between 0.5 and 1 T and the interior's at or below 0.1 T, on the paper's reading. No local loop or switching-field map is shown; only three positive-field images with no field between 0.5 and 1 T. The text goes from "suggesting" in the abstract to "This behavior indicates a higher coercive field near the edges" in the body (p. 6).

**Literature.** None.

**Alternatives.** The same four alternatives as D-07. In addition, on the paper's reading the interior switches at about 0.1 T, which agrees with the RMCD coercive field (about 0.09 T at 10 K, Fig. 3d) and not with the SQUID coercive field (0.55 T, Fig. 2c); the edges at 0.5 to 1 T lie near the SQUID value. A SQUID-sized switching field for the edge and a much smaller one for the interior could mean the ensemble is dominated by the edges and defects, or that the flake is not the same material state; the paper does not discuss it (E-05).

**Standard practice.** A switching-field map from images taken at closely spaced fields, in both sweep directions (P-31).

**Strongest reading.** In this flake the edge rim keeps a different iso-B contrast from the interior up to at least 0.5 T, consistent with, but not demonstrating, a higher switching field at the edges.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** a field series at 0.5 to 1 T in both sweep directions, with the stray-field model of D-07.
- **Summary:** Rim and interior differ up to 0.5 T in one flake; a higher edge coercivity is a possible reading, not a result.

### D-09: Candidate mechanisms for the edge behaviour

**Check.** Hedged ("may be attributed to"), three mechanisms listed, none tested, and the paper says imaging and modelling are needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** thickness and composition maps of the edge (AFM, Raman).
- **Summary:** A hedged list of mechanisms with no test.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08
- Registry changes made in this phase: none
