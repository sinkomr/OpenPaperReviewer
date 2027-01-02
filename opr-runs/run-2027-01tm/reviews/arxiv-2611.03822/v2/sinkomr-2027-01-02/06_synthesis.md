# Review of "Coexisting Kondo and Weyl-like transport in the kagome heavy-fermion metal, YbyCo3Ge3-xSnx"

| | |
|---|---|
| Paper | arXiv:2611.03822v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Yb-filled Co-kagome crystals are heavy-fermion metals whose longitudinal magnetoresistance contains, besides a single-ion Kondo part, a Weyl-like chiral-anomaly part that survives below Kondo coherence. The heavy low-temperature state, the transverse-field Kondo scaling and an excess negative longitudinal magnetoresistance unsaturated to 32 T are shown. The Weyl identification is not. It rests on one fit term. There is no angle dependence, no non-4f control and no located Weyl node. Refitting the paper's own plotted points indicates that at 0.44 K the excess is not shown to be quadratic: with the paper's free Kondo scale it is close to linear in B, and a second Kondo field scale describes it as well.

**In plain language.** At high magnetic fields these crystals keep lowering their electrical resistance more than the simplest magnetic model predicts. The authors attribute the extra part to exotic "Weyl" particles. The measurements shown cannot tell that explanation apart from more ordinary ones.

## 2. What the paper establishes

- An upturn in resistance below about 25 K in the Yb crystals and not in the Y or Tb analogues (A-02).
- A large Cp/T of 0.55–0.66 J mol_Yb⁻¹ K⁻² at 2.2 K (A-05).
- Transverse-field magnetoresistance of Yb0.48 that scales onto a j = 1/2 Kondo curve from 0.35 to 24 K (B-01, B-03).
- A clear failure of the same single curve for B ∥ c (B-04), and negative magnetoresistance of about 21 % at 32 T still falling (C-01). The fit statistics quoted reproduce (C-03).
- An unsaturated negative longitudinal contribution beyond one Kondo curve, though not its B² form (C-02).
- Weak localization and a constrained spin-disorder term cannot account for the response (C-06, C-07).
- Flat and dispersive bands in ARPES well below E_F, and kagome bands in the calculated host (D-01, D-03).
- The description of Ce3Bi4Pd3 matches its source (E-06).

Fitting all fields of the heat capacity jointly, using two voltage-contact pairs and plotting the fit residuals are good practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The Weyl or chiral-anomaly identification has no specific evidence (E-01, E-02, E-03, E-05)

The only comparison orientation (B ⊥ c, I ∥ c) changes the field–crystal direction along with the field–current angle. The angle dependence that defines the anomaly [C-001] and that the paper's own YbPtBi benchmark used [C-002] is not measured. No magnetoresistance of the Y analogue is shown. The compound is centrosymmetric and paramagnetic, so Weyl nodes would have to be field-made; no calculation locates any, and the Zeeman energy at 32 T (3.7 meV for g ≈ 2) is small against the stated ~50 meV gap. Field-made nodes need not give B² [C-004], so I-2 alone does not exclude an anomaly. Separating two terms in a fit does not show two electron populations. The claim of distinct origins and the proposed route to combined functionality depend on this. An angle rotation showing a cos²θ excess, present also where Yb is absent, would change the assessment.

### 3.2 Major

#### I-2: The extra term is not shown to be quadratic (C-02)

The paper states that the additional contribution is proportional to B². The reviewer recovered the plotted points from the PDF and reproduced the paper's fit (0.31 pp against 0.32). With the exponent free it is 1.12 ± 0.08 at 0.44 K and 1.21 ± 0.08 at 1.35 K; it is 1.8 at 2.7 K and rises to about 5.8 at 10 K. At 0.44 K a linear term or a second Kondo scale fits better (0.23 pp against 0.31). The existence of an unsaturated extra contribution stands; its quadratic form does not at base temperature. This assumes the paper's Kondo baseline and uses binned points, and the exponent moves with the fitted Kondo field scale (confidence Medium). A free-exponent comparison on the unbinned data would resolve it.

![Residuals and fitted exponent](figures/reanalysis_exponent.png)

*Left: the B² fit leaves a wave that the alternatives reduce. Right: no single exponent describes all temperatures. Redrawn from points recovered from Fig. 3 of Dubbelman et al., arXiv:2611.03822v2.*

#### I-3: Comparisons that presume the Weyl reading, and alternatives not tested (B-05, C-08, E-04)

The magnetization–transport mismatch along c remains after the extra channel is added (B* ≈ 4–5 T against BM* ≈ 1.9 T at 2 K), so it does not identify a non-Kondo part (B-05). "Only" the chosen model fits among those tested, but simple untested ones do as well (C-08). The contrast with YbPtBi assumes the excess is a Weyl signal (E-04). Disorder in Kondo scales can separate susceptibility and resistivity field dependences [C-011].

#### I-4: The band calculation omits the low-temperature structure (D-05)

Crystals of Yb0.5Co3Ge3 grown with the recipe used for Yb0.48 distort below about 95 K into P63/m [C-005], the paper's own reference 24; see also [C-006]. The transport fits and ARPES are all colder than that; the DFT uses the P6/mmm cell and the paper does not mention the distortion. In Fig. 4e the 4f band is also about 80 meV below E_F rather than at it. Low-temperature XRD and a recalculation would settle it.

#### I-5: The Sommerfeld coefficients are model extrapolations (A-06)

Data stop at 2.2 K at 0.55–0.66 J; the quoted 1.8–2.0 J comes from one resonant-level model, and about half of R ln 2 lies below the data. The heavy-fermion character stands on the measured values. Heat capacity to 0.3 K would settle the number.

## 4. Minor and cosmetic points

- Yb0.19 has no zero-field resistance maximum; its 1.0 K value is field-induced (A-03, A-04). Field alone can produce such a maximum in a single-ion Kondo system.
- The data and code DOIs were not registered on 2027-01-02 (E-07).
- T* = 2.4(26) K from magnetization is too uncertain to test agreement (B-02).
- The channel in Yb0.37 at 2.7 K is marginal (C-04); Bch values carry no uncertainties (C-05).
- The supplement is absent, so XPS, refinements, entropy, jetting, the 50 meV gap and the ARPES overlay could not be checked (A-01, A-07, A-08, C-09, D-04, D-06).
- The linear ARPES branches are not followed to E_F (D-02).
- Fig. 4e is titled "YbCo6Ge6" and the caption says Yb0.5Co3Ge3; reference 37 lacks journal data and reference 18's author field is garbled; reference 5 has a published erratum (doi:10.1038/natrevmats.2016.66).
- The coherence maximum (4.4 K) lies above the fitted T* (2.2 K), an ordering that deserves a comment (reviewer judgement).

## 6. References

Refs 10, 12, 13, 14, 16, 17, 24, 25 and 26 support what they are cited for, read as arXiv versions. Reference 24 also reports a structural transition that the paper does not discuss. Schlottmann (27), Bravo (35), Stewart (37) and Kawabata (38) were not read.

## 7. Methods

Sound: joint Kondo fits with residuals shown; two Yb fillings in the high-field data; multi-field heat capacity. Gaps: no angle dependence or non-4f control; extra-term form untested; no absolute resistivity; heat capacity stops at 2.2 K; DFT structure; unresolved data DOIs and absent supplement. See `05_methods.md`, which includes the reanalysis and its code.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1–2.

1. ρ(B, θ) with θ between B and I on the Yb crystals (I-1).
2. The same longitudinal measurement to 32 T on the Y analogue (I-1).
3. Free-exponent and alternative-model fits on unbinned isotherms, with uncertainties (I-2).
4. Low-temperature XRD of these batches and DFT in that structure, with Weyl nodes under field located if present (I-1, I-4).
5. Heat capacity to 0.3 K (I-5).
6. Publication of the supplement, data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: γ(0) = 1.8, 2.02 J | established in part |
| A-08: Trivalent Yb | not established |
| B-01: Transverse MR scaling | established |
| C-01: Unsaturated to 32 T | established |
| C-02: Extra term ∝ B² | established in part |
| D-01: Flat and dispersive ARPES bands | established |
| D-05: 4f band at E_F hybridizing | established in part |
| E-01: Distinguishable Kondo and Weyl-like parts | not established |
| E-02: Chiral anomaly | not established |
| E-03: Distinct electronic origins | not established |
| E-05: Route to functionality | not established |

Verdicts over all 35 claims: 12 Supported, 10 Partially Supported, 6 Unsupported, 1 Contradicted, 6 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Yb range 0.19–0.48 | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Upturn only in Yb crystals | 1 | Supported | none | High |
| A-03 | Coherence at ambient pressure | 2 | Partially Supported | Minor | High |
| A-04 | Maximum 4.4 → 1.0 K at 1 T | 2 | Partially Supported | Minor | High |
| A-05 | Cp/T ≈ 600 mJ at 2 K | 2 | Supported | none | Medium |
| A-06 | γ(0) = 1.8, 2.02 J | 2 | Partially Supported | Major | Medium |
| A-07 | Entropy 0.88–1.07 R ln 2 | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Trivalent Yb | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Transverse MR scaling | 2 | Supported | none | High |
| B-02 | M and MR scales agree, B ⊥ c | 1 | Partially Supported | Minor | High |
| B-03 | Scaling below coherence maximum | 2 | Supported | none | Medium |
| B-04 | Longitudinal deviation | 2 | Supported | none | High |
| B-05 | M mismatch implies non-Kondo MR | 2 | Unsupported | Major | Medium |
| C-01 | Unsaturated to 32 T | 2 | Supported | none | High |
| C-02 | Extra term ∝ B² | 2 | Partially Supported | Major | Medium |
| C-03 | Residual 1.18 → 0.32 pp | 1 | Supported | none | High |
| C-04 | Channel temperature range | 2 | Partially Supported | Minor | High |
| C-05 | Bch values | 2 | Partially Supported | Minor | High |
| C-06 | Weak localization negligible | 1 | Supported | none | Medium |
| C-07 | Spin-disorder term fails | 1 | Supported | none | High |
| C-08 | Only Kondo + channel fits | 2 | Partially Supported | Major | Medium |
| C-09 | Current jetting disfavoured | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Flat and dispersive ARPES bands | 1 | Supported | none | Medium |
| D-02 | Linear bands toward E_F | 1 | Partially Supported | Minor | Medium |
| D-03 | CoGe kagome bands | 1 | Supported | none | High |
| D-04 | 50 meV gapped crossing | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | 4f band at E_F hybridizing | 2 | Partially Supported | Major | Medium |
| D-06 | ARPES superposition | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Distinguishable Kondo and Weyl-like parts | 3 | Unsupported | Critical | Medium |
| E-02 | Chiral anomaly | 3 | Unsupported | Critical | Medium |
| E-03 | Distinct electronic origins | 3 | Unsupported | Critical | Medium |
| E-04 | Unlike YbPtBi | 3 | Unsupported | Major | Medium |
| E-05 | Route to functionality | 2 | Unsupported | Critical | Medium |
| E-06 | Ce3Bi4Pd3 description | 1 | Supported | none | High |
| E-07 | Data and code available | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. T. Son and B. Z. Spivak, Chiral anomaly and classical negative magnetoresistance of Weyl metals, Phys. Rev. B 88, 104412 (2013) | full_text | confirmed |
| C-002 | C. Y. Guo et al., Evidence for Weyl fermions in a canonical heavy-fermion semimetal YbPtBi, Nat. Commun. 9, 4622 (2018) | full_text | confirmed |
| C-003 | S. Liang et al., Experimental tests of the chiral anomaly magnetoresistance in the Dirac-Weyl semimetals Na3Bi and GdPtBi, Phys. Rev. X 8, 031002 (2018) | full_text | confirmed |
| C-004 | J. Cano et al., Chiral anomaly factory: creating Weyl fermions with a magnetic field, Phys. Rev. B 95, 161306 (2017) | full_text | confirmed |
| C-005 | Y. Wang et al., Electronic properties and phase transition in the kagome metal Yb0.5Co3Ge3, Chem. Mater. 34, 7337 (2022) | full_text | confirmed |
| C-006 | A. Korshunov et al., Unravelling disorder in kagome Yb0.5Co3Ge3, arXiv:2508.13719 (2025) | full_text | confirmed |
| C-007 | Z. Cheng et al., Pressure-dependent magnetotransport measurement in kagome metal Yb0.5Co3Ge3, arXiv:2410.23872 (2024) | full_text | confirmed |
| C-008 | S. Dzsaber et al., Giant spontaneous Hall effect in a nonmagnetic Weyl-Kondo semimetal, PNAS 118, e2013386118 (2021) | full_text | confirmed |
| C-009 | H. Tan et al., Three-dimensional higher-order saddle-point-induced flatbands in Co-based kagome metals, Phys. Rev. Research 6, 043132 (2024) | full_text | confirmed |
| C-010 | A. Kawabata, Theory of negative magnetoresistance in three-dimensional systems, Solid State Commun. 34, 431 (1980) | metadata | unverified |
| C-011 | A. Chattopadhyay et al., Weak magnetoresistance of disordered heavy fermion systems, arXiv:cond-mat/9805127 (1998) | full_text | confirmed |
| C-012 | P. Schlottmann, Bethe-ansatz solution of the ground state of the SU(2j+1) Kondo (Coqblin-Schrieffer) model, Z. Phys. B 51, 223 (1983) | none | unverified |
| C-013 | G. R. Stewart, Heavy-fermion systems, Rev. Mod. Phys. 56, 755 (1984) | metadata | unverified |
| C-014 | M. Bravo et al., Crystal growth and physical properties of hybrid CoSn-YCo6Ge6 structure type LnxCo3(Ge1-ySny)3 (Ln = Y, Gd), Inorg. Chem. 62, 18049 (2023) | metadata | unverified |
| C-015 | H.-H. Lai et al., Weyl-Kondo semimetal in heavy-fermion systems, PNAS 115, 93 (2018) | full_text | confirmed |
| C-016 | M. Hirschberger et al., The chiral anomaly and thermopower of Weyl fermions in the half-Heusler GdPtBi, Nat. Mater. 15, 1161 (2016) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material: fit functions, refinements, XPS, Curie–Weiss, entropy, jetting test and extra DFT were not seen.
- The authors' data and code could not be obtained (DOIs unregistered).
- The reanalysis uses points read from vector graphics and assumes the Schlottmann curve of Fig. 2a as baseline; the authors' parallel-channel formula was inferred from Fig. 3 and reproduces their numbers, but SI §6.1 was not seen. The digitized curve was checked in Phase 7 against an independently computed Bethe-ansatz curve.
- Sources 27, 35, 37 and 38 were not opened; others were read as preprints.
- Core checklist card benchmarks were not re-opened in this run; they are cited only by card id.
