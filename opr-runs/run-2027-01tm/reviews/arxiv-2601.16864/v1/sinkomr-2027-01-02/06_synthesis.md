# Review of "Interaction Induced Magnetotransport in a 2D Dirac-Heavy Hole Hybrid Band System"

| | |
|---|---|
| Paper | arXiv:2601.16864v1 |
| Notices on the paper | none found on the arXiv page or the journal page (published version: Sci. Rep. 16, 2381) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures low-field ρxx and ρxy of two gapless HgTe quantum-well Hall bars holding light Dirac holes and heavy holes, from about 10 to 50 K, and interprets them with a two-band friction model. The observations largely stand, and the deposited raw curves confirm them: large magnetoresistance at low T, a Hall resistivity several times the single-carrier value, and a zero-field resistivity rising close to T². The interpretation is much weaker than stated. The Hall ratio is 3–5, not "nearly an order of magnitude". The paper says a simpler two-band model fails but neither defines nor shows it; a plain two-carrier model without interband terms fits the deposited data closely. The printed expressions for the effective densities drop the heavy holes in the decoupled limit. So the fits show that the data can be described this way, not that the framework is validated.

**In plain language.** The measurements of how this material's resistance changes with temperature and magnetic field look real and are openly available. Collisions between two kinds of charge carriers are a reasonable explanation for the rise of resistance with temperature. The paper has not shown that its particular theory is needed, and several equations and figure labels are wrong.

## 2. What the paper establishes

- Large positive magnetoresistance and strongly non-single-carrier Hall response in both devices (G-01, D-04, D-05), nonmonotonic ρxy(T) in sample A (D-02).
- A zero-field resistivity following about T² from 10 to 50 K (E-01; refitted exponent 2.2).
- A hybrid Dirac plus heavy-hole spectrum with a much larger heavy-hole density of states (B-01, B-02) and pinning-related peak asymmetry (B-03).
- A correct two-conductor field dependence (F-01), and correct background statements (A-01, A-04).
- Raw R(B,T) curves openly deposited, which allowed the refits used here.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Hall enhancement is overstated (D-01)

1/Pe = 1.95 kΩ/T (the dashed line of Fig. 2b). The measured ρxy at 0.35 T is 2.1–2.45 kΩ against 0.68 kΩ: a ratio of 3.1–3.6. Low-field slopes from the deposit give 3.6–5.4 [C-006]. "Nearly an order of magnitude" and "tenfold" are not supported; several-fold is.

#### I-2: The temperature law of the field-dependent part and of the rates (E-02, F-08, F-13)

The zero-field T² holds. The field-dependent excess is a decrease of the magnetoresistance with T; with a free offset its exponent is 0.9 ± 0.3 (A) or 1.3 ± 0.3 (B) at 0.29 T, T² fits only modestly worse, and differenced log slopes give 1.7–2.9, so the exponent is weakly fixed. The fitted rates of Fig. 5a do follow about constant + cT², but Fig. 5b is not ∆Ki as defined (it is non-zero at 10 K), no exponent is fitted, and a "universal mechanism" does not follow. The derivation a/c ∝ T² takes a limit that the stated masses and fitted rates do not satisfy; with them a/c falls with T, as the measured ratio does. Fitting a + cTⁿ with uncertainties would settle the exponents.

#### I-3: The model comparison does not discriminate, and the printed model is wrong (F-02, F-06, G-02, G-03)

With K3 = K4 = 0, Eqs. (3), (5), (6) give α = kd and β = 0: the heavy holes vanish from σ0. The plotted curves may come from correct code, but none is given. The paper states that a two-band model without intravalley scattering fails "for any choice" of parameters, but does not define or show it. An independent two-carrier fit without interband terms, with as many free parameters per temperature, reaches 0.5–1.6% rms on sample A and 1–6% on B [C-006]. The paper's three rates are also refitted at every temperature. The narrower statement that survives: a two-component model with T-dependent rates describes the data.

#### I-4: The friction mechanism is plausible but not isolated (F-09, G-04)

Eq. (15) is for degenerate Dirac and heavy-hole gases, while Sec. IV places the regime where heavy holes are partially or non-degenerate, where Ref. [21] predicts T³ [C-005]. Phonons and thermal redistribution are not estimated and no density without the effect is shown. The magnetoresistance and Hall enhancement are largest at low T and need only two carrier types; collisions plausibly set the T dependence.

## 4. Minor and cosmetic points

- A-02: Ref. [1] says T² is not guaranteed without Galilean invariance [C-001].
- A-03: "any scattering mechanism" gives no magnetoresistance only for one isotropic band.
- B-04: current stated as 1–10 nA; the deposit says 100 nA, which reproduces the figures [C-006].
- B-05 (cosmetic): hole side is Vg − VCNP = −3.4 V, not +3.4 V.
- C-01, C-02: magnetoresistance exceeds 100% only below about 16 K and falls to 12–17%, not "slightly".
- C-03: Fig. 3a temperature colours are reversed relative to Fig. 2a; unit should be Ω.
- D-03: the density-sensitivity explanation is asserted.
- E-03, E-04: α ≈ 3 and the factor 5–6 are in Ref. [21], not found in the preprint of [30].
- E-05, F-05, F-07, F-12: caveats on interband scattering, unquantified agreement, K4 being tied to K3, and a model curve that reuses fitted rates.
- F-03: Eq. (13) should read K4/K3 ≈ 0.04.
- F-04: the off-diagonal coupling grows in magnitude.
- F-10: momentum balance is md Pd/τdh = mh Ph/τhd.
- F-11: A = 2.8 depends on an unstated vF and a screening vector smaller than the paper's density of states implies.
- G-05: deposit lacks sample A above 0.29 T, fit parameters and code; the data URL is malformed.
- Also: "[? ]" placeholder in Sec. III; Fig. 4 caption mentions a dashed line that is not drawn; stated temperature range 4.2–50 K while figures start at 7–10 K.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[20] and [21] support their use. [1], [2], [31] support part of it; [1] qualifies the general T² statement. The preprint of [30] does not contain two results attributed to it; they are in [21]. Zaremba [4], the basis of the model, could not be read. Ziman [3] was not opened.

## 7. Methods

Two devices and open raw curves are strengths. Gaps: current and symmetrization unclear; figure processing offsets unstated or inconsistent; no residuals, uncertainties, code or control density; degeneracy at the working density not stated.

## 8. What would settle the open questions

1. Correct Eqs. (5), (6), publish the code, and predict all curves from Eq. (15) with a single T-independent constant (smallest set for the Major findings, with 2).
2. Show the failing two-band fit and its constraints next to the paper's fit, with residuals.
3. Measure the density dependence from single-carrier to two-carrier occupation.
4. Fit exponents with free offsets and quote uncertainties.
5. State µ − Δ, valley degeneracy and vF; estimate phonon scattering.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: corrections to MR and Hall | established |
| G-02: agreement with frictional model | established in part |
| G-03: strong validation | established in part |
| G-04: collisions are a key mechanism | established in part |
| D-01: Hall ratio near ten | established in part |
| E-01: zero-field T² | established |
| E-02: both excesses T² | established in part |
| F-08: universal T² of rates | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | no e-e resistivity for parabolic bands | 1 | Supported | none | High |
| A-02 | T² expected without Galilean invariance | 1 | Partially Supported | Minor | High |
| A-03 | no magnetoresistance from any scattering | 1 | Partially Supported | Minor | Medium |
| A-04 | prior theory on e-e magnetoconductivity | 1 | Supported | none | High |
| B-01 | hybrid band structure | 1 | Supported | none | Medium |
| B-02 | heavy-hole density of states dominates | 1 | Supported | none | Medium |
| B-03 | asymmetric peak from pinning | 1 | Supported | none | Medium |
| B-04 | excitation current | 1 | Contradicted | Minor | High |
| B-05 | working gate voltage and density | 1 | Partially Supported | Cosmetic | High |
| C-01 | magnetoresistance above 100% | 1 | Partially Supported | Minor | High |
| C-02 | magnetoresistance falls slightly with T | 1 | Partially Supported | Minor | High |
| C-03 | subtracted magnetoresistivity (Fig. 3a) | 1 | Partially Supported | Minor | High |
| D-01 | Hall coefficient order of magnitude above 1/Pe | 2 | Partially Supported | Major | High |
| D-02 | Hall resistivity nonmonotonic in T | 1 | Supported | none | Medium |
| D-03 | why Hall is nonmonotonic | 2 | Unsupported | Minor | Medium |
| D-04 | two-band description needed | 1 | Supported | none | High |
| D-05 | sample B behaves the same | 1 | Supported | none | High |
| E-01 | zero-field resistivity follows T² | 2 | Supported | none | High |
| E-02 | magnetoresistivity excess follows T² | 2 | Partially Supported | Major | Medium |
| E-03 | T³ regime attributed to Ref. [30] | 2 | Partially Supported | Minor | Medium |
| E-04 | interaction resistivity 5–6 times impurity | 2 | Partially Supported | Minor | Medium |
| E-05 | low-T MR from two subbands | 2 | Partially Supported | Minor | Medium |
| F-01 | two-band field dependence | 1 | Supported | none | High |
| F-02 | effective densities, Eqs. (5), (6) | 1 | Contradicted | Major | High |
| F-03 | ratio K3/K4 | 1 | Contradicted | Minor | High |
| F-04 | off-diagonal coupling reduced | 1 | Contradicted | Minor | High |
| F-05 | excellent agreement of fits | 2 | Partially Supported | Minor | Medium |
| F-06 | simpler two-band model fails | 2 | Unsupported | Major | Medium |
| F-07 | which parameters depend on T | 1 | Partially Supported | Minor | High |
| F-08 | universal T² of excess rates | 2 | Partially Supported | Major | Medium |
| F-09 | T² rates from interparticle scattering | 2 | Unsupported | Major | Medium |
| F-10 | momentum balance orders τdh and τhd | 1 | Contradicted | Minor | High |
| F-11 | fitted interaction strength A | 2 | Unsupported | Minor | Medium |
| F-12 | calculated excess matches Fig. 3b | 2 | Partially Supported | Minor | Medium |
| F-13 | saturation ratio a/c grows as T² | 2 | Contradicted | Major | Medium |
| G-01 | corrections to MR and Hall observed | 2 | Supported | none | High |
| G-02 | agreement with the frictional model | 2 | Partially Supported | Major | Medium |
| G-03 | strong validation of the framework | 2 | Partially Supported | Major | Medium |
| G-04 | collisions are a key mechanism | 2 | Partially Supported | Major | Medium |
| G-05 | data availability | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pal et al., Lith. J. Phys. (2012) | full_text | confirmed |
| C-002 | Kovalev et al., PRL (2025) | full_text | confirmed |
| C-003 | Ziman, Principles of the Theory of Solids | none | unverified |
| C-004 | Kiliptari and Maslov, PRB (2025) | full_text | confirmed |
| C-005 | Gusev et al., PRB (2024) | full_text | corrected |
| C-006 | Zenodo record 17279292 | full_text | confirmed |
| C-007 | Gusev et al., 2D Mater. (2022) | full_text | confirmed |
| C-008 | Zaremba, PRB (1992) | metadata | unverified |
| C-009 | Levin et al., PRResearch (2024) | full_text | confirmed |

The checklist cards' benchmark sources were not used as the basis of any finding.

## Appendix C: Limits of this review

- Zaremba [4] and Ziman [3] not read (no open copy found for [4]).
- Refs. [1], [2], [20], [21], [30], [31] read as arXiv versions only, and only the parts relevant to their use.
- The journal version was checked for notices only, not compared with v1.
- The refits use one field polarity, up to 0.29 T for sample A, and no error model; they test description, not physics.
- Values read from figures carry the stated reading uncertainties. Fit parameters of Fig. 5 are not deposited, and the paper's curves could not be recomputed.
