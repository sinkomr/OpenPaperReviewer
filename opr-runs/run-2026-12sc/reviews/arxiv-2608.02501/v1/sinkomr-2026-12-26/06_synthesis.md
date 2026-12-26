# Review of "Superconducting dome due to the Fano-Feshbach shape resonance in artificial high-Tc superlattices"

| | |
|---|---|
| Paper | arXiv:2608.02501v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pulsed-field transport on La2CuO4 / La1.55Sr0.45CuO4 superlattices with varying layer ratio L/d and concludes that a Fano-Feshbach shape resonance, as in the Bianconi-Perali-Valletta (BPV) theory, produces the superconducting dome, with multiband superconductivity and a BEC-to-BCS crossover. The data do show a dome in Tc against L/d and large, upward-curving resistive critical fields that are higher on the underdoped side. They do not test the proposed mechanism. The single most important reason is that each step from data to mechanism uses a signature that ordinary cuprate physics also produces, and no distinguishing quantity is measured. Some statements in the text also disagree with the paper's own figures, notably the position of the Hc2 maximum and of the insulator-metal transition.

**In plain language.** The authors grew layered copper-oxide films and measured how superconductivity responds to very strong magnetic fields. Superconductivity is strongest at an intermediate layer ratio, which is a solid observation. The claim that this confirms a particular theory goes well beyond what these measurements can show. Some statements in the text do not match the paper's own graphs.

## 2. What the paper establishes

- A superconducting dome in Tc against nominal L/d, 16 to 44 K (B-01).
- Resistive critical fields with upward curvature (D-01), larger on the underdoped side.
- The crossing of R(H) isotherms moves to lower field with underdoping (C-02) and is absent for the δ ≥ 0.15 samples in the measured range (C-03).
- The doping formula is stated as a formal average (A-02).
- ξ0 from the paper's procedure is shorter on the underdoped side (about 1.9-2.1 nm against 2.5 nm), within the limits of E-01 and E-02.
- Method strengths: isotherms shown for eight samples, two critical-field criteria shown side by side, descending-branch pulsed data.

## 3. Main problems

### 3.1 Critical

#### I-1: The mechanism is asserted, not tested (F-01, F-02)

The dome is compared with BPV calculations by colour overlays without a Tc scale (Fig. 8a, b). No Fermi surface, subband splitting, gap or spin-orbit coupling is measured. Changing L/d changes the nominal doping δ = 0.45(1 − L/d) and the well width together, so a geometric resonance is not separated from an ordinary doping dome. The text places the measured Tc maximum at 0.75 and the calculated one at 2/3 [C-008]; the Fig. 8b overlay is highest near 0.75 and the measured position is uncertain (B-02), so this is not counted for or against. A measurement that separates geometry from carrier density, or observes the predicted Fermi-surface change, would be needed.

#### I-2: Upward curvature does not show two bands (D-02)

The only evidence is the shape of resistive H50 and H100. The paper's own reference 37 reports the same positive curvature across bulk cuprates and questions whether the resistive field is Hc2 [C-001]. In high-field work on YBCO the resistive transition at T > 0 is vortex-solid melting [C-002]. Vortex physics, fluctuations and inhomogeneity are not excluded. Earlier two-band fits by the group [C-006] concern the same kind of resistive field, and no fit or gap measurement is shown here.

#### I-3: The BEC-to-BCS crossover has no dimensionless measure (F-03)

ξ0 changes between about 1.9 and 2.6 nm. Neither kFξ0 nor Δ/EF is given. An order-of-magnitude estimate gives kFξ0 from about 4 to 13 depending on which carriers are counted (assumed a = 0.378 nm).

### 3.2 Major

#### I-4: The critical-field maximum and the comparison with bulk (D-04, D-05)

A maximum on the underdoped side stands; the stated position does not. The text places the μ0Hc2(0) maximum at L/d ≈ 0.75. Fig. 8a shows about 61 T there and 70-71 T at 0.80-0.83; Fig. 6a shows 61 T against 73.5-78 T.

![Fig. 8d of the paper: the dashed Hc2 curve peaks near L/d = 0.81, not 0.75](figures/fig8d.png)

*What to look at: the red dashed curve. From Fig. 8d of Campi et al., arXiv:2608.02501v1; cropped.*

The "unlike bulk" comparison shows bulk Tc only; bulk YBCO Hc2 also has an underdoped peak, near p = 0.08 with a minimum near 0.11 [C-002].

#### I-5: The normal-state fit and what is built on it (C-06, C-07, F-06)

Fig. 4a plots "measured" 60 T resistances at about 1 K spacing, but Figs. 2 and 3 show at most about 14 isotherm temperatures per sample. s, A, B and all uncertainties are missing. With the normalization of Eq. 1, r0 + A·150² + B·150⁵ must be zero or negative. The Kondo temperatures, the regime labels and the "two components" statement rest on this fit.

![Fig. 4a: densely spaced 60 T points](figures/fig4a.png)

*What to look at: the spacing of the open circles compared with the isotherm temperatures of Fig. 2. From Fig. 4a of Campi et al., arXiv:2608.02501v1; cropped.*

#### I-6: Where the insulator-metal transition is (C-08, C-01, C-04)

The paper defines it by loss of the low-temperature upturn and puts it at L/d = 0.67. The measured 60 T points of the 0.75 sample show no upturn and its isotherms no crossing within range, Fig. 4b and 4c draw the line at 0.72-0.73, and one 0.67 sample flattens rather than staying linear. The reply that residual superconductivity hides a weak upturn at 0.75 cannot be excluded, hence medium confidence.

#### I-7: The coherence length (E-02)

The Fig. 7b values invert through Eq. 2 to fields unlike those of Fig. 8a (79 T against 38 T at 0.89; 92 T against 71 T at 0.80), and no rule connecting them is stated. The authors' earlier study gives other ξ0 values for two of the same compositions [C-007].

#### I-8: Criteria of the critical fields (D-03)

The normal-state reference is not defined. Several 1.5 K transitions are incomplete at the top of the measured range while H100 values up to 78 T are plotted, and no extrapolation is marked.

#### I-9: Transport regime names (C-05, C-10, C-11)

A Kondo origin is not separated from localization. No scattering rate supports "Planckian". No T² analysis supports a Fermi-liquid component.

#### I-10: Positions of the optima (B-02, E-03)

Tc at 0.75 (44.0 K) exceeds that at 0.78 by 0.4 K and one 0.67 point in Fig. 8a by about 1 K (the printed 0.67 values are 40.7 and 41.2 K), without uncertainties or repeats, and earlier papers of the group put the optimum at 2/3 [C-005]. Tcξ0 is largest for the 0.67 samples, by 7-13% over neighbours 0.07-0.08 away; this gives a broad maximum, not a resolved one at 2/3.

#### I-11: Absence of charge order (F-04)

No probe of charge order was used.

## 4. Minor and cosmetic points

- A-01, A-03: structure, Rashba coupling and low disorder are not characterized here.
- A-04: Fig. 6 reuses data from an earlier study that combined DC and pulsed magnets [C-006]; the caption says so, against the Sec. 3 statement that all data are pulsed descending-branch. The origin of the 0.44 and 0.50 series is not stated.
- E-01: ξ0 is shorter on the underdoped side, but a strictly monotonic fall is not resolved within the Fig. 7b error bars.
- A-05: "eight samples, δ ≈ 0.08-0.18" does not match the figures.
- B-03: Sec. 2 puts the Tc maximum at 0.66-0.7 with δ 0.10-0.12; both disagree with the data and formula.
- C-09: the bulk crossover doping is 0.16-0.195 in the cited work.
- D-06: the group's earlier paper already mapped seven compositions.
- F-05: the theory overlay is qualitative.
- F-07: ref. 37 does not discuss charge-density waves.
- F-08: the Chung theory is entry 69, not [68]; the Fig. 6 caption's [5] is also wrong.
- Text points to Fig. 5(a, b) and Fig. 6(b) where Figs. 6 and 7(b) are meant; Fig. 2 caption says "temperature" for field; Fig. 3 caption says d is shown and it is not.

## 6. References

Ref. 37 does not support the CDW sentence. Refs 38 and 39 support the bulk crossover value in part. Ref. 44 gives the fit equation for zero field above 50 K and a Tc optimum at 2/3. Ref. 46 is the source of part of the plotted critical-field data; ref. 47 has earlier DC data on compositions that reappear here. Ref. 55 is the calculation as described. All were read in full as preprints except ref. 38 (published). The other references were checked for record only.

## 7. Methods

Sound in outline: high-field transport with shown isotherms and two criteria. Gaps: no sample table or structural data, undefined Tc and normal state, unmarked extrapolations, an under-reported fit, mixed data sources, and no data statement.

## 8. What would settle the open questions

1. A measurement unique to the proposed mechanism (Fermi-surface change or two gaps at L/d = 2/3), or series that vary geometry at fixed carrier density. *(needed for I-1)*
2. A thermodynamic or thermal-conductivity Hc2, or spectroscopy of the gaps. *(I-2)*
3. Carrier density and gap across the series. *(I-3)*
4. A sample and provenance table with one rule for Hc2(0) and uncertainties.
5. A refit of measured points with all parameters.
6. Replicate samples between L/d = 0.6 and 0.8 at fixed d.

The first three are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: experimental validation of BPV theory | not established |
| F-02: dome due to the shape resonance | not established |
| B-01: superconducting dome observed | established |
| B-02: maximum Tc at 0.75, shifted from bulk | established in part |
| C-08: IMT at L/d = 0.67 | established in part |
| D-04: Hc2 maximum at 0.75 | established in part |
| D-02: persistent multiband superconductivity | not established |
| E-03: Tcξ0 peaks at 2/3 | established in part |
| F-03: BEC-to-BCS crossover | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Superlattice design with Rashba coupling | 2 | Partially Supported | Minor | Medium |
| A-02 | Formal doping formula | 1 | Supported | none | High |
| A-03 | Structurally cleaner platform | 2 | Partially Supported | Minor | Medium |
| A-04 | All data from the pulsed descending branch | 1 | Contradicted | Minor | High |
| A-05 | Eight samples span the full doping range | 1 | Contradicted | Minor | High |
| B-01 | Dome observed in AHTS | 2 | Supported | none | High |
| B-02 | Maximum Tc at L/d = 0.75 | 2 | Partially Supported | Major | Medium |
| B-03 | Maximum Tc at L/d 0.66-0.7 | 1 | Contradicted | Minor | High |
| C-01 | Isosbestic-like crossing below δ = 0.15 | 2 | Partially Supported | Major | High |
| C-02 | Crossing field falls with underdoping | 1 | Supported | none | Medium |
| C-03 | No crossing above δ = 0.15 | 1 | Supported | none | Medium |
| C-04 | Linear R(T) down to lowest T at δ = 0.15 | 2 | Partially Supported | Major | Medium |
| C-05 | Upturn is logarithmic and Kondo-like | 2 | Partially Supported | Major | Medium |
| C-06 | Fig. 4a shows measured 60 T resistances | 1 | Contradicted | Major | High |
| C-07 | Kondo temperatures define two regimes | 2 | Unsupported | Major | Medium |
| C-08 | IMT at L/d = 0.67 | 2 | Partially Supported | Major | Medium |
| C-09 | Bulk crossover at δ ≈ 0.18 | 1 | Partially Supported | Minor | High |
| C-10 | Planckian regime at δ ≈ 0.15 | 3 | Unsupported | Major | High |
| C-11 | Fermi-liquid T² on the overdoped side | 2 | Unsupported | Major | High |
| D-01 | Upward curvature of the resistive fields | 1 | Supported | none | High |
| D-02 | Curvature demonstrates multiband superconductivity | 3 | Unsupported | Critical | High |
| D-03 | H50 and H100 give a robust phase boundary | 2 | Partially Supported | Major | High |
| D-04 | Hc2 maximum at L/d ≈ 0.75 | 2 | Partially Supported | Major | High |
| D-05 | Underdoped side enhanced, unlike bulk | 3 | Partially Supported | Major | Medium |
| D-06 | No earlier systematic Hc2 map | 2 | Partially Supported | Minor | Medium |
| E-01 | ξ0 falls monotonically with underdoping | 2 | Partially Supported | Minor | Medium |
| E-02 | ξ0 from extrapolating ξ(T) | 2 | Partially Supported | Major | Medium |
| E-03 | Tcξ0 peaks at 2/3 | 2 | Partially Supported | Major | Medium |
| F-01 | Experimental validation of BPV theory | 3 | Unsupported | Critical | High |
| F-02 | Dome is due to the shape resonance | 3 | Unsupported | Critical | High |
| F-03 | BEC-to-BCS crossover | 3 | Unsupported | Critical | High |
| F-04 | No CDW instability | 3 | Unsupported | Major | High |
| F-05 | BPV captures the shape of the dome | 2 | Partially Supported | Minor | Medium |
| F-06 | Evidence for two components in the pseudogap | 3 | Unsupported | Major | Medium |
| F-07 | Ref. 37 cited for CDW competition | 1 | Partially Supported | Minor | Medium |
| F-08 | Chung theory cited as [68] | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ando et al. 1999 | full text (preprint) | confirmed |
| C-002 | Grissonnanche et al. 2014 | full text (preprint) | confirmed |
| C-003 | Balakirev et al. 2006 | full text | confirmed |
| C-004 | Legros et al. 2019 | full text (preprint) | confirmed |
| C-005 | Campi et al. 2024 | full text (preprint) | confirmed |
| C-006 | Campi et al. 2025 | full text (preprint) | confirmed |
| C-007 | Campi et al. 2026 | full text (preprint) | corrected |
| C-008 | Valletta et al. 2024 | full text (preprint) | confirmed |
| C-009 | Goldhaber-Gordon et al. 1998 | full text (preprint) | confirmed |
| C-010 | Gao et al. 2026 (ref. 36) | abstract | confirmed |
| C-011 | Logvenov et al. 2023 (ref. 43) | abstract | confirmed |
| C-012 | Publisher's Note related to ref. 45 | metadata | removed |
| C-013 | Ayres et al. 2022 (ref. 67) | abstract | confirmed |
| C-014 | Ayres et al. 2024 (ref. 68) | abstract | confirmed |
| C-015 | Chang et al. 2025 (ref. 69) | abstract | confirmed |

## Appendix C: Limits of this review

- Preprint versions were read for C-001, C-002 and C-004 to C-009; findings resting on C-006 and C-007 (A-04, E-02) rely on those versions.
- C-010, C-011 and C-013 to C-015 were read as abstracts only; no finding rests on their content beyond their identity. C-012 was dropped.
- Phase 7 was done in a separate context from phases 0-6.
- Values read from figures carry the reading errors given in the extraction.
- No raw data are available; no fit or extrapolation was redone.
- References other than those above were not read; checklist core-card benchmark sources were not opened and no finding rests on them.
