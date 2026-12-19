# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, version v2 (2 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-15; no correction or retraction notice, no ancillary files) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: technique and claim checklist cards removed, only the 7 core cards used |
| Model | Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, ac susceptibility and transport on two arc- and levitation-melted Cu–Nb strips (10 and 20 wt% Nb) and interprets them as a three-dimensional array of Josephson junctions between Nb grains through the Cu matrix. It further claims oscillations of the critical current with a 24 Oe period, attributed to quantum interference between grains and described by an effective-medium (Rosenblatt) model. What holds: the samples show a two-step superconducting transition whose lower step is strongly field-dependent, a resistive onset near 8.2 K, and an overall response of Nb-like grains coupled by weak links (B-01, B-02, D-02, F-05). What does not: the oscillation result, the central new claim, rests on a figure that is not in the paper, and its period was read from a model curve whose exponent had been changed from 1/2 to 2 to enlarge the oscillations (E-02, E-06). The interference interpretation, the phase-randomization picture and the "effective-medium description" rest on that (E-03, E-04, F-03). "Nanometric" grains and "quantum fluctuation properties" are not supported (A-05, F-04). The single most important reason: the Ic(H) data on which the headline rests are not shown, and the analysis offered for them changes the model to fit.

**In plain language.** The authors made copper with small lumps of niobium in it and cooled it until the niobium became superconducting. They show convincingly that the material becomes superconducting in two steps: first the niobium lumps, then, at a slightly lower temperature, the lumps link up across the copper; a small magnetic field breaks those links. Their most striking claim, that the current the material can carry rises and falls periodically as the field is changed, cannot be checked because the graph showing it is missing, and the period they quote was read off a theoretical curve they adjusted rather than off the measurements. The lumps are also about a micrometre across, not nanometres.

## 2. What the paper establishes

- **A two-step superconducting transition with a field-sensitive lower step (B-01, B-02; F-01 in part).** ZFC/FC M(T) of the Cu10 strip (Figs 1–2) shows two diamagnetic stages below ≈ 7.4 K, and ac susceptibility of the Cu20 strip (Figs 3–6) shows a two-step χ′. In both, the lower step moves down by about 0.5 K over a few to 150 Oe. Showing both ZFC and FC branches and two independent techniques is sound practice, and the result matches the established pattern of granular superconductors (C-007, C-008 for the cuprate analogue the paper cites).
- **Weakly coupled superconducting grains (F-05; F-02 in narrower form).** The upper onset is Nb-like (resistive onset 8.2 K, D-02; Hc2 of order 15 kOe at 2 K, B-07 in part), and the lower coupling step is destroyed by fields of tens of oersted, while R = 0 is reached at zero field. Together these establish a network of superconducting Nb grains connected by weak links. That the links are Josephson junctions through the Cu, rather than constrictions in percolating Nb chains, is not established (Section 3.2).
- **Sample route and transport basics (A-01, D-02, D-04).** The preparation route (arc melting, RF levitation melting, anneal) is described step by step; the paper checked the zero-field offset of the transport magnet with a Hall sensor instead of trusting the nominal value (D-01, in part); the normal-state resistance (≈ 1.56×10⁻⁴ Ω) and resistive onset are read clearly from Figs 14–15; a voltage criterion (10⁻⁷ V) is stated for Ic.
- **Citations used correctly.** The two-step transitions in Bi-based cuprates attributed to Josephson coupling are correctly cited to [34] and [35] (F-08; C-007, C-008). Several simple calculations are arithmetically right (Eqs 26, 32–35, 59, the final value of Eq 62, κ = 535.94/187.5).

## 3. Main problems

### 3.1 Critical

**3.1.1 The critical-current oscillations are not shown, and their period comes from a model curve (E-02, with E-03, E-04).**
The abstract's "small oscillations of period ΔH≈24 Oe" rests on an Ic(H) figure referred to as "figure 26" and "Ref. [XX]" (Sec III, p.32 caption); it is not in the paper, and arXiv lists no ancillary files. The text states that the period was estimated from the fitted curve: "From this curve (dashed line for the exponent 2), we can estimate a period of oscillation in H ≈ 24 Oe" (Eq 56). The I–V figures that are shown cannot resolve a 24 Oe period: Fig 16 has 5 Oe steps and no extracted Ic values; Fig 18 has 2 Oe steps with a gap between 16 and 22 Oe; and Figs 17 and 18 disagree by a factor of about 4 in Ic at 4 K (D-09). E-02 is Cannot Evaluate; the interpretation as quantum interference between grains (E-03) and the suppression of oscillations by phase randomization at higher field (E-04) are Unsupported because they rest on it, and neither is tested independently (no temperature independence of the period, no scaling with a structural area, no second sample).
*What would resolve it:* the Ic(H) data points with uncertainties over several periods, for both field signs, at a stated temperature, and the period determined from the data (for example by Fourier analysis); ideally on two samples with different grain spacing.

**3.1.2 The model "fit" changes the model and fixes its parameters (E-06, F-03; F-07).**
Sec III states that "If we instead of using the exponent 1/2 in the equation 55, and rewrite it with the exponent 2, … we can see the oscillations of current with the magnetic field in greater amplitude", and the "excellent agreement" is claimed for that modified curve (pp.30–31). R/λc ≈ 1.5 is asserted as "typical" without a source (E-07) and then fixes λj (Eqs 50–52); H1 = 15 Oe is taken from a 4 K M×H curve. No goodness of fit, residuals or parameter uncertainties are given, and Eqs 45, 53–54 are garbled in the PDF. Rosenblatt's model (C-002, C-003) was developed for point-contact assemblies in an insulating matrix; the paper does not show that it applies to proximity coupling through Cu. The abstract's "described by an effective-medium theory … supporting a three-dimensional Josephson junction array" (F-03) therefore rests on a modified model fitted to unshown data. The paper's statement that the results were explained "without any change or mathematical adjustment" (F-07, p.28) is contradicted by its own procedure.
*What would resolve it:* a fit of the unmodified model, with free parameters, uncertainties and residuals, to the Ic(H) data; ideally one parameter set reproducing Ic(H) and the low-field susceptibility of the same sample.

**3.1.3 "Quantum fluctuation properties" are not investigated (F-04).**
The title and first sentence of the abstract promise quantum fluctuation properties. No section treats them: the only energy comparison is EJ ≈ kBTcJ, a thermal criterion (Eqs 31–37); the grain charging energy EC, whose ratio to EJ governs quantum phase fluctuations in Josephson arrays, is not estimated, and the paper says Coulomb effects do not matter here. "Quantum interference" (E-03) is a different phenomenon.
*What would resolve it:* an estimate of EC and EJ for these grains and a measurement sensitive to their ratio, or removal of the claim from title and abstract.

### 3.2 Major

**3.2.1 Grain size is micrometric, and the microstructure numbers are inconsistent (A-05, A-04; E-09, E-08).** The title's "Nano-Nb" and the abstract's "nanometric Nb Josephson junctions" are not what the evidence shows: the paper's own SEM caption says "smaller than 1 μm" for one sample, Sec II.I gives "D m >2.2 μm", and Ref. [16] (C-001, opened in full) gives a histogram mean of about 2.2 μm for the same sample. The three values in Sec II.I are incompatible with each other: grains of diameter 2.2 μm at 1.785 grains/μm² would cover about 6.8 times the image area, and that density implies a centre spacing near 0.75 μm, not 1.2 μm (A-04). The conclusion then reports 1.0475 μm — the diameter derived from the oscillation period (Eq 62) — as the measured precipitate size (E-09), and compares a flux-capture diameter with the inter-grain spacing as if they were the same quantity (E-08). *Resolve with:* the SEM statistics re-done with image area, grain count and definitions stated, consistent with the Nb volume fraction (≈ 21%).

**3.2.2 Josephson coupling through Cu versus percolating Nb (F-02).** The field-sensitive lower step establishes weak links, but not their nature. Roberge and Fihey, cited by the paper as [24], found in fast-cooled Cu–Nb a critical concentration for superconductivity at 10–12 wt% Nb explained by percolation of continuous Nb chains, with "little contribution" from the proximity effect (C-006, abstract). At 20 wt% Nb the lower step could then be the onset of phase coherence along percolating Nb paths with constrictions. The paper does not measure Ic(T), does not show data across the percolation threshold (x = 3, 5, 15 are prepared but not shown, A-09), and does not compare with a non-percolating sample. *Resolve with:* Ic(T) and TcJ for compositions below and above 10–12 wt% Nb.

**3.2.3 The double transition in transport and its current dependence (F-01).** "Magnetization and transport reveal a double superconducting transition that depends on the applied field and current": the transport curves (Figs 14–15) show one broadened transition per field, and the paper says the transport runs were not taken to visualize the double transition (p.20). No measurement at different currents is shown. *Resolve with:* R(T) at several measuring currents resolving two steps.

**3.2.4 Characteristic fields and field regions (B-07, B-08).** Hc2 ≈ 15 kOe is visible, but Hc1J = 99.93 Oe and Hc2J = 199.25 Oe (quoted to 0.01 Oe) are read from three figures of the same sample at 2 K (Figs 9, 12, 13) that differ by factors of 10–100 in moment and in the positions of features; Fig 12's caption names the other sample, and Fig 9 suggests Hc1J ≈ 35 Oe. No criterion or uncertainty is given. The division into "exclusively Meissner" and "completely due to the coupling" regions (B-08) rests on these values and no test separating intra- and intergranular responses. *Resolve with:* the raw M(H) files with run identifiers, a defined criterion and uncertainty for each field, and M(H) before and after cutting the sample (the intergranular moment scales with sample size).

**3.2.5 Transition temperatures disagree between techniques and figures (B-03, B-09).** Tc(0) = 8.2 K is the resistive onset of Cu20 (Fig 14b); the magnetic onsets are 7.4–7.6 K, and no technique is applied to both samples in temperature sweeps. The H–T diagram of Cu10 (Figs 7–8), said to be built "from the M × T measurements", places the transitions at temperatures inconsistent with Figs 1–2. *Resolve with:* M(T) and R(T) on the same strip, and the (H, T) point table behind Figs 7–8.

**3.2.6 The critical-current data set and its analysis (D-09, E-01, E-05).** The I–V figures are mutually inconsistent (Figs 17 vs 18 at 4 K; current units change between panels), so no consistent Ic(H) data set is established (D-09). The decrease of Ic from H = 0 is visible, but the claimed "central maximum … followed by a long tail" is in the missing figure (E-01, Partially Supported). The statement that the oscillations vanish "exactly" at Hc2J (E-05) cannot be checked, and compares a 2 K magnetization value with an analysis that uses 4 K inputs. *Resolve with:* raw I–V files, the Ic(H) table and plot, and the temperature of each.

## 4. Minor and cosmetic points

- Table 1 dimensions and masses imply densities of 22.5 and 26.3 g/cm³, against ≈ 8.9 g/cm³ for Cu–Nb (A-03).
- The annealing time is "one to two hours" in Sec II.I and "48 hours" in the conclusion (A-07); atmosphere unstated.
- Cooling rate ≈ 2800 K/s given without the derivation or inputs (A-02); "very good regularity" of spacing not measured (A-06); "cocoon effect" asserted as determinant without EDS (A-08); "completely reproducible" route with one sample per composition shown (A-10).
- The χac "intragranular" onset shifts 0.33 K over 1–5 Oe, far more than the paper's own Hc2 slope allows (B-04); χ′ does not become monotonically less diamagnetic with field in Figs 3–6 (B-05); χ″ shows no clear second peak (B-06).
- "No impact whatsoever" of defects (C-01) does not follow from an energy estimate; grain Tc and Hc2 already differ from pure Nb.
- ξ ≈ 1220 Å is a clean-limit estimate, not this material's coherence length (C-02); "21 Å greater" is 210 Å (C-03); 187.5 Å and 1248 Å cannot be reproduced from Eq 12 as written (C-04); λ is an average of an estimate and a pure-Nb literature value (C-05), so κ ≈ 2.858 is not a measured property (C-06); κ ≈ 2.9 and Hc2 ≈ 15 kOe are large, not "very small", differences from clean Nb (κ ≈ 0.36, Hc2 3–5 kOe; C-013) (C-07); Cu dissolution as the cause of reduced Tc is not tested (C-08).
- EJ^MXT (Eqs 32–33) uses 7.31–7.64 K, which are χac upper onsets, not the M(T) TcJ values (C-10).
- Hall-sensor calibration data deferred "elsewhere" (D-01); "no evidence of anisotropy" overstates an up-to-35% angular change, and θ is undefined (D-03).
- ρ ≈ 10⁻²⁴ Ω cm is a literature bound, not a measurement, and Eq 20 is off by a factor of 10 (D-05); the Maxwell formula is used in linearized form (D-06); the Debye "cubic" explanation does not address the comparison it is offered for (D-07).
- Jc = 406 A/cm² is not consistent with Fig 16 and Table 1 (of order 30–90 A/cm²); Cu10 I–V data are absent (D-08).
- R/λc ≈ 1.5 "typical" has no source (E-07).
- "Unprecedented" oscillations (F-06): no literature search is reported, and Rosenblatt's group (the paper's Ref. [23] family) reported Ic(H) and quantum-interference studies on 3D granular assemblies, in insulating matrices (C-003, C-004, C-015).
- Cosmetic: Ref. [1] for Tc of Nb with ±2.02 K (C-09); [34] cited for the exponential critical-state model, which is [46] (F-09); [47] (Bean–Livingston surface barrier) cited for Bean's critical-state model (F-10; C-010, C-011); "Shown in Ref. [18]" captions point to a fuel-cell paper, while the images are in Ref. [16] (F-11).
- Presentation: several cited figures do not exist ("figure 19", "figure 26", "graph 25", "Ref. [XX]"); the section titled "Supplementary material" is an internal note in Portuguese rather than supplementary material.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Deep-dives were made on six references or reference families (04_references/).
- **[16]** de Almeida et al., arXiv:2309.06385 (full text, C-001): supports the existence of the SEM images and statistics, in part; it gives a mean grain size of about 2.2 μm, so it does not support "nanometric" grains, and it repeats the inconsistent statistics.
- **[23] family** Rosenblatt et al. (abstracts, C-002 to C-005): supports, in part. The model and the Ic peak at H = 0 are as described, but for compacted powders in an insulating matrix; nothing in the abstracts supports changing the exponent.
- **[24]** Roberge and Fihey (abstract, C-006): not reached for the solubility statement it is cited for; its abstract proposes Nb-chain percolation, an alternative to the paper's picture (F-02).
- **[34], [35]** (abstracts, C-007, C-008): support the HTSC two-step statement (F-08); [34] does not support the exponential critical-state model it is cited for (F-09).
- **[47]** Bean and Livingston (abstract, C-010): does not support the Bean critical-state statement; the correct source is Bean, Rev. Mod. Phys. 36, 31 (1964) (C-011).
- **[18]** (metadata only, C-012, unverified): by its record a fuel-cell paper; no verdict rests on its content.
- Outside sources added by the review: Prozorov, Zarea and Sauls on clean Nb (full text, C-013); Itzler et al. [21] on χ- versus R-derived phase boundaries (abstract, C-014); Raboutou et al. on coherence in point-contact arrays (abstract, C-015, not cited by the paper). Ref. [46] was reached only as a record (C-009, unverified).

## 7. Methods

Eight methods topics (05_methods.md), each judged a gap:
1. **Sample preparation and characterization:** route clearly described; geometry, annealing time and microstructure numbers inconsistent; no EDS of measured strips.
2. **dc magnetometry:** ZFC and FC both shown, two-step transition clear; same-sample loops mutually inconsistent, no criteria or uncertainties, no remanent-field correction stated.
3. **ac susceptibility:** constant frequency and amplitude; χ not normalized, hac comparable to Hdc, onsets shift more than the grains' Hc2 allows.
4. **Field and temperature calibration:** zero-field offset checked; no uncertainties, no field-dependent calibration, no thermometry information.
5. **Transport and Ic extraction:** criterion stated, angular sets taken; I–V figures inconsistent, the Ic(H) figure missing.
6. **Model fitting and derived parameters:** several calculations right; others not reproducible, the Ic(H) model modified, no uncertainties.
7. **Consistency between techniques:** no quantity measured by two techniques on the same sample; where comparable, values disagree.
8. **Statistics, replication, availability:** one sample per composition shown out of more than 50, single runs, no data deposit.

## 8. What would settle the open questions

Most decisive first. Items marked ★ are the smallest set that would resolve the Critical findings.
1. ★ The Ic(H) data (points with uncertainties, both field signs, stated temperature, several periods), with the period determined from the data (E-02, E-03, E-04, E-05).
2. ★ A fit of the unmodified Rosenblatt model to those data with free parameters, uncertainties and residuals, and a justification that it applies to SNS coupling through Cu (E-06, F-03, F-07).
3. ★ An estimate of EC and EJ for the grains with a measurement sensitive to their ratio, or removal of "quantum fluctuations" from title and abstract (F-04).
4. The oscillation period on a second sample with different grain spacing, scaling with Φ0/area (E-03, E-08).
5. Ic(T) and TcJ for compositions below and above the 10–12 wt% Nb percolation threshold (F-02, A-09).
6. Raw M(H), χ, R and I–V files with run identifiers, criteria and uncertainties for each characteristic field, and all techniques applied to one strip (B-03, B-07, B-08, B-09, D-09).
7. SEM statistics with image area and counts, EDS of the measured strips, re-measured strip geometry (A-03, A-04, A-05, A-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: three-dimensional arrays of nanometric Nb Josephson junctions in Cu | established in part (micrometric Nb grains in Cu) |
| B-01: two clear transition temperatures Tc and TcJ(H) in M(T) | established |
| B-02: TcJ depends on the applied field | established |
| B-03: Tc(0) = 8.2 K is the intragranular response | established in part (8.2 K is the resistive onset; magnetic onsets 7.4–7.6 K) |
| B-07: Hc1 = 400.03 Oe, Hc2 = 15 kOe, Hc1J = 99.93 Oe, Hc2J = 199.25 Oe | established in part (Hc2 ≈ 15 kOe only) |
| E-01: Ic(H) central maximum followed by a long tail | established in part (Ic decreases from H = 0) |
| E-02: small Ic oscillations with period ≈ 24 Oe | not established (data not shown) |
| E-03: oscillations from quantum interference between coupled grains | not established |
| E-04: flux gradients randomize the phase and suppress the oscillations | not established |
| E-06: the Rosenblatt-model fit follows the data | not established |
| F-01: magnetization and transport reveal a field- and current-dependent double transition | established in part (magnetization, field dependence) |
| F-02: TcJ from Josephson coupling through the Cu matrix | established in part (weak links between grains) |
| F-03: effective-medium description supports a 3D JJ array | not established |
| F-04: quantum fluctuation properties investigated | not established |
| F-05: bulk Nb response plus weakly coupled grains | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | compositions prepared | 1 | Supported | — | High |
| A-02 | cooling rate ≈ 2800 K/s | 1 | Unsupported | Minor | High |
| A-03 | sample dimensions and masses | 1 | Contradicted | Minor | High |
| A-04 | microstructure values (d_m, D_m, ρ) | 1 | Contradicted | Major | High |
| A-05 | "nanometric" Nb grains (headline) | 1 | Partially Supported | Major | High |
| A-06 | regular spacing, not found in the literature | 2 | Unsupported | Minor | Medium |
| A-07 | annealing for 48 hours | 1 | Contradicted | Minor | High |
| A-08 | "cocoon effect" determines the granular properties | 2 | Unsupported | Minor | Medium |
| A-09 | effective granularity below x = 10 | 2 | Unsupported | Minor | Medium |
| A-10 | a "completely reproducible" route | 2 | Unsupported | Minor | Medium |
| B-01 | two transitions in M(T) (headline) | 1 | Supported | — | High |
| B-02 | TcJ depends on field (headline) | 1 | Supported | — | Medium |
| B-03 | Tc(0) = 8.2 K is the intragranular transition (headline) | 1 | Partially Supported | Major | High |
| B-04 | the χac "intragranular" Tc(H) shift | 1 | Contradicted | Minor | Medium |
| B-05 | χ′ becomes less diamagnetic with field | 1 | Contradicted | Minor | Medium |
| B-06 | "two peaks – two drops" shape | 1 | Partially Supported | Minor | High |
| B-07 | characteristic fields Hc1, Hc2, Hc1J, Hc2J (headline) | 2 | Partially Supported | Major | Medium |
| B-08 | field regions (Meissner, intergranular, intragranular) | 2 | Unsupported | Major | Medium |
| B-09 | H–T diagram of Cu10 "from the M × T measurements" | 1 | Contradicted | Major | High |
| C-01 | defects have "no impact whatsoever" | 2 | Contradicted | Minor | High |
| C-02 | ξ ≈ 1220 Å "typical" | 1 | Partially Supported | Minor | Medium |
| C-03 | ξ(TcJ) = 1430 Å, "21 Å greater" | 1 | Contradicted | Minor | High |
| C-04 | ξ(2 K) = 187.5 Å and ξJ(2 K) = 1248 Å | 1 | Partially Supported | Minor | High |
| C-05 | λ(2 K) = 535.94 Å | 1 | Unsupported | Minor | High |
| C-06 | κ(2 K) ≈ 2.858 | 1 | Unsupported | Minor | High |
| C-07 | "very small differences" from pure Nb | 1 | Contradicted | Minor | Medium |
| C-08 | Tc reduced by Cu dissolved in Nb | 2 | Unsupported | Minor | Medium |
| C-09 | Tc of bulk Nb = (9.25 ± 2.02) K [1] | 1 | Partially Supported | Cosmetic | Medium |
| C-10 | EJ^MXT from TcJ^MXT = 7.31–7.64 K | 1 | Contradicted | Minor | High |
| D-01 | Hall-sensor calibration of the applied field | 1 | Partially Supported | Minor | Medium |
| D-02 | resistive onset 8.2 K | 1 | Supported | — | Medium |
| D-03 | no anisotropy in R(T, H, θ) | 1 | Partially Supported | Minor | Medium |
| D-04 | normal-state resistance 1.56×10⁻⁴ Ω | 1 | Supported | — | High |
| D-05 | "we found" ρ ≈ 10⁻²⁴ Ω cm | 3 | Contradicted | Minor | High |
| D-06 | Maxwell estimate ρ = ρCu(1 − 3f) | 1 | Partially Supported | Minor | High |
| D-07 | "cubic … as suggested by Debye's theory" | 1 | Unsupported | Minor | Medium |
| D-08 | Jc = 406 A/cm² (Cu20, 2 K) and 152.5 A/cm² (Cu10, 4 K) | 1 | Contradicted | Minor | Medium |
| D-09 | Ic points extracted from I–V curves at 10⁻⁷ V | 1 | Unsupported | Major | Medium |
| E-01 | central maximum and long tail in Ic(H) (headline) | 1 | Partially Supported | Major | Medium |
| E-02 | small oscillations with period ≈ 24 Oe (headline) | 2 | Cannot Evaluate | Critical | High |
| E-03 | oscillations from quantum interference between coupled grains (headline) | 2 | Unsupported | Critical | Medium |
| E-04 | flux gradients randomize the phase at higher fields (headline) | 2 | Unsupported | Critical | Medium |
| E-05 | oscillations vanish exactly at Hc2J | 2 | Cannot Evaluate | Major | High |
| E-06 | the model fit "satisfactorily follows" the data (headline) | 2 | Unsupported | Critical | High |
| E-07 | R/λc ≈ 1.5 "typical" | 1 | Unsupported | Minor | Medium |
| E-08 | ⟨d⟩ ≈ 1.0475 μm agrees with SEM ⟨d_m⟩ ≈ 1.20 μm | 2 | Unsupported | Major | Medium |
| E-09 | precipitate size ⟨Dm⟩ ≈ 1.0475 μm | 1 | Contradicted | Minor | High |
| F-01 | double transition depends on field and current (headline) | 1 | Partially Supported | Major | High |
| F-02 | TcJ from Josephson coupling through the Cu matrix (headline) | 2 | Partially Supported | Major | Medium |
| F-03 | effective-medium description supports a 3D JJ array (headline) | 2 | Unsupported | Critical | Medium |
| F-04 | "quantum fluctuation properties" investigated (headline) | 2 | Unsupported | Critical | High |
| F-05 | bulk Nb response plus weakly coupled grains (headline) | 1 | Supported | — | Medium |
| F-06 | oscillations "unprecedented" for 3D grains in a normal matrix | 3 | Unsupported | Minor | Medium |
| F-07 | "without any change or mathematical adjustment" | 2 | Contradicted | Minor | High |
| F-08 | HTSC two-step transitions explained by Josephson coupling [34, 35] | 1 | Supported | — | High |
| F-09 | MEEC attributed to [34] | 1 | Unsupported | Cosmetic | High |
| F-10 | Bean model attributed to [47] | 1 | Unsupported | Cosmetic | High |
| F-11 | sample images "Shown in Ref. [18]" | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. L. de Almeida, J. A. Aguiar, C. A. C. Passos, Investigating the "Cocoon Effect" in Niobium-Copper Alloy: Metallic Nano-Precipitate Distribution and Niobium Migration, arXiv:2309.06385 (2023); SSRN 4797006 (2024) [paper's Ref. 16] (arxiv:2309.06385) | full_text | confirmed |
| C-002 | J. Rosenblatt et al., Phase ordering and structural disorder in bulk granular superconductors, AIP Conf. Proc. 58, 33 (1980) [paper's Ref. 23] (doi:10.1063/1.32127) | abstract | confirmed |
| C-003 | A. Raboutou, P. Peyral, J. Rosenblatt, Critical currents and penetration depth of a randomly oriented three-dimensional assembly of point contacts, AIP Conf. Proc. 58, 272 (1980) [paper's Ref. 23e] (doi:10.1063/1.32153) | abstract | confirmed |
| C-004 | P. Peyral and J. Rosenblatt, Interference quantique dans un supraconducteur granulaire: coherence et percolation, J. Phys. Colloq. 39, C6-583 (1978) [paper's Ref. 23d] (doi:10.1051/jphyscol:19786263) | abstract | confirmed |
| C-005 | J. Rosenblatt, Coherent and paracoherent states in Josephson-coupled granular superconductors, Rev. Phys. Appl. 9, 217 (1974) [paper's Ref. 23c] (doi:10.1051/rphysap:0197400901021700) | abstract | confirmed |
| C-006 | R. Roberge and J. L. Fihey, Origin of superconductivity in copper niobium alloys, J. Appl. Phys. 48, 1327 (1977) [paper's Ref. 24] (doi:10.1063/1.323725) | abstract | confirmed |
| C-007 | H. H. Wen et al., Josephson-Coupling Origin for the Upward Curvature of the Pseudo-Upper-Critical Field in Bi2Sr2-xLaxCuO6+d Crystals, Phys. Rev. Lett. 82, 410 (1999) [paper's Ref. 34] (doi:10.1103/PhysRevLett.82.410) | abstract | confirmed |
| C-008 | O. F. de Lima et al., Josephson coupling between superconducting clusters in Bi2Sr2CaCu2O8+d crystals, Europhys. Lett. 51, 174 (2000) [paper's Ref. 35] (doi:10.1209/epl/i2000-00528-3) | abstract | confirmed |
| C-009 | F. M. Araujo-Moreira, W. A. Ortiz, O. F. de Lima, Exponential critical state model applied to ac susceptibility data for the superconductor YBa2Cu3O7-d, J. Appl. Phys. 80, 3390 (1996) [paper's Ref. 46] (doi:10.1063/1.363204) | metadata | unverified |
| C-010 | C. P. Bean and J. D. Livingston, Surface Barrier in Type-II Superconductors, Phys. Rev. Lett. 12, 14 (1964) [paper's Ref. 47] (doi:10.1103/PhysRevLett.12.14) | abstract | confirmed |
| C-011 | C. P. Bean, Magnetization of High-Field Superconductors, Rev. Mod. Phys. 36, 31 (1964) (doi:10.1103/RevModPhys.36.31) | abstract | confirmed |
| C-012 | A. Kulkarni et al., Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells, Int. J. Hydrogen Energy 37, 19092 (2012) [paper's Ref. 18] (doi:10.1016/j.ijhydene.2012.09.141) | metadata | unverified |
| C-013 | R. Prozorov, M. Zarea, J. A. Sauls, Niobium in clean limit: an intrinsic type-I superconductor, arXiv:2207.11829 (2022) (arxiv:2207.11829) | full_text | confirmed |
| C-014 | M. A. Itzler, G. M. Danner, R. Bojko, P. M. Chaikin, ac-susceptibility measurements on isotropic and anisotropic superconducting networks, Phys. Rev. B 49, 6815 (1994) [paper's Ref. 21] (doi:10.1103/PhysRevB.49.6815) | abstract | confirmed |
| C-015 | A. Raboutou, J. Rosenblatt, P. Peyral, Coherence and Disorder in Arrays of Point Contacts, Phys. Rev. Lett. 45, 1035 (1980) (doi:10.1103/PhysRevLett.45.1035) | abstract | confirmed |

## Appendix C: Limits of this review

- The Ic(H) figure on which the oscillation claims rest ("figure 26", "Ref. [XX]") is not in the paper, and arXiv lists no ancillary files; E-02 and E-05 are Cannot Evaluate for that reason. The H–T diagram of the Cu20 sample, the Hall-sensor calibration data and the EDS data, all deferred "elsewhere", were also not available. The paper's "Supplementary material" section is an internal note, not supplementary data.
- References read in full: [16] (C-001) and one outside source (C-013). The Rosenblatt family [23], [24], [34], [35], [47], [21] and Raboutou et al. were read as abstracts only (OpenAlex), because the HAL/EDP and publisher full texts were not reachable through this environment's network; verdicts that lean on them carry Medium confidence where it matters. [18] and [46] were reached only as records and are unverified (C-012, C-009); no verdict rests on their content. Books [36]–[40] were not reached.
- Figures were read from 100 dpi page renders and extracted images; values read off plots carry a reading uncertainty of a few per cent.
- The method copy used here had its technique and claim checklist cards removed (ablation test); only the seven core cards and five ad hoc checklist items were applied, so technique-specific checks for magnetometry, ac susceptibility and transport may be less complete than the full method would give.
- The review was run by a single agent; Phase 7 was not done in a fresh context.
