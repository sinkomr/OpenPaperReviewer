# Group D: bias dependence and headline values

### D-01: all 5 nm sensors plateau

**Claim (verbatim).** "All 5 nm-thick sensors reach an efficiency plateau with SMSPD current" (abstract)

**Internal evidence.** 0.41 µm: above about 12 µA the points are flat within errors (weighted mean 0.193 ± 0.004, χ² 9.4 for 7 d.o.f.), over a narrow current range with ±1.4 µA horizontal errors. 1 µm: points above 33 µA show no trend but scatter more than the errors (χ² 38/15), largely between pixels. 0.72 µm: values rise steeply up to about 28 µA; above that they are 0.15–0.16 near 28 µA, 0.16–0.21 near 34–35 µA, and at 37.7–38.8 µA two of three pixels fall to 0.11 and 0.095 while the third reads 0.19–0.20. Without the two low points, the values from 27 µA up fit a constant (χ² 11.8/9), but 33–40 µA averages 0.187 ± 0.010 against 0.159 ± 0.003 at 27–30 µA (2.6 σ), so neither a flat response nor a continued rise is excluded. The paper does not mention the fall. No plateau criterion or fit is given. Values extracted from the vector Fig. 8.

**Literature.** [35] (C-004) shows what a long photon-count-rate plateau looks like, over an extended bias range.

**Alternatives.** The fall at the top 0.72 µm biases coincides with DCR near 10^6 Hz (Fig. 9), so rate-induced dead time or latching is a likely cause; if so it could also hide a continuing rise.

**Standard practice.** A plateau is usually shown with a criterion (P-26) and against I/I_switch; scatter should match errors (P-20).

**Strongest reading.** The 0.41 µm sensor, and less tightly the 1 µm sensor, show flattening; the 0.72 µm data do not establish a plateau.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9
- **Would settle it:** Finer bias steps up to the switching current with higher statistics at the top points, plotted against I/I_sw, with a sigmoid or slope fit.
- **Summary:** flattening is visible for 0.41 and 1 µm; the 0.72 µm data do not show a plateau

### D-02: consistent with saturated internal efficiency

**Claim (verbatim).** "consistent with saturated internal detection efficiency" (abstract)

**Internal evidence.** Rests entirely on D-01. For charged particles the deposited energy is broadly distributed, so a flat region means only that lowering the threshold further adds few events in the range scanned.

**Literature.** [35] (C-004) reads a count-rate plateau as saturated internal efficiency for monoenergetic mid-infrared photons; [36] (C-005) was reached only as an abstract, which says nothing about plateaus.

**Alternatives.** A plateau can also come from two populations (wire hits detected, substrate-assisted hits not yet) or from rate effects that cancel a rise.

**Standard practice.** Saturation is usually confirmed by showing the plateau persists at a second temperature or against I/I_sw (P-9, P-26).

**Strongest reading.** For the 0.41 µm (and plausibly 1 µm) sensor the data are compatible with saturation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 8; C-004
- **Would settle it:** Same as D-01.
- **Summary:** compatible for two widths, not shown for 0.72 µm

### D-03: maximum efficiencies per width

**Claim (verbatim).** "maximum detection efficiencies are 21.5 ± 1.2% … 19.9 ± 1.4% … and 16.2 ± 0.6% … for wire widths of 0.41, 0.72, and 1 µm, respectively." (§4.2 p. 11)

**Internal evidence.** The highest plotted points in Fig. 8 are 0.224 ± 0.022 (0.41), 0.208 ± 0.024 (0.72) and 0.170 ± 0.006 (1 µm, pixel 8 at 48.4 µA). The quoted values are 0.8–0.9 points lower, and 19.9 ± 1.4 and 16.2 ± 0.6 match no plotted point with those errors (0.216 ± 0.013 is close to the first). How a maximum is chosen (pixel, point, average or fit) is not stated. A maximum over several noisy points is also biased upward, unequally for sensors with 2, 3 and 4 pixels.

**Literature.** None needed.

**Alternatives.** The values may come from a fit or an average not described.

**Standard practice.** Selection rule should be stated (P-19, P-22).

**Severity.** Using the highest plotted points instead (22.4, 20.8, 17.0 %; Fig. 8) keeps the same ordering, so this calls for a correction and leaves the conclusions standing.

**Strongest reading.** Top-of-range efficiencies are roughly 19–22 %, 16–21 % and 15–17 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** Define the plateau estimator and give it per pixel with its uncertainty.
- **Summary:** the quoted maxima cannot be traced to Fig. 8 and their definition is missing

### D-04: plateau efficiency rises as width narrows

**Claim (verbatim).** "the plateau efficiency increases as the wire width decreases" (abstract)

**Internal evidence.** Weighted means of the upper-range Fig. 8 points (own calculation, statistical only): 19.3 ± 0.4 % (0.41, ≥11 µA), 16.1 ± 0.3 % (0.72, 27–36 µA), 14.9 ± 0.3 % (1 µm, ≥33 µA). So 0.41 µm is higher than both others. Between 0.72 and 1 µm the 1.2-point difference is smaller than the spread among 1 µm pixels (13.9–17.0 % at the Table 2 biases), which overlaps the 0.72 µm pixels (15.3–16.4 %); C-07 itself calls them comparable there. The quoted 21.5 vs 19.9 % differ by less than 1 σ; the quoted 19.9 vs 16.2 % differ by about 2.4 σ, which favours the paper but rests on maxima of unstated definition (D-03).

**Literature.** [27] (C-002) reports 75 % fill-factor-normalized for a 4.7 nm, 1 µm-wide device, against about 37–43 % here at 5 nm and 1 µm, so factors other than width change this efficiency by nearly two.

**Alternatives.** Pixel-to-pixel and chip-to-chip variation (one chip per width); different gap widths at equal fill factor; unequal bias relative to switching current.

**Standard practice.** Comparison at matched I/I_sw or DCR, with pixel spread in the uncertainty (P-27, P-22).

**Strongest reading.** On these chips the 0.41 µm sensor has a higher upper-range efficiency than the 0.72 and 1 µm sensors; a monotonic trend with width is not separated from pixel spread.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Table 2; C-002
- **Would settle it:** Plateau values per pixel with common estimator, ideally on more than one chip per width.
- **Summary:** 0.41 µm is higher; the 0.72 versus 1 µm ordering is within pixel spread

### D-05: 24.4 % below 10^4 Hz

**Claim (verbatim).** "the best-performing pixel achieving 24.4 ± 0.6% (61.0 ± 1.6% microwire-fill-factor-normalized) at fewer than 10^4 dark counts per second" (abstract)

**Internal evidence.** No point in Fig. 8 is 24.4 ± 0.6 %. At the Table 2 currents (34.7–34.8 µA, DCR 3.7–5.1×10^3 Hz) the 10 nm pixels give 22.2–23.2 % (Fig. 8) and the text gives 23.6 %. The higher points, 25.4 ± 1.3 % at 35.8 µA and 25.1 ± 1.3 % at 36.1 µA, have no reported DCR: Fig. 9 ends at 34.8 µA for pixel 5, where DCR rose from 5×10^2 to 4×10^3 Hz within the last 1 µA. Extending that slope would exceed 10^4 Hz within about 0.5 µA (own extrapolation, rough).

**Literature.** None needed.

**Alternatives.** 24.4 % may be an average or fit that includes points above 34.8 µA, whose DCR may exceed the stated limit.

**Standard practice.** Efficiency and DCR should be quoted at the same operating point (P-28, P-19).

**Strongest reading.** A 10 nm pixel reaches about 23 % (58 % fill-factor-normalized) with DCR of 4–5×10^3 Hz; up to about 25 % at higher current with DCR not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8, Fig. 9, Table 2, §4.2
- **Would settle it:** Name the pixel and current for 24.4 % and give the DCR measured there.
- **Summary:** the 24.4 % value is not shown at any point with a reported DCR below 10^4 Hz

### D-06: 10 nm highest and unsaturated

**Claim (verbatim).** "The 10 nm-thick sensor reaches the highest efficiency without saturating" (abstract)

**Internal evidence.** All three 10 nm pixels rise up to the highest current scanned (Fig. 8), and at the map biases they exceed every 5 nm pixel (22.2–23.2 % against ≤18.5 %; Fig. 7).

**Literature.** None needed.

**Alternatives.** Higher efficiency could reflect thickness or other film differences (T_c, resistance); that bears on the explanation (E-03), not on the observation.

**Standard practice.** P-26: no plateau is claimed.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8
- **Summary:** monotonic rise to the top bias and highest values

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-04, D-06
- Registry changes made in this phase: none
