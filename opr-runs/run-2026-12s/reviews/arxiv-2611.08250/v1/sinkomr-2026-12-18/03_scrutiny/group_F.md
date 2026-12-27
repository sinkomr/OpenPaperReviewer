# Group F: Use and significance

### F-01: A practical means of reconstructing inaccessible growth conditions

**Claim (verbatim).** "The experimentally constrained model therefore provides a practical means of reconstructing otherwise inaccessible growth conditions and a basis for optimisation of sapphire-confined floating-zone growth of incongruently melting alloys." (Abstract; Sec. 5)

**Internal evidence.** What the paper has: one growth, one composition profile, a model fitted to it with about ten adjustable numbers (C-02), and a reconstruction of h_w(z_s), v_s(z_s) (Fig. 6). What it lacks: a check of the reconstructed quantities (D-06, E-01), parameter uncertainties or a sensitivity analysis (P-3, P-29), a second growth to which the model is applied, and any prediction made before an experiment. "Therefore" refers back to the model's reproduction of the profile and the EBSD check, both of which are calibration or weakly discriminating. The Discussion itself calls the model "simplified" and "used diagnostically" (Sec. 4, p. 8) and says K* "necessarily represent the remaining unresolved segregation physics".

**Alternatives.** The reconstruction is one of a family of parameter sets that reproduce the profile; the paper searched manually, not for the extent of the family.

**Standard practice.** A model offered as a tool for reconstruction or optimisation is shown to work on a second case, or to predict, with uncertainty on its outputs (P-28).

**Strongest reading.** The model gives a plausible, physically motivated reconstruction of the zone history of one growth, consistent with its composition profile. How well it reconstructs the real conditions, or how it would guide an optimisation, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06, E-01
- **Basis:** paper: Sec. 3.3; Sec. 3.4; Sec. 4, p. 8; App. A.7; Fig. 6
- **Would settle it:** the model applied to a second growth with the same fixed parameters (only the geometry and power setting changed) and the outcome compared with its composition profile, plus a sensitivity analysis with uncertainties on h_w and v_s.
- **Summary:** a calibrated one-growth reconstruction with no axial validation or sensitivity analysis is not yet a practical means of reconstruction.

### F-02: A method for growth optimisation

**Claim (verbatim).** "In its present form, the model provides a method for growth optimisation, enabling the possibility of testing parameters such as relative lamp power, translation speed, crystal diameter, seed crystal and feed-rod lengths, and external heat sinks prior to time- and material-consuming growth experiments." (Sec. 4, p. 9)

**Internal evidence.** Asserted. The model uses an absorbed power that is a fitted number (65 W), a feed composition that is a fitted number, and K* that are read from the tail of the run's own profile. The inputs that would change under optimisation (lamp power, diameter, heat sinks) are not linked to the model: lamp power does not enter, only absorbed power does, and the sapphire tube is absent, so changing the diameter changes the tube coupling that is not modelled. Fluid flow, which sets K* in practice, is not modelled (p. 8). No prediction of a new growth was tested.

**Standard practice.** Show that the model predicts an outcome for a second set of parameters (P-28, P-29).

**Strongest reading.** The model could in principle be used for rough trends in zone height with rod length and power. That it can optimise a growth is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Sec. 4, p. 9; Table 2; App. A.7
- **Would settle it:** a predicted and then measured composition profile for a second growth made with a different translation speed or length.
- **Summary:** a model whose power, feed composition and K* are fitted to one run is not shown to predict a changed one.

### F-03: Readily adaptable to other configurations

**Claim (verbatim).** "the generic heat-input formulation makes it readily adaptable to other crucible-confined zone-melting configurations" (Sec. 4, p. 9)

**Check.** Asserted. The heat input is a Gaussian line source with fitted power and width; adapting it needs a new calibration to each furnace. The paper offers the template (to be placed on Zenodo, not yet available).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, p. 9; Data availability
- **Would settle it:** the template applied to another furnace.
- **Summary:** adaptability is asserted; the template was not available to check.

### F-04: A practical basis for reducing trial and error

**Claim (verbatim).** "the model provides a practical basis for reducing trial-and-error optimisation, limiting material losses, and improving the efficiency and reproducibility of crystal growth" (Sec. 5, p. 10)

**Check.** It rests on F-01 and F-02. No growth was made with the help of the model, no material saving is quantified and reproducibility is not measured (A-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Sec. 5, p. 10
- **Would settle it:** a model-guided second growth, with its outcome compared with the unguided one.
- **Summary:** the efficiency and reproducibility benefits follow from F-02 and are not measured.

### F-05: Higher rates push K* towards unity

**Check.** This is the textbook boundary-layer behaviour of effective segregation: with growing rate the effective coefficient approaches 1 (Burton, Prim and Slichter 1953, record checked only, not opened). The paper words it as an expectation. The claim in the same sentence that the apparent macroscopic segregation falls follows from it. No data of this paper bear on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** it is the standard expectation, stated as such; no source was opened.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
