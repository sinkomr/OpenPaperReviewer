# Scrutiny, group B: Zero-field temperature scan

### B-01: Zero-field signal versus temperature

**Claim (verbatim).** "In zero field, a broad and horizontally elongated low-Q signal develops above TSR and weakens as the system approaches the paramagnetic state." (Abstract)

**Internal evidence.** Fig. 2a shows two lobes along Qx from 330 to 390 K, little at 310 and 290 K, nothing at 410 and 430 K. The reviewer's signed sector sums give 4.4, 15.0, 11.2 and 1.0 ×10^3 at 310, 330, 390 and 410 K, so the trend does not depend on the integration rule (A-04). The background (440 K) is above the 423 K ordering temperature [C-007].

**Literature.** No outside source is needed for the observation.

**Alternatives.** Structural scattering would be removed by the high-temperature subtraction unless it moved with temperature. The signal is tied to magnetic order by its loss near TC. Its field response at 345 K (C-01) supports a magnetic origin there. The lobes sit at the beamstop edge (P-12), so their peak position and full shape are not measured.

**Standard practice.** One crystal, one pass in temperature, no errors on I.

**Strongest reading.** As written. "Horizontally elongated" describes the intensity outside the beamstop.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** Horizontal lobes are plain in the maps at 330-390 K, weak at 290-310 K and absent at 410-430 K.

### B-02: I(T) tracks the contrast

**Internal evidence.** Fig. 2b rises between 310 and 320 K and falls by 410 K, as the maps do. Its levels of 8×10^3 below TSR and 5×10^3 at 420-430 K follow from dropping negative pixels (A-04): signed sums at 430 K are consistent with zero.

**Alternatives.** A real residual signal at 420-430 K is not supported by the maps.

**Strongest reading.** I(T) gives the temperature window but not the contrast ratio or a residual signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Signed sums with errors.
- **Summary:** The shape of I(T) is right, but its off-signal levels are an artefact of the summing rule.

### B-03: d varies little

**Internal evidence.** Fig. 2c over 320-400 K is flat within its bars while Fig. 2b falls from 18 to 11 ×10^3. The steps to about 2060 Å outside this window are noise-dominated values (A-04) and are not a change of length scale; the sentence concerns the signal interval.

**Strongest reading.** As written, for 320-400 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Between 320 and 400 K d stays within about 2350-2440 Å while I falls by about 40 %.

### B-04: d compared with imaging

**Claim (verbatim).** "Its magnitude remains comparable to the mesoscale texture lengths reported in L-TEM studies" (p. 7)

**Internal evidence.** The only imaging length the paper gives is "about 100 nm at 310 K" (p. 2). At 310 K, d = 4330-4400 Å, about 440 nm, up to 900 Oe (Fig. 4c), 4.4 times larger. At 345 K, d = 2000-2330 Å, and 2350-2440 Å in Fig. 2c, 2-2.4 times larger. A 100 nm period would scatter at q = 2π/1000 Å = 0.0063 Å^-1, outside every ROI (upper limits 0.005, 0.002, 0.0025 Å^-1). The supplement states that d is set partly by the beamstop and ROI and is not a period (p. 13); the main text nevertheless keeps the comparison in Secs. 3 and 4.

**Literature.** Refs. [2] and [3] could not be opened [C-002, C-003], so they may report other lengths. The verdict rests on the figure the paper quotes.

**Alternatives.** An "order of magnitude" reading of "comparable" would make the statement too weak to carry any support for a texture.

**Strongest reading.** d lies in the hundreds of nanometres, a factor of 2-4 above the quoted helix period.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2 (about 100 nm at 310 K); Figs. 2c, 4c; Table S1
- **Would settle it:** State the imaging lengths with temperature and compare them with a resolved peak position, measured to lower Q (USANS or VSANS).
- **Summary:** d is 200-440 nm against the roughly 100 nm the paper itself quotes, and the ROIs stop short of the Q of a 100 nm period.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
