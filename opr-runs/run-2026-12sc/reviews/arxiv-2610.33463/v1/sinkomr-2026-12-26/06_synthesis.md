# Review of "Chemical Substitution as a Route to Anomalous Surface Superconductivity in NiBi3"

| | |
|---|---|
| Paper | arXiv:2610.33463, v1 |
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

The paper reports that NiBi3 crystals grown with Pb (labelled NiBi2.8Pb0.2) show a resistive drop starting near 8.1 K, above the bulk transition at 4.1 K, and assigns it to a two-dimensional surface superconducting state with Hc3/Hc2 up to 4.3. The 8 K step, its field suppression and the absence of bulk screening there are established. The surface assignment, the BKT transition and the Hc3/Hc2 ratio are not. The most important reason is that nothing locates the superconductor or excludes a Pb–Bi phase left from the Bi–Pb flux, which superconducts in the same temperature and field range; in addition, the ratio divides the critical field of the 8 K transition by that of the 4 K one.

**In plain language.** The crystals start losing some electrical resistance at about twice the temperature at which they become superconducting throughout. That is a real observation. The paper does not show that it happens on the crystal surface in the way it describes; a small amount of a different lead–bismuth material could produce it.

## 2. What the paper establishes

- A resistive onset near 8.1–8.3 K in Pb-grown crystals that the parent crystal does not show (B-01, B-02), suppressed by magnetic field as a superconducting transition would be (D-01).
- No bulk diamagnetic screening at 8 K, against screening consistent with 100% below 4.1 K (C-03, C-06, C-01). This part is well done, in two orientations.
- The NiBi3 structure is retained, with Pb detected by EDS (A-01, A-03).
- Bulk critical fields: Hc1(0) 7.7 and 5.0 mT, Hc2(0) 0.91 and 2.3 T, both Hc2 values well above the parent's and far below the Pauli limit; κ ≫ 1 (D-02, D-03, D-04, D-06).
- The plotted angular onset fields at 2 K peak sharply at 90° and follow the Tinkham form, with the reservations of F-01.
- Pb–Bi alloys superconduct in this temperature range, as the paper says (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The surface state is not located and a Pb–Bi phase is not excluded (F-05, F-06)

No etching, polishing, thickness series, contact comparison or local probe places the superconductor at the surface. Crystals were grown in a Bi–Pb flux and separated by centrifugation (p.26), and the paper notes flux on the crystals (p.5). Pb–Bi phases superconduct at 8.5–9 K with Hc2 of roughly 1.9–3.9 T [C-001, C-002]. The resistance below 8 K stops at a plateau instead of reaching zero, which a series segment or disconnected patches of a second phase would give. Powder XRD does not exclude a percent-level phase. The review does not show that such a phase is the cause; it shows that the paper does not rule it out. What survives is that Pb in the growth is associated with a non-bulk 8 K resistive transition.

#### I-2: The BKT transition and the low-dimensional conclusion are not shown (F-03, F-04, F-02)

At the quoted TBKT = 8.1 K, ρbb is still about 20 μΩcm, three quarters of normal (Fig. 2a), and it does not reach zero until the bulk transition. A BKT transition is where ohmic resistance disappears [C-004]. The Halperin–Nelson "linear fit" of Fig. 7d is a near-vertical line through the few points of the steep rise. The V(I) curves at 7.91–8.30 K are only mildly curved: V ∝ I^1.07 to I^1.23 on average from pixel readings, where BKT requires an exponent of 3 at the transition; the text calls them strongly nonlinear.

![Fig. 7c and 7d of the paper](figures/fig7cd.png)

*Upper curves in (c), 7.91–8.30 K, are only mildly curved; in (d) the fit line is almost vertical. From Fig. 7 of Barik et al., arXiv:2610.33463v1; cropped to panels (c) and (d).*

#### I-3: Hc3/Hc2 ≈ 4.3 combines two different transitions (E-02, E-03)

The numerator is the onset field, extrapolated to zero temperature, of the transition starting at 8.1 K. The denominator is the 50% field of the 4.1 K bulk transition. Conventional Saint-James–de Gennes surface superconductivity appears below the bulk Tc, up to 1.695 Hc2(T) [C-005]. A surface with enhanced pairing, which the paper suggests (p.22), could nucleate above Tc, but then 1.695 is not the benchmark, and nothing shows that the 8 K state is at a surface. The paper notes the mixed criteria and geometry effects (p.22) but keeps the number in the abstract and conclusion. What survives is that a resistive feature persists to fields several times the bulk Hc2 (E-03, Major).

### 3.2 Major

#### I-4: The angular analysis is incomplete and not clearly two-dimensional (F-01)

Hc∥/Hc⊥ is only 1.31. In the thin-film expressions this gives a thickness of about 28 nm against ξ ≈ 11 nm at 2 K, outside the thickness-below-ξ regime [C-004]. Fig. 7b includes angles (75, 80, 88, 95, 100, 120°) with no curves in Fig. 7a, and the onset rule behind the error bars is not stated.

#### I-5: The ρcc data do not support anisotropic coherence (B-04, B-05)

As drawn in Fig. 2b, current passes through the thickness at one end of the crystal and voltage is read at the other, so the signal is non-local rather than ρcc. It rises by about 27% on cooling through 8 K, which is not a weak anomaly. It is still about 33 μΩcm at 3.5 K and 20 μΩcm at 2 K, where ρbb is zero and shielding is full. A bulk superconductor cannot have finite resistance in one direction there, so this contact configuration is not measuring an intrinsic resistivity.

#### I-6: The penetration-depth result is wrong (D-07)

Eqs. (11) and (12) assign the two orientations backwards; the uniaxial GL relations give ξ∥b ≈ 30 nm and ξ⊥b ≈ 12 nm, not 19 and 7.5 nm (D-05, Minor: the qualitative statements about ξ survive). λ⊥b inherits the error. From the paper's own Hc1, λ is about 360 nm for H∥b and 260 nm for H⊥b, not 256 and 646 nm; the reported 2.7-fold increase for H⊥b becomes about 1.1. The parent column of Table 1 uses a third convention.

#### I-7: Reproducibility data are missing (B-03)

The text refers to a Supplemental Material that is not available.

## 4. Minor and cosmetic points

- A-02: flux ratio x is not stated, so "nominal NiBi2.8Pb0.2" is not the charge composition.
- A-04: lattice incorporation of Pb is not demonstrated by the small cell changes (≤2σ).
- A-05: the plotted (004) shift implies Δc ≈ 0.15 Å against a refined 0.015 Å.
- A-06: HRTEM 5.5 against 5.7 Å cannot resolve a 0.13% change (c/2 = 5.74 Å).
- C-02: the claimed absence of an anomaly at 8 K cannot be judged on a 0–7 J/mol K scale (a full weak-coupling jump would be about 1–4% of Cp); the non-bulk conclusion rests on magnetization.
- C-04: the fitted normal-state curve lies below the data throughout 2.5–4 K, an excess entropy that is not allowed, so γ = 3.6 mJ/mol K² is not reliable.
- D-05: ξ values need recomputing (see I-6).
- C-05: the jump ratio 2.67 depends on the invalid γ.
- D-08: the superfluid-stiffness inference rests on the wrong λ.
- E-01: Hc3(0) values are extrapolations from data up to 2 T without uncertainties.
- E-04: the boundary-condition explanation is untested.
- E-05: most reference numbers in Fig. 6b point to unrelated entries.
- F-08: the Bi2212 coexistence statement (p.13) cites a La1.875Ba0.125CuO4 paper [C-007].
- [14] and [23] are the same work; [29] carries the DOI of [16]; Saint-James and de Gennes [C-009] (record checked, not opened) is not cited.

## 6. References

Refs [32], [33], [23] support their use; [16], [30], [40] in part; [31] does not support the Bi2212 statement. All were read as arXiv versions. [33] has a registered correction whose content was not opened.

## 7. Methods

Magnetometry is sound and is the strongest evidence in the paper, and the field-dependent transport is consistent. Gaps: no test for flux-derived phases or surface location; a ρcc geometry that fails its own check; BKT analysis without its criteria; a normal-state Cp fit that breaks entropy balance; mixed conventions in Table 1; missing supplement.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1–3.

1. Etch or polish the measured crystal and repeat ρbb(T); map Pb on the surface and a cross-section; measure a Bi–Pb flux residue blank.
2. Low-current log–log V(I) from 4.1 to 8.3 K and R(T) on a log scale, or drop the BKT claim.
3. Define Hc2 and Hc3 with one criterion for a single transition below 4.1 K.
4. All angular R(H) curves with the onset rule.
5. In-field Cp with entropy balance; high-gain M(T) near 8 K.
6. Multi-terminal c-axis transport.
7. Recompute ξ and λ; release the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: resistive onset near 8.1 K | established |
| C-03: 8 K state is non-bulk | established |
| E-02: Hc3/Hc2 ≈ 4.3 | not established |
| E-03: persists beyond bulk Hc2 | established in part |
| F-01: cusp with 2D Tinkham form | established in part |
| F-02: nonlinear I–V above 4.1 K | established in part |
| F-03: BKT transition at 8.1 K | contradicted |
| F-04: low-dimensional character | not established |
| F-05: surface superconducting state | not established |
| F-06: Pb substitution stabilizes it in NiBi3 | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS composition | 1 | Supported | — | Medium |
| A-02 | Composition compared with "nominal starting stoichiometry" | 1 | Partially Supported | Minor | High |
| A-03 | Structure type retained | 1 | Supported | — | High |
| A-04 | Pb in the host lattice, no second phase | 2 | Partially Supported | Minor | Medium |
| A-05 | XRD shift against refined c | 1 | Partially Supported | Minor | High |
| A-06 | HRTEM spacing | 1 | Unsupported | Minor | High |
| B-01 | Resistive onset near 8 K | 2 | Supported | — | High |
| B-02 | Absent in the parent | 1 | Supported | — | Medium |
| B-03 | Reproducibility across crystals and batches | 2 | Cannot Evaluate | Major | High |
| B-04 | Out-of-plane resistivity at 8 K | 2 | Contradicted | Major | High |
| B-05 | Anisotropic coherence from ρcc | 2 | Unsupported | Major | High |
| C-01 | Bulk transition near 4 K | 1 | Supported | — | High |
| C-02 | No specific-heat anomaly at 8.1 K | 2 | Unsupported | Minor | High |
| C-03 | Non-bulk character from magnetization | 2 | Supported | — | High |
| C-04 | Sommerfeld coefficient and normal-state fit | 2 | Unsupported | Minor | High |
| C-05 | Enhanced jump ratio | 2 | Unsupported | Minor | High |
| C-06 | Shielding fraction | 1 | Supported | — | Medium |
| D-01 | Field suppression of the 8 K step | 1 | Supported | — | High |
| D-02 | Lower critical fields | 1 | Supported | — | Medium |
| D-03 | Upper critical fields enhanced over the parent | 2 | Supported | — | Medium |
| D-04 | Orbital limiting | 1 | Supported | — | High |
| D-05 | Coherence lengths | 1 | Contradicted | Minor | High |
| D-06 | Type-II | 1 | Supported | — | High |
| D-07 | Penetration depth enhanced 2.7-fold | 2 | Contradicted | Major | High |
| D-08 | Reduced superfluid stiffness | 2 | Unsupported | Minor | High |
| E-01 | Extrapolated surface critical fields | 2 | Partially Supported | Minor | Medium |
| E-02 | Hc3/Hc2 ≈ 4.3 | 3 | Unsupported | Critical | High |
| E-03 | Feature persists beyond bulk Hc2 | 2 | Partially Supported | Major | High |
| E-04 | Modified boundary condition | 2 | Unsupported | Minor | Medium |
| E-05 | Comparison plot | 1 | Partially Supported | Minor | High |
| F-01 | Cusp and 2D Tinkham fit | 2 | Partially Supported | Major | Medium |
| F-02 | Strongly nonlinear I–V above 4.1 K | 2 | Partially Supported | Major | High |
| F-03 | BKT transition at 8.1 K | 2 | Contradicted | Critical | High |
| F-04 | Low-dimensional character established | 3 | Unsupported | Critical | Medium |
| F-05 | Surface superconducting state | 3 | Unsupported | Critical | High |
| F-06 | Pb substitution stabilizes the enhanced state in NiBi3 | 3 | Partially Supported | Major | High |
| F-07 | Pb–Bi chemistry reaches this temperature range | 1 | Supported | — | High |
| F-08 | Coexistence "in Bi2212" cited to [31] | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Karn et al. 2024 (arXiv:2404.14773v2) | full text | confirmed |
| C-002 | Gutowska et al. 2024 (arXiv:2411.18315v3) | full text | confirmed |
| C-003 | Shang et al. 2023 (arXiv:2305.03278v1) | full text | confirmed |
| C-004 | Saito et al. 2016 (arXiv:1703.03541v1) | full text | confirmed |
| C-005 | Zeinali et al. 2016 (arXiv:1609.03434v1) | full text | confirmed |
| C-006 | Gati et al. (arXiv:1809.07789v2) | full text | confirmed |
| C-007 | Li et al. 2007 (arXiv:cond-mat/0703357v2) | full text | confirmed |
| C-008 | Guo et al. 2020 (arXiv:1906.08582v1) | full text | confirmed |
| C-009 | Saint-James and de Gennes 1963 | metadata | unverified |

## Appendix C: Limits of this review

The Supplemental Material was not available. Published versions of sources were not opened; arXiv versions were read, several by searched passages. Tinkham's textbook, Halperin–Nelson, the anisotropic GL relations and the thin-film Tinkham expression are used as textbook knowledge and were not verified against an opened source. Values in Fig. 6b for other materials were not checked. No raw data were available; plotted values carry reading uncertainty. No correction content for [33] was read.
