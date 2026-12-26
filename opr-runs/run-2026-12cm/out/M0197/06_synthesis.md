# Review of "Angle-resolved thermoelectric transport in EuTi3Bi4"

| | |
|---|---|
| Paper | arXiv:2612.20398v1 |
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

The paper reports Seebeck and Nernst measurements on two EuTi3Bi4 crystals as a function of field, field angle and temperature. The measured behaviour of the Nernst signal is well shown: it is small for in-plane fields, follows roughly sin θ at 4 T, and is nonlinear in field up to 100 K. The interpretation goes further than the data. The extracted "anomalous" component depends on the chosen fitting form: a sum of two ordinary terms fits the 50-100 K curves as well or better. Nothing measured or calculated ties it to Berry curvature. Separately, the angle dependence of the Seebeck coefficient in the main-text crystal is opposite to that in the supplementary crystal at 10-100 K, and the paper does not say so.

**In plain language.** The researchers heated one end of a small crystal and measured the voltages that appear along and across it in a magnetic field. The sideways voltage bends with field in an interesting way. The paper suggests this comes from an unusual quantum-geometric effect, but ordinary behaviour of two kinds of charge carriers would produce the same curve. The two samples also disagree on how the lengthwise voltage depends on the field direction.

## 2. What the paper establishes

- Sxx is positive in all curves (B-01) and depends strongly on field and angle in both crystals (B-02, B-04, B-05).
- Sxy is strongly suppressed for in-plane fields (C-01), nonlinear up to 100 K (C-03, C-04, C-05) and follows about sin θ at 4 T (C-06). The contour maps agree with the line cuts (C-07).
- αxy is nonlinear at low field; the quoted values are reproduced from Figs. 2-4 (D-01).
- Sxy is not simply proportional to the magnetization (E-01). This is a useful negative result.
- A fit with Eq. (1) contains a rapidly saturating term (D-03), and the data are compatible with an anomalous contribution (E-04).
- Methods done well: field-parity separation (A-04), a heater-current linearity test at 50 K (A-05), two crystals with angle-resolved data, and magnetization and resistivity alongside the thermoelectric data (A-06, A-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The anomalous and Berry-curvature attribution is not established (E-02, E-03, F-02)

The conclusion says the data support an anomalous Nernst contribution with Berry curvature as its most likely origin. The three pieces of support are a nonlinear Hall conductivity, a rapid low-field change in Sxy and its persistence in αxy. They are not independent: at 50-75 K the Hall term in the conversion is only about 1-2% of αxy, so αxy repeats Sxy (D-02). A nonlinear Hall response is what multiband conductors show, and no anomalous Hall part is separated. Shu et al., which the paper cites for the crystal structure only, analysed the Hall response of this compound with two bands and attributed its anomalies to multiband transport and/or van Hove singularities [C-001]. Their crystals show a low-field Hall sign change that Fig. S1 does not, so the samples differ.

For Berry curvature specifically there is no calculation and no isolated intrinsic term. In a paramagnet at zero field such a term must be induced by field or magnetization. At 75-100 K the magnetization is linear to 6 T (Fig. 2b), while the fitted step saturates below about 1 T, where the Eu moments are about 1% polarized (estimate in E-03). No cause for that field scale is offered. The abstract's wording, that the origin remains open, is what the data support.

*Resolution:* a joint multicarrier analysis of σxx, σxy, αxx and αxy; an anomalous remainder, if any, compared with a calculated αxy; a nonmagnetic analogue.

### 3.2 Major

#### I-2: The decomposition does not single out an anomalous component (D-04)

Eq. (1) is empirical, adopted as such in its source [C-003]. The paper reports no µ, B0 or SN and no uncertainties, yet states a well-defined amplitude and characteristic field. In a refit of the curves read from the vector figure, two ordinary terms with the same number of parameters and no tanh step give residuals of 0.56%, 0.41% and 0.30% of maximum at 50, 75 and 100 K, against 0.54%, 0.56% and 0.36% for Eq. (1). At 5 and 10 K Eq. (1) fits better than two ordinary terms, but an arctan step fits better still and changes the amplitude. The two-term parameters were not tested against transport data, so this shows non-uniqueness, not that the signal is ordinary.

![Eq. (1) and a two-term ordinary form against the data](figures/fit_comparison.png)

*Both forms overlie the data at 75 and 100 K. Redrawn by the reviewer from the vector data of Fig. 7(d,e) of J. Chen et al., arXiv:2612.20398v1.*

#### I-3: The Seebeck anisotropy is opposite in the two crystals (B-03)

At 50 K and 4 T, Q2 (main text) changes by about 35% with the field out of plane and 49% in plane; Q1 (supplement) changes by about 91% and 11%. The ordering is reversed at 10-100 K and agrees at 200 K. The paper does not mention it. The in-plane axes of current and field are not stated for either crystal, and the magnetization of ordered EuTi3Bi4 depends on the in-plane direction [C-002], so this may be an orientation effect, although that source does not show the anisotropy at 10-100 K; thickness or mounting could also matter. The paper's conclusion names no preferred direction, and both crystals are anisotropic. What is not established is which form of the anisotropy belongs to the compound.

![Sxx at 50 K in the two crystals](figures/sxx_q1_q2_50K.png)

*Compare the 0° curve with the others. From Figs. 3(c) and S2(b) of J. Chen et al., arXiv:2612.20398v1; cropped and placed side by side, titles added.*

*Resolution:* state the axes; measure oriented crystals with ∇T along a and along b.

## 4. Minor and cosmetic points

- Fig. 1(c) labels the plate normal b and an in-plane axis c; the text has c normal to the plate (A-03).
- Fig. S2 caption says the field effect is strongest near out-of-plane; at 200 K, panel (e), it is strongest at 0° (B-06).
- At 5 and 10 K the θ = -5° Nernst signal reaches about a quarter to two fifths of the 90° value at low field, far above sin 5° (C-02).
- αxy at 50-75 K is not an independent check of the Nernst nonlinearity (D-02).
- The quoted tanh amplitudes carry no uncertainty and depend on the form (D-05).
- The components and sign convention of α = σS are not written; at 5 K the choice changes αxy from 0.017 to 0.024 A m⁻¹ K⁻¹. The quoted value uses σxx Sxy − σxy Sxx.
- No lead-thermopower correction, sample dimensions, smoothing or averaging is stated.
- References [8] and [14] are the same work.

## 6. References

The record lookup matched the references it was run on [1]-[8], [10]-[13], [15]-[20], [22], [24], [26]-[28]. Read in full as preprints: [22], [26], [12], [27], [4], [24]; each supports the use made of it, [12] as an empirical form from a different material. The result of [22] on the origin of the anomalous Hall behaviour is not discussed. A concurrent preprint on the same compound reporting thickness-dependent Hall and magnetization behaviour is not cited [C-008]; it argues for a Berry-curvature origin of a surface Hall response in thin flakes and does not test the present Nernst analysis.

## 7. Methods

Thermometry with a linearity test at 50 K and parity separation are sound. Gaps: crystal axes and dimensions, lead correction, processing details, fit parameters and alternatives, and any multiband analysis. The Nernst results of the two crystals agree in sign and rough size; the Seebeck angle dependence does not. Data are available on request only.

## 8. What would settle the open questions

1. (Critical) Joint multicarrier fit of σ and α at each temperature, with all parameters and uncertainties.
2. (Critical) If a remainder survives, a calculation of αxy under field for the paramagnetic state, and the same measurement on YbTi3Bi4.
3. Oriented crystals with ∇T along a and along b, axes and dimensions stated.
4. Fine angle steps through θ = 0° at 5 and 10 K.
5. Lead correction, heater series at 5 K, raw voltages.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Sxx positive | established |
| B-02: field and angle dependences | established |
| B-03: anisotropic longitudinal response | established in part |
| C-01: Sxy suppressed in plane | established |
| C-03: nonlinear Sxy up to 100 K | established |
| C-07: contour maps | established |
| D-01: αxy nonlinearity | established |
| D-03: saturating term in the fit | established |
| D-04: resolved component with well-defined amplitude and field | established in part |
| E-01: not proportional to magnetization | established |
| E-02: support for an anomalous contribution | established in part |
| E-03: anomalous term with Berry-curvature origin | not established |
| E-04: consistent with an anomalous contribution | established |
| F-02: platform for anomalous thermoelectric transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported |  | High |
| A-02 | Laue pattern | 1 | Supported |  | Medium |
| A-03 | Angle convention and axes | 1 | Partially Supported | Minor | High |
| A-04 | Symmetrization | 1 | Supported |  | High |
| A-05 | Linearity in ΔT | 1 | Supported |  | High |
| A-06 | Magnetic transition | 1 | Supported |  | High |
| A-07 | Magnetization curves | 1 | Supported |  | High |
| B-01 | Sign of Sxx | 1 | Supported |  | Medium |
| B-02 | Field and angle dependence exist | 1 | Supported |  | High |
| B-03 | Anisotropy not reproduced between crystals | 2 | Partially Supported | Major | Medium |
| B-04 | Zero-field peak | 1 | Supported |  | High |
| B-05 | Temperature dependence at 90° | 1 | Supported |  | High |
| B-06 | Caption contradicts its 200 K panel | 1 | Contradicted | Minor | High |
| C-01 | Suppression in plane | 1 | Supported |  | High |
| C-02 | Near-plane signal at low temperature | 1 | Partially Supported | Minor | Medium |
| C-03 | Nonlinear Sxy | 2 | Supported |  | High |
| C-04 | Low-temperature profile | 1 | Supported |  | High |
| C-05 | Evolution on warming | 1 | Supported |  | High |
| C-06 | sin θ dependence | 1 | Supported |  | Medium |
| C-07 | Contour maps | 1 | Supported |  | High |
| D-01 | Nonlinearity in αxy | 2 | Supported |  | High |
| D-02 | αxy is not an independent test | 2 | Partially Supported | Minor | High |
| D-03 | Saturating term in the fit | 2 | Supported |  | High |
| D-04 | Decomposition is not unique | 2 | Partially Supported | Major | High |
| D-05 | Extracted amplitudes | 2 | Partially Supported | Minor | Medium |
| E-01 | Not proportional to M | 2 | Supported |  | High |
| E-02 | Support for an anomalous contribution | 2 | Partially Supported | Major | High |
| E-03 | Berry-curvature origin | 3 | Unsupported | Critical | High |
| E-04 | Consistency statement in the abstract | 2 | Supported |  | Medium |
| E-05 | Not a linear ordinary response | 1 | Supported |  | High |
| E-06 | Berry-phase relations | 1 | Supported |  | High |
| F-01 | Novelty | 2 | Supported |  | Medium |
| F-02 | Platform statement | 2 | Partially Supported | Major | High |


## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shu et al., Complex magnetotransport in the paramagnetic state of the magnetic kagome metal EuTi3Bi4, Phys. Rev. B 111, 155103 (2025) | full_text | confirmed |
| C-002 | Ortiz et al., Evolution of highly anisotropic magnetism in the titanium-based Kagome metals LnTi3Bi4, Chemistry of Materials 35, 9756 (2023) | full_text | corrected |
| C-003 | Liang et al., Anomalous Nernst effect in the Dirac semimetal Cd3As2, Phys. Rev. Lett. 118, 136601 (2017) | full_text | confirmed |
| C-004 | Wang et al., Giant Nernst effect and field-enhanced transversal zNT in ZrTe5, Physical Review B 103, 045203 (2021) | full_text | confirmed |
| C-005 | Xiao, Yao, Fang, Niu, Berry-phase effect in anomalous thermoelectric transport, Phys. Rev. Lett. 97, 026603 (2006) | full_text | confirmed |
| C-006 | Guo et al., Tunable magnetism and band structure in kagome materials RETi3Bi4 family with weak interlayer interactions, Science Bulletin 69, 2660 (2024) | full_text | confirmed |
| C-007 | Behnia, Aubin, Nernst effect in metals and superconductors: a review of concepts and experiments, Rep. Prog. Phys. 79, 046502 (2016) | full_text | confirmed |
| C-008 | Chen et al., Large anomalous Hall response with pronounced thickness dependence in EuTi3Bi4, arXiv:2612.20417 (2026) | full_text | confirmed |


## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints; published versions were not opened.
- [1]-[3], [5]-[11], [13], [15]-[21], [23], [25], [28] were checked at most as bibliographic records or title lookups, not read; no finding rests on them.
- The reference-lead benchmark (P-23) is the reviewer's unverified judgement.
- Raw data were not available. The refit used the plotted, antisymmetrized curves.
- Values read from panels carry about ±0.01 µV/K at 50 K.
- The search for earlier thermoelectric work (F-01) was not exhaustive.
