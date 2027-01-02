# Group E

### E-01: Straight interface

**Check.** Fig. 5a shows a straight boundary over about 600 nm (50 nm scale bar), with adsorbates along it. Fig. S13 was not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The boundary is visible in the topograph.

### E-02: Chemistry from topography

**Claim (verbatim).** "The abrupt topographic transition across the interface indicates an abrupt chemical transition" (p. 3)

**Internal evidence.** Fig. 5a, 5b show a height-contrast step; no chemical contrast is measured by STM.

**Literature.** Refs. 22 and 23 concern WSe2-MoS2 [C-007, abstract; C-008, record only].

**Alternatives.** A height step can come from strain, adsorbates, a fold, a thickness or substrate-coupling change, or electronic contrast.

**Standard practice.** Chemically sensitive measurement at the same junction (P-6).

**Strongest reading.** The two sides differ in apparent height across a narrow boundary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Atomic-resolution STM through the junction, or STEM of the same boundary.
- **Summary:** Apparent height does not establish how abrupt the chemistry is.

### E-03: STM imaging of seamless boundaries

**Claim (verbatim).** "scanning tunneling microscopy and spectroscopy (STM and STS) enable direct imaging of the seamless boundaries in Mo(W)Te2 lateral heterostructures" (Abstract; Fig. 5b)

**Internal evidence.** The text says Fig. 5b "reveals seamless stitching of the two lattices". Fig. 5b (about 80 nm wide) shows smooth shading with no atomic corrugation, and the dashed guide line covers the junction. Atomic lattices appear only in Fig. 5c, as two separate images of the sides, each about 5 nm wide, not through the junction.

**Literature.** None needed.

**Alternatives.** A boundary with dislocations, a narrow gap filled by adsorbate, or a grain boundary would look the same at this sampling.

**Standard practice.** An atomically resolved image that contains the junction (P-8, P-10).

**Strongest reading.** STM images a long, straight boundary between two regions of different contrast.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b, 5c
- **Would settle it:** An atomic-resolution topograph spanning the boundary, unprocessed.
- **Summary:** STM shows a straight boundary; no image shows the lattices joined.

### E-04: 1T' lattice and chain direction

**Check.** Fig. 5c shows stripe lattices with rectangular FFTs. From the WTe2 panel the periods are about 0.64 nm across the stripes and 0.32 nm along them, consistent with 1T' chains running vertically, along the interface direction of Fig. 5b if the frames share orientation. The axes are labelled a across and b along the chains. The opened studies [C-003, C-006] put a along the chains; both settings are in use (recollection), so this is not an error, but the paper could state which it uses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** Periodicities fit a 1T' lattice with chains along one axis.

### E-05: Spectral differences

**Check.** Fig. 5d shows similar curves with peaks at about -0.62, 0.42, 1.15 V (MoTe2 side) and -0.66, 0.50 V (WTe2 side). No number of spectra or spread is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Summary:** The measured curves are similar with small peak differences.

### E-06: Agreement with calculated DOS

**Claim (verbatim).** "which agrees well with the calculated DOS of monolayer MoTe2 and WTe2 reported in previous studies [24,25]" (p. 3)

**Internal evidence.** No calculated curve is shown, no peak energies are compared, and no tolerance is given. Fig. 5d is flat and near zero from about -0.45 to -0.1 V.

**Literature.** Ref. 25 is an STM study of step edges on bulk WTe2; its supplement gives a calculated monolayer WTe2 DOS with finite DOS near E_F, and its measured bulk terrace has finite dI/dV at all energies [C-003]. It gives nothing for MoTe2. Ref. 24 (abstract only) reports MBE monolayers and calls 1T'-MoTe2 semimetallic [C-004]. Published monolayer WTe2 STS (on bilayer graphene) has a gap of about 55 meV; on a wide bias scale (its Fig. 4a) conductance is low from about -0.4 to +0.3 eV, rises steeply below about -0.5 eV and peaks near +0.5 eV [C-005], much like the WTe2 curve in Fig. 5d. The calculated monolayer WTe2 DOS of ref. 25 has a feature near +0.4 eV but finite weight at E_F [C-003].

**Alternatives.** Agreement of a few broad peaks can be chance; a setpoint-dependent linear-scale spectrum can hide small DOS near E_F; residue between layer and Au would change the spectra.

**Standard practice.** Overlay with calculation and with published monolayer spectra, on a low-bias scale with set point stated (P-12).

**Strongest reading.** The broad features of the WTe2 curve resemble a published experimental monolayer spectrum; no comparison with calculation is made, and nothing opened gives one for MoTe2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; C-003; C-005
- **Would settle it:** Low-bias spectra with stated set point, plotted with calculated monolayer DOS for both materials.
- **Summary:** Agreement is asserted without any comparison shown.

### E-07: No substrate effect

**Claim (verbatim).** "suggesting that the Au (111) substrate does not obscure the intrinsic electronic states" (p. 3)

**Internal evidence.** Inferred from E-06. Read with the literature, the WTe2 curve of Fig. 5d has the broad features of monolayer WTe2 measured on bilayer graphene [C-005]: low conductance around E_F, a steep rise below -0.5 V and a peak near +0.5 V. No spectra on another substrate, and none of bare Au to verify the tip.

**Literature.** Au(111) is a metal that can hybridize with and dope a monolayer; the opened STS studies did not use transferred layers on Au [C-003, C-005].

**Alternatives.** Doping, hybridization, strain or transfer residue could shift or broaden states while leaving a similar-looking curve.

**Standard practice.** Reference spectra and a second substrate (P-6, P-12).

**Strongest reading.** On Au(111), broad WTe2 spectral features resembling those of monolayer WTe2 survive. Low-energy states are not tested, and nothing comparable was checked for MoTe2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 5d; C-005
- **Would settle it:** Spectra of the same materials on an inert substrate, or a quantitative comparison with calculation including Au.
- **Summary:** Broad WTe2 features match published monolayer spectra; low-energy states and MoTe2 are not tested.

### E-08: Band bending at the interface

**Claim (verbatim).** "the interfacial STS spectra exhibit a dip-like feature near the WTe2 side, which can be attributed to band bending driven by interfacial charge redistribution" (p. 3)

**Internal evidence.** In Fig. 5d the change extends from the boundary (30 nm) to about 50 nm. In Fig. 5b a raised, brighter strip lies on the WTe2 side over much the same range.

**Literature.** No source cited.

**Alternatives.** The raised strip (strain, decoupling from Au, trapped residue or an extra layer) would change the spectra without interfacial charge. Electrostatics: a line charge at height d above a metal gives a potential proportional to ln(1 + 4d^2/x^2); for d = 0.3-0.5 nm (assumed) it falls to about 1% of its 1 nm value by x = 10 nm. Bending over 10-20 nm is therefore hard to obtain on Au(111).

**Standard practice.** Height-resolved spectra at several junctions and a model of screening (P-6).

**Strongest reading.** Spectra within about 20 nm of the boundary on the WTe2 side differ from those farther away.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, 5d
- **Would settle it:** Line spectra across a junction with no topographic feature, or on a second substrate.
- **Summary:** The mechanism is not tested and metallic screening argues against its length scale.

### E-09: Distinct real-space LDOS

**Claim (verbatim).** "while uncovering their distinct real-space distributions of the local density of states" (Abstract; Fig. 5e)

**Internal evidence.** Fig. 5e: at +0.5 V the WTe2 side is bright and the MoTe2 side mostly dark; at -0.6 V the contrast tends to reverse. The maps are patchy and their processing is not described. Constant-current maps also carry set-point effects.

**Literature.** None needed.

**Alternatives.** Set-point height differences or the raised strip could add to the contrast; spectra in Fig. 5d independently differ between sides.

**Standard practice.** Describe processing and set point (P-7).

**Strongest reading.** dI/dV contrast differs between the two sides at the two biases shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, 5e
- **Summary:** The two sides show different dI/dV contrast at both biases.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: none
