# Group E: Thermal engineering (device B)

### E-01: Step height

**Check.** Methods A, the Fig. 5 caption, Fig. S2 and S9 give 360 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S2; Methods A; Fig. 5 caption
- **Would settle it:** Correct the number.
- **Summary:** AFM, methods and captions give 360 nm.

### E-02: Expected conductance contrast from oxide porosity

**Claim (verbatim).** "Because e-beam evaporated SiO2 is more porous and amorphous than thermally grown oxide, we expect GTaIrTe4 -thermal SiO2 ≫ GTaIrTe4 -evaporated SiO2" (Sec. E, p. 10)

**Internal evidence.** Table S2 sets G on evaporated oxide to 7.37e4, one hundredth of the thermal-oxide value, which SI S5 calls an estimate. Both oxides are amorphous.

**Literature.** Hopkins et al. [41] concerns Al/Si interfaces, roughness and native oxide (abstract) [C-013]. Kimling et al. [49], cited in Table S2, reports conductances of order 10^8 W/(m² K) for interfaces with amorphous SiO2 (abstract) [C-014]. The thermal-oxide value is taken from work on monolayer WSe2 [C-015]. SI S5 states that the hundredfold figure is an estimate and cites [42], which reports a spread of literature values for MoS2 on SiO2 (E-06).

**Alternatives.** Lower effective conductance on the step could come from poor mechanical contact on a rough or shadowed surface; this was not measured.

**Standard practice.** P-14.

**Strongest reading.** The step region may sink heat less well; by how much is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S2; C-013; C-014
- **Would settle it:** Thermoreflectance or calibrated Raman thermometry on and off the step.
- **Summary:** The sources cited on p. 10 and in Table S2, read as abstracts, do not concern evaporated SiO2; the hundredfold contrast is an estimate, not a measurement.

### E-03: Raman confirms thermal confinement

**Check.** A 4 mW line scan damaged only the step side. That indicates higher temperature there under this excitation; it does not isolate the interface conductance from oxide conductivity or adhesion. Whether the photocurrent maps preceded the damage is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10, SI S8
- **Would settle it:** Anti-Stokes or peak-shift thermometry at low power.
- **Summary:** Burning on the step side only indicates hotter local conditions, but is a single qualitative damage event with no temperature or conductance value.

### E-04: Visible absorption unaffected by step

**Check.** The two curves coincide, as expected when little light reaches the substrate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5E
- **Summary:** A 200 nm metallic film is optically thick at these wavelengths.

### E-05: Enhancement caused by reduced heat dissipation

**Claim (verbatim).** "Our modeling and characterization predicts that this enhancement arises from reduced heat dissipation: lower TBC in the gap and across the evaporated SiO2 step area produces greater local heating and thus stronger PTE response." (Sec. E, p. 10)

**Internal evidence.** The model localizes current on the step when G is reduced a hundredfold. Raman damage (E-03) points to hotter conditions. The enhancement factor is not quantified in data or model.

**Literature.** No outside source verified supports the assumed contrast (E-02).

**Alternatives.** Strain at the step changing S (E-07); doping or charge from evaporated oxide changing S or σ; position relative to contacts; the extra 360 nm of oxide under the step, which hinders heat flow whatever the boundary conductance is. Strain was probed on a different flake; doping not at all.

**Standard practice.** P-5, P-14: a flat-substrate control on evaporated oxide without a step would separate these.

**Strongest reading.** Reduced heat sinking is a likely contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5H, S10, S11
- **Would settle it:** Same flake geometry on flat evaporated oxide and across a step of thermal oxide.
- **Summary:** Heat confinement is plausible and indicated by the Raman damage, but the model assumes the contrast and other step effects are not excluded.

### E-06: Two-order reduction consistent with literature

**Check.** The preprint of [42] measures CVD MoS2 monolayers and states that values for exfoliated flakes range 0.44-50 MW/(m² K) [C-012]. That spread mixes samples and techniques.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-012
- **Would settle it:** Cite a controlled comparison.
- **Summary:** Ref. [42] quotes a wide spread of literature values for MoS2 on SiO2 across techniques, not a controlled reduction caused by interface quality.

### E-07: Minimal strain on the step

**Check.** Fig. S11C shows dips at the two transitions, largest on the 194.6 cm-1 mode (about 195.1 to 194.1). The SI limits the strain to the transition regions and notes the calibration is from WTe2. The flat on-step region returns to baseline, so the paper's reading of little strain holds on the flat step; the transitions are not strain-free, and device B itself was not mapped.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S11, SI S9
- **Would settle it:** Strain map of device B.
- **Summary:** Peaks shift by 0.25 to about 0.9 cm-1 at the step edges, which the SI itself equates to 1-4 % strain in WTe2, on a different flake.

### E-08: LWIR simulation replicates device B

**Check.** In Fig. 5K the negative lobe reaches about −2 nA against +3 nA; in Fig. 5L it is roughly −0.2 to −0.3 against +1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5K-L
- **Would settle it:** Quantitative line cuts of data and model.
- **Summary:** Lobe positions and signs agree, but the simulated negative lobe is far weaker than the measured one.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
