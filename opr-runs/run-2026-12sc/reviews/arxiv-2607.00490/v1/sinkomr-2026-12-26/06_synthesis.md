# Review of "A Versatile Analytical Model for Fast and Accurate Determination of Feedline-Coupled Resonators for Superconducting Qubit Readout"

| | |
|---|---|
| Paper | arXiv:2607.00490v1 (published as IEEE TMTT 73, 8059 (2025); that version not opened) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a conformal-mapping and four-port network model of a feed-line-coupled λ/4 resonator in a flip-chip stack and tests it against Ansys simulations and one ten-resonator chip. The model, once completed, does what Table II says: a re-implementation reproduces its Q_c values within 3%, and they track full-wave simulation to 25% and resonance frequencies to better than 1%. As printed, however, the equations do not give these results; most importantly Eq. (2) uses one electrical length for two modes with different velocities, which halves Q_c and removes its dependence on coupler position. The experiment confirms the ordering of Q_c, but the model exceeds the measured values by 14-81%, the chip-spacing explanation offered does not cover that, and the close frequency agreement omits a kinetic-inductance shift that the paper itself estimates.

**In plain language.** The paper offers formulas that predict two key properties of the small resonators used to read out quantum bits. The predictions agree well with detailed computer simulation. Some printed formulas have errors or omissions, so a reader cannot use them as they stand. Against the real chip, frequencies come out close, but the predicted coupling strength is off by a sizeable amount.

## 2. What the paper establishes

- The network reduction to S'21 is correct (A-06), and the description of the approach is accurate (E-05).
- Calculated mode impedances agree with 2D simulation within the 10% scale (B-01), and a zero-thickness simulation shows that most of the offset comes from neglecting conductor thickness (B-04), a well-chosen control.
- Against full-wave simulation, f_r agrees within 1% (C-01, C-03). Coupler position barely moves f_r but changes Q_c about fourfold (C-06, C-07).
- A chip with ten resonators was built and measured at about 20 mK, with all ten dips identified (D-01); measured Q_c follows the predicted ordering (D-14).
- The prior-work descriptions of [14] and [15] are supported (E-02, E-03), λ ≈ 80 nm is a reasonable literature value (D-08), and closed-form evaluation is far cheaper than 3D simulation (E-01), though no timing is given.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The printed model does not reproduce the paper's results (A-01, A-02)

Eq. (2) has a single θ = βl_c, although Eqs. (17)-(18) give different ε_eff for the even and odd modes (5.01 and 5.47 at d = 5 µm, recomputed). With one θ, Res. 1, 2 and 7 give Q_c = 9.0, 15.8 and 25.0 ×10³ against 17.1, 30.7 and 54.1 in Table II, and the Fig. 7(b) sweep is nearly flat (18-20 ×10³ instead of 44 to 10.5). With separate θ_e and θ_o the table and figure are reproduced. Three smaller errors also have to be fixed first: Eq. (16) lacks (ε_r - 1), Eq. (23) lacks a factor 2 [C-004], and the port assignment conflicts with Eq. (2) (A-03 to A-05, minor). The results were evidently computed with the right expressions; the text needs to state them. Details and the recomputation table are in `05_methods.md`, Topic 1.

#### I-2: The quoted 20% bound on Q_c against simulation is exceeded (C-04)

Table II, Res. 7: model 54.1, simulation 43.3 ×10³, a 25% difference. Fig. 7(b) also reaches about 23% at l_s = 3000 µm. The f_r bound (<1%) holds.

#### I-3: Agreement with measured frequencies does not include a known shift (D-04)

The paper estimates L_k/L_g = 3.1% and says neither model nor simulation includes it (p. 11), and its p. 10 reading that the data lie closer to the model because simulations lack kinetic inductance does not hold, since the model lacks it too (D-07, minor). Applying 1/√1.031 to Res. 6 gives 6.074 GHz (model) and 6.116 GHz (simulation) against 6.165 GHz measured: the simulation is then closer. Raw model-data agreement is consistent with two offsets cancelling. This rests on the paper's own computed L_k, which was not measured.

#### I-4: Measured Q_c differs from the model far more than "closely" suggests, and chip spacing does not explain it (D-05, D-11)

(model - measured)/measured is 14-81% over the ten resonators. Fig. 12(c) lets h_s move Res. 6 only between 32.4 and 26.5 ×10³ over 9.5-11.5 µm; the measured value is 19.9 ×10³. Res. 2, near nominal spacing, is 17 against 30.7. Feed-line mismatch [C-006], the unassigned 7.6 GHz feature next to Res. 2, unmodelled coupling or fit bias remain open.

![Measured, modelled and simulated coupling Q of the ten resonators](figures/fig11b_qc.png)

*What to look at: the circles (measurement) lie below the triangles (model) for every resonator; the Res. 6 inset gap is about 10×10³. From Fig. 11(b) of Luo et al., arXiv:2607.00490 (published version CC BY 4.0); cropped to panel (b) and reduced in size.*

#### I-5: Versatility is proposed, not demonstrated (E-04)

The abstract states application to planar and 3D architectures. Only the top-grounded, edge-coupled flip-chip stack is computed against anything; planar, backside-metal and broadside forms have field plots and formulas only. Sec. II-D itself calls this "potential extensibility".

## 4. Minor and cosmetic points

- A-03, A-04, A-05: Eq. (16), Eq. (23), port labels (see I-1).
- A-07: the lumped-stub pad model is tested for one geometry; 1% in f_r, 25% in Q_c.
- A-08: spurious-mode suppression by interconnects is asserted, not shown.
- B-02, B-03: maximum impedance errors are about 0.7 and 1.7 Ω at d = 1 µm, not below 0.5 and 1.5 Ω.
- C-02, C-05, C-09: relative Q_c error reaches 23-25%; the bias is not strictly one-signed; [15] quotes under 20%.
- C-08, C-10: the causes given for model-simulation differences are untested.
- D-02: the chip does not vary coupler length or l_s, and d changes together with l_o; position dependence is checked against simulation only (Fig. 7).
- D-03: the 7.6 GHz attribution is untested.
- D-06: the Res. 6 downshift is 45 MHz (6.210 - 6.165), not 60 MHz.
- D-07: kinetic inductance accounts for the downshift from simulation, not for the closer match to the model.
- D-09, D-10: "agrees well to experimental characterizations" has no data or citation; the shift from 3.1% is 1.5%, not 2%.
- D-12: the h_s spread is comparable to [7], but the implied tilt (about 310 µrad) is about four times [7]'s (76 ± 35 µrad).
- D-13: f_r varies by about 100 MHz in each series, not 150 MHz; the model's Q_c range is 6×10³. "0.5 µm ± 1 µm" evidently means 10.5 µm.
- Cosmetic: Sec. II-C says "port 3" where the pad is on the open end.

## 6. References

[14] supports its use; [15] supports it; [7] supports it in part (tilt differs); [31] supports λ ≈ 80 nm in part (abstract only). [17], cited for Eq. (2), could not be opened; no finding rests on it. [18]-[22], the conformal-mapping sources, were confirmed as records only and not opened. All 32 reference records match.

## 7. Methods

Sound: the thickness control in Fig. 6(c); HFSS as an independent check of the network model; a complex notch fit with raw data shown for Res. 6. Gaps: equations incomplete or wrong as printed; no code or data; HFSS settings absent; no uncertainties; one chip; measured h_s and L_k not carried into the comparison; d and l_o confounded.

## 8. What would settle the open questions

1. Corrected Eqs. (2), (16), (23), the port convention, and code that regenerates Table II and Fig. 7.
2. Model f_r and Q_c at each resonator's local h_s, with L_k, against tabulated measurements with uncertainties.
3. A second package or cooldown with a characterised feed line, to test mismatch as the cause of the Q_c gap.
4. Resonators varying l_s and l_c at fixed d.
5. One FEM comparison each for planar and broadside forms.

There are no Critical findings; items 1-2 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: closed-form S21 giving accurate f_r and Q_c | established in part |
| C-03: f_r within 1% of simulation | established |
| C-04: Q_c within 20% of simulation | established in part (25%) |
| D-04: measured f_r confirms accuracy | established in part |
| D-05: measured Q_c aligns closely | established in part (ordering, not value) |
| E-01: fast, low computational cost | established |
| E-04: planar and 3D versatility | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The network reduction is right, but the printed inputs (Eqs. 2, 16, 23) do not reproduce the paper's own results until corrected. | 2 | Partially Supported | Major | High |
| A-02 | A single electrical length for both modes gives Q_c about half the Table II values and almost no position dependence. | 2 | Contradicted | Major | High |
| A-03 | Eq. (16) omits the factor (ε_r - 1); as printed it gives ε_eff ≈ 1.4 and Z0 ≈ 100 Ω. | 1 | Contradicted | Minor | High |
| A-04 | Eq. (23) lacks a factor 1/2: it gives 101.6 Ω for the Table I line, not about 50 Ω. | 1 | Contradicted | Minor | High |
| A-05 | In Eq. (2) ports 1 and 2 lie on different conductors, so this assignment gives /S'21/ ≈ 0.02 away from resonance. | 1 | Contradicted | Minor | High |
| A-06 | The port elimination is algebraically correct. | 1 | Supported | none | High |
| A-07 | The lumped stubs reproduce the FEM shift within 1% in f_r and 25% in Q_c, for one pad geometry. | 2 | Partially Supported | Minor | Medium |
| A-08 | No simulation or measurement with and without the interconnects is shown. | 1 | Unsupported | Minor | Medium |
| B-01 | The heat map stays within its 0.1-10% scale and my recomputed Z0 match the plotted calculation. | 1 | Supported | none | Medium |
| B-02 | At d = 1 µm Z0e differs by about 0.7 Ω. | 1 | Contradicted | Minor | High |
| B-03 | At d = 1 µm Z0e differs by about 1.7 Ω. | 1 | Contradicted | Minor | High |
| B-04 | The t = 0 simulation removes most of the offset, which is a direct test. | 2 | Supported | none | High |
| C-01 | Differences read 28-63 MHz, below 0.82%. | 2 | Supported | none | High |
| C-02 | The absolute bound and the trend hold; the relative error reaches about 23% at l_s = 3000 µm. | 2 | Partially Supported | Minor | High |
| C-03 | All ten Table II cases and the Fig. 7 sweep are below 0.82%. | 2 | Supported | none | High |
| C-04 | Table II gives 25% for Res. 7, above the stated 20%; the bound that holds is 25%. | 2 | Partially Supported | Major | High |
| C-05 | Model exceeds simulation in most cases but not at l_o = 0, and by a factor that varies from 1.02 to 1.25. | 1 | Partially Supported | Minor | High |
| C-06 | f_r varies by under 0.5% and Q_c by a factor of about 4 in both model and HFSS. | 2 | Supported | none | High |
| C-07 | Q_c falls about fourfold from the short end to the open end; the wording is already tentative and applies to this geometry. | 2 | Supported | none | Medium |
| C-08 | Spurious modes, impedance error and arc length are each plausible but none is quantified. | 2 | Unsupported | Minor | High |
| C-09 | [15] reports under 20% for h_s ≥ 7 µm; this paper reaches 25%. | 1 | Partially Supported | Minor | High |
| C-10 | No simulated ε_eff is reported for comparison. | 1 | Unsupported | Minor | High |
| D-01 | One chip with ten resonators was fabricated and measured; ten dips are seen. | 1 | Supported | none | High |
| D-02 | All four parameters are listed, but l_c and l_s are fixed and d changes with l_o, so the experiment does not test them separately. | 1 | Partially Supported | Minor | High |
| D-03 | No test of the attribution is shown; the feature sits beside the Res. 2 dip. | 2 | Unsupported | Minor | Medium |
| D-04 | Raw model and measurement agree closely, but the model omits a kinetic-inductance shift of about 1.5%, so the agreement is not accuracy at that level. | 2 | Partially Supported | Major | Medium |
| D-05 | Order and trend agree, but the model exceeds measured Q_c by 14% to 81%. | 2 | Partially Supported | Major | High |
| D-06 | Simulation 6.210 minus measurement 6.165 GHz is 45 MHz (Table II: 6.21 vs model 6.16 is 50 MHz). | 1 | Contradicted | Minor | High |
| D-07 | L_k accounts for the downshift from simulation, not for the closer match to the model, which omits L_k too. | 2 | Partially Supported | Minor | High |
| D-08 | Gubin et al. report about 80 nm for thick Nb films, rising only below 50 nm. | 1 | Supported | none | Medium |
| D-09 | No experimental characterization is shown or cited. | 1 | Unsupported | Minor | High |
| D-10 | 1 - 1/√1.031 = 1.5%, not 2%. | 1 | Contradicted | Minor | High |
| D-11 | The paper's own sensitivity curve gives Q_c ≥ 26×10³ for Res. 6 up to 11.5 µm, against 19.9×10³ measured. | 2 | Contradicted | Major | High |
| D-12 | The spread in mean spacing is comparable to [7], but the implied tilt is about four times that reported there. | 1 | Partially Supported | Minor | High |
| D-13 | f_r varies by about 100 MHz in each of model and simulation; 8×10³ is the simulation's Q_c range, the model's is 6×10³. | 1 | Contradicted | Minor | High |
| D-14 | Measured Q_c rises monotonically within each half as model and simulation do. | 1 | Supported | none | High |
| E-01 | Closed-form evaluation is far cheaper than 3D FEM; no timing is reported, but [15] shows a 1000-fold gain even for 2D FEM. | 1 | Supported | none | Medium |
| E-02 | [15] fits end-correction coefficients of its circular structure to 3D FEM. | 1 | Supported | none | High |
| E-03 | [14] treats a planar CPW coupler with equal mode velocities. | 1 | Supported | none | High |
| E-04 | Only the top-grounded, edge-coupled flip-chip case is validated; planar, backside-metal and broadside variants are untested proposals. | 2 | Partially Supported | Major | High |
| E-05 | Describes what Sec. II does. | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H.-X. Li et al., doi:10.1109/TQE.2023.3302371 | full_text | confirmed |
| C-002 | I. Besedin and A. P. Menushenkov, doi:10.1140/epjqt/s40507-018-0066-3 | full_text | confirmed |
| C-003 | G. J. Norris et al., doi:10.1140/epjqt/s40507-023-00213-x | full_text | confirmed |
| C-004 | M. Göppl et al., doi:10.1063/1.3010859 | full_text | confirmed |
| C-005 | S. Probst et al., doi:10.1063/1.4907935 | full_text | confirmed |
| C-006 | M. S. Khalil et al., doi:10.1063/1.3692073 | full_text | confirmed |
| C-007 | C. U. Lei et al., doi:10.1063/5.0003907 | full_text | confirmed |
| C-008 | A. I. Gubin et al., doi:10.1103/PhysRevB.72.064503 | abstract | confirmed |
| C-009 | N. Pinto et al., doi:10.1038/s41598-018-22983-6 | full_text | confirmed |
| C-010 | T. Jensen et al., doi:10.1109/TMTT.2007.909617 | metadata | unverified |
| C-011 | J. Krupka et al., doi:10.1109/TMTT.2006.883655 | abstract | confirmed |

## Appendix C: Limits of this review

- The IEEE published version was not opened; corrections made there would not be visible here.
- [17] and [18]-[22] not read; [23] and [31] read as abstracts.
- Preprint versions were read for [7], [14], [15] and others (see citations).
- Values read from figures carry the stated reading uncertainties.
- The re-implementation is the reviewer's own; its pad-resonator f_r differs from Table II by 28-46 MHz. The script is not part of this folder; its inputs and conventions are given in `05_methods.md`.
- No access to the authors' code, data or HFSS models.
