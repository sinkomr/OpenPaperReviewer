# Group E: Framework, novelty and significance

### E-01: "We establish a transport framework"

**Claim (verbatim).** "we establish a transport framework by combining independently measured thermal and electrical conductivities with normalized and unnormalized transport figures of merit" (Abstract; p. 4)

**Internal evidence.** What exists: κ (SSTR) and σ (four-point probe) of six blanket PVD metal films measured independently (three new, three earlier), the product κσ with and without a normalization, a one-parameter model (B-01), and a series-stack calculation for Cu/Ta (C-03). Gaps: (1) κσ is not derived from a circuit criterion: RC delay scales with resistivity, self-heating with κ, EM with current density and temperature. Under WF (the authors' own premise) κσ = κ²/(L0T) = L0Tσ², so it reproduces the ranking by σ, or by κ, up to a constant; the product treats low σ and high κ as interchangeable, and the cited reviews of the field benchmark resistivity at line width, EM and adhesion. (2) The confining dimension is the film thickness only, not line width, height or sidewall liner. (3) The normalized panel is not bulk-normalized (B-06) and the model is not quantitatively validated (B-05). (4) No uncertainty is carried to κσ (A-03). (5) The liner model cannot be reproduced (C-03). (6) No code or table of data. "Independently measured" is correct for the new data: σ and κ were measured separately. Defence pass: the paper defines its framework as that combination (p. 4), not as a circuit model, and the claim is judged on that definition; what makes it Major is that the framework is neither validated (B-05) nor given uncertainties (A-03) nor tied to a device metric.

**Literature.** [C-002] and [C-003] define resistivity-, reliability- and thermal-based benchmarking criteria for the same candidate set.

**Alternatives.** None applicable.

**Standard practice.** A framework states what it predicts, the validity range, uncertainties, and is reproducible (P-13, P-14, P-30).

**Strongest reading.** The paper reports independently measured κ and σ of blanket films and compares their product with a simple size-effect model and a Cu/Ta stack calculation; a framework in the sense of a validated, reproducible selection method is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 2-4, Figs 2, 3, SI Eqs S1-S14; C-002; C-003
- **Would settle it:** a derivation linking κσ to a device-level metric plus a quantitative model-data comparison with uncertainties.
- **Summary:** Measured κ, σ and a κσ product are presented; the metric has no stated link to circuit performance, no uncertainty, and the model is not validated.

### E-02: Novelty of the framework

**Claim (verbatim).** "Although several alternative metals have been proposed, a quantitative framework for evaluating their transport performance under nanoscale confinement remains unavailable." (Abstract)

**Internal evidence.** Asserted. The paper cites benchmarking work [5], [6], [8], [12] itself.

**Literature.** [C-002] (full text) already contains a thin-film model (Mayadas-Shatzkes with experimentally calibrated reflection and specularity parameters) for size-dependent κ and ρ of alternative metals, narrow-line resistance models and benchmarking criteria; [C-003] and [C-011] benchmark the candidates by ρ₀λ. None of them combines measured κ and σ in the product κσ, so a narrower novelty (a combined figure of merit with measured κ) stands.

**Alternatives.** None.

**Standard practice.** Novelty statements are limited to what the cited literature lacks.

**Strongest reading.** Quantitative size-dependent frameworks for ρ and κ of these metals exist; what is new here is the product κσ from independent measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-011
- **Summary:** Quantitative size-effect frameworks for these metals exist in the cited literature; only the combined κσ figure is new.

### E-03: "A critical experimental dataset"

**Claim (verbatim).** "this work establishes a comprehensive framework for evaluating nanoscale interconnect materials and provides a critical experimental dataset for the selection of metals in next-generation integrated circuits." (p. 2)

**Internal evidence.** New data: Ir, Mo, Co SSTR κ∥ at 25, 50, 100 nm (nine values with ±15-50% uncertainty), four-point-probe σ at 5-100 nm, three TDTR values at 100 nm. Not given: a table of values, the number of films per condition, any film characterization, resistivities, a data-availability statement. Cu, Ru, W data are reused. The 25 nm values are the least certain, and the thinner range relevant to scaled lines (<20 nm) has no thermal data. Defence pass: the new κ values are plotted with error bars in Fig. S5 and the SI gives the synthesis, the method and the inputs (SI pp. 5-10, Table S1), so the authors can answer that the dataset is documented; what is missing (table of values, replicate counts, film characterization, data statement) changes none of the conclusions beyond those already narrowed in A-03 and E-01, and "critical" is a significance adjective. By the rubric tests this is a correction after which every conclusion stands as written: Minor.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Data and uncertainties should be tabulated and archived (P-1, P-3, P-20).

**Strongest reading.** A small dataset of κ and σ for three PVD films at three thicknesses, partly well constrained at 50-100 nm, with no tabulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S5, Table S1, Figs 2b, 3
- **Would settle it:** a data table with uncertainties, film characterization and a repository.
- **Summary:** The new dataset is nine thermal values with large errors at 25 nm, untabulated and uncharacterized; "critical" is overstated.

### E-04: "Intrinsic transport performance alone is insufficient"

**Claim (verbatim).** "The results demonstrate that intrinsic transport performance alone is insufficient for material selection once thickness scaling and integration constraints are considered." (p. 4)

**Internal evidence.** What is shown: Cu κσ falls with thickness (2.6-7.5 times, C-02) and with a liner (magnitude not reproducible, C-03). By the paper's own Fig. 3b, as-deposited Cu with the Ta layer remains the highest κσ at every measured thickness (27-110 nm), and annealed Cu falls to the level of the alternatives only at 27 nm (C-04). On the paper's metric the thickness-scaling and liner corrections do not change the winner in three of four cases. The integration constraints are not measured here (D-02 to D-05). The statement is generic and true in the sense that integration matters; the evidence is not what "demonstrate" implies. Defence pass: the authors can point to Fig. 3a (Cu falls 2.6-7.5 times) and to annealed 27 nm Cu with Ta falling below Co in Fig. 3b; the review grants both, and keeps Major because the p. 4 conclusion says "demonstrate" for liner and integration constraints that are neither reproducible (C-03) nor measured (D-02 to D-05).

**Literature.** [C-002] makes the same point from line-resistance models.

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** The data show that Cu's κσ falls substantially with thickness and annealing; its liner penalty and the integration constraints are argued, not demonstrated here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs 3a, 3b; C-002
- **Would settle it:** line-level κσ or resistance data with liner for Cu and the alternatives at ≤20 nm.
- **Summary:** Cu still tops κσ in Fig. 3b except annealed 27 nm; the liner magnitude and the integration constraints are not demonstrated.

### E-05: Cu resistivity rise

**Check.** The statement is established background: [C-002] (and [C-003] abstract) describe the resistivity increase of Cu with decreasing dimensions; [C-001] measures Cu films down to 27 nm by four-point probe and finds lower κ with thickness through electron scattering and grain-boundary effects. "Near 25 nm" is the range of those data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established; [4] and [5] describe the size-dependent rise for Cu down to ≈27 nm.

### E-06: Interconnects limit circuit performance

**Check.** [C-002] opens with the same statement: "Interconnect resistance and reliability have emerged as critical factors limiting the performance of advanced CMOS circuits."

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established background confirmed in [5].

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
