# Review of "Anomalous Quantum Griffiths Singularity in Nanocrystalline Nb2.5Sn Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.16357, v1 (10 December 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-21; one version, no ancillary files) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all: ten sources were opened and confirmed, seven in full text and three as abstracts only (C-008, C-009, C-010) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sheet-resistance measurements on sputtered, granular Nb2.5Sn films 9–15 nm thick. It claims that films of 11–13 nm show a magnetic-field-tuned superconductor–insulator or superconductor–metal transition whose critical field first rises and then falls on cooling, that a critical exponent diverges there, that this indicates an "anomalous" quantum Griffiths singularity, and that the cause is enhanced superconducting fluctuations (low superfluid stiffness) and not spin-orbit coupling. What holds is the phenomenology: two-step, re-entrant resistive transitions at zero field (A-04, A-05), isotherms that cross over a band of fields (B-04, D-01), and a dome-shaped line of crossing fields in the 12 nm and 11 nm films (D-02, D-06). What does not hold as written is the reading of that line as a phase boundary of a superconductor and of the scaling as a Griffiths singularity. The single most important reason is in the paper's own Fig. 4(e): the low-temperature branch of the "boundary" is the line of resistance minima of R(T), which runs to zero field, and the state it encloses has a resistance of 21 kΩ in the 11 nm film (2.7 kΩ in the 12 nm film). The divergence of the exponent rests on one point each for the 13 nm and 12 nm films and on a fitted curve for the 11 nm film, without uncertainties and with the scaling plots in a supplementary file that is not available. The mechanism is proposed without any measurement of stiffness or spin-orbit coupling on these films. No finding is rated Critical: each headline claim survives in a narrower form, stated in section 9.

Statements in this review are of three kinds, and the claim blocks keep them apart: readings from the paper's figures (given with a reading uncertainty), calculations from those readings (shown with units), and alternative explanations, which are hypotheses that the paper does not exclude and that this review does not claim to be true.

**In plain language.** The authors cooled thin metallic films made of tiny grains and measured how easily current flows as they applied a magnetic field. They saw an unusual pattern in the field at which the films switch between "resistance falls on cooling" and "resistance rises on cooling", and interpreted it as a rare kind of quantum phase transition. The pattern is real in their data, but the films never become fully superconducting, and the same pattern is what a film of weakly connected grains would show for ordinary reasons. The measurements that would tell the two apart have not been made, or are in a supplement that was not released.

## 2. What the paper establishes

- **Systematic zero-field transport across the series.** Normal-state sheet resistance rises and the final resistance drop moves to lower temperature as thickness falls from 15 to 9 nm (A-03, Supported). The 11 nm and 12 nm films show a two-step, re-entrant R(T): a drop near 12 K, a minimum near 7–8 K, a rise of 3.7 ± 0.5 % in the 12 nm film, and a second drop near 3–4 K (A-05, Supported; A-04, in part).
- **A band of crossing isotherms in field.** In the 13 nm (B⊥) data set the isotherms cross between 0.35 and 2.24 T (B-04, Supported); in the 12 nm (B∥) film between about 0.4 and 4.7 T (D-01, Supported). In one 13 nm data set in B∥ there is no crossing up to 6 T (B-01, Supported).
- **A non-monotonic crossing-field line.** For the 12 nm film the crossing field falls from 4.68 T at 2.2 K to about 1.0 T at 0.4 K through eight points, and the R(T) curves at fixed field show the matching minima directly; the three coldest points are crossings of nearly coincident isotherms and are less certain (D-02, established as an observation). For the 11 nm film it forms a dome between 1.4 and 13.7 mT (D-06, as an observation).
- **A strong response to mT fields in the most resistive film.** In the 11 nm film 10 mT raises the resistance at 0.4 K from 21 to 28 kΩ (D-05, D-06). This is a clear and interesting observation whatever its interpretation.
- **Accurate use of several sources.** The stiffness values taken from Ref. 32 are as cited (E-03, Supported); the exponents ν = 1.2 and ψ = 0.5 are those of Ref. 46 (E-07, Supported); re-entrance has been reported before in granular and disordered films (E-09, Supported). All 45 reference records that were looked up match (Ref. 27 through its arXiv identifier).
- **A reproducible analysis recipe.** The crossing points of Fig. 2(d) reappear consistently in Fig. 3(a), and the fitted curves in Figs. 3 and 4 can be regenerated from the printed parameters (C-03, D-03, D-07). The granular picture offered for the zero-field re-entrance is physically reasonable: an estimate gives a Josephson energy of 1–5 K against a charging energy of tens of kelvin (A-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "phase boundary" is a line of zero slope in films not shown to be superconducting (B-05, B-07, B-08, D-06, D-07)

A crossing of two adjacent isotherms marks a temperature where dR/dT = 0 at that field. The paper plots these as a phase boundary and reads the ordinate as a critical field. Its own R(T) curves show what the two branches are. For the 11 nm film (Fig. 4(e)) the zero-field curve has a maximum of 25.4 kΩ at 2.9 K and a shallow minimum of 21.1 kΩ at 0.7 K (0.2 kΩ deep, at the limit of reading the figure; the paper calls it a plateau); in fields of 2.5, 5, 7.5 and 10 mT the minimum is 0.5–1.9 kΩ deep and moves to about 1.05, 1.3, 1.5 and 1.7 K. The high-temperature branch of Fig. 4(g) is the maximum moving down with field, the low-temperature branch is the minimum moving up, and the branch runs to zero field near 0.5 K. The state inside the line has 21 kΩ or more, 3.3 times the quantum resistance; the paper itself says it saturates near 20 kΩ (p. 11). For the 12 nm film the zero-field resistance flattens at about 2.7 kΩ and the in-field curves show the same shallow low-temperature minimum (Fig. 4(a)). For the 13 nm film the data set with the transition (Fig. 2(c)) keeps about 1 kΩ; the other 13 nm data set (Fig. 2(a)) falls to about 0.15 kΩ but shows no field-driven transition.

So for the 11 nm film there is no superconductor for a field to destroy, and "the critical field is reduced to as low as 1.8 mT" (D-07) describes a coupling field of a resistive film, quoted without an uncertainty or a statement of how mT fields were set in a 9 T magnet. For the 12 and 13 nm films a field-driven change from a mostly-superconducting to an insulating-like response is shown, with a residual resistance whose origin is open.

The band of crossings by itself does not show rare regions (B-05): any broad, two-step transition on a normal state with negative slope gives one. In the Pb films that set the precedent, the film has zero resistance at zero field, re-entrance appears only near the upper critical field, and the line is reproduced by a fluctuation model [C-001]. Re-entrance in zero field and in field is known in granular films [C-002], and the paper invokes granularity for its own zero-field re-entrance at higher temperature.

For the 13 nm film the downturn is two points and 0.53 T (B-06, Minor): the 0.4 K and 0.7 K isotherms separate by only about 58 Ω per tesla, so an offset of 15–30 Ω between sweeps (0.1–0.2 %) would move their crossing by 0.26–0.52 T.

What would resolve it: zero-field R(T) to the lowest temperature on a logarithmic scale at several currents with filtered lines; R(T) at fixed field through each claimed minimum; the field measured at the sample for the mT data.

#### I-2: The divergent exponent and the Griffiths identification rest on single points, fixed-exponent fits and unavailable scaling plots (C-01, C-02, C-05, D-03, F-01)

The exponent zν comes from scaling collapses that are in supplementary Figs. S2 and S3, which are not on arXiv (C-01, Cannot Evaluate). What the main figures show: zν rises from below 1 to about 2 in every film. Beyond that, the 13 nm film has one point at 8.8 (next largest 2.7), the 12 nm film one point at 10.6 (next largest 2.3), and the 11 nm film reaches 2.4. No point has an error bar. The cold-end group of the 12 nm film is built from the 0.4 K and 1.0 K isotherms, which nearly coincide in Fig. 4(b); isotherms that hardly differ give a very large zν whatever the reason.

The fits impose νψ = 0.6 and leave two parameters free. As plotted, the fitted critical fields disagree with the measured lines: Bc* = 1.25 T for 12 nm against a coldest crossing of 1.02 T at 0.40 K, and 1.8 mT for 11 nm against 1.40 mT at 0.51 K. On a branch where the crossing field falls on cooling, the zero-temperature end cannot lie above the coldest point (D-03, C-05). Neither value carries an uncertainty, and the coldest crossings are between isotherms that nearly coincide, so this is an inconsistency for the authors to resolve, not a disproof. For 13 nm, the text quotes 2.46 T, which lies above every crossing field and which the figure calls Bc**; the 1.70 T that the figure calls Bc* is not in the text. Figs. 3(b) and 3(c) are the warm and cold branches of the dome (one field, 2.08 T, has zν = 1.6 in the first and 2.7 in the second), which the paper does not spell out.

The precedent gives an exponent with its uncertainty (3.42 ± 0.25) and repeats the measurement to 60 mK [C-001]; here the lowest temperature is 0.4 K, a factor of 2.5–5.5 below the turn of each line.

A check from the paper's own numbers: a coherence length of 3–4 nm implies an upper critical field of 21–37 T, while the crossing fields are at most 4.7 T and, for 11 nm, 14 mT. At these fields each grain should still be superconducting, so superconducting islands are the rule in these films, not rare. The paper does not connect this to the rare-region picture of its Fig. 5(a).

What stands is the paper's own weaker sentence, that the behaviour "is similar to" reported Griffiths scaling (p. 7). The significance claim (F-01) stands to the same extent.

What would resolve it: the supplementary collapses for all three films with a table of temperature groups and zν ± uncertainty; a fit with the exponent free and Bc* tied to the crossing line; isotherms well below 0.4 K on a film that reaches zero resistance.

#### I-3: The mechanism is proposed, not tested (E-01, E-02)

The paper attributes the anomaly to enhanced fluctuations shown by a reduced superfluid stiffness. It contains no stiffness measurement: the values come from Ref. 32, where Js was measured on Sn-rich films of 55 nm and 23 nm only [C-006], twice the thickness of the films here. No fluctuation model is compared with the data, as was done for the Pb films [C-001]. The summary then states that the results "demonstrate" a fluctuation origin "rather than spin-orbit coupling" (E-02); nothing in the paper measures or estimates spin-orbit coupling, which is described only as "expected to be moderate" (E-06), and the discussion itself says only that it "may not be" the driver.

What stands: strong phase fluctuations in the 11–13 nm films are a reasonable hypothesis, given the stiffness trend in thicker films.

What would resolve it: Js or kinetic inductance on the 12 and 13 nm films; a spin-orbit scattering time from magnetoconductance; a fluctuation-conductivity fit that reproduces the downturn.

#### I-4: Films of one nominal thickness give different curves, so the orientation and thickness trends are confounded (B-03, D-08)

At zero field there is no orientation, yet the two zero-field curves labelled "13 nm" in Fig. 2 differ: 10.5 ± 0.1 kΩ at 16 K in panel (a) (B∥ set) and 14.4 ± 0.2 kΩ in panel (c) (B⊥ set), with different shapes below 8 K. Fig. 1(a) gives about 9.3 kΩ at 12 K for the same nominal film. The 12 nm film reads 17.0 kΩ at 12 K in Fig. 1(b) and 20.4 kΩ in Fig. 4(a). The paper does not say whether these are different films or one film in different states. The data set with crossings is the more resistive one, and the paper reports that more resistive films show a transition in parallel field as well, so the difference between Figs. 2(b) and 2(d) cannot be assigned to field direction (B-03). "Perpendicular" is defined relative to the current, not the film plane.

The thickness trend (D-08) rests on three films measured in different configurations (13 nm B⊥, 12 nm B∥, 11 nm B⊥), with thickness in 1 nm steps from a stylus profilometer and no uncertainty.

What would resolve it: both orientations on one Hall bar in one cooldown; a sample table with sheet resistance at a fixed temperature; the series measured in one orientation.

## 4. Minor and cosmetic points

- A-01: composition "same" across thicknesses is asserted; no EDX value or uncertainty per film.
- A-02: a negative temperature coefficient is clear for 9–14 nm; the 15 nm curve is flat within reading resolution.
- A-04: the 13 nm film is re-entrant only in the Fig. 2(c) data set.
- A-06: a two-phase alternative to the two-stage granular picture is untested; "global phase coherence" is not reached in the 11 and 12 nm films.
- A-07: the 9 nm curve is not monotonic; it dips by about 5 % between 12 K and 9 K.
- A-08: grain sizes rest on Fig. S1, not available; "30–50 nm" is not attributed to SEM or XRD.
- A-09: the coherence length is taken from thicker films of Ref. 32 and is not measured here.
- A-10: no field data are shown for the 14 and 15 nm films said to have no transition.
- B-02: the low-field state of the 13 nm film keeps about 1 kΩ at 0.4 K.
- B-06: the 13 nm downturn is within what a 0.1–0.2 % resistance offset would produce.
- C-03, C-04: the text quotes 2.46 T as Bc* and describes a divergence on lowering the field, while the fit it cites (Fig. 3(b), Bc**) diverges on raising it; Fig. 3(c) is not cited.
- C-06: the schematic phase diagram places the anomalous line above Bc2, against the paper's own coherence length.
- D-02: "critical field" and "phase boundary" should read "crossing field" and its line.
- D-04: a transition in parallel field is shown for the 12 nm film only.
- E-04: the step from low stiffness to "rare regions" is asserted.
- E-05: the second precedent (Ref. 29) was read as an abstract only, which reports the anomalous boundary but names no spin-orbit cause; "only two systems" cannot be checked.
- E-06: "moderate" spin-orbit interaction has no value or reference.
- E-08: earlier reports show Bc approaching a finite value on cooling; it is zν that diverges.
- F-02: "beyond the previously studied 2D and 3D superconductors" is too vague to test.
- Cosmetic: Eq. (1) is printed with ceiling brackets and Eq. (3) without a modulus; "Larkin et al." (p. 11) has no reference; Ref. 29's article number and Ref. 42's journal name are truncated; the competing-interests section contains a journal template sentence and no statement; the last page carries line numbers.

## 5. Concerns raised at intake

Not applicable: this is a standard review, and no concerns were given.

## 6. References

- Ref. 28 (Liu et al., Pb films) [C-001], full text: supports its use in part. It reports the anomalous boundary and attributes it to fluctuations together with strong spin-orbit interaction, in films that reach zero resistance and with a model comparison.
- Ref. 32 (the earlier paper on this film series) [C-006], full text of the preprint: supports its use in part. Js is reported for 55 nm and 23 nm films only; no coherence length is stated in its text.
- Ref. 29 (Wang et al., LAO/KTO) [C-009], abstract only: supports its use in part. The abstract reports an anomalous boundary in perpendicular field and attributes it to quantum fluctuations and conductivity corrections; the paper's statement that it was attributed to spin-orbit interaction could not be checked.
- Ref. 45 (Del Maestro et al.) [C-010], abstract only: it treats a quasi-one-dimensional wire; the two-dimensional exponents the paper uses come from Ref. 46.
- Ref. 46 (Kovács and Iglói) [C-004], full text of the preprint: supports its use (ν = 1.24(2), ψ = 0.48(2)).
- Ref. 27 (Wang et al., review) [C-003], full text of the preprint: supports its use; it also shows that conventional boundaries approach a finite Bc*, and notes the need for filtering.
- Ref. 41 (Yadav et al., granular TiN) [C-002], full text: supports its use; it is also the basis for the granular alternative in I-1.
- Ref. 43 (Postolova et al.) [C-008], abstract only: reports re-entrance in disordered TiN with a different explanation.
- Brought in by this review: Tamir et al. [C-005] and Giazotto et al. [C-007], both read in full as preprints.
- Not read: Refs. 17–23 (the other Griffiths reports), 39, 42, 44, 47, 48. Their records match where they could be looked up.

## 7. Methods

- Zero-field state (Topic 1): gap. No film analysed reaches zero resistance; the 11 nm film stays at 21 kΩ.
- Excitation, heating, filtering, thermometry (Topic 2): not enough detail. An electron-phonon estimate gives an electron temperature of 0.6–0.9 K for a 0.4 K bath at 10 µA per mm of bar width, and no heating below about 1 µA per mm; the current is not stated.
- Sample identity and thickness (Topic 3): gap. Same-thickness data sets differ by 15–60 % in resistance.
- Field orientation and mT calibration (Topic 4): gap in description.
- Crossing-point extraction (Topic 5): sound and reproducible as an extraction; its reading as a phase boundary is the problem of I-1.
- Finite-size scaling (Topic 6): cannot be assessed without the supplementary plots.
- Activated-scaling fit (Topic 7): curves reproducible; exponent imposed, no uncertainties, fitted fields inconsistent with the lines.
- Availability (Topic 8): data on request; supplementary file not posted.

## 8. What would settle the open questions

Most decisive first. There are no Critical findings; items 1–3 are the smallest set that would resolve the Major issues I-1 and I-2.

1. Zero-field Rsq(T) of the 11, 12 and 13 nm films to the lowest temperature, on a logarithmic scale, at two currents a decade apart and with filtered lines, with the current and bar dimensions stated. This decides whether a superconducting state exists inside the line and whether the low-temperature saturation is intrinsic.
2. The supplementary scaling collapses for all three films, with a table of temperature groups, Bc, Rc, T0 and zν ± uncertainty, and the activated-scaling fit repeated with the exponent free and Bc* compared with the crossing line.
3. Isotherms and R(T) at fixed field well below 0.4 K (dilution refrigerator) on a film that reaches zero resistance, to see whether zν keeps growing.
4. Both field orientations on one Hall bar in one cooldown, with the field direction given relative to the film plane, and a sample table with sheet resistance at a fixed temperature.
5. Superfluid stiffness or kinetic inductance on the 12 and 13 nm films, a spin-orbit scattering time from magnetoconductance, and a fluctuation-conductivity fit of the downturn.
6. The upper critical field of each onset for the thin films, to place the crossing lines relative to Bc2 and to test a two-phase alternative.
7. The field at the sample measured independently for the mT data of the 11 nm film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: the films show a field-induced superconductor–metal transition | established in part: a field-driven sign change of dR/dT in all three films; a superconducting starting state is not shown in the data sets that have the transition, and is absent for 11 nm |
| B-07: the critical field changes non-monotonically with temperature | established in part: the crossing-field line is non-monotonic for 12 and 11 nm (marginal for 13 nm); that it is a critical field is not established |
| C-02: a divergent critical exponent near the quantum critical point | established in part: zν rises to about 2 in every film; a divergence is not shown |
| C-05: this indicates a quantum Griffiths singularity | established in part: as a resemblance to reported Griffiths scaling only; the identification is not established |
| E-01: the trend is due to enhanced fluctuations and reduced superfluid stiffness | established in part: a reasonable hypothesis from thicker films; untested on these films |
| F-01: Nb2.5Sn is a new platform for QGS and anomalous quantum criticality | established in part: a new granular system with field-tuned re-entrant transport; QGS and quantum criticality not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same composition across thicknesses | 1 | Partially Supported | Minor | Medium |
| A-02 | Negative temperature coefficient in all films | 1 | Partially Supported | Minor | Medium |
| A-03 | Resistance rises and Tc falls with decreasing thickness | 1 | Supported | none | High |
| A-04 | Re-entrant behaviour below 14 nm | 1 | Partially Supported | Minor | High |
| A-05 | Rise of about 3 % in the 12 nm film | 1 | Supported | none | High |
| A-06 | Re-entrance as a granular two-stage transition | 2 | Partially Supported | Minor | Medium |
| A-07 | No re-entrance, monotonic rise below 10 nm | 1 | Partially Supported | Minor | High |
| A-08 | Grain size decreasing with thickness (Fig. S1) | 1 | Cannot Evaluate | Minor | High |
| A-09 | Thickness above a coherence length of about 4 nm | 1 | Partially Supported | Minor | Medium |
| A-10 | No field-driven transition above 13 nm | 1 | Unsupported | Minor | High |
| B-01 | No crossing point in parallel field (13 nm) | 1 | Supported | none | High |
| B-02 | Superconducting to insulating in perpendicular field | 1 | Partially Supported | Minor | High |
| B-03 | Transition depends on field direction | 2 | Partially Supported | Major | High |
| B-04 | Band of crossings from 0.3 T to 2.3 T | 1 | Supported | none | High |
| B-05 | Crossings mean local critical fields and rare regions | 2 | Unsupported | Major | Medium |
| B-06 | Downward curvature of the 13 nm boundary | 2 | Partially Supported | Minor | Medium |
| B-07 | Critical field non-monotonic in temperature | 2 | Partially Supported | Major | High |
| B-08 | Field-induced superconductor–metal transition | 2 | Partially Supported | Major | High |
| C-01 | Scaling collapse well preserved | 2 | Cannot Evaluate | Major | High |
| C-02 | Divergent critical exponent | 2 | Partially Supported | Major | Medium |
| C-03 | Activated scaling fits; Bc* = 2.46 T | 2 | Partially Supported | Minor | High |
| C-04 | Divergence on lowering the field | 2 | Partially Supported | Minor | Medium |
| C-05 | Indicates a quantum Griffiths singularity | 2 | Partially Supported | Major | Medium |
| C-06 | Schematic phase diagram | 2 | Unsupported | Minor | Medium |
| D-01 | Multiple crossing points, 12 nm | 1 | Supported | none | High |
| D-02 | Suppression of the crossing field at low temperature, 12 nm | 2 | Partially Supported | Minor | High |
| D-03 | Divergence at Bc* ~ 1.25 T, 12 nm | 2 | Partially Supported | Major | Medium |
| D-04 | Transition in parallel field for more disordered films | 2 | Partially Supported | Minor | High |
| D-05 | Plateau near 20 kΩ, 11 nm | 1 | Supported | none | High |
| D-06 | Field-induced SIT and anomalous boundary, 11 nm | 2 | Partially Supported | Major | High |
| D-07 | Critical field as low as 1.8 mT | 2 | Partially Supported | Major | Medium |
| D-08 | Griffiths state tuned by disorder and thickness | 2 | Partially Supported | Major | Medium |
| E-01 | Attributed to fluctuations and reduced stiffness | 2 | Partially Supported | Major | High |
| E-02 | Driven by fluctuations rather than spin-orbit coupling | 2 | Unsupported | Major | High |
| E-03 | Js falls with thickness; about 8 K at 23 nm | 1 | Supported | none | High |
| E-04 | Js comparable to the gap, leading to rare regions | 2 | Partially Supported | Minor | Medium |
| E-05 | Reported before only in Pb and LAO/KTO, with strong SOI | 1 | Partially Supported | Minor | Medium |
| E-06 | Spin-orbit interaction is moderate | 2 | Unsupported | Minor | High |
| E-07 | ν = 1.2, ψ = 0.5 for the 2D infinite-randomness point | 1 | Supported | none | High |
| E-08 | Bc increases on cooling and diverges in most systems | 1 | Partially Supported | Minor | High |
| E-09 | Re-entrance reported earlier in granular films | 1 | Supported | none | Medium |
| F-01 | New platform for QGS | 2 | Partially Supported | Major | Medium |
| F-02 | Extends quantum criticality beyond 2D and 3D | 2 | Unsupported | Minor | Medium |

Counts: 9 Supported, 26 Partially Supported, 6 Unsupported, 0 Contradicted, 2 Cannot Evaluate. Severities: 0 Critical, 14 Major, 20 Minor.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nat. Commun. 10, 3633 (2019) (paper's Ref. 28) | full_text | confirmed |
| C-002 | Yadav et al., Sci. Rep. 13, 22701 (2023) (Ref. 41) | full_text | confirmed |
| C-003 | Wang, Liu, Ji and Wang, Rep. Prog. Phys. 87, 014502 (2024), read as arXiv:2312.07354 (Ref. 27) | full_text | confirmed |
| C-004 | Kovács and Iglói, Phys. Rev. B 82, 054437 (2010), read as arXiv:1005.4740 (Ref. 46) | full_text | confirmed |
| C-005 | Tamir et al., Sci. Adv. 5, eaau3826 (2019), read as arXiv:1804.04648 (not cited by the paper) | full_text | confirmed |
| C-006 | Poojary et al., J. Alloys Compd. 1058, 186937 (2026), read as arXiv:2603.00954 (Ref. 32) | full_text | confirmed |
| C-007 | Giazotto et al., Rev. Mod. Phys. 78, 217 (2006), read as arXiv:cond-mat/0508093 (not cited by the paper) | full_text | confirmed |
| C-008 | Postolova et al., Sci. Rep. 7, 1718 (2017) (Ref. 43) | abstract | confirmed |
| C-009 | Wang et al., Sci. Adv. 10, eadp1402 (2024) (Ref. 29), abstract read from the OpenAlex record | abstract | confirmed |
| C-010 | Del Maestro et al., Phys. Rev. Lett. 101, 035701 (2008), abstract read as arXiv:0802.3900 (Ref. 45) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary information (Figs. S1–S3) was not available: it is not on the arXiv listing and the paper has no published version. C-01 and A-08 are Cannot Evaluate for that reason, and the exponents of C-02, D-03 and D-07 could not be traced to their scaling plots.
- Refs. 29, 43 and 45 were read as abstracts only (Ref. 29 from the OpenAlex record, because the publisher's site refused the request and no preprint was found). Whether Ref. 29 attributes its anomaly to spin-orbit interaction, as the paper says, was not checked.
- Refs. 32, 27, 46 and the two sources this review brings in were read as arXiv preprints, not in their published versions; differences were not checked. Ref. 32's supplementary information was not available.
- Refs. 17–23, 39, 42, 44, 47 and 48 were not read; only their records were checked where an identifier could be found.
- All values taken from figures were read from the PDF's raster images (about 200–260 pixels per inch as embedded), with the reading uncertainties stated in 00_extraction.md. Curves that overlap within a line width could not be separated, which limits what can be said about the 13 nm crossings near 2 T.
- The heating estimate uses a cooling law and coupling constants measured for elemental metals; it is an order of magnitude and depends on a current and bar width the paper does not give.
- That high-field superconducting magnets retain fields of mT order (checklist item P-27) is recalled and was not verified in this run.
- No raw data were available; nothing was reanalysed beyond what can be read from the figures.
- Phase 7 was done by a separate agent that had the phase files but not the reasoning behind them. It changed one verdict (D-03, from Unsupported to Partially Supported) and corrected several statements; 07_verification.md lists them.
- The review was made by an AI model without a human check. It is a draft for a qualified person to verify.
