# Review of "Optical signatures of -1/3 fractional quantum anomalous Hall state in twisted MoTe2"

| | |
|---|---|
| Paper | arXiv:2602.04561v1 (the listing gives Phys. Rev. Lett. 136, 056601 (2026); the published text was not read) |
| Notices on the paper | none found (arXiv listing, Crossref, OpenAlex) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports optical detection of a fractional quantum anomalous Hall (FQAH) state at hole filling ν = −1/3 in twisted bilayer MoTe2. The magnetometry holds up: a hysteresis loop and a separate remanent-signal island near the −1/3 marker, weaker, colder and narrower in displacement field than at −2/3 and −1. The step from ferromagnetism to an FQAH state does not. That step needs an incompressible state at the filling with Chern number 1/3. The photoluminescence (PL) shows no clear incompressible feature at −1/3, nothing identifiable follows the "−1/3" guide line across magnetic field, and the two guide lines in Fig. 4(a) are drawn with the same slope, that of Chern number about 1. The exact diagonalization shows that a fractional Chern insulator is possible in a single-band model, not that the device hosts one.

**In plain language.** The authors see that electrons in a layered crystal become magnetic when there is one hole for every three moiré cells. They argue that this is an exotic "fractional" state that should conduct only along its edges in a precise way. The data shown demonstrate the magnetism but not the exotic property.

## 2. What the paper establishes

- Ferromagnetic response at ν ≈ −1, −2/3 and −1/3 at 1.5 K, tunable and suppressed by displacement field (C-01, C-03, C-04, D-01). The absence of a loop at −1/2 (C-05) is a useful internal contrast: ferromagnetism at −1/3 is not simply a smooth tail of the −1 state.
- Onset temperatures of about 11, 3.5 and 2.4 K, and the smallest field range and temperature at −1/3 (D-02, D-03).
- In the preprint versions of the cited earlier studies that were read, ferromagnetism ends at fillings of larger magnitude than 1/3 (C-02), and the sources read report no −1/3 FQAH state (G-02). So a magnetic signal at −1/3 is a new observation relative to them.
- Trion PL registers the ν = ±1 states clearly (B-01).
- The exact diagonalization gives three near-degenerate states separated by a gap (F-01).
- The placement of the "−1/3" guide in Fig. 4(a) is consistent: measured from the neutrality gap near n ≈ −0.7×10^12 cm^-2, the two guides are at 1.0 and 3.1×10^12, a ratio of one third.

All of the main-text data come from one device.

## 3. Main problems

### 3.1 Critical

#### I-1: The field dependence does not show a Chern number at −1/3 (E-01, E-02, E-03, E-05)

The claim of non-trivial topology rests on Fig. 4(a): PL maps at 0 to 4 T with two straight "eye guides". No extracted positions, fit or slope value appears in the main text; Fig. S5, which may hold them, was not available.

- Along the "−1/3" guide the 1, 2 and 3 T maps show no local PL minimum or energy jump whose movement could be followed.
- A Chern number of 1/3 moves a state by C eB/h × 4 T = 3.2×10^10 cm^-2, about 4 pixels on this axis, far less than the width of the intensity variations.
- Both guides have the same slope, 13.1 and 13.3 pixels over 4 T, about 2.5×10^10 cm^-2/T. That is the slope for |C| ≈ 1. The text says the −1 slope is steeper, and a −1/3 FQAH state needs a slope one third as large. The drawing matches neither (E-03).

![Fig. 4(a) with the slope a C = 1/3 state would have](figures/fig4a_slope.png)

*Compare the white "−1/3" guide, drawn by the paper's authors, with the green dashed line, which the reviewer drew from the same starting point with one third of the guide's slope: what C = 1/3 predicts relative to a C = 1 line. From Fig. 4(a) of Pan et al., arXiv:2602.04561v1 (arXiv non-exclusive distribution licence); cropped, enlarged and overlaid by the reviewer.*

The guides are drawn by eye, and the supplement may contain a fit that differs from them. What would resolve this is the fitted position of each feature against field, with uncertainties, both field signs, and the fitted Chern numbers.

#### I-2: Ferromagnetism is reported as a fractional quantum anomalous Hall state (G-01, G-07, G-05)

An FQAH state needs broken time-reversal symmetry, an incompressible state at the filling, and a fractional Chern number. Only the first is shown. The PL has at most a change of slope at −1/3 (I-3), and the Chern number is not determined (I-1). Ferromagnetism does not discriminate: Cai et al. see it at compressible fillings near −0.4 to −0.5 [C-001], Fig. 2(d) here shows RMCD of the same size at −1/2, and He et al. find a ferromagnetic charge-density wave (CDW) competitive at −1/3 [C-006]. The narrower statement that survives, ferromagnetism near −1/3, is not a weaker form of an FQAH state, which is why these are graded Critical. The conclusions themselves name transport quantization as the next step; the title and abstract nevertheless state a detection.

### 3.2 Major

#### I-3: The PL does not show the features the text reports (B-02)

In Fig. 1(c) the text reports prominent features at all three fillings. Only −1 is clear (intensity step and blueshift); the −2/3 marker shows none and the −1/3 marker a change of slope. Fig. 1(d) shows no ridge or minimum along either fractional arrow. Line cuts of PL intensity and energy would settle this.

#### I-4: The exact diagonalization does not exclude a charge-density wave or identify the observed state (F-03, F-05)

Fig. 4(d) is the occupation of momentum orbitals in one eigenstate. Such an eigenstate has translation-invariant density whether or not charge orders, and a localized crystal has a flat momentum distribution, so uniformity does not rule out a CDW. The usual test is the density structure factor on clusters that admit the ordering momenta [C-005]; cluster shape and parameters are not in the main text. The calculation keeps one band, although the introduction states that mixing with the next band is substantial, and He et al. find that the −1/3 FCI survives only where mixing is negligible [C-006].

## 4. Minor and cosmetic points

- A-03: the figures put ν = −1 at about 3.1 to 3.9×10^12 cm^-2 from neutrality against the stated 3.59, with unstated offsets between data sets (about 0.7×10^12 in Fig. 4(a)). The labels in Fig. 2 agree with 3.59.
- D-08: the second device is only in Fig. S4, which was not available; the main-device result does not depend on it.
- D-04: "minimal dependence on the electric field" at −1/3 is the opposite of Fig. 3(e), where the signal is confined to |D/ε0| ≲ 50 mV/nm.
- F-04: ref. [50] is cited for homogeneity of an FCI ground state; it stresses that the density of such a state is non-uniform [C-008].
- A-02: Fig. 1(b) shows a single-particle gap, not an interaction gap; model parameters are not given.
- B-03: nothing tests topology on the electron side.
- D-05: half the carrier density at −1/3 would lower the ordering temperature without weaker pair exchange.
- D-06: no spin gap or mixing effect is measured to support the particle-hole explanation.
- D-07 and G-06: uniformity rests on Fig. S3; why others saw no signal cannot be tested here. The twist angle is a further possible difference.
- F-02: excited states are not plotted under flux.
- G-03: the cited "resistance anomalies" near −1/3 are insulating states at large displacement field [C-009] [C-010].
- D-02: no criterion or uncertainty is given for the Curie temperatures (no change of verdict).

## 6. References

[19], [20], [21], [25], [28], [30] and [41] support the uses checked. [31], [32] and [42] support them in part. [33] supports the band-mixing statement and in addition favours a CDW at −1/3. [34] supports the competition statement. [50] does not support the appeal to homogeneity. All were read as arXiv versions. Records of the references checked match; [7] carries an erratum on which no claim depends.

## 7. Methods

- **RMCD:** sound for showing ferromagnetism; sweep rate, Tc criterion and power dependence are not stated.
- **PL and Středa analysis:** the weak point. Eye guides stand in for extracted positions and a fit.
- **Calibration:** the gate-to-density conversion and the offsets in n are not given, and markers move between figures.
- **Replication:** second spot and device are only in the supplement.
- **Exact diagonalization:** single band, one parameter point, no structure factor.
- **Availability:** no data or code statement; the supplement is not posted with the preprint.

## 8. What would settle the open questions

The first two form the smallest set that would resolve the Critical findings.

1. Fitted PL feature positions at −1/3 against field (both signs, higher fields if possible), with C and its uncertainty, shown beside −1 and −2/3.
2. Failing that, transport with R_xy near 3h/e² and small R_xx at zero field.
3. Line cuts of PL intensity and energy at zero field, with one stated density calibration.
4. The supplement (Figs. S1–S5), posted with the preprint, with the second device's calibration.
5. ED with structure factor, stated clusters and parameters, and two bands.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: ferromagnetic states at −1, −2/3, −1/3, field tunable | established |
| D-02: Curie temperatures about 11, 3.5, 2.4 K | established |
| D-03: −1/3 has the narrowest field range and lowest temperature | established |
| E-01: −1/3 PL disperses with field, consistent with non-trivial origin | not established |
| E-05: slopes show the −1/3 state is non-trivial | not established |
| F-05: ED supports a topologically non-trivial state | established in part |
| G-01: detection of a −1/3 FQAH state | not established |
| G-07: experiment and theory support a non-trivial fractional state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual-gated rhombohedral bilayer | 1 | Supported | none | Medium |
| A-02 | Flat C = −1 band, gapped | 1 | Partially Supported | Minor | Medium |
| A-03 | Moiré density and twist angle | 1 | Partially Supported | Minor | Medium |
| B-01 | PL suppression and blueshift at correlated states | 1 | Supported | none | High |
| B-02 | Prominent PL features at all three fillings | 2 | Partially Supported | Major | Medium |
| B-03 | Electron side non-magnetic and trivial | 1 | Partially Supported | Minor | Medium |
| C-01 | Ferromagnetism at −1, −2/3, −1/3, field tunable | 2 | Supported | none | Medium |
| C-02 | Absent in earlier reports | 2 | Supported | none | Medium |
| C-03 | RMCD enhanced near correlated fillings | 2 | Supported | none | Medium |
| C-04 | Switching loop at −1/3 | 2 | Supported | none | High |
| C-05 | No loop at −1/2 | 1 | Supported | none | High |
| D-01 | Field suppression at −1 | 1 | Supported | none | High |
| D-02 | Curie temperatures | 2 | Supported | none | Medium |
| D-03 | −1/3 most fragile | 2 | Supported | none | High |
| D-04 | Minimal field dependence at −1/3 | 1 | Contradicted | Minor | High |
| D-05 | Weaker exchange at −1/3 | 2 | Partially Supported | Minor | Medium |
| D-06 | Particle-hole asymmetry explains fragility | 2 | Unsupported | Minor | Medium |
| D-07 | Spatial uniformity | 2 | Cannot Evaluate | Minor | Low |
| D-08 | Reproduced in a second device | 2 | Cannot Evaluate | Minor | Low |
| E-01 | PL at −1/3 disperses with field | 3 | Unsupported | Critical | Medium |
| E-02 | Linear shift of both states | 3 | Unsupported | Critical | Medium |
| E-03 | −1 slope steeper | 3 | Unsupported | Major | Medium |
| E-04 | Středa criterion | 1 | Supported | none | High |
| E-05 | Slopes show −1/3 is topological | 3 | Unsupported | Critical | Medium |
| F-01 | Three ground states and a gap | 1 | Supported | none | Medium |
| F-02 | Spectral flow over three flux quanta | 1 | Partially Supported | Minor | Medium |
| F-03 | Uniform occupation rules out CDW | 2 | Unsupported | Major | Medium |
| F-04 | Uniformity matches an FCI, citing [50] | 2 | Contradicted | Minor | High |
| F-05 | ED supports the interpretation | 2 | Partially Supported | Major | Medium |
| G-01 | Detection of a −1/3 FQAH state | 3 | Unsupported | Critical | Medium |
| G-02 | −1/3 FQAH previously elusive | 1 | Supported | none | Medium |
| G-03 | Resistance anomalies near −1/3 | 1 | Partially Supported | Minor | High |
| G-04 | Theory: band mixing and CDW competition | 1 | Supported | none | High |
| G-05 | Sequence of QAH states identified | 2 | Partially Supported | Major | Medium |
| G-06 | Fragility may explain earlier absence | 1 | Cannot Evaluate | Minor | Medium |
| G-07 | Conclusion: topologically non-trivial | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cai et al., Nature 622, 63 (2023), arXiv:2304.08470v2 | full_text | confirmed |
| C-002 | Park et al., Nature 622, 74 (2023), arXiv:2308.02657v1 | full_text | confirmed |
| C-003 | Xu et al., PRX 13, 031037 (2023), arXiv:2308.06177v3 | full_text | confirmed |
| C-004 | Anderson et al., Science 381, 325 (2023), arXiv:2303.17038v1 | full_text | confirmed |
| C-005 | Reddy et al., PRB 108, 085117 (2023), arXiv:2304.12261v3 | full_text | confirmed |
| C-006 | He, Simon, Parameswaran, arXiv:2505.06354v1 | full_text | confirmed |
| C-007 | Wang et al., PRL 132, 036501 (2024), arXiv:2304.11864v2 | full_text | confirmed |
| C-008 | Liu et al., PRB 111, L201105 (2025), arXiv:2402.04303v3 | full_text | confirmed |
| C-009 | Park et al., arXiv:2503.10989v1 | full_text | confirmed |
| C-010 | Xu et al., arXiv:2504.06972v2 | full_text | confirmed |
| C-011 | An et al., Nat. Commun. 16, 5131 (2025), arXiv:2407.13674v1 | full_text | confirmed |
| C-012 | Lu et al., Nature 626, 759 (2024), arXiv:2309.17436v4 | full_text | confirmed |
| C-013 | Xie et al., Nat. Mater. (2025), arXiv:2405.16944v2 | full_text | confirmed |
| C-014 to C-027 | Paper's background refs. [1]–[7], [9], [12]–[14], [22], [49] and the erratum to [7] (record check only) | metadata | unverified |

## Appendix C: Limits of this review

- Only arXiv v1 was reviewed. The published version and its supplemental material were not read (publisher pages answered 403). Figs. S1–S5 and the ED details were unavailable; verdicts on E-01, E-02 and E-05 could change if they contain fitted positions.
- Positions and slopes were read from the embedded figure images. Treating the dark gap in each PL map as charge neutrality is the reviewer's reading. The line cuts of Figs. 1(c) and 4(a) were reconstructed from colour maps; parts of two Fig. 4(a) panels are saturated.
- Sources were read as arXiv versions. The sources that findings rely on (C-001 to C-013) were opened and confirmed; verification is marked partial because background references of the paper listed in the checklist phase (C-014 to C-027) were checked by record only.
- The search for earlier −1/3 results was limited to the sources listed; novelty was not searched exhaustively.
- Ref. [49] and the other background references were not read. The benchmark sources of the core checklist cards were not opened in this run.
