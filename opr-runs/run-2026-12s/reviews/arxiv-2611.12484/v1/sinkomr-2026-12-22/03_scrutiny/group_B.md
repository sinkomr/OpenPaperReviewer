# Group B: Low-bias transport and barrier extraction

### B-01: Low-bias J–V of three devices

**Check.** At ±2 V, J is about 4e3–5e3, 5e4–8e4 and 1.7e5–1.8e5 A/m² for A, B, C (read ±15%). Absolute current also rises as W falls (A ≈0.1 µA, B ≈0.7–1.0 µA, C ≈1.2 µA), so the result does not come from the normalisation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2a shows both features for these three devices.

### B-02: Non-scaling current and barriers

**Claim (verbatim).** "This implies that the current I = JAcontact does not scale with the contact area, indicating the possible presence of different Schottky barriers in each device at the same bias." (p. 2)

**Internal evidence.** The current indeed does not scale with L×W; it falls as W grows.

**Checks on alternatives, literature and practice.** In a lateral top-contact device current enters over roughly the transfer length from the channel-side edge, times W. A published value for undoped contacts is 590 nm [C-004], far below L = 5.1 µm, so footprint area is not the relevant variable and J here is not a physical current density. With injection ∝ W, I/W still differs by about 40 times (A to C), so something other than geometry differs: local thickness, metal–flake overlap, residue, channel doping, or barriers. The paper's word 'possible' hedges, but later sections treat barriers as the cause.

**Standard practice.** Checklist P-3, P-8, P-9.

**Reply from the paper.** p. 2 says only 'possible presence' of different barriers, and the non-scaling survives normalisation by W. The sentence stands once J is read as footprint-normalised and other causes are noted.

**Strongest reading.** Current per unit width differs strongly between the three devices; the cause is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a,c, Fig. 2a; C-004
- **Would settle it:** Transfer-length-method structures or four-probe measurements on the same flake.
- **Summary:** The current does not scale, but L×W is not the injection area and barriers are one of several causes.

### B-03: Contacts dominate transport

**Claim (verbatim).** "It is reasonable to expect that in this type of configuration the J − VDS is mostly determined by the conduction at the M oS2 -metal interface." (p. 2)

**Internal evidence.** No four-probe, transfer-length or channel-length series is shown. A 1.5 µm channel is in series with two contacts.

**Checks on alternatives, literature and practice.** The paper's own band calculation puts the channel conduction band about 0.11 eV above E_F, so thermally activated channel conduction is comparable to the fitted barriers (63–208 meV). Two-contact devices are commonly modelled as two back-to-back junctions with a series resistance [C-003].

**Reply from the paper.** d is equal on all devices (p. 2) yet I/W differs about 40 times (Fig. 2a), so a uniform channel cannot explain the differences. This does not exclude locally varying channel properties, or a large channel share in the more conductive devices.

**Standard practice.** Checklist P-3, P-8.

**Strongest reading.** Contacts may dominate; this is assumed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 3c; C-003
- **Would settle it:** Four-probe or transfer-length measurements against temperature.
- **Summary:** No measurement separates contact from channel resistance.

### B-04: Thermionic-emission model

**Claim (verbatim).** "At high temperatures, we can disregard the tunneling mechanisms [33, 34]. Therefore, to determine the Schottky barrier height we assume the thermionic emission conduction model" (p. 2, Eqs. 2–3)

**Internal evidence.** Eq. 2 as printed gives exp(+qΦB/kT) and Eq. 3 a positive coefficient of qΦB; the fitted slopes are negative, so these are sign errors in the printed equations.

**Checks on alternatives, literature and practice.** Order of magnitude (calculation): with A* = 1.2e6 × 0.45 = 5.4e5 A m⁻² K⁻² (assumed m* = 0.45 m0), J = A*T²exp(−Φ/kT) at 280 K is 8e6 to 3e9 A/m² for the fitted barriers, 2e3 to 6e4 times the measured J at 2 V. Using a 0.6 µm injection length instead of 5.1 µm reduces the gap only 8.5 times. Alternatives not excluded: channel or series resistance, hopping or trap-limited conduction, thermionic-field emission. [33], [34] concern other heterostructures by their titles and were not read. Fitted prefactors in thin-film contacts can depart from theory, but no intercept is reported to show it; the two-dimensional form of the law (T^3/2) is not discussed. Two back-to-back junctions are treated as one [C-003].

**Standard practice.** Checklist P-3, P-4, P-8.

**Strongest reading.** An Arrhenius activation energy can be fitted to J(T).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2, 3, Fig. 2a,c; C-003; C-004
- **Would settle it:** A model of two junctions plus channel fitted to full J–V–T data, with a prefactor check.
- **Summary:** The model's applicability is assumed, and its prefactor disagrees with the data by orders of magnitude.

### B-05: Device B barrier, negative bias

**Claim (verbatim).** "In this case, i.e. for Device B and negative voltage bias, the obtained value for qΦB is 63.6 meV." (p. 3, Fig. 2c)

**Internal evidence.** From Fig. 2c slopes, activation energies are about 52 meV at 0.2 V and 35 meV at 2 V; a linear √V extrapolation gives 60–68 meV, consistent with 63.6.

**Checks on alternatives, literature and practice.** Fig. 2c starts at 270 K although Fig. 2b has a 280 K curve. At −2 V that point is ln(J/T²) = −0.41, about 0.74 above the fitted line (a factor of 2). The omission is not stated. Lowest-bias points at low T deviate from the lines; Fig. 2b shows the current zero shifted to about −0.3 V at 100 K. Uncertainty quoted only from the fit.

**Standard practice.** Checklist P-2, P-4.

**Strongest reading.** A zero-field activation energy near 60 meV for 100–270 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** State the fit windows and show the fit with all temperatures.
- **Summary:** The fit output is reproducible as an activation energy, with the 280 K point left out.

### B-06: Range of barrier heights

**Claim (verbatim).** "We report different SBHs from 60 meV up to 208 meV in the same M oS2 flake" (Abstract; p. 3, Fig. 3)

**Internal evidence.** Fig. 3 shows fitted values from 63 to 208.5 meV.

**Checks on alternatives, literature and practice.** Test (calculation, assuming similar prefactors for the two polarities of one device): J(−)/J(+) at 280 K should be exp(−ΔΦ/kT). For A it predicts 0.04, observed about 0.8; for B it predicts 6.6 (lower barrier at negative bias), observed about 0.7, the opposite sense. Between devices at negative bias B and C have equal barriers but J differs 3 times. The test uses 2 V data, where field lowering (about 13–22 meV) applies to both polarities. Different prefactors of 1–2 orders would be needed, which the paper neither reports nor explains. The errors (±6 meV for one point, others invisible) exclude model uncertainty.

**Standard practice.** Checklist P-2, P-5, P-8.

**Strongest reading.** Arrhenius analysis of three devices on one flake returns effective energies of 63–208 meV; they are not established as contact barrier heights.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3a,b; C-003
- **Would settle it:** Report the intercept prefactors and fit both junctions consistently; verify with a second method.
- **Summary:** The fitted energies differ, but they do not behave as the barriers that limit the current.

### B-07: Barrier versus contact area

**Claim (verbatim).** "In both cases, the SBH tends to increase with contact area." (p. 3, Fig. 3a,b)

**Internal evidence.** At positive bias the three values rise monotonically; at negative bias B (63.6) and C (63) coincide and only A is high.

**Checks on alternatives, literature and practice.** Area varies only through W, with one device each, at different positions on the flake (one at the array edge). Position, thickness and residue are confounded with size. Five devices were measured; data for three are shown. No mechanism by which a barrier height depends on lateral electrode width is given; the paper itself allows inhomogeneity.

**Standard practice.** Checklist P-3, P-7.

**Strongest reading.** In these three devices the fitted energy does not decrease with W.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3a,b
- **Would settle it:** Several devices per width, at randomised positions, on more than one flake.
- **Summary:** One device per size; at negative bias two of three are equal.

### B-08: Reported fitted values

**Claim (verbatim).** "For VDS < 0V SBH is around 63 meV for the smaller devices and more than a factor of two larger for device A. In contrast, for VDS > 0V SBH increases continuously from 68.7 meV up to 128.4 meV" (p. 3, Fig. 3)

**Internal evidence.** The values agree with the plotted points (208.5/63 = 3.3).

**Standard practice.** Checklist P-6.

**Strongest reading.** The quoted numbers are the fit outputs plotted in Fig. 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** The text matches Fig. 3; physical meaning is judged under B-06.

### B-09: Error bars from fitting

**Claim (verbatim).** "The error bars are estimated from the fitting process described in the supplementary material. In all cases, except for Device A for negative bias, the error bar is indistinguishable." (Fig. 3 caption)

**Internal evidence.** Fig. 3 matches the description. How errors were obtained and propagated cannot be checked.

**Standard practice.** Checklist P-2.

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption
- **Would settle it:** The supplementary fit description.
- **Summary:** The fit procedure is in the missing supplement.

### B-10: SPCM agreement

**Claim (verbatim).** "Scanning Photocurrent Microscopy (SPCM) studies in the same flake are in agreement with a Schottky diode-like behavior (see Fig. S7)." (p. 3)

**Internal evidence.** No SPCM data appear in the main text.

**Standard practice.** Checklist P-3.

**Strongest reading.** Not evaluable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Fig. S7 with bias dependence.
- **Summary:** Fig. S7 was not supplied.

### B-11: Below the ideal Ti/MoS2 value

**Check.** 63–208 meV are below 413 meV. Pinning near the MoS2 conduction band, with low contact barriers, is established [C-006]; the text on p. 3 lists it, though the conclusion's list of causes omits it. The comparison holds for the effective energies, whatever their exact meaning (B-06).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-006
- **Summary:** All fitted values are well below 413 meV, as expected with Fermi-level pinning.

### B-12: Band calculation

**Claim (verbatim).** "As expected, the conduction band of the device with the highest current density is the closest to the Fermi level at the interface with the metal." (p. 3, Fig. 3c)

**Internal evidence.** The curves end at the fitted barriers (boundary inputs), so the ordering at the interface restates Fig. 3a,b. Parameters are in Fig. S8, not supplied. The calculation is at equilibrium.

**Standard practice.** Checklist P-4.

**Strongest reading.** The sketch illustrates the fitted values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Predict currents from the calculated profile and compare.
- **Summary:** The band edges at the contacts are the fitted values fed in, so this is not an independent test.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07, B-11
- Registry changes made in this phase: none
