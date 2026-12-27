# Phase 3: Group F, Quantities, cross-device and general claims

### F-01: Efficiencies derived from the fit

**Claim (verbatim).** "The global fit also gives access to the product 𝜂𝑠𝑒𝑝 · 𝑎, and from it the differential EQE and IQE and the charge-collection efficiency 𝜂𝑐𝑜𝑙"

**Internal evidence.** Table S1 arithmetic is consistent: ηcol = Rrec/(Rrec+RS+Rtr) gives 71.9, 14.6, ≈51 %; EQE = a·ηsep·ηcol gives 51.0, 4.9 % (recomputed; third device 36.1 % implies 49.5 %, as tabulated). But ηsep is 34.7 % for a cell with Jsc 24.1 mA cm⁻², above the 23.5 of the cell with 74 %. The UV-vis absorptance (96, 96, 93 ± 1 %) is not described and is high for light that must pass glass and ITO. Uncertainties appear to be fit errors only; photon-flux calibration is not propagated.

**Literature.** The relations are cited to ref. 24 [C-001] (abstract only).

**Alternatives.** A photon-flux calibration error or an inaccurate a would rescale ηsep; a strongly voltage-dependent separation could give a low value at Voc. Nothing in the paper tests these.

**Standard practice.** Calibration and absorptance description with propagated uncertainty (P-2, P-3).

**Strongest reading.** The fit returns the product a·ηsep as defined by the circuit, given the flux calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Experimental Section
- **Would settle it:** Compare with EQE measured at Voc under the same light bias.
- **Summary:** Arithmetic holds; physical values are unvalidated.

### F-02: High-frequency arcs are recombination-type

**Check.** All three show the arc in IMVS and non-inverted in IMPS (Figs 2-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen directly in all three devices.

### F-03: IMVS matches IS; IMPS shifted modestly

**Check.** Devices 1 and 2 agree (5 against 4 Hz). In device 3 IMVS is at 398 Hz against IS 251 Hz although the circuit makes them identical (recomputed 267 Hz); IMPS is at 158 Hz. IMPS shifts are factors of 1.5 to 2.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 2-4
- **Would settle it:** Quote frequency uncertainties from fits.
- **Summary:** Coincidence holds to within a factor of 1.6, not exactly.

### F-04: One circuit per device fits all three

**Claim (verbatim).** "For each device, a simple equivalent circuit that explicitly includes the photogenerated current fits the three techniques simultaneously."

**Internal evidence.** Figs 2-4 show one parameter set per device following all three spectra, including inverted arcs. Deviations: IMPS high-frequency amplitude about 9-10 % high in Figs 2d and 4d; the low-frequency IMPS shift in Fig. 4d is not fitted (stated). No residuals.

**Literature.** Ref. 24 [C-001].

**Alternatives.** Other circuits might fit as well (A-04).

**Standard practice.** Goodness-of-fit measures (P-6).

**Strongest reading.** As written, with agreement of about 10 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs 2-4; Table S1
- **Summary:** The plotted fits follow the three spectra.

### F-05: The ambiguity is resolved

**Claim (verbatim).** "combining IS with IMVS and IMPS resolves the ambiguity in interpreting impedance spectra and clarifies the functional roles of electronic and ionic processes in PSCs."

**Internal evidence.** The three devices show the method separating a series-path process (D-02) from parallel ones. It does not separate accumulation from suppressed recombination (p. 14), nor establish location or microscopic nature (p. 21). One device per response type, one intensity each.

**Literature.** Ref. 29 [C-004] used all three techniques on perovskite cells and ref. 28 [C-005] used IS and IMPS; Pockett et al. [C-007], not cited, measured all three in 2015 (IMPS at short circuit).

**Alternatives.** Within distributed or multi-node circuits a transport limitation can also appear in IMVS; not examined (A-03).

**Standard practice.** Replicates and competing circuits (P-9, P-11).

**Strongest reading.** In these three devices, the joint data decide whether each resolved arc is a series-path element or acts on the internal node, within a lumped circuit. The paper states these limits itself (§2.1 p. 11: transport-type means the series path; §3 p. 21: functional role only, not microscopic nature), but the abstract ("resolves the ambiguity") and §4 p. 22 ("uniquely assigning processes") go beyond that limit, so the headline has to be narrowed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1 p. 11; §2.2 p. 14; §3
- **Would settle it:** Apply to replicate devices and to a system with independently known transport limitation.
- **Summary:** Resolves series against parallel placement, not all the ambiguity of IS.

### F-06: Independent of the model

**Claim (verbatim).** "Adding IMPS and IMVS data clarifies this ambiguity independently of the model."

**Internal evidence.** Asserted. The classification is read off the circuits of Fig. 1g,h; the raw signature (no IMVS arc, inverted IMPS arc) needs a model to become "transport".

**Literature.** None cited.

**Alternatives.** Drift-diffusion or distributed models might assign the same signatures differently; not tested.

**Standard practice.** A second model class would test it (P-11).

**Strongest reading.** The extra data constrain any model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, p. 21
- **Would settle it:** Show the same assignment from a drift-diffusion simulation with a contact barrier.
- **Summary:** The data add constraints; assignment still uses a model.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
