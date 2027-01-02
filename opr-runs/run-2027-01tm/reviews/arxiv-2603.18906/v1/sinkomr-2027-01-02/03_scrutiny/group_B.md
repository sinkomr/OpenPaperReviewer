# Group B: reversal imaging and hysteresis

### B-01: domains imaged through reversal

**Claim (verbatim).** "By imaging stray magnetic fields as a function of applied field, we map the formation and evolution of domains through magnetic reversal." (Abstract)

**Internal evidence.** Fig. 1a–f (full mesa) and Fig. S3 (22 images of a corner) show a saturated-state edge signal, then contrast of both signs that peaks near 200 mT and vanishes by about 300 mT, with a partial down-sweep. Raw-looking scans with scan-line noise are shown.

**Literature.** Comparable MFM and SQUID imaging of reversal exists (refs. 11, 13, 14) [C-011, C-013, C-014].

**Alternatives.** Topographic or electrostatic cross-talk is excluded by the field dependence: the contrast disappears at saturation.

**Standard practice.** One mesa; no repeated loop is reported (P-16). This is a note, not a defect in what is claimed.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The field series directly shows domain contrast appearing and disappearing through reversal.

### B-02: onset at 130 mT

**Check.** In Fig. S3 the 130 mT image shows no clear islands and the 140–150 mT images show the first few; many islands are seen from about 160 mT. Fig. 1b, cited for the onset, is the 160 mT image; Fig. 1a is 130 mT. The narrower statement, first isolated islands at about 140 mT and many by 160 mT, is what the images show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Figs. 1a,b, S3b–e
- **Would settle it:** A noise-thresholded island count at each field.
- **Summary:** Onset field and cited panel do not match well.

### B-03: island number and area grow

**Check.** Area of reversed sign increases through Fig. 1c–f. Island number rises and then falls: past about 200 mT the reversed regions merge and the remaining islands are the unreversed ones (Fig. 1e,f).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1c–f
- **Would settle it:** Island count and area fraction against field.
- **Summary:** Area increases; number does not increase monotonically.

### B-04: coercive field about 200 mT

**Check.** Fig. 1g crosses zero near 0.21 T on the up sweep and 0.20 T (magnitude) on the down sweep; images at 200 mT have comparable areas of both signs. The value is specific to one edge rectangle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the plotted points.

### B-05: edge field and magnetization

**Claim (verbatim).** "The magnitude of this stray field at the edges is proportional to the integral of the normal-to-plane magnetization of the sample" (p. 3)

**Internal evidence.** No derivation. For a thin perpendicularly magnetized film, the field just inside an edge at height d behaves as that of an edge line current and is set by Mz within a few d of that edge (here a few hundred nanometres of a 10 µm mesa). It is not the integral over the sample.

**Alternatives.** None needed.

**Strongest reading.** The edge signal is proportional to the local average of Mz near the edge segment used. Fig. 1g is therefore the hysteresis loop of a strip about 0.4 µm wide (Fig. S3a rectangle).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. S3a; magnetostatics of a thin film edge
- **Would settle it:** Comparing the edge loop with a loop from the dc Bz flux integrated over the whole mesa.
- **Summary:** The edge signal is a local, not a sample-integrated, measure.

### B-06: imaging loop agrees with transport

**Claim (verbatim).** "Magnetic images acquired over a range of applied fields yield a hysteresis loop of the stray magnetic field that agrees well with corresponding transport measurements." (p. 5)

**Internal evidence.** Fig. 1g: zero crossings ≈ 0.20–0.21 T (imaging, 5 K, edge strip) against ≈ 0.26 T (transport, 4.2 K, Hall bar, read from the figure; the text quotes ∼0.25 T), 20–25% apart. Vertical scales are independent, so only coercive field and shape can be compared. Several imaging points lie well inside the transport loop.

**Alternatives.** Temperature difference, device difference, local edge coercivity, slow relaxation.

**Strongest reading.** Both show hysteresis of the same sense with coercive fields of the same order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1g
- **Would settle it:** Transport and imaging at the same temperature, ideally on the same device.
- **Summary:** Same qualitative loop; coercive fields differ by about a fifth.

### B-07: difference explained by temperature

**Check.** No coercivity-against-temperature data are given, and device geometry and the edge-strip average also differ. A 20–25% change between 4.2 and 5 K is possible but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, p. 3
- **Would settle it:** Hall-bar coercive field measured at 5 K.
- **Summary:** The temperature explanation is asserted without Hc(T).

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
