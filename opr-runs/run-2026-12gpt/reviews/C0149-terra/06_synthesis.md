# Review of "Nodeless d-wave pairing in monolayer FeSe revealed by intra-unit-cell Josephson interferometry"

| | |
|---|---|
| Paper | arXiv:2610.34382v1 |
| Notices on the paper | None shown on [arXiv landing page](https://arxiv.org/abs/2610.34382) |
| Review | standard; 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | gpt-6.1-terra; effort: medium, supplied by user |
| Tool | Codex CLI 0.180.0 |
| Citation verification | partial; four substantive sources verified, reference 50 metadata only |
| Human check | none |

This is an AI-assisted draft review, checked in a separate Phase 7 context; no human review has been performed. It assesses claims and evidence, not authors.

## 1. Summary

The available figures show a strong intra-unit-cell zero-bias contrast with low-signal diagonal lines, accompanied by spatially dependent spectra and a distinct NbSe2 comparison. The proposed d-wave calculation reproduces the dominant geometry, and mirror-related sign cancellation is a plausible explanation. The main PDF does not, by itself, establish a unique sign structure: the readout is a nonnegative conductance, the junction and material-specific alternatives remain incompletely bounded, and the supplementary figures containing gap calibration, repeats and alternative models are missing. The paper's claims are therefore more secure as a model-consistent interpretation than as a unique identification.

**In plain language.** A tiny superconducting probe measures a striking pattern that changes within each crystal cell. A calculation based on one possible superconducting state produces a similar pattern. Because the measured pattern does not directly label positive and negative phases, other explanations and measurement conditions need further testing. Important supporting information was not available for this review.

## 2. What the paper establishes

The presented Fig. 1 data exhibit a central peak and approximately quadratic conductance scaling (A-06); the proposed Josephson assignment is consistent with these observations but not uniquely determined (A-04). The FeSe spectra show strong site-dependent contrast (B-02–B-04). The NbSe2 control has finite profiles over the plotted tracks (B-05), disfavoring a completely material-independent tip artefact (B-06). The one-Fe d-wave schematic can be fully gapped on the displayed electron pockets (C-01), and the ideal mirror symmetry exchanges bonds with opposite signs (D-01, D-03). These are conditional model statements, not direct measurements of the sign.

## 3. Main problems

### 3.1 Critical

None identified on the available evidence. A missing supplement prevents judgment of some claims rather than proving them false.

### 3.2 Major

#### I-1: The pattern does not uniquely determine the relative phase (D-02, D-04, D-05)

Figures 2–4 and the ideal mirror model support a plausible phase-sensitive interpretation. Yet g0 is proportional to a squared amplitude in the assumed regime and does not directly show the sign on opposite sides of a low-signal line. The NbSe2 comparison uses a different material and different setpoint; it narrows generic instrumental explanations but cannot rule out FeSe-specific tunnelling weights or accidental cancellation. Main-text evidence also does not quantify junction asymmetry, registry uncertainty or a floor for zero. The missing S5 comparison prevents independent appraisal of the proposed alternatives. Phase-referenced measurements and a sensitivity analysis of realistic tips, material-specific matrix elements and competing states would sharpen the identification.

#### I-2: Qualitative agreement and reproducibility need quantification (B-01, C-03)

Fig. 2 displays the claimed strong modulation but its reproducibility across independent samples and tips is assigned to unavailable Supplementary Fig. 4, and no noise threshold supports exact zero. The calculated panel in Fig. 3 uses normalized |IJ| whereas the paper relates the measured g0 to |IJ|²; a visual resemblance of maxima and lines remains, but there is no like-for-like residual or uncertainty analysis. Supply the supplementary material and raw, registered maps; compare normalized squared current with measured conductance under the same processing and quantify variation.

## 4. Minor and unavailable points

- Normal-tip gap data (A-02) and independent Nb tip calibration (A-03) are in missing Supplementary Figs. 1–2, so the present sample's gap and exact tip gap cannot be evaluated from the supplied material. This is not a finding that the sample is ungapped.
- The assignment of the central feature to Josephson tunnelling is plausible but a field, temperature or RF comparison and environment characterization would better separate processes (A-04, A-05). [C-001] provides an example in another system.
- The s-wave alternative maps are in missing Supplementary Fig. 5 (C-05); their outcomes cannot be independently assessed. An extension to p-wave and twisted systems is a proposal rather than a demonstrated result (D-06).
- Independent sample counts, modulation amplitude, selection and processing details, and code are not available in the main text (Methods Topics 1, 4 and 6).

## 6. References

The opened full-text sources support the methodological possibility of fluctuation-dominated Josephson STM [C-001] and Wannier-based phase-sensitive continuum response [C-002], and theoretical feasibility of a nodeless d-wave FeSe state [C-003]. The FeSe overview [C-004] supports background but does not verify the present atomic registry. All are different experiments or models from the paper under review. Paper references beyond the four DOI-checked records remain unverified; checks for correction notices are incomplete. See `04_references/` and `01_checklist_and_references.md`.

## 7. Methods

The simultaneous topography and conductance maps, site spectra and a material comparison provide useful cross-checks. The setpoint arithmetic is consistent: 30 mV/80 nA = 375 kΩ. An illustrative equal-gap estimate gives a current scale of about 5.9 nA and EJ/kB about 0.14 K at that resistance; the actual asymmetric junction and effective noise can differ, so this does not decide its phase dynamics. Model details, repeat measurements, local noise, analysis and independent replication are insufficiently documented in the accessible text (see Methods Topics 1–6).

## 8. What would settle the open questions

1. Release the missing supplement, raw maps, registration and analysis code, including repeat measurements across independently prepared films and tips.
2. Measure local signal and environment through a superconducting-to-normal transition, and quantify the zero floor, tip structure, lattice alignment and spatially varying normal-state response.
3. Test the sign with a phase reference or a symmetry perturbation, and compare measured conductance with squared-current predictions for realistic competing states, tip geometries and spin–orbit coupling.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Fully gapped spectrum | Cannot evaluate the present-sample normal-tip data: supplement missing |
| B-01: Bond maxima and robust diagonal nodes | Established in part: strong modulation and near-zero lines in shown map; repeatability and exact zero unquantified |
| C-03: Model reproduces main pattern | Established in part: qualitative geometry agrees, not a quantitative observable-matched comparison |
| D-02: Opposite-sign destructive interference | Established in part as a model-consistent interpretation, not uniquely demonstrated |
| D-04: Fingerprint of nodeless d wave | Established in part as a plausible candidate, not uniquely identified |
| D-05: Local phase-sensitive probe | Established in part under the model's junction assumptions |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Atomically resolved topography of monolayer FeSe grown on STO substrates | 2 | Supported | none | High |
| A-02 | Tunnelling spectra acquired with a normal-metal tip reveal a fully gappe | 2 | Cannot Evaluate | Minor | Low |
| A-03 | gap of 𝛥𝑡𝑖𝑝 ∼ 1.4 meV | 2 | Cannot Evaluate | Minor | Low |
| A-04 | a pronounced zero-bias Josephson peak | 2 | Partially Supported | Minor | Medium |
| A-05 | both processes involve Cooper-pair transfer | 2 | Partially Supported | Minor | Medium |
| A-06 | both 𝑔0 and 𝑔A scale linearly with 1/𝑅𝑁2 | 2 | Supported | none | High |
| B-01 | maxima centred on Fe–Fe bonds and robust nodal lines along | 2 | Partially Supported | Major | Medium |
| B-02 | the Josephson peak and dips are nearly absent at the Fe and Se sites | 2 | Supported | none | High |
| B-03 | the Andreev features are also substantially reduced | 2 | Supported | none | High |
| B-04 | The Josephson and Andreev responses thus exhibit similar spatial pattern | 2 | Supported | none | Medium |
| B-05 | line profiles remain finite with no nodal minima | 2 | Supported | none | High |
| B-06 | rules out a generic modulation imposed by the superconducting tip, atomi | 2 | Partially Supported | Minor | Medium |
| C-01 | The quasiparticle spectrum can therefore remain fully gapped | 2 | Supported | none | High |
| C-02 | The nodal directions of the d-wave form factor correspond to the Fe–Se d | 2 | Supported | none | Medium |
| C-03 | It closely reproduces the principal features of the experimental map | 2 | Partially Supported | Major | Medium |
| C-04 | the calculated response exhibits only weak atomic-scale modulation and n | 2 | Supported | none | High |
| C-05 | Corresponding calculations (Supplementary Fig. 5) produce intra-unit-cel | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Fourier transforming the cos 𝑘𝑥 − cos 𝑘𝑦 form factor gives nearest | 2 | Supported | none | High |
| D-02 | these nodal lines arise from destructive interference between Josephson  | 2 | Partially Supported | Major | Medium |
| D-03 | The relevant mirror operations leave the Fe–Se directions | 2 | Supported | none | Medium |
| D-04 | identify it as a fingerprint of nodeless d-wave pairing | 2 | Partially Supported | Major | Medium |
| D-05 | Our results establish intra-unit-cell Josephson interferometry as a loca | 2 | Partially Supported | Major | Medium |
| D-06 | including candidate p-wave and twist-engineered systems | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Naaman et al., PRL 87, 097004 (2001), [arXiv version](https://arxiv.org/pdf/cond-mat/0103229v1) | full_text | confirmed for method comparison |
| C-002 | Choubey & Hirschfeld, PRB 110, 184519 (2024), [arXiv version](https://arxiv.org/pdf/2406.09878v1) | full_text | confirmed for theoretical method |
| C-003 | Agterberg et al., PRL 119, 267001 (2017), [arXiv version](https://arxiv.org/pdf/1706.01978v3) | full_text | confirmed for theoretical possibility |
| C-004 | Huang & Hoffman, Annu. Rev. Condens. Matter Phys. 8, 311 (2017), [institutional copy](https://ciqm.harvard.edu/uploads/2/3/3/4/23349210/huangd2017.pdf) | full_text | confirmed for background |

| C-005 | Mei, Qin & Hu, arXiv:2510.15788 (2025), [record](https://arxiv.org/abs/2510.15788) | metadata | unverified; bibliographic triage only |

## Appendix C: Limits of this review

The supplied 17-page PDF and the arXiv source endpoint lack the cited Supplementary Figs. 1–5, Sections S1–S4 and Tables 1–2. The arXiv page has no supplementary link and no published version listed. Raw maps, independent sample inventory, precise model parameters and code were not available. Outside sources [13], [15] and [40] were read as preprints, not their published full texts; [32] was read in an institutional copy. Other paper references and publisher correction notices remain unverified. Phase 7 checked the review in a separate context; it remains an AI-assisted draft for a qualified person to check. Reference 50 [C-005] was checked only as a bibliographic record and is not relied on for a substantive finding.
