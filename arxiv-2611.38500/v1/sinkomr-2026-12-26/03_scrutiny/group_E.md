# Group E: Kinetics

### E-01: fits with R2 > 99.99%

**Check.** R2 > 0.9999 over the range in Fig. 4c (ln falls by about 1 between 50 and 200 s) needs residual scatter near 0.003. The plotted points scatter by several hundredths about the line. Fit windows are not stated (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** the fit windows and residuals.
- **Summary:** The visible noise is incompatible with the quoted R2, at least for Fig. 4c.

### E-02: effective diffusion coefficient about 1e-4 cm2/s at 300 °C

**Claim (verbatim).** "The analysis reveals extremely high effective diffusion coefficients of 10-4 cm2/s" (p. 6)

**Internal evidence.** Fig. 4a: 2 × 10-5 to 1.2 × 10-4 cm2/s. Fig. 4b: slope about -2.8 × 10-3 s-1 (τ ≈ 360 s). The formula, the length L and the GITT timing are not stated. With τ = 4L²/(π²D) I infer L = 0.31-0.32 cm for panels b, c and d, consistent with a few-millimetre composite layer (my estimate 0.25 cm from 0.6 g in a 10 mm die). So the value is self-consistent if the relaxation is diffusion across the whole pellet. D scales as L². A rough chemical-capacitance estimate at 1.3 V needs σ ≈ 8 × 10-4 S/cm, below the measured β″ value, so it is not excluded.

**Literature.** For the Ag analogue (ref. 17) only the abstract was read; it reports very high chemical diffusion coefficients in RbAg4I5:graphite, a different system [C-007].

**Alternatives.** RC-type or thermal relaxation can also be exponential; no thickness-scaling test.

**Standard practice.** State L and the model; verify τ ∝ L² (P-7).

**Strongest reading.** Pellets relax on a few-hundred-second scale at 300 °C, corresponding to about 1e-4 cm2/s if L ≈ 3 mm is the diffusion length.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b
- **Would settle it:** relaxation times for two or three thicknesses.
- **Summary:** Plausible and internally consistent, but L, the formula and a length-scaling test are missing.

### E-03: about 1e-4 cm2/s at 25 °C

**Claim (verbatim).** "delivering 𝐷𝑒𝑓𝑓 ~10-4 cm2·s-1" (p. 8)

**Internal evidence.** Fig. 4c, d give 2.8 and 3.4 × 10-4, higher than at 300 °C, although ionic conductivity falls by more than an order of magnitude on cooling (Fig. S4-1). Estimate at 0.4 V: Fig. 2g gives Q ≈ 6.7 mAh/g and dlnQ/dE ≈ 2.8 V-1, so about 66 F per g graphite, or about 39 F/cm3 (20 wt% graphite, 2.9 g/cm3 assumed). A chemical D of 3.4 × 10-4 then needs an ambipolar conductivity of about 1.3 × 10-2 S/cm, at least 9 times the β″ ceramic's value at 100 °C (1.5 × 10-3), before dilution in the composite. Extrapolating the SPS points of Fig. S4-1 to 25 °C gives about 2 × 10-4 S/cm, some 70 times below the need; even the quoted 0.003 S/cm is about 4 times below it. This assumes Fig. 2g describes the pellet of Fig. 4d and that transport is ion-limited. OCV = 2.22 V (Fig. 4c) lies above the range of any 25 °C curve shown. The cell is not described.

**Literature.** None needed.

**Alternatives.** Electronic or interfacial RC relaxation; a much shorter or longer effective path; fast interfacial conduction far above the bulk ceramic, which is unmeasured.

**Standard practice.** Independent conductivity of the composite and L-scaling (P-9).

**Strongest reading.** A slow tail with τ of about 110-140 s is observed at 25 °C. Fast interfacial conduction, far above the bulk ceramic, would rescue the value; that is the paper's hypothesis, but no measurement shows it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, d, 2g, S4-1
- **Would settle it:** L-dependence of τ and the composite's ionic conductivity at 25 °C.
- **Summary:** The room-temperature value needs far more ionic conductivity than the paper measures, and the relaxation is not shown to be diffusion.

### E-04: faster than hard carbon by several orders

**Claim (verbatim).** "but the redistribution rate is faster by several orders of magnitude" (abstract)

**Internal evidence.** p. 6 says 4-6 orders, with refs. 20, 21. Deff is a chemical coefficient of a composite; no like-for-like hard carbon is measured. At 300 °C Fig. 4a gives 2 × 10-5 to 1.2 × 10-4 cm2/s.

**Literature.** Ref. 20 is a muon-spin estimate of the self-diffusion coefficient of Na+ in hard carbon, 2.5 × 10-11 cm2/s at 300 K [C-003]. A chemical coefficient differs from it by a thermodynamic factor. Ref. 21 could not be opened [C-005].

**Alternatives.** The 25 °C value is not established (E-03), and the 300 °C value assumes a diffusion length of about 3 mm (E-02).

**Standard practice.** Compare the same quantity at the same temperature and geometry (P-16).

**Strongest reading.** If the 300 °C value holds, the gap to the hard-carbon figure is more than five orders, so a thermodynamic factor of even 100 leaves several orders. The room-temperature comparison, and the figure of 4-6 orders as a like-for-like ratio, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4; C-003
- **Would settle it:** hard-carbon pellets measured by the same GITT protocol.
- **Summary:** A large gap is plausible at 300 °C if E-02 holds; unlike quantities are compared and the room-temperature case is not shown.

### E-05: supercapacitive contribution can be ignored

**Check.** Asserted by analogy and from poor c-axis transport (refs. 19, 22, not opened). The samples are polycrystalline with many interface orientations, and alignment is not quantified; "may apply" is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 7
- **Would settle it:** separation of double-layer and ambipolar terms by impedance.
- **Summary:** Offered as a possibility with no measurement.

### E-06: permeation gives a compatible bound

**Claim (verbatim).** "leading only to a lower bound for 𝐷𝑒𝑓𝑓 which is however compatible with the GITT measurements" (p. 7)

**Internal evidence.** Fig. S4-6a reads 0.015 and 0.007 mV from the first point (reversed wiring), with no transient. No bound value or calculation is given. p. 8 calls the same result an "upper limit". The temperature run (S4-6b) shows -0.1 to +0.09 V, not discussed beyond thermalisation.

**Literature.** None needed.

**Alternatives.** A short circuit, Na creeping round the pellet edge, or an electronically shunted separator also give zero volts. Reversing the wires (Fig. S4-6a) checks instrument offset, not these. No control with a non-permeable pellet.

**Standard practice.** A resolved time-lag transient and a blocking control (P-8).

**Strongest reading.** If zero volts reflects Na having crossed about 3 mm within the 20 min assembly time, D is at least about 1e-4; that premise is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4-6, pp. 7-8
- **Would settle it:** a permeation transient, with a control pellet lacking β″ or graphite.
- **Summary:** A flat near-zero voltage with no control cannot distinguish permeation from a short.

### E-07: whiskers show interfacial transport

**Claim (verbatim).** "display two-dimensional extrusions of oxidized Na (Na2O or Na2CO3) coming out from the interfaces between the two phases (Fig. 3d, e)" (p. 7)

**Internal evidence.** The images show needle- and slab-like objects on a porous surface; some appear to root on alumina grains or holes. No EDS or other identification. The text ties them to permeation studies, the caption to 2 min contact with Na.

**Literature.** None needed.

**Alternatives.** Transport through pores; surface diffusion of Na around the pellet; growth on defects.

**Standard practice.** Composition mapping and a count of root sites (P-10).

**Strongest reading.** Reactive deposits, plausibly Na-derived, appear on the far face.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e
- **Would settle it:** EDS/EELS identification and statistics of nucleation sites.
- **Summary:** Neither the composition nor the interfacial origin of the whiskers is shown.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-06
- Registry changes made in this phase: none
