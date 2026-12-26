# Review of "Electrochemical Growth of Full Volume Meissner Effect Superconducting BKBO"

| | |
|---|---|
| Paper | arXiv:2609.30677v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Ba1−xKxBiO3 crystals electrochemically in three progressively controlled setups and reports that the potentiostatic three-electrode one gives a ten-fold sharper transition, potential-controlled substitution and a full-volume Meissner effect. The data do show that the Method 3 crystal has a narrower transition and a larger diamagnetic signal than the other two crystals. The narrowing is about 2–5 times, not 10. No composition is measured. Most important: the paper does not say whether the susceptibility is field-cooled or zero-field-cooled and applies no demagnetization correction, so "full volume Meissner effect" is not established.

**In plain language.** The authors improved their crystal-growing apparatus and their best crystal behaves better as a superconductor than the earlier ones. The evidence does not yet show that the whole volume of that crystal is superconducting, or why it improved.

## 2. What the paper establishes

- A detailed, reusable description of three growth setups with a fixed melt recipe and temperature.
- Methods 1 and 2 give crystals with onset near 32 K and broad transitions (C-01, B-01).
- One crystal from a potentiostatic 50 mV growth has a main transition near 21–23 K, a few times narrower than the others, and flat cubic facets (C-10, C-11). Its low-temperature screening signal is of order the full value.
- Crystal mass and volume are printed for each curve and are mutually consistent.
- The in-situ impedance and current record of a 35 mV growth, with fit error bars, shows a clear induction period and a rapid change between 5 and 15 h.

## 3. Main problems

### 3.1 Critical

#### I-1: "Full volume Meissner effect" is not established (C-08)

Fig. 4e reaches 4πχ ≈ −1.09 (about −1.13 relative to its +0.05 normal-state level). The protocol is not stated. Zero-field-cooled screening can be complete while field-cooled expulsion is small in a pinned superconductor [C-006], and an outer shell can screen a non-superconducting interior. The magnitude above 1 shows that demagnetization matters and was not corrected: a perfectly screening cube gives about −1.64 [C-005]. Calculation: apparent full screening is −1/(1−N); reading −1.13 as 100 % requires N ≈ 0.12, whereas for a cube-like crystal (N ≈ 0.39) it is about 70 %. The crystal's shape and orientation are not given, so even if “Meissner” is meant loosely as screening, “full” is not fixed. **Resolve with** field-cooled and zero-field-cooled curves, dimensions and orientation, and the corrected fraction. A large field-cooled signal with a small-N geometry would reverse this finding.

### 3.2 Major

#### I-2: The sharpening is a few-fold, and homogeneity is inferred (C-06, C-07)

No width is defined. From Fig. 1, widths for Methods 1/2/3 are 8.9/11.3/3.8 K (10–90 %) and 4.5/6.8/1.6 K (25–75 %); over four criteria the gain is 2.4–5.3. Method 3 also has a weak tail up to about 31 K and a kink near 22 K, neither discussed. Ref. 22 reports ΔT = 1 K at 32 K [C-001]. **Resolve with** stated widths, XRD and composition analysis.

#### I-3: Potential control of substitution is not demonstrated here (D-01)

No potassium content is measured, only one potentiostatic crystal has a susceptibility curve, and the 35 mV product has none. The general statement is in ref. 22 [C-001]; the abstract should attribute it. **Resolve with** composition and Tc against potential.

#### I-4: The improvement cannot be attributed to particular setup changes (C-09, F-01, F-02)

Control mode, electrodes, working-electrode preparation, insulation, current and doping all changed together between Methods 2 and 3, and one crystal per method is shown with no count of growths. Method 2's better temperature control did not narrow the transition. Signal sizes compare crystals of different mass and unknown shape. **Resolve with** replicates and one-variable changes.

#### I-5: Impedance conclusions go beyond what is shown (E-07, E-09)

No crystal quality is linked to any EIS signature, so the stop criterion is a proposal. The 15 mV comparison rests on absent data and one run each. Calculation: in the Tafel regime a ten-fold current change in 15 mV at 498 K would need αn ≈ 6.6; unless 35 mV lies very close to the unreported equilibrium potential, nucleation, area or reference drift (hypotheses) should be tested. **Resolve with** the supplement, a Kramers–Kronig test and repeated or potential-step growths.

## 4. Minor and cosmetic points

- Small fit errors do not show that the equivalent circuit is unique or its elements physical; the fits and residuals are in the missing supplement. The measured current supports the broad growth history independently (E-02).
- Text and Fig. 6 disagree on the evolution of n (E-03), on changes after 100 h (E-06) and, at 13–14 h, on σ (E-05).
- The 25-fold Qdl increase has no stated baseline (E-04).
- Assertions without data: growth temperature optimum, gradient values, current independence, reference composition (B-02, B-03, B-04, D-02).
- "55 volume percent" is an uncorrected apparent susceptibility (C-02); "slightly larger" describes a 0.55 to 0.79 change (C-04).
- Domain-number readings of curve shapes are untested (C-03, C-05).
- The reaction equation balances for x = 0.5 only (B-05).
- Crucible volume is 250 ml (p. 4) and 320 ml (Fig. 2 caption); current range differs between p. 5 and p. 7.
- "500 fits" against about 720–750 expected spectra.
- "Ba(OH2)·8·H2O" should read Ba(OH)2·8H2O; y-axes read "4PiChi/H" in Figs. 2–4; "electrochemcial", "nuceli".
- Ref. 7 appears not to be cited in the text (on p. 2 the superscripts go from 6 to 8).
- Rsoln/L constancy and the 50 mV values could not be checked (E-01, E-08); the earlier-literature statements A-03 and A-04 could not be fully checked.

## 6. References

Ref. 22 supports its uses at abstract level [C-001] and weakens the novelty of the potential-control statement. Ref. 5 supports the thermodynamic part of its sentence [C-004]. Ref. 11's abstract does not contain the Meissner-volume statement and its full text was not reached [C-002]. Refs. 15 and 21 were not read. All listed references with a record looked up exist.

## 7. Methods

Susceptibility: no protocol, demagnetization or uncertainty. Composition and structure: not measured. Comparison design: recipe and temperature fixed (sound), but several variables change at once and there are no replicates. EIS: an informative time series, with unverifiable fit quality. Availability: no data statement, supplement missing.

## 8. What would settle the open questions

1. **(Resolves I-1.)** ZFC and FC curves on the Method 3 crystal with dimensions, orientation and demagnetization correction.
2. XRD and ICP or WDS on the measured crystals.
3. Several growths per setup and potential, with a table of Tc, width and corrected fraction.
4. A potential series, including the 35 mV crystal.
5. The supplement, with EIS fits, residuals and validity test.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-06: order-of-magnitude sharper transition | established in part |
| C-08: full-volume Meissner effect | not established |
| D-01: substitution controlled by potential | established in part (from earlier work) |
| F-01: systematic growth of high-quality crystals | established in part |
| F-02: best quality from potentiostatic three-electrode setup | established in part |
| E-09: 15 mV changes rate and EIS parameters | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | maximum Tc about 32 K | 1 | Supported |  | High |
| A-02 | no thermodynamic discontinuities | 1 | Supported |  | Medium |
| A-03 | low Meissner volumes common | 1 | Cannot Evaluate | Minor | Low |
| A-04 | sharper widths reported earlier | 1 | Cannot Evaluate | Minor | Low |
| B-01 | melt ratio gives highest Tc | 1 | Supported |  | Medium |
| B-02 | 225 °C best | 1 | Unsupported | Minor | High |
| B-03 | gradient reduced to <10 K | 1 | Unsupported | Minor | Medium |
| B-04 | current has no effect on width | 1 | Unsupported | Minor | High |
| B-05 | reaction equation | 1 | Partially Supported | Cosmetic | High |
| C-01 | 32 K onset, Method 1 | 1 | Supported |  | High |
| C-02 | broad, 55 vol.% | 1 | Partially Supported | Minor | High |
| C-03 | many domains | 2 | Unsupported | Minor | Medium |
| C-04 | Method 2 vs Method 1 | 1 | Partially Supported | Cosmetic | High |
| C-05 | fewer domains | 2 | Unsupported | Minor | Medium |
| C-06 | ten times sharper | 2 | Partially Supported | Major | High |
| C-07 | sharpness shows homogeneity | 2 | Partially Supported | Major | Medium |
| C-08 | full Meissner phase | 2 | Unsupported | Critical | Medium |
| C-09 | volume fraction rises | 2 | Partially Supported | Major | Medium |
| C-10 | flat shiny facets | 1 | Supported |  | Medium |
| C-11 | different state | 2 | Supported |  | Medium |
| D-01 | potential controls substitution | 2 | Partially Supported | Major | Medium |
| D-02 | reference x ≈ 0.4 | 1 | Unsupported | Minor | Medium |
| E-01 | Rsoln, L constant | 1 | Cannot Evaluate | Minor | High |
| E-02 | parameters physical | 2 | Unsupported | Minor | Medium |
| E-03 | n falls slowly | 1 | Contradicted | Minor | High |
| E-04 | 25× Qdl, few nuclei | 2 | Partially Supported | Minor | Medium |
| E-05 | σ falls with area | 1 | Partially Supported | Minor | High |
| E-06 | no other late changes | 1 | Contradicted | Minor | High |
| E-07 | EIS as stop signal | 2 | Unsupported | Major | Medium |
| E-08 | 50 vs 35 mV values | 2 | Cannot Evaluate | Minor | High |
| E-09 | 15 mV large change | 2 | Cannot Evaluate | Major | Medium |
| F-01 | systematic high-quality crystals | 2 | Partially Supported | Major | Medium |
| F-02 | Method 3 best | 2 | Partially Supported | Major | Medium |
| F-03 | relevance to other oxides | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. D. Han, L. Chang, D. A. Payne, Top-seeded growth of superconducting (Ba1-xKx)BiO3 crystals by an electrochemical method, J. Cryst. Growth 128, 798 (1993) | abstract | confirmed |
| C-002 | T. Noji et al., Single-Crystal Growth of the Superconducting Ba1-xKxBiO3 by the Floating-Zone Method, AIP Conf. Proc. 850, 671 (2006) | abstract | confirmed |
| C-003 | S. Pei et al., Structural phase diagram of the Ba1-xKxBiO3 system, Phys. Rev. B 41, 4126 (1990) | abstract | confirmed |
| C-004 | P. Kumar, D. Hall, R. G. Goodrich, Thermodynamics of the Superconducting Phase Transition in Ba0.6K0.4BiO3, Phys. Rev. Lett. 82, 4532 (1999) | full_text | confirmed |
| C-005 | R. Prozorov, V. G. Kogan, Effective demagnetizing factors of diamagnetic samples of various shapes, Phys. Rev. Applied 10, 014030 (2018) | full_text | confirmed |
| C-006 | D. A. Mayoh et al., Superconducting and normal-state properties of the noncentrosymmetric superconductor Re6Zr, Phys. Rev. B 96, 064521 (2017) | full_text | confirmed |
| C-007 | D. Hall et al., Magnetization measurements on single crystals of superconducting Ba0.6K0.4BiO3, Phil. Mag. B 80, 61 (2000) | full_text | confirmed |
| C-008 | W. D. Mosley et al., Preparation and superconductivity of Ba1-xKxBiO3 single crystals, J. Cryst. Growth 128, 804 (1993) | metadata | unverified |
| C-009 | B. J. Kim et al., EXAFS observation of two distinct Bi-O distances below Tc for a Ba0.6K0.4BiO3 single crystal, Physica C 392-396, 286 (2003) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement cited by the paper was not available.
- Refs. 15 and 21 were not opened; refs. 11 and 22 only at abstract level (publisher and repository pages unreachable).
- Curve values were digitized from the figures (about ±0.5 K in widths, ±0.02 in 4πχ); no raw data.
- No benchmark source for impedance validation or replication practice was opened; those points are reviewer judgement.
- Demagnetization numbers are a sensitivity estimate, since the crystal shape is unknown.
