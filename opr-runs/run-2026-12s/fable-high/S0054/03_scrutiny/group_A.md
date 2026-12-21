# Group A: Background and what the techniques can do

### A-01: Theory predicts space-charge layers at solid-state battery interfaces

**Check.** The cited paper [C-001] was read in full. It presents a first-principles model of the Li/LiPON/LixCoO2 system at open-circuit equilibrium and states that it "predicts interfacial potential drops driven by both electron transfer and Li+ space-charge layers". That is what the sentence says. The model leaves "the spatial width and microscopic structure of the interface" to future work, which matters for D-01 and D-02 but not for this sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited theory paper, read in full, predicts interfacial potential drops and Li+ space-charge layers in a solid-state battery.

### A-02: Earlier work on a capacitive-to-battery transition at nanoscale interfaces

**Check.** The abstract of [C-002] says it gives "theoretical support for a mass storage anomaly proposed for nanocomposites in the context of lithium batteries which forms the transition between an electrostatic capacitive mechanism and an electrode mechanism", from calculations on a Ti/Li2O model interface. The paper's sentence matches. The source is theory for a metal/Li2O nanocomposite, not a cathode/electrolyte interface; the sentence does not say otherwise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited abstract describes interfacial storage as a transition between capacitive and electrode mechanisms, as the paper says.

### A-03: Electron and X-ray methods cannot quantify lithium distributions

**Claim (verbatim).** "While methods utilizing electrons or X-rays provide valuable structural or chemical information, they do not allow for quantitative determination of lithium and its distribution, particularly in multilayer thin film structures." (p. 3)

**Internal evidence.** Asserted; no reference is attached.

**Literature.** The abstract of [C-008] reports operando STEM-EELS on an all-solid-state battery with a LiCoO2 cathode: "we succeeded in clearly observing the quantitative Li-ion distribution in the operando condition", with features resolved 10–20 nm from the LiCoO2/solid-electrolyte interface. That is a quantitative determination of lithium and its distribution by an electron method, near the same kind of interface. Only the abstract was read, but it settles the point: the statement as written, without qualification, is not right.

**Alternatives.** A narrower statement would hold: electron methods need thinned cross-sections and give relative rather than absolute areal densities, while NDP and ERDA work on the intact stack. The paper does not make that narrower statement.

**Standard practice.** A sentence that rules out other techniques normally cites the work it sets aside.

**Strongest reading.** Ion-beam and neutron methods give absolute Li depth profiles on intact multilayers without sample thinning; that advantage is real and is all the paper needs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** rewording to the advantage that is real (absolute, non-destructive profiling of the intact stack), with the operando electron-microscopy work cited.
- **Summary:** An operando STEM-EELS study reports quantitative Li distributions near a LiCoO2/electrolyte interface, so the blanket statement fails; no conclusion depends on it.

### A-04: NDP is sensitive to lithium, independent of chemical state, and absolute

**Check.** The abstracts of two of the five cited works were read. [C-011] reports "real-time quantification of Li transport using a nondestructive neutron method"; [C-006] reports that "NDP is a very efficient experimental tool for direct analysis of Li distribution in Li batteries". Both fit the sentence. Independence from chemical state follows from the method counting products of a nuclear reaction, which the paper states (p. 3). Refs. [9], [10] and [12] were not read beyond their records for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-011
- **Summary:** Two cited abstracts describe NDP as a quantitative, non-destructive lithium probe, consistent with the standard description given.

### A-05: ToF-ERDA gives quantitative multi-element profiles with nanometre-scale resolution

**Claim (verbatim).** "the ToF-ERDA technique (Time-of-Flight Elastic Recoil Detection Analysis) enables the acquisition of quantitative multi-element depth profiles with high sensitivity to lithium and nanometer-scale resolution [13–16]" (p. 3; Abstract 4)

**Internal evidence.** Fig. 2 shows multi-element profiles, lithium included, through the whole stack: that part is demonstrated. No depth resolution is stated for this sample, at the surface or at the LCO/LAGP interface. Fig. 2 bounds it. Digitized, the pristine Li falling edge (84 % to 16 % of peak) is about 1090 ×10^15 at/cm² wide and the rising edge about 670. With the paper's 450 nm for a stack spanning about 4800 ×10^15 at/cm², these are roughly 100 nm and 60 nm. They are upper limits on the resolution, since substrate roughness and intermixing also widen edges, but no feature narrower than several tens of nanometres is resolved at this interface.

**Literature.** Ref. [13] [C-003], abstract only, reports for thin-film batteries that "a depth resolution of 120 × 10^15 ions/cm2 could be achieved for Li by conventional TOF-ERDA" with light ions at grazing incidence, and 310 to 1030 ×10^15 atoms/cm² for the other methods compared. On the scale above, 120 ×10^15 at/cm² is about 11 nm. Ref. [15], on this set-up, could not be opened [C-013].

**Standard practice.** The resolution at the depth in question, from a sharp buried layer or a simulation (P-21). Neither is given.

**Strongest reading.** The set-up gives quantitative multi-element profiles, lithium included, through a 450 nm stack, with interface widths of 60–100 nm in this sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, edge widths of the pristine Li profile; C-003
- **Would settle it:** the Li depth resolution at the depth of the LCO/LAGP interface, from a simulation of this stack and geometry or from a sharp buried reference layer.
- **Summary:** Multi-element Li profiling is shown, but buried edges in Fig. 2 are 60–100 nm wide and ref. [13] reports about 120 ×10^15 at/cm² at best.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (C-02, D-02)
- Registry changes made in this phase: none
