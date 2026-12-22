# Group D: Ks trends

### D-01: Reference slope

**Claim (verbatim).** "The Py/Pt bilayer exhibits a nearly linear decrease of Ks with increasing temperature, with dKs/dT = (-7.24 ± 0.18) x 10-10 V/K." (p. 6, Fig. 5a, Table 1)

**Internal evidence.** A fit to all 16 digitized 0 nm points gives -7.67e-10 V/K. Without the 280 K point it gives -7.18e-10 ± 0.19e-10 V/K, matching the quoted value. That point lies about 0.04 µV below the line in Fig. 5a. The exclusion is not stated. Table 1 gives the uncertainty as 0.17, the text 0.18.

**Literature.** No outside source needed.

**Alternatives.** Choice of fit range changes the value by about 6%.

**Standard practice.** Exclusions should be stated (P-6).

**Strongest reading.** The reference decreases nearly linearly, with the quoted slope up to 260 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, Table 1
- **Would settle it:** State the fit range.
- **Summary:** Value reproduces only with an unstated exclusion.

### D-02: Two linear regimes and thickness-dependent T*

**Claim (verbatim).** "The symmetric voltage coefficient Ks exhibits two approximately linear temperature regimes, separated by a characteristic temperature T* whose value depends on the thickness of the α-Fe2O3 layer." (abstract; Fig. 5)

**Internal evidence.** For 30 and 40 nm, Ks does not just change slope: it steps from 0.283 and 0.273 µV at 40 K to 0.212 and 0.210 µV at 60 K. The high-temperature fits extrapolate to about 0.224 µV at 40 K, about 20% below the measured 40 K points. No point lies between 40 and 60 K. The step is not discussed. For 100 nm there is no step, and a two-line fit is almost equally good for a break anywhere from about 50 to 130 K (summed squared residual 3.4–4.1e-4 µV², against 1.8e-3 for one line). No rule for choosing T*, no uncertainty, one sample per thickness.

**Literature.** No outside source needed.

**Alternatives.** A step between 40 and 60 K could be a change of measurement run, contact or thermometry condition, or a real transition; a smooth curve would also describe the 100 nm data. The reference shows neither.

**Standard practice.** Breakpoints are normally fitted with an uncertainty, and error bars shown on Ks (P-6, P-8).

**Strongest reading.** The hematite-containing samples have a steeper Ks(T) at low temperature than at high; 30 and 40 nm show an abrupt drop between 40 and 60 K, and the 100 nm break is broad.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b–d, Table 1
- **Would settle it:** Dense temperature points across 30–150 K, repeated, with a fitted breakpoint and its uncertainty.
- **Summary:** The step is ignored and the 100 nm T* is not determined by the data.

### D-03: Steeper slope below T*

**Claim (verbatim).** "a significantly larger magnitude of dKs/dT is noted below the characteristic temperature T*." (abstract; p. 7)

**Internal evidence.** Refits of the digitized data give low and high slopes of -1.77 and -0.27 (30 nm), -1.27 and -0.33 (40 nm) and -0.84 and -0.27 (100 nm), in 1e-9 V/K. The sign of the difference holds for each. For 40 nm the low slope is uncertain (±0.5), about 1.9 standard errors. The 100 nm ratio is 3.1, not the 1.3 that Table 1 implies (D-04).

**Literature.** No outside source needed.

**Alternatives.** Fit-range choice changes magnitudes but not the ordering.

**Standard practice.** Error bars on Ks would help (P-4, P-8).

**Strongest reading.** In all three spacer samples Ks falls more steeply at low temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b–d
- **Summary:** Figure data support the ordering of slopes.

### D-04: Table 1, 100 nm row

**Claim (verbatim).** "100 nm ~ 80 −1.13 ± 0.15 × 10−9 −8.40 ± 0.45 × 10−10" (p. 7, Table 1, 100 nm row)

**Internal evidence.** Table 1 gives -1.13 ± 0.15e-9 V/K below T* and -8.40 ± 0.45e-10 V/K above. Fits to Fig. 5d give -8.4 ± 0.6e-10 for 1.6–80 K and -2.7 ± 0.4e-10 for 100–280 K. The tabulated "above" value is the low-temperature slope; the tabulated "below" value matches neither line. From the line ends in the figure: (0.246 - 0.180) µV / 78 K = 8.4e-10 V/K and (0.174 - 0.125) µV / 180 K = 2.7e-10 V/K. The other rows reproduce.

**Literature.** No outside source needed.

**Alternatives.** Digitization error (about ±0.003 µV, under 10% in slope) cannot explain a factor of three.

**Standard practice.** Tables should match the plotted fits (P-4).

**Strongest reading.** The plotted 100 nm lines have slopes of about -8.4e-10 and -2.7e-10 V/K. The authors can answer that their conclusions rest on the plotted lines (Fig. 5d) and on the p. 7 statement that Ks falls faster below T*; both hold with the corrected values, so this is a correction to one table row.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5d, Table 1
- **Would settle it:** Correct the 100 nm row and release the Ks values.
- **Summary:** Tabulated 100 nm slopes disagree with the figure.

### D-05: Modified by presence and thickness

**Claim (verbatim).** "These results demonstrate that the temperature dependence of Ks is strongly modified by the presence and thickness of the α-Fe2O3 layer" (p. 7)

**Internal evidence.** Spacer samples differ in shape from the reference. Between thicknesses, Ks is compared across different devices with no normalization to Pt resistance, rf field or linewidth. The low-temperature resonance also differs between stacks (V_mix peaks near 112 to 99 mT in Fig. 3; about 119 and 105 mT resonance fields for 0 and 100 nm in Fig. 4), so the Py layers or their environment differ. 30 and 40 nm are nearly alike.

**Literature.** ISHE voltage scales with detector resistance and precession angle [C-005].

**Alternatives.** Sample-to-sample differences in Pt resistance, contact geometry, Py properties or drive conditions.

**Standard practice.** P-7 and P-11 are not met.

**Strongest reading.** Inserting an iron-oxide layer changes the temperature dependence of the voltage; a thickness dependence rests on one device each.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5; C-005
- **Would settle it:** Normalized Ks on repeated devices measured at one frequency and power.
- **Summary:** Presence has an effect; the thickness dependence is not isolated.

### D-06: Systematic thickness dependence

**Claim (verbatim).** "The temperature dependence of the spin pumping coefficient Ks varies systematically with the thickness of α-Fe2O3 layer" (p. 8, conclusion)

**Internal evidence.** Plotted low-temperature slopes fall in magnitude with thickness (1.77, 1.27, 0.84e-9 V/K). High-temperature slopes are not monotonic (2.7, 3.3, 2.7e-10; reference 7.2e-10), and Table 1 as printed gives 8.4e-10 for 100 nm. The 40 nm low slope has a 40% uncertainty. T* takes the value ~40 K for both 30 and 40 nm.

**Literature.** No outside source needed.

**Alternatives.** Device-to-device scatter is unmeasured.

**Standard practice.** Several thicknesses and repeats would be needed (P-5, P-7).

**Strongest reading.** The fitted low-temperature slope decreases across the three thicknesses; nothing else is clearly ordered.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Table 1
- **Would settle it:** Repeat devices with error bars and uniform drive conditions.
- **Summary:** Only one of the fitted quantities is ordered in thickness.

### D-07: 100 nm symmetric amplitude

**Claim (verbatim).** "For the Py/Pt reference, symmetric component reaches ~ 0.39 μV, while ~ 0.21 μV is obtained for the Py/α-Fe2O3(100 nm)/Pt heterostructure." (p. 6, Fig. 4)

**Internal evidence.** The Fig. 4b inset peaks at 0.21 µV, but Fig. 5d at 1.6 K shows 0.243 ± 0.003 µV. For 0 nm the two agree (0.40 and 0.395 µV).

**Literature.** No outside source needed.

**Alternatives.** The two could come from different runs or fits, which is not said.

**Standard practice.** One value per quantity (P-4).

**Strongest reading.** The 100 nm amplitude at 1.6 K is 0.21–0.24 µV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, Fig. 5d
- **Would settle it:** Say which fit gives which value.
- **Summary:** Fig. 4b and Fig. 5d disagree by about 15%.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
