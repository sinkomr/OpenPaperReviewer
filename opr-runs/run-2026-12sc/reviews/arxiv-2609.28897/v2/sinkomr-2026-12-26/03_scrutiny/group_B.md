# Group B: Position-dependent slew rate and jitter

### B-01: three groupings across the sweep

**Claim (verbatim).** "The peaks centered at approximately −10 µm and 10 µm correspond to relatively faster slew rates, indicating edge detection events, whereas the center detections (0 µm) exhibit noticeably slower slew rates." (p. 4, Fig. 1c,d)

**Internal evidence.** Fig. 1d shows a slow cluster near −5.8 ×10^8 V/s at 0 µm and fast clusters near −7.2 ×10^8 V/s at about −9.4 and +10.7 µm. Two loose ends: the text calls the sweep 'approximately 20 µm' while the axis spans 30 µm, and counts appear beyond the strip edges. The micrometer calibration and spot size are not given (P-10). One device.

**Literature.** No earlier measurement of this was opened in this run. Ref. 26 predicts position-dependent jitter in wide NbN strips from simulation [C-003].

**Alternatives.** Sweeping onto the taper or a lead would change pulse shape; Methods says tapers were avoided during alignment. Drift in bias or amplifier gain over a scan would not be expected to be symmetric about the centre.

**Standard practice.** A second device or a repeated sweep would be good to have; not required for the observation.

**Strongest reading.** Pulse slew rate depends on where the focused 532 nm spot sits across the strip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** The map shows fast slew near ±10 µm and slow slew near 0 µm.

### B-02: coordinate encoded in slew rate

**Claim (verbatim).** "we demonstrated that the transverse coordinate of photon incidence dictates the slew rate of the output pulse." (p. 12, Conclusion; p. 3)

**Internal evidence.** Fig. 1d supports a dependence. But with the spot nominally at the centre, Figs. 2b,c, 3a and 3c still show a large fast (edge-like) population, whereas Fig. 1d at 0 µm shows almost none. The slew values of the two clusters also differ: about 580 and 720 mV/ns in Fig. 1d against about 715 and 935 mV/ns in Figs. 2d and 3c. Different wavelength, spot size or bias could explain both, but these are not stated for all panels. The distribution at any position is broad, and the two edges give the same slew, so slew could at most indicate distance from the centre.

**Literature.** Ref. 26 attributes wide-strip intrinsic jitter to dependence on absorption site, from simulation [C-003].

**Alternatives.** A spot comparable to the strip width would mix edge and centre events; nothing in the paper gives the spot size. A slew dependence on absorption energy or on longitudinal position is not tested.

**Standard practice.** The spot profile should be measured for a spatial-mapping claim (P-10).

**Strongest reading.** The fraction of fast-slew versus slow-slew events changes with the transverse position of the spot, with fast events associated with the edges.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 2d, 3c
- **Would settle it:** A knife-edge measurement of the spot size, and slew distributions at each position with the spot much smaller than the strip.
- **Summary:** A population-level dependence is shown; a one-to-one, resolved mapping is not.

### B-03: bimodality with threshold

**Claim (verbatim).** "shifting the threshold further from the signal onset alters the jitter distribution from a nearly Gaussian to a bimodal shape." (p. 4, Fig. 2b)

**Internal evidence.** Fig. 2b shows broadening from about 35 ps (−20 mV) to 42 ps (−50 mV) and 59 ps with two peaks (−100 mV). The −20 mV curve is skewed: half-maximum at −20 and +14 ps, quarter-maximum at −31 and +21 ps, with a broad shoulder on the early side.

**Literature.** Threshold-dependent time walk is standard in pulse timing; no source needed for the qualitative effect.

**Alternatives.** Amplifier noise would broaden symmetrically and would not produce a second early peak.

**Standard practice.** Adequate for the qualitative trend.

**Strongest reading.** Raising the threshold turns a single skewed peak into a bimodal, broader distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** A Gaussian or EMG fit to the −20 mV histogram with residuals.
- **Summary:** Bimodality appears at −100 mV, but the −20 mV histogram is not nearly Gaussian.

### B-04: peaks assigned to edge and centre

**Claim (verbatim).** "The two peaks in this bimodal structure correspond to the edge (faster slew) and the center (slower slew) of the device." (p. 4)

**Internal evidence.** Fig. 2d shows two clusters in (delay, slew): about 940 mV/ns at −16 ps and 715 mV/ns at +6 ps. Fig. 2c shows the early peak growing from Center to Edge. Estimate (straight-line ramps): at a 100 mV threshold the slew difference alone gives 100 mV × (1/0.935 − 1/0.715) ns/V = −33 ps, matching the 33–35 ps peak separation in Figs. 2b,c.

**Literature.** No outside source needed.

**Alternatives.** Two bias states or two longitudinal regions (taper) could give two populations; their growth toward the strip edge argues against this. The association is with position of a spot of unknown size.

**Standard practice.** A spot smaller than the strip would make the assignment direct (P-10).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2d
- **Summary:** Delay, slew and spot position move together as the assignment requires.

### B-05: proportional growth toward edge

**Claim (verbatim).** "translating the illumination spot toward the strip edge causes proportional growth in the counts associated with the earlier edge peak." (p. 4, Fig. 2c)

**Internal evidence.** Early-to-late peak height ratios of about 0.71, 0.87 and 0.98 for 'Center', 'Off Center', 'Edge'. No positions in µm, so proportionality cannot be tested. Fig. 2a's caption says all pulses were taken at the wire centre while its arrow reads 'Closer to edge'.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Give positions.

**Strongest reading.** The early peak grows monotonically as the spot moves toward the edge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Peak weight against position in µm.
- **Summary:** Growth is monotonic over three unquantified positions; proportionality is not shown.

### B-06: jitter strongly set by slew rate

**Claim (verbatim).** "we reveal that detector timing jitter is strongly influenced by a spatially dependent slew rate between edge and center absorption events." (abstract)

**Internal evidence.** At −100 mV the width is about 59 ps against 35 ps at −20 mV (Fig. 2b), with the separation explained by the slew difference (estimate under B-04). The strength depends on threshold, which the paper states.

**Literature.** Ref. 26 expects position-dependent jitter in wide strips [C-003].

**Alternatives.** Longitudinal geometric delay would not correlate with slew as in Fig. 2d. A narrow-wire control under the same readout is absent (P-3); the within-device threshold and position dependence partly stands in for it.

**Standard practice.** One device; adequate for existence of the effect, not for its size in SSPDs generally.

**Strongest reading.** As written, for this device at thresholds away from the onset.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b–d
- **Summary:** At high thresholds the slew difference accounts for the observed peak separation.

### B-07: near-onset threshold mitigates

**Check.** Fig. 2b shows the width falling from about 59 ps to 35 ps and the second peak disappearing at −20 mV. A residual skew remains, so mitigation is partial, which the wording allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The −20 mV threshold reduces width from about 59 to 35 ps.

### B-08: additional jitter contribution

**Check.** Longitudinal propagation delay (ref. 31 [C-013], background, not read) shifts arrival time; the correlation of delay with slew in Fig. 2d marks a different contribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Its correlation with slew distinguishes it from propagation delay.

### B-09: PNR masking

**Check.** Single-photon slew spreads by about 30% (715 to 935 mV/ns, Fig. 2d). This is a hedged implication; no multi-photon data are taken, and refs. 33–34 were not read [C-014] [C-015], so how large the two-photon slew change is in this geometry is untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged caution consistent with a 30% single-photon slew spread.

### B-10: primary mechanism of bimodality

**Claim (verbatim).** "This spatial discrepancy is the primary mechanism driving the emergence of macroscopic bimodal jitter in micrometer-scale geometries." (p. 12, Conclusion)

**Internal evidence.** For the measured device the slew difference accounts for the bimodal separation (B-04). All data are from one 20 µm WSi strip.

**Literature.** Ref. 14 shows rail-dependent latency histograms for a 20 µm WSi wire (widths for 5–20 µm) and suggests, without confirming, two merging latency distributions [C-001]; it does not report slew.

**Alternatives.** In other films, widths or readouts, taper events or edge defects could dominate.

**Standard practice.** A claim about micrometre-scale geometries needs more than one width (P-7).

**Strongest reading.** In this 20 µm WSi strip, the edge-centre slew difference is the main source of the bimodal histogram seen at high thresholds.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** The same threshold and position analysis on further widths and devices.
- **Summary:** Shown in one 20 µm device at high threshold, not for micrometre geometries generally.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-07
- Registry changes made in this phase: none
