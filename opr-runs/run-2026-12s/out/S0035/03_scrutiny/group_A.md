# Group A: Growth, structure and samples

### A-01: Lateral MoSe2/WSe2 domains grown on Si/SiO2

**Check.** Fig. 1a shows alternating optical contrast in a hexagonal flake (20 µm scale bar), and the HAADF-STEM image in Fig. 1b shows Z-contrast between two lattices at one interface, which together identify alternating MoSe2 and WSe2 domains; Methods p. 11 give a CVD recipe on 285 nm SiO2/Si. Raman and PL are described in Methods but not shown, so domain identity rests on contrast. The claim only needs lateral domains on Si/SiO2, which the images show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, 1b
- **Summary:** Optical and STEM contrast show alternating lateral domains on Si/SiO2; composition maps are not shown.

### A-02: Bilayer thickness of about 1.2 nm

**Check.** The abstract gives "an active-material thickness of ~1.2 nm" and the figure captions say "bilayer", but the paper shows no AFM height, Raman, PL or optical-contrast calibration for the layer number or the thickness; Methods describe Raman and PL but give no result. The value is plausible for a TMD bilayer (an interlayer spacing near 0.65 nm per layer gives about 1.3 nm, an unopened recollection), so "atomically thin" is likely true, but the number is asserted. Conclusions stand for any few-layer thickness.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract p. 1; Fig. 1 captions; no thickness or layer-number data
- **Would settle it:** AFM step height and Raman or PL of the measured device.
- **Summary:** The thickness and layer number are stated but no measurement of them is shown.

### A-03: Bilayer devices outperform monolayer and trilayer

**Check.** The sentence reports a layer-number comparison of thyristor characteristics (p. 3). No data, no metric of "perform better", no number of devices are given in the paper or its figures. The choice of bilayer in all figures is therefore unexplained by shown evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; no figure or table for it
- **Would settle it:** I–V statistics for mono-, bi- and trilayer devices from the same growth.
- **Summary:** A layer-number comparison is asserted with no data.

### A-04: Sharp 1D lateral interface

**Check.** Fig. 1b shows one MoSe2/WSe2 interface at 2 nm scale-bar resolution with coherent lattices and a diffraction pattern with a single set of spots. That supports a coherent, seamless stitch at the imaged place. The conclusion extends this to "atomically sharp 1D lateral junctions" in the device (three junctions); only one interface in one sample was imaged, no device junction was imaged, and no width or alloying profile is given (sequential CVD often yields graded interfaces, unopened recollection). The narrower statement stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Conclusion p. 10
- **Would settle it:** STEM or EDS line profiles across J1, J2 and J3 of a measured device.
- **Summary:** One imaged interface is sharp and coherent; the device junctions are not imaged.

### A-05: KPFM surface-potential difference of about 70 mV

**Check.** Stated once (p. 3) as "confirmed" by KPFM; no image, line profile, tip, mode or calibration is given. The quantity is a surface potential difference, not a band offset; the cited ref. 34 (C-003) reports a band offset of 0.1–0.2 eV between the same materials, which the paper does not reconcile with 70 mV. It is also used later to size the depletion width (C-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; no KPFM figure; C-003
- **Would settle it:** The KPFM map and line profile with the calibration and tip details.
- **Summary:** A KPFM value is quoted without data.

### A-06: FET on/off ratio of 10^6 and n/p polarity

**Check.** The text reports n-type MoSe2 with Ni/Au, p-type WSe2 with Pd/Au, linear output curves and an on/off ratio of 10^6; none of these curves is shown. The statement is routine, so it may well be true, but it is not supported by anything in the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; no transfer or output curves
- **Would settle it:** Transfer and output curves of the single-domain FETs.
- **Summary:** Contact and FET quality are asserted without curves.

### A-07: Rectification confirms the p-n junction

**Check.** The text says the transfer characteristics across the junction "show rectification behavior", with no curve, no rectification ratio and no reverse-bias data. For this paper the single-junction I–V up to breakdown is also the missing control for B-03; the rectification claim alone is routine.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; no diode data
- **Would settle it:** Diode I–V of a single MoSe2/WSe2 junction in forward and reverse bias.
- **Summary:** Junction rectification is stated, not shown.

### A-08: Scalable, reproducible CVD process

**Check.** About 20–25 devices contribute to Fig. 2d, so the switching shape is reproduced across devices. No yield, number of growths, flakes or wafers is given; the flakes in Fig. 1a are about 60 µm across and one growth is described. "Scalable" is not tested (no large-area or wafer-scale result), and the spread of V_BO within that set (45–86 V at CG = 0 V) and the 5–183 V range across Figs. 1d, 2c and 2h show wide device variation. The source temperature of 1050 °C (substrates at 750–800 °C) is far above the usual back-end CMOS thermal budget (a general constraint I recall, not opened), which the paper does not discuss next to "CMOS-compatible". The narrower statement is that a CVD process gives devices that switch, with variable parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d–g; Methods p. 11; Fig. 1d, 2c, 2h
- **Would settle it:** Device yield and parameter spread over several growths and an area larger than one flake.
- **Summary:** Many devices switch, but yield and scalability are not shown.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07 (B-03), A-05 (C-05)
- Registry changes made in this phase: none
