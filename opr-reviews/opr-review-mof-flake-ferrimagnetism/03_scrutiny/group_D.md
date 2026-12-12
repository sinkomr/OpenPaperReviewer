# Group D: Scanning NV microscopy

Re-read: p. 6; Fig. 4 rendered at 100 dpi and panel (d) at 220 dpi. Ref. [52] read in full (ref_52.md).

### D-01: Spatial resolution better than 100 nm

**Claim (verbatim).** "With a spatial resolution better than 100 nm, SNVM could examine local magnetic variations beyond the resolution of optical detection methods." (p. 6)

**Internal evidence.** No NV–sample distance, no line profile and no pixel size are given. In Fig. 4d the 2 μm scale bar spans roughly 20 pixels, i.e. ≈ 90–100 nm per pixel, so the images cannot show features below ≈ 100–200 nm whatever the probe's intrinsic resolution. The flake is under an h-BN layer of unstated thickness, which adds to the stand-off distance that sets resolution in stray-field imaging (P-31).

**Literature.** Ref. [52] determines the NV–sample distance and reports it as part of quantitative NV imaging [C-007].

**Alternatives.** Not applicable.

**Standard practice.** State and calibrate the stand-off distance; show a line cut across an edge (P-31).

**Strongest reading.** The instrument may be capable of sub-100 nm resolution; the images shown are sampled at ≈ 100 nm and no measured resolution is reported.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4d scale bar and pixelation; C-007
- **Would settle it:** NV stand-off distance and an edge line profile from Fig. 4d.

### D-02: Spatially varying magnetic contrast at 0.1 T (Fig. 4b,c)

**Claim (verbatim).** "At 10 K under a perpendicular field of 0.1 T, the image reveals spatially varying magnetic contrast across a h-BN-encapsulated FeCA flake (Figure 4b,c)" (p. 6)

**Internal evidence.** Fig. 4c is a PL map (0.942–1.028) with pixel-scale, noise-like variation and no visible flake outline or structure; the scanned region (red box in Fig. 4b) lies over the flake. Nothing identifies which variation is magnetic, and no reference scan (off-flake, above T_order, or at another field) is shown (P-5, P-7, P-32).

**Literature.** Not applicable.

**Alternatives.** Shot noise in PL counts; topography; PL quenching unrelated to field.

**Standard practice.** An off-flake reference and a scan above the ordering temperature.

**Strongest reading.** A PL map over the flake region varies by ≈ ±4 %; that this is magnetic contrast is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, p. 6
- **Would settle it:** The same map above T_order and the PL noise level from an off-flake region.

### D-03: −1 T exceeds the saturation field

**Claim (verbatim).** "At −1 T, the external field far exceeds the saturation field (Figure S8), the magnetic contrast is approximately uniform and remains largely unchanged at −0.1 T." (p. 6)

**Internal evidence.** Fig. S8 is missing. The RMCD loop at 2 K is not saturated at ±0.8 T (Fig. 3a), and the ensemble loop at 0° saturates by ≈ 1 T only at 2 K (Fig. 2c), so whether 1 T "far exceeds" saturation at 10 K for this flake cannot be checked. The images at −1 T and −0.1 T in Fig. 4d are similar, as stated.

**Literature.** Not applicable.

**Alternatives.** Not assessable without Fig. S8.

**Standard practice.** Not assessable.

**Strongest reading.** The −1 T and −0.1 T images look alike; the saturation statement rests on missing material.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4d, Fig. S8 (not supplied), Fig. 3a
- **Would settle it:** Fig. S8.

### D-04: Edge-enhanced contrast from +0.1 to +0.5 T, uniform again at +1 T

**Claim (verbatim).** "When the field reaches +0.1 T, the magnetization distribution exhibits a pronounced non-uniformity, with a higher signal near the edges than in the central region. This inhomogeneous distribution persists until the field reaches +1 T, at which point the contrast becomes uniform again, consistent with completion of magnetic reversal." (p. 6)

**Internal evidence.** Fig. 4d: at −1 and −0.1 T the flake shows high (red) contrast over most of its area; at +0.1, +0.3 and +0.5 T the interior is low (cyan/green) and the edges high. The +1 T image is not like −1 T: high contrast appears over the upper part and along edges, with a patchy interior. So the change between −0.1 and +0.1 T and the edge pattern at 0.1–0.5 T are as described, but "uniform again" at +1 T is not evident. The images are PL contrast in iso-B mode, not a magnetization map (the paper says so: "rather than providing a quantitative field map"), so "magnetization distribution" is an interpretation. One sweep direction, one flake, no repeat (P-55, P-50).

**Literature.** Ref. [52] shows that a uniformly magnetized out-of-plane flake produces stray field "predominantly from the edges" [C-007]: edge-enhanced contrast is what uniform magnetization looks like in stray-field imaging.

**Alternatives.** (i) Edge stray field of a uniformly magnetized flake. (ii) Change of the iso-B resonance condition with the applied field: at fixed microwave frequency the contour that is resonant moves with the bias field, so contrast changes with field even if magnetization does not; whether the frequency was retuned is not stated. (iii) Off-axis field components at ±1 T reduce NV contrast; the NV orientation is not stated (P-32). (iv) Topographic contrast at edges (no topography shown).

**Standard practice.** Quantitative ODMR field maps, topography, and a scan above the ordering temperature (P-7, P-32).

**Strongest reading.** The iso-B contrast pattern over the flake changes between −0.1 and +0.1 T and shows edge-enhanced contrast from +0.1 to +0.5 T; the +1 T image differs from both and is not uniform.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, p. 6; C-007
- **Would settle it:** Quantitative stray-field maps (or iso-B at stated frequencies) at each field, with a reference scan above T_order.

### D-05: SNVM resolves inhomogeneous magnetization reversal (headline)

**Claim (verbatim).** "Scanning nitrogen-vacancy microscopy (SNVM) further resolves spatially inhomogeneous magnetization reversal at the nanoscale" (Abstract)

**Internal evidence.** Rests on Fig. 4d (D-04). The change of interior contrast between −0.1 and +0.1 T is consistent with reversal of the interior near the RMCD coercive field (≈ 0.09 T at 10 K, Fig. 3d), and the persistence of a different pattern to 0.5 T is suggestive. But the paper does not show that the contrast maps magnetization: no field calibration, no NV axis, no microwave frequency, no stand-off distance, no topography, no reference above T_order, a single unrepeated sweep on one flake (P-31, P-32, P-34, P-50, P-55). Laser and microwave heating at 10 K are not discussed (P-34).

**Literature.** Ref. [52] establishes that stray-field imaging of a uniformly magnetized flake gives edge contrast [C-007]; in iso-B mode the same edge pattern appears for a flake that has fully reversed, and the reversed flake's stray-field pattern is the mirror of the original, so a change of pattern between field signs does not by itself require inhomogeneous reversal.

**Alternatives.** As D-04: edge stray field; field-dependent iso-B condition; NV contrast quenching by off-axis field; topography. None is tested. "At the nanoscale" is not shown: the features are a few hundred nanometres to micrometres wide and the resolution is unmeasured (D-01).

**Standard practice.** Quantitative field maps reconstructed to magnetization, or at minimum images at fixed field after field excursions (remanent states), which remove the field-dependent imaging condition.

**Strongest reading.** SNVM shows a field-dependent, spatially non-uniform contrast pattern over the flake at 10 K, with the interior changing near ±0.1 T; that this is spatially inhomogeneous magnetization reversal is suggested, not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, p. 6, Fig. 3d; C-007
- **Would settle it:** Remanent-state SNVM images (zero field after each field step) with quantitative ODMR, plus one image above T_order.

### D-06: Higher coercive field at the edges (headline)

**Claim (verbatim).** "This behavior indicates a higher coercive field near the edges, which may be attributed to enhanced domain wall pinning caused by defects, partial reduction of ligands, or distinct local structures at edges." (p. 6)

**Internal evidence.** The only evidence is that edge contrast persists from +0.1 to +0.5 T while the interior contrast has changed (D-04). No local hysteresis loop is measured at edge versus interior pixels, which is the direct test. The RMCD map (Fig. 3b) shows edge structure that the paper attributes to optical effects, yet the SNVM edge contrast is attributed to magnetism without a comparable check.

**Literature.** Edge-concentrated stray field is the expected signature of uniform magnetization [C-007]. A flake that has fully reversed in its interior and at its edges would still show strong edge contrast.

**Alternatives.** Edge stray field of a uniform (fully reversed) flake; topographic or optical edge contrast; the field-dependent iso-B condition. None is excluded.

**Standard practice.** Pixel-resolved hysteresis (contrast versus field at edge and interior points, both sweep directions), or remanent-state imaging.

**Strongest reading.** Edge contrast persists at fields where interior contrast has changed; higher edge coercivity is one possible reading among several, and the abstract's hedged "suggesting" is closer to the evidence than the conclusion's "displaying higher coercive fields".

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, p. 6, Fig. 3b; C-007
- **Would settle it:** Local contrast-versus-field loops at edge and interior pixels over a full ± sweep, in quantitative ODMR mode.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05 (E-01, E-02, E-03)
- Registry changes made in this phase: none
