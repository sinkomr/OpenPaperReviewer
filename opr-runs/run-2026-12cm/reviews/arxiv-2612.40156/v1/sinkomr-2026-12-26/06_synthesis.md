# Review of "Field-induced intermediate phases via quantum–entropic competition in the triangular supersolid magnet K2Co(SeO3)2"

| | |
|---|---|
| Paper | arXiv:2612.40156, v1 |
| Notices on the paper | none found (arXiv listing, which notes acceptance in Physical Review X) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports specific heat to 24 T, magnetization, THz spectroscopy and magnetocaloric curves on K2Co(SeO3)2, with tensor-network calculations. The main phase-boundary dome, the THz modes and the fitted exchange constants hold up, and there are weak extra specific-heat features near both ends of the 1/3 plateau. The interpretations go further than the evidence. The most important problem is the bond-nematic identification: in Fig. 5(g), the calculated state labelled up-up-down already favours the same bond direction as the state identified as nematic, although symmetry forbids any preference there. The low-field crossover presented as new was reported in 2024 in a work the paper cites, and the nematic order cannot be a remnant of the Ψ supersolid, which keeps the lattice rotation symmetry. The abstract and summary call the phase only potential or putative, but the introduction says the simulations establish it.

**In plain language.** The measurements map how this magnet's ordered states appear and disappear as temperature and magnetic field change. The broad map is convincing. The claim of a new "hidden" kind of order near 20 tesla is not shown by what is in the paper. The supplementary material, which may answer some questions, was not available.

## 2. What the paper establishes

- A dome-shaped transition into the up-up-down phase with a maximum of 11.2 K, nearly symmetric about 9.6 T (A-04), with sharp λ peaks consistent with three-state Potts order (A-03). The field coverage of the calorimetry is extensive.
- A second, weak specific-heat feature between 18.8 and 19.8 T (B-01), and broad Schottky-like maxima in the polarized state whose field slope matches a gap opening at gµB per tesla (B-04).
- Two sharp THz magnon modes with opposite field slopes (C-01), and exchange constants Jxy = 0.217 meV, Jz = 2.90 meV, gz = 7.63 that reproduce them; an independent linear spin-wave recalculation agrees (C-03).
- Magnetocaloric T(H) curves to high field with little hysteresis (D-01).
- Calculated heat capacity and isentropes that broadly reproduce the measured dome (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The bond-nematic identification is not supported (E-06, E-07, F-01)

The evidence shown is a snapshot of transverse bond correlations at one field and temperature (Fig. 5(f), h = 2.86, t = 0.05) with horizontal bonds strongest. Fig. 5(g) (t = 0.032), labelled up-up-down, shows the six bonds around a down spin as two dark-red horizontal and four pink diagonal ones. A symmetric three-sublattice up-up-down state is unchanged by a 120° rotation about that site, so the three bond directions must be equal. On the figure's colour scale the contrast in (g) is at least as large as in (f). Either the calculation imposes a horizontal preference, and then the preference at t = 0.05 cannot be read as nematic order; or rotation symmetry stays broken in the state the paper calls up-up-down, which the paper neither says nor allows for (Fig. 1(c)), and then the preference does not mark a separate intermediate regime. The rendering's lighting darkens horizontal rods somewhat, much less than this contrast. No order parameter against temperature or bond dimension is shown in the main text; the supplement was not available. The verdict has Medium confidence for that reason. The abstract's "potential" and the summary's "putative" do not lower the severity: the introduction states the phase as established, Fig. 3(c) labels it, and the hedged form rests on the same snapshot.

Separately (E-07, Major), the text calls the nematic order the composite left behind when the Ψ supersolid melts, and says Ψ breaks C3. A √3×√3 state (wavevectors ±K) keeps the 120° lattice rotation about every site, and uniform products of its order parameters are rotation scalars. The text's C3 is the choice among three sublattices, a translation symmetry. A nematic state would need its own spontaneous breaking; the proposed domain-wall mechanism is left to unpublished work. The statement that the scenario "naturally accounts" for the anomaly (F-01) therefore has no support beyond an energy scale of order Jxy.

![Bond correlations of Fig. 5(f,g)](figures/fig5fg.png)

*Compare the bond colours in (g), labelled up-up-down: horizontal bonds at the down spins are dark red, diagonal ones pink (colour scale below: in-plane bond correlation). From Fig. 5 of Shin et al., arXiv:2612.40156v1; CC BY 4.0; cropped to panels (f) and (g) and the colour bar, and reduced in size.*

### 3.2 Major

#### I-2: The high-field feature and the intermediate-regime synthesis (B-02, F-03, F-04)

A second specific-heat feature exists, mostly as a shoulder. It is not shown to be a phase transition of the whole sample, and the supersolid it is said to lie "above" is not observed (the paper says so). Fig. 3(c) puts the two lines 0.2-0.4 T apart, 1-2 % of the field: a second or tilted crystallite (8-11°) is one possibility that nothing in the paper excludes, though the 17 T data give no clear sign of it; the sample is not described. Ref. [30] saw a split anomaly in magnetization at 17.5 T on its own sample [C-002], which favours an intrinsic feature, but this paper's 17 T curve has a single peak. The abstract's "both SS states evolve ... through intermediate crossover regimes" (F-03) and "hierarchical sequences of symmetry breaking transitions" (F-04) should be narrowed to what is seen: a crossover at low field and an unidentified weak feature at high field. Resolution: a second characterized crystal, two field angles, and a second thermodynamic probe.

#### I-3: The low-field crossover: priority, boundary and mechanism (A-07, A-08, A-11)

A broad specific-heat feature does move up from the zero-field 0.8 K hump. But the paper's own reference [28] already reported a broad crossover line from that bump into the up-up-down phase, below the Potts line, to about 2.6 T [C-009] (A-11). Above about 1.4 T the feature here is a shoulder without a stated criterion, and positions in Figs. 2(b) and 3 differ by up to 0.45 K (A-07). The "polarity freezing at the Zeeman scale" is not tested: the points move at about 1 K/T while gzµB/kB is 5.1 K/T (a simple two-level maximum would move at 2.1 K/T), and gapped magnons are an untested alternative (A-08).

## 4. Minor and cosmetic points

- A-01: "0.3 K" and "0.8 K" at "0.3 T" are the zero-field values; the figures give about 0.45 K and 1.0-1.2 K at 0.3 T.
- A-02: "confirming the Y-type SS" from calorimetry alone should read "consistent with".
- A-05: orange points end near 3.3 T, not 4 T.
- A-06: the boundary is taken to 0.7 T at 2 K from broad dM/dH maxima, where there is no specific-heat peak. Ref. [28] reports an endpoint of the specific-heat line near 1.05 T and 4.5 K [C-009]; Ref. [30] an apparent termination near 1.1 T and 4.5 K that may reflect vanishing entropy [C-002].
- A-09: slow approach to the plateau at 2 K follows from thermal rounding (gµB × 0.7 T is only 1.8 kB × 2 K).
- A-10: the field-reduced Z6 anisotropy is asserted.
- B-03: the difference from Ref. [30] is larger than a lower maximum temperature.
- B-05: the polarized state breaks no symmetry; "PM-UUU transition" is a crossover.
- B-06: extrapolations have no uncertainty; demagnetizing field reaches 0.27 T.
- B-07: the conjectured 19-20 T window disagrees with Hc2 = 19.8 and Hc3 = 20.3 T.
- B-08: Ref. [30] measured to 30 T; it does not say a 20 T saturation field limits measurements.
- C-02: Fig. 4 panel labels (RCP, LCP) reverse the caption; the text cites Fig. 4(b) for Fig. 4(c).
- C-04: interlayer test not available (Cannot Evaluate).
- C-05 (cosmetic): the factor 1/2 in Eq. (1) needs a sum over ordered pairs.
- D-02: isentropes following a phase boundary are ordinary thermodynamics [C-007].
- E-01: Ref. [25] supports the Ψ state for the model [C-003], but the paper's own iDMRG data are in the unavailable supplement and an earlier 2D DMRG study draws a V-type high-field phase [C-004]; "establish" is better as "favour".
- E-02: Ref. [23] is DMRG, not semiclassical or mean field; Ref. [24] is an erratum.
- E-04: at h = 2.86 the calculated upper feature is a broad hump with twice the measured separation.
- E-05: α = 0.1 lies outside 0.07-0.08 and no calculation at the fitted value is shown.
- F-02: zero-field ordering temperatures do not bound those near saturation.
- F-05: a high-field double feature and a low-field crossover were reported before.
- Elsewhere: Sec. II A cites Fig. 1(c) for Fig. 2(c); the text compares h = 2.50 with 18 T while Fig. 5(c) shows 17.0 T; the MCE start temperature of 1.5 K matches no curve; fields are given as up to 24, 25 and 28 T for different probes; Ref. [31] is a placeholder; Ref. [9] swaps given and family names [C-010].

## 6. References

Ref. [25] supports its use. [28], [29], [30], [23] and [24] support in part: [28] also pre-reports the crossover; [29]'s finite-field picture has no meeting point at 0.7 T; [30] does not state the measurement limit attributed to it; [23] is DMRG; [24] is the erratum of the article that carries the result. All were read as arXiv versions.

## 7. Methods

Sound: wide and dense calorimetry; a THz determination of the Hamiltonian that checks out; up and down magnetocaloric sweeps. Gaps: no methods section or sample description; no stated criteria or uncertainties for weak anomalies; tensor-network convergence deferred to a supplement that was not available; no data or code statement.

## 8. What would settle the open questions

1. Bond energies in all three directions against temperature, bond dimension and initial state at h = 2.86, showing zero anisotropy in the up-up-down and paramagnetic states (smallest set for I-1).
2. Cp on a second characterized crystal and at two field angles, plus a symmetry-sensitive probe (ultrasound or optical anisotropy) between the two high-field lines.
3. Lattice-subtracted Cm at 0.3-3 T compared with a finite-temperature calculation.
4. The supplement, with iDMRG energies against width and bond dimension.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: low-field polarity crossover | established in part |
| B-02: additional high-field phase transition | established in part |
| E-06: bond-nematic phase | not established |
| F-03: both SS states melt via intermediate regimes | established in part |
| F-04: hierarchical symmetry-breaking sequences | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two anomalies below 1 T | 1 | Contradicted | Minor | High |
| A-02 | BKT assignment and Y-type SS | 2 | Partially Supported | Minor | Medium |
| A-03 | lambda peak and Potts transition | 1 | Supported |  | High |
| A-04 | dome maximum and symmetry | 1 | Supported |  | High |
| A-05 | magnetization and heat-capacity boundaries | 1 | Partially Supported | Minor | High |
| A-06 | boundary convergence at 0.7 T, 2 K | 2 | Unsupported | Minor | Medium |
| A-07 | low-field polarity crossover | 2 | Partially Supported | Major | Medium |
| A-08 | Zeeman-scale freezing mechanism | 2 | Unsupported | Major | Medium |
| A-09 | transverse fluctuations from slow plateau | 2 | Unsupported | Minor | High |
| A-10 | field-reduced Z6 anisotropy | 2 | Unsupported | Minor | Medium |
| A-11 | novelty of the low-field crossover | 3 | Contradicted | Major | High |
| B-01 | secondary high-field anomaly | 2 | Supported |  | High |
| B-02 | second high-field phase transition | 3 | Partially Supported | Major | Medium |
| B-03 | comparison with earlier double peak | 2 | Partially Supported | Minor | Medium |
| B-04 | polarized-state Schottky peak | 1 | Supported |  | High |
| B-05 | PM-UUU called a transition | 1 | Unsupported | Minor | High |
| B-06 | extrapolated critical fields | 2 | Partially Supported | Minor | Medium |
| B-07 | supersolid below 0.3 K at 19-20 T | 2 | Unsupported | Minor | Medium |
| B-08 | saturation field limits measurements | 1 | Partially Supported | Minor | High |
| C-01 | two magnon modes | 1 | Supported |  | High |
| C-02 | circular-polarization selection | 1 | Partially Supported | Minor | High |
| C-03 | exchange constants from fit | 2 | Supported |  | High |
| C-04 | interlayer exchange ruled out | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | Hamiltonian as written | 1 | Partially Supported | Cosmetic | High |
| D-01 | magnetocaloric curves | 1 | Supported |  | High |
| D-02 | heating attributed to attempted transitions | 1 | Unsupported | Minor | High |
| E-01 | Psi ground state | 2 | Partially Supported | Minor | Medium |
| E-02 | why V was previously favoured | 1 | Partially Supported | Minor | High |
| E-03 | calculation reproduces phase diagram | 2 | Supported |  | Medium |
| E-04 | calculated two-peak structure | 2 | Partially Supported | Minor | High |
| E-05 | rounded anisotropy | 2 | Unsupported | Minor | High |
| E-06 | bond-nematic phase from simulations | 3 | Unsupported | Critical | Medium |
| E-07 | nematic as remnant of the Psi state | 3 | Contradicted | Major | High |
| F-01 | bond nematic explains the anomaly | 3 | Unsupported | Major | Medium |
| F-02 | energy-scale argument against supersolid | 2 | Partially Supported | Minor | Medium |
| F-03 | both SS states melt via intermediate regimes | 2 | Partially Supported | Major | Medium |
| F-04 | hierarchical symmetry breaking | 3 | Partially Supported | Major | Medium |
| F-05 | richer than the canonical sequence | 3 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Zhu et al., doi:10.1038/s41535-025-00791-2 | full_text | confirmed |
| C-002 | T. Chen et al., arXiv:2402.15869 | full_text | confirmed |
| C-003 | Y. Xu et al., doi:10.1103/PhysRevB.111.L060402 | full_text | confirmed |
| C-004 | D. Sellmann et al., doi:10.1103/PhysRevB.91.081104 | full_text | confirmed |
| C-005 | D. Yamamoto et al., doi:10.1103/PhysRevLett.112.127203 | full_text | confirmed |
| C-006 | R. Zhong et al., doi:10.1103/PhysRevMaterials.4.084406 | full_text | confirmed |
| C-007 | M. Garst et al., doi:10.1103/PhysRevB.72.205129 | full_text | confirmed |
| C-009 | M. Zhu et al., doi:10.1103/PhysRevLett.133.186704 | full_text | confirmed |
| C-010 | L. Nie et al., doi:10.1073/pnas.1406019111 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not available (not on arXiv, TeX source holds the main text only, no publisher page yet). C-04 and part of E-01 depend on it; E-06 might be answered by it.
- All sources were read as preprints or accepted manuscripts; published versions were not opened. Ref. [24]'s erratum was not opened.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- Refs. [1]-[22], [26], [27], [32]-[43] were checked at record level only; [40] is unpublished.
- The arXiv abstract page was read through a tool that paraphrases long text.
