# Group E: Resolution, patterns and compact integration

### E-01: Imaging of features down to 100 µm

**Claim (verbatim).** "enabling faithful imaging of contact features down to 100 μm." (Abstract)

**Internal evidence.** Fig. 4D shows stripes from a mold with nominal 100 µm lines, spaced about 1 mm. Column-averaged profiles of the published image (scale from the 5 mm bar) give a full width at half prominence of about 0.5 mm at a pitch of 1.0 mm, with modulation (peak − valley)/(peak + valley) of about 0.15. The 200 µm lines of Fig. 4E give the same 0.54 mm, and the 500 µm lines of Fig. 4F about 0.9 mm. The width thus stops following the feature near 0.5 mm. The stripe tests show no two features closer than about 1 mm; elsewhere the finest separated detail found is in the QR code of Fig. 4J, whose modules and finder-pattern gaps are about 0.6 mm (finder about 4.0 mm across seven modules, scale from the 2 mm bar).

**Literature.** Earlier continuous EL pressure imagers report far finer resolution: above 1000 dpi (C-001) and 30 µm (C-002).

**Alternatives.** Detection of an isolated narrow ridge is possible at any blur width; it does not show resolution. Blur could come from the lens, the PET substrate, the 50 µm top film or the porous layer, and these are not separated.

**Standard practice.** P-12: resolution needs gratings of decreasing pitch or an edge or line spread function.

**Strongest reading.** Ridges about 100 µm wide at ~1 mm pitch produce visible light stripes about 0.5 mm wide; the finest separated detail shown is about 0.6 mm (Fig. 4J), several times 100 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4D–F; C-001; C-002
- **Would settle it:** Line pairs from 1 mm down to 0.1 mm gap, or an edge response, with the camera resolution measured separately.
- **Summary:** A 100 µm ridge is detected but drawn about 0.5 mm wide, as are 200 µm ridges; 100 µm resolution is not shown.

### E-02: Complex patterns without reconstruction

**Claim (verbatim).** "…reproduces complex contact patterns without computational reconstruction of electrical fields." (Abstract)

**Internal evidence.** Fig. 4G, H show dragon, panda, Braille and Chinese characters recognizable in emitted light; Fig. 4J shows a QR code. Only grayscale and pseudocolour mapping are applied (§4).

**Literature.** Direct EL pressure imaging is established (C-001).

**Alternatives.** Patterns are molded metal reliefs under load; no inverse solve is involved.

**Standard practice.** Images are selected examples; loads are not given.

**Strongest reading.** Millimetre-scale relief patterns are reproduced directly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4G, H, J
- **Summary:** Recognizable images in raw emitted light.

### E-03: Three peaks in the Fig. 4I profile

**Check.** Fig. 4I shows three maxima about 0.8–1 mm apart with valleys near 0.04–0.06 of a 0.25 scale, so neighbouring strokes are distinguishable, which is what the sentence claims. Separately from the claim, the ordinate is light intensity relabelled as "Height (mm)" with no stated conversion, the tops are flat at exactly the scale maximum (clipped), and the labels 61, 162 and 176 µm match the widths of the flat tops, not the half-maximum widths of 0.35–0.5 mm. The caption calls it a height profile; the text an intensity profile.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4I and caption; §2.5
- **Summary:** Three peaks about 0.9 mm apart are separated; axis labels and width labels need correction.

### E-04: Less than 5 mm and substantially thinner

**Claim (verbatim).** "…expected to enable compact contact imaging in an assembly less than 5 mm thick, substantially thinner than conventional vision-based tactile sensors." (Abstract)

**Internal evidence.** No laminated assembly is built, sectioned or measured. Fig. 1A marks d ≥ 14 mm for passive designs without a source.

**Literature.** A microlens-array vision-based tactile sensor 5 mm thick has been reported (C-003), so the comparison does not hold against all such sensors.

The cited 5 mm device is a research design, arguably not a "conventional" sensor, so this qualifies the comparison rather than refutes it. The wording is prospective ("is expected to"), and §3 says integrated devices are still to be evaluated; that tempers the claim but leaves thickness, field of view and lensless resolution without any measurement.

**Alternatives.** A lensless contact configuration needs a sensor at least as large as the sensing area and accepts blur of about 1.3 times the emitter-to-sensor distance (Lambertian estimate), 0.16 mm through 125 µm; neither is examined.

**Standard practice.** A prototype with measured thickness and resolution.

**Strongest reading.** Removing the illumination path removes one reason for thickness, so a thin assembly is a reasonable prospect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3, Fig. 1A, B; C-003
- **Would settle it:** Build the laminated device and report its thickness, field of view and resolution.
- **Summary:** A plausible prospect, not shown; 5 mm optical tactile sensors already exist.

### E-05: Direct CMOS readout demonstrated

**Claim (verbatim).** "Although direct CMOS readout has been demonstrated…" (§3)

**Internal evidence.** §4 says an HBV-1917HD V33 CMOS sensor was "integrated underneath" and that patterns were captured through the ITO/PET electrode; the images of Figs. 2D, 3 and 4 show this camera readout without illumination or reconstruction. No photograph, cross-section, stand-off distance or optics is given. The imaged discs and patterns are 12–20 mm across (scale bars, Fig. 4H axes), larger than a webcam-class sensor die would normally be, so a lens and stand-off are likely (reviewer's inference; the part's datasheet was searched for and not found). The same sentence of §3 says the performance of fully integrated devices remains to be evaluated.

**Literature.** No source found for the camera model.

**Alternatives.** A camera module with a lens at a distance would give the images shown; that is optical readout of the emission, not contact readout.

**Standard practice.** P-10: show the assembly.

**Strongest reading.** A CMOS camera below the device records the emission directly, without illumination.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, §4, Figs. 3J, 4
- **Would settle it:** A photograph and cross-section of the sensor and device, with the sensor part, lens and working distance.
- **Summary:** Camera readout from below is shown; the optics and stand-off behind "direct" are not described.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
