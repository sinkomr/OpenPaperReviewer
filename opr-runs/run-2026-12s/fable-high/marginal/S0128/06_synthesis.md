# Review of "Observation of the Nernst effect driven by longitudinal spin fluctuations"

| | |
|---|---|
| Paper | arXiv:2609.26407v1 (submitted 22 September 2026) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in sintered Mn1-aCraSb (a = 0 and 0.2) the transverse thermopower S_xy, measured through the Ettingshausen effect by lock-in thermography, stays finite across the Curie temperature T_C while the anomalous Hall resistivity vanishes there; that the transverse thermoelectric conductivity α_xy derived from the two therefore peaks at T_C; and that a calculation with longitudinal spin fluctuations reproduces the peak, which the title calls an observation of a new, fluctuation-driven Nernst effect. The measurements themselves are sound as far as they go, and the finite in-field signal at and just above T_C is real within its error bars. The interpretation does not follow from them. The single most important reason is that S_xy was measured in a field of 0.33 T, whereas the magnetization and the Hall resistivity it is set against are zero-field extrapolations that vanish at T_C by definition; at 0.33 T the sample still carries about 0.12 T of magnetization at T_C, so a conventional anomalous signal is expected there, and the "peak" is what is left after subtracting a zero-field quantity from an in-field one. The peak is, in addition, one data point at 1.2–1.4 error bars for a = 0 and absent at T_C for a = 0.2; it depends on a relative sign that the paper's own equation and figures do not agree on; and the model curve has two hand-set parameters and no dependence on field or magnetization.

**In plain language.** A magnet loses its permanent magnetization at its Curie temperature, and the "anomalous" sideways voltage that heat flow produces in a magnet is expected to disappear with it. The authors measured that sideways effect in a small applied magnetic field and found it still present at the Curie temperature, and proposed a new cause: fluctuating spins. But a magnet in a magnetic field is still partly magnetized at its Curie temperature, which would give the same result for the ordinary reason, and the paper compares its in-field measurement with quantities that describe zero field. The measurements needed to tell the two explanations apart, chiefly how the signal changes with field, were not made.

## 2. What the paper establishes

- The four samples are single-phase NiAs-type material by powder diffraction, with Cr-rich precipitates in the doped ones that the paper reports and shows (A-01, A-02), in a compound family whose structure and ferromagnetism are documented (A-05).
- The lock-in thermography measurement works as described: uniform, field-odd, current-reversing Ettingshausen signals on the a = 0 and 0.2 bars (B-02); a frequency dependence that the heat-diffusion fit follows, with the steady-state value about 10 % above the 1 Hz value (B-05); and signals that fall to zero some tens of kelvin above each T_C (B-03). Placing a paramagnetic bar (a = 0.6) in the same frame gives a null that bounds an ordinary, field-linear Nernst term to about a tenth of the signal (B-07).
- In 0.33 T, S_xy is non-zero at T_C for a = 0 (−0.50 ± 0.10 ×10⁻⁷ V K⁻¹ at 480 K), 3 K below T_C for a = 0.2 (−0.39 ± 0.07 at 447 K), and at one to three temperature points above T_C, and it falls more slowly than the zero-field spontaneous magnetization (the part of C-01 that stands).
- The zero-field-extrapolated anomalous Hall resistivity falls steeply towards T_C and is small there (the part of C-02 that stands).
- The longitudinal resistivity is smooth through T_C, so any feature of S_I is a feature of α_xy (C-03).
- The magnitudes in Fig. 4 can be recomputed from the Extended Data (S_II and α_xy to within a few per cent, the reading uncertainty of the plots), and the model curve follows from Eq. (11) (C-05, C-06, E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The attribution to longitudinal spin fluctuations is not established (E-04, D-06, E-02, E-03, F-01)

The title and conclusion state that a Nernst effect driven by longitudinal spin fluctuations is observed and demonstrated (E-04). The case has three legs: a signal that outlasts the Hall effect (issue I-2), a peak in α_xy (issue I-3), and a calculation that reproduces the peak. On the third:

- The model result, Eq. (10), is a Gaussian-fluctuation integral F(Q), which has a cusp at T_C, times a prefactor containing "a phenomenological constant Λxy" (E-02). A Nernst response is odd under reversal of field and magnetization, and the experiment isolates exactly the field-odd part (Eqs. 5, 6). F depends on temperature through μ_GL, which is even in the magnetization, and the prefactor is given no dependence on H or M. As written, the expression is finite in the paramagnet with no field-odd factor. The calculation the paper says it follows is explicitly "to linear order in magnetic field" [C-004]. With the factor M(H, T) that symmetry requires, the curve would not have the plotted shape on either side of T_C.
- The comparison of Fig. 4c uses two numbers set by hand, Q = 0.5 and a prefactor of −0.025, the second fixing the height at T_C (E-03). With them the curve passes within the error bars of the four a = 0 points above T_C, whose error bars are 40–170 % of their values. It lies a factor of two or more above the a = 0.2 points above T_C (−0.49 against −0.235 ± 0.09 at T/T_C = 1.033) and 3 to 17 times below the data of both samples below T_C.
- The alternatives are argued against, not measured against (D-06). The most ordinary one, the anomalous response to the magnetization induced by the 0.33 T field, is not mentioned. The exclusion of drag effects is an argument from other materials (D-03); the exclusion of Seebeck-based contributions rests on a product that vanishes because of its Hall factor (D-04); and the paper's ref. 35 reports a canted spin structure in Cr-substituted MnSb [C-006] (its abstract does not give the composition range), which is not discussed where spin-texture mechanisms are set aside.
- The measured S_xy shows no enhancement at T_C. It falls monotonically through it in both samples (Fig. 4a,b).

The concluding statement that spin fluctuations "can be a driving force of the Nernst effect" (F-01) depends on E-04; in its general form it is already reported in the paper's refs. 51 and 14 [C-008], [C-013].

What would resolve it: S_xy and ρ_xy on the same bar as functions of field, in steps of 2–5 K through T_C, compared with M(H, T). A contribution that does not scale with M(H, T) and that a field suppresses as it suppresses critical fluctuations would support the claim; a signal that tracks M(H, T) would not.

### 3.2 Major

#### I-2: An in-field Nernst signal is compared with zero-field Hall and magnetization values (C-01, C-02, D-01, D-02)

S_xy is measured at 0.33 T at every temperature (p. 4; Methods). M_s is the Arrott intercept and ρ_AHE "the intercept value of linear fitting for ρxy_odd in the range of 2–3 T" (p. 9): both are spontaneous, zero-field quantities and are zero above T_C by construction. The premise that the anomalous Nernst effect must disappear at T_C (D-01) holds for the spontaneous effect, as in the paper's ref. 32, where zero-field loops give "Syx is zero above Tc" [C-001]. It does not hold in a field: at 480 K and 0.33 T the a = 0 sample has μ0M ≈ 0.12 T (Extended Data Fig. 2a), 17 % of its 335 K value, and the paper's ref. 52 reports a pronounced Nernst signal near T_c measured in 2 kOe [C-005].

In fairness to the paper, the in-field magnetization does not obviously account for the whole signal: S_xy/μ0M rises from 1.3 at 335 K to 2.3 at 459 K and 4.2 at 480 K (in 10⁻⁷ V K⁻¹ T⁻¹), and the one Hall isotherm above T_C (500 K, a = 0) reads close to zero at 0.33 T. But the ratio rises throughout the ordered phase, the 480 K value is sensitive to a temperature offset of a few kelvin between instruments (issue I-3), the 500 K isotherm is irregular, and the paper makes neither argument. ρ_AHE is not shown above T_C at all, and its values near T_C are plotted at temperatures for which no isotherm is identified (C-02).

The inference that the Mott relation breaks down (D-02) does not follow either. In both cited works the relation ties α_xy to the energy derivative of σ_xy [C-001], [C-010]; proportionality of S_xy to ρ_AHE follows only with an added power-law assumption and for one and the same magnetization [C-001]. Here an in-field S_xy is set against a zero-field Hall intercept, so the relation is not tested.

What would resolve it: the LIT signal against field at fixed temperatures around T_C, extrapolated to zero field; ρ_xy_odd at the LIT field from closely spaced isotherms; both against M(H, T).

#### I-3: The α_xy peak is marginal and rests on an undocumented sign and temperature scale (C-04, C-05, C-06, B-08)

S_I, and from it α_xy = S_I/ρ_xx, is the difference S_xy − S_II of two quantities from different instruments.

- Size and position (C-04, C-05). For a = 0 the peak is the single point at T_C, −1.11 ± 0.27 ×10⁻² A K⁻¹ m⁻¹, against neighbours of −0.73 ± 0.19 and −0.59 ± 0.26: 1.2 and 1.4 combined error bars. Fig. 4c starts at T/T_C = 0.8; the three a = 0 points below that, computed from Fig. 4a and Extended Data Fig. 3b, are −1.77, −1.46 and −1.13, as large as or larger than the peak. For a = 0.2 the largest values (−0.66 ± 0.16) are at T/T_C = 0.92–0.96 and the point nearest T_C is lower (−0.52 ± 0.13), so there is no peak at T_C. The error bars of S_I equal those of S_xy, so the uncertainty of S_II is not included.
- Sign (C-06). Eq. (2) gives S_II = −ρ_AHE α_xx. With ρ_AHE positive (Extended Data Fig. 4c) and S_xx negative (Extended Data Fig. 3a) this is positive; Fig. 4 plots S_II negative. No convention linking the Hall geometry to the thermography geometry is stated. With the other sign, S_I for a = 0 would run −1.30, −1.37, −1.13, −0.94, −0.57, −0.23 from 335 to 498 K, with no maximum.
- Temperature (B-08). The feature sits on one point between neighbours 20 K away, and five instruments supply the quantities combined at each point. No temperature uncertainty or cross-check is given; M_s falls from 0.165 T to zero between 470 and 480 K, so a 10 K offset would relocate the point.
- Construction. Because S_II is zero above T_C by definition (issue I-2) and S_xy is not, a bump in S_I at T_C follows from the subtraction for any in-field signal that survives T_C.

What would resolve it: 2–5 K steps through T_C over the full range for a = 0, 0.2 and 0.4; S_II from the Hall response at the LIT field with its uncertainty; the sign convention verified on one bar in one geometry; T_C located in each setup.

## 4. Minor and cosmetic points

- A-03: T_C values carry no uncertainty; Arrott data are shown for a = 0 only (about ±5 K there).
- A-04: the agreement of the T_C trend with ref. 36 could not be checked (Cannot Evaluate).
- B-01: the conversion from A_odd^0Hz/j to S_xy is not given ("see Methods" leads nowhere); a reconstruction reproduces the plotted value to about 7 %.
- B-04: the negative sign of S_xy is assigned by comparison with earlier work, with no reference sample or convention shown.
- D-03: the exclusion of drag effects is argued from other materials; phonon drag, named in the abstract, is not discussed in the body.
- D-04: S_II vanishes because ρ_AHE does; nothing follows about spin-fluctuation effects in S_xx, which changes slope at T_C.
- D-05: the description of earlier anomalies is confirmed for refs. 51 and 52; ref. 9 was not read.
- E-05: the stated reason for the model's failure below T_C is unsupported; the data there include the conventional anomalous term.
- F-02, F-03: no enhancement of the total S_xy is shown and no performance estimate is given. For scale, S_xy at T_C is about 0.05 μV K⁻¹, against 3.1 μV K⁻¹ reported for a SmCo5-type magnet in the paper's ref. 10 [C-002].
- B-06 (cosmetic): "gradually decreases to zero above 500 K" fits a = 0 only.
- E-01 (cosmetic): ref. 53's abstract speaks of short-range, not specifically longitudinal, fluctuations.
- Cosmetic: the Kubo formula is cited to ref. 52, an experimental preprint that does not contain it; the caption of Extended Data Fig. 5 cites a non-existent Eq. (12); "cups shape" for cusp; ref. 35 prints its authors as "Ki, W. J. T., Cox, D. E. & Siiirane, G." (Takei, Cox and Shirane); ref. 42 repeats its author; ref. 49 prints "Schiirmann".
- The a = 0.4 bar has a finite signal at its T_C but is left out of the Hall and α_xy analysis; the abstract's "a series of … samples" is two samples.
- Fig. 3g includes points above 560 K that Fig. 4 omits; their error bars exceed their values.

## 5. Concerns raised at intake

None: this is a standard review, and the intake question was not asked because the run was automated.

## 6. References

Record check: 52 of 58 references match their records. Differences: ref. 35 (authors garbled), ref. 56 (edition year), refs. 3 and 5 (indexing forms), ref. 41 (not found under the DOI tried). Correction notices exist on the records of refs. 12, 22, 36, 38 and 51; none was read, and none bears on a verdict.

Deep-dives (`04_references/`):

- Refs. 32 and 31 (full text): support in part. They establish the Mott relation as a relation to ∂σ_xy/∂E and the vanishing of the spontaneous effect above T_c; they do not support the inference of a breakdown. Ref. 32 does not contain the word "fluctuation", though it is cited on p. 6 for a spin-fluctuation influence on the Nernst effect.
- Refs. 13 and 10 (full text): support the method, and state the conditions (full magnetization, or a correction for the actual magnetization) that the present analysis does not meet near T_C.
- Ref. 54 (full text): supports the calculation as a template in another system; its result is linear in field.
- Ref. 53 (abstract): supports in part.
- Ref. 35 (abstract): supports the structure; adds canting in Cr-substituted MnSb and the dependence of T_C on preparation.
- Ref. 52 (full text): supports in part; does not contain the Kubo formula it is cited for.
- Ref. 51 (abstract): supports.
- Ref. 36 (two-sentence summary only): could not access. Refs. 44 and 45 (abstracts): could not access for the point cited.

Not read: refs. 9, 14 (abstract only), 50 (abstract only), 57 and 58.

## 7. Methods

- Lock-in thermography: acquisition sound (field-odd extraction, current reversal, uniform images, a paramagnetic null in the same frame); reduction to S_xy not documented.
- Magnetization state: the central gap. In-field and zero-field quantities are combined within 20 K of T_C, where they describe different states.
- Hall effect: sound below 400 K; above it the isotherms are few and noisy, ρ_AHE points appear at temperatures with no identified isotherm, and the sign convention is not stated.
- Thermometry: each instrument reasonable; no uncertainty and no cross-check between five temperature scales.
- Uncertainties and sampling: S_II carries no uncertainty; one bar per composition; steps of about 18 K; two of four samples analysed; plot window cut at 0.8 T_C.
- Samples: phase purity shown, precipitates reported; matrix composition not measured.
- Model: algebra consistent; vertex not derived; no field or magnetization dependence; two parameters set by hand.
- Availability: data on request only.

## 8. What would settle the open questions

1. **Field dependence of the LIT signal at fixed temperatures below, at and above T_C, with M(H, T) of the same bars** (smallest set that addresses the Critical finding, together with item 2). If S_xy tracks M(H, T), the conventional explanation suffices; if a part does not, and is suppressed by field as critical fluctuations are, the claim gains real support.
2. **ρ_xy_odd at the LIT field from closely spaced, labelled isotherms through T_C**, so that S_II, S_I and α_xy are formed from quantities at one field.
3. Temperature steps of 2–5 K through T_C over the full measured range, for a = 0, 0.2 and 0.4, with a second bar per composition.
4. The sign convention for S_xy, ρ_AHE and Eq. (2), checked on one bar in one geometry.
5. T_C located in each setup from its own signal, with the offsets between temperature scales.
6. Propagated uncertainties for S_II, S_I and α_xy; the conversion formula and dimensions for S_xy.
7. The model vertex derived with its dependence on M and H, parameter estimates, and a fit to both samples on both sides of T_C.
8. Matrix composition of each sample; deposition of the numerical data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: the anomalous Nernst effect is expected to vanish at T_C | established in part (for the zero-field effect; not for a measurement in 0.33 T) |
| C-01: S_xy finite across T_C, not following M_s | established in part (finite in 0.33 T; compared with the zero-field M_s) |
| C-02: ρ_AHE and S_II vanish exactly at T_C | established in part (zero-field intercept only; not shown above T_C or at the LIT field) |
| C-04: S_I peaks around T_C | established in part (one point for a = 0; below T_C for a = 0.2) |
| C-05: α_xy peaks near T/T_C = 1 | established in part (one point at 1.2–1.4 error bars for a = 0; not for a = 0.2) |
| E-03: the fluctuation calculation reproduces α_xy | established in part (four a = 0 points above T_C, two hand-set parameters) |
| E-04: a Nernst effect driven by longitudinal spin fluctuations is demonstrated | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD: hexagonal, no other intermetallic phase | 1 | Supported | none | High |
| A-02 | Cr precipitates in doped samples | 1 | Supported | none | Medium |
| A-03 | T_C = 480, 450, 385, 295 K | 1 | Partially Supported | Minor | Medium |
| A-04 | T_C trend agrees with ref. 36 | 1 | Cannot Evaluate | Minor | Low |
| A-05 | MnSb structure, ferromagnetism, Cr solid solution | 1 | Supported | none | Medium |
| B-01 | LIT gives precise isothermal S_xy | 2 | Partially Supported | Minor | Medium |
| B-02 | Clear, homogeneous H-odd signals | 1 | Supported | none | High |
| B-03 | A_odd falls to zero above T_C | 1 | Supported | none | High |
| B-04 | Sign of S_xy is negative | 1 | Partially Supported | Minor | Medium |
| B-05 | Steady state by heat-diffusion fit | 1 | Supported | none | Medium |
| B-06 | A_odd^0Hz/j to zero above 500 K; a = 0.6 null | 1 | Partially Supported | Cosmetic | High |
| B-07 | S_ONE negligible | 2 | Supported | none | Medium |
| B-08 | Sample temperature precisely determined | 2 | Partially Supported | Major | Medium |
| C-01 | S_xy finite across T_C, not following M_s | 2 | Partially Supported | Major | High |
| C-02 | ρ_AHE and S_II zero exactly at T_C | 2 | Partially Supported | Major | High |
| C-03 | Anomaly belongs to α_xy, not ρ_xx | 1 | Supported | none | High |
| C-04 | S_I peak-like around T_C | 2 | Partially Supported | Major | Medium |
| C-05 | α_xy peak near T/T_C = 1 | 2 | Partially Supported | Major | Medium |
| C-06 | How S_xy, S_I, S_II were obtained | 2 | Partially Supported | Major | Medium |
| D-01 | ANE expected to vanish at T_C | 1 | Partially Supported | Major | High |
| D-02 | Breakdown of the Mott relation | 3 | Unsupported | Major | High |
| D-03 | Drag effects excluded | 2 | Unsupported | Minor | Medium |
| D-04 | No Seebeck-based fluctuation contribution | 2 | Unsupported | Minor | High |
| D-05 | Earlier anomalies come with finite ρ_AHE anomaly | 2 | Partially Supported | Minor | Medium |
| D-06 | Previous mechanisms cannot explain the result | 2 | Unsupported | Major | Medium |
| E-01 | Fisher and Langer as origin | 1 | Partially Supported | Cosmetic | Medium |
| E-02 | Model result for α_xy^SFNE | 2 | Partially Supported | Major | Medium |
| E-03 | Calculation reproduces α_xy | 2 | Partially Supported | Major | High |
| E-04 | SFNE demonstrated | 3 | Unsupported | Critical | Medium |
| E-05 | Reason for mismatch below T_C | 2 | Unsupported | Minor | Medium |
| F-01 | Spin fluctuations can drive the Nernst effect | 3 | Unsupported | Major | Medium |
| F-02 | A new way of boosting conversion | 2 | Unsupported | Minor | Medium |
| F-03 | SFNE far above room temperature; applications | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pu et al., Phys. Rev. Lett. 101, 117208 (2008); arXiv:0807.4942 | full_text | confirmed |
| C-002 | Miura et al., Appl. Phys. Lett. 115, 222403 (2019); arXiv:1910.03748 | full_text | confirmed |
| C-003 | Miura et al., Appl. Phys. Lett. 117, 082408 (2020); arXiv:2007.15277 | full_text | confirmed |
| C-004 | Ussishkin, Phys. Rev. B 68, 024517 (2003); arXiv:cond-mat/0211384 | full_text | confirmed |
| C-005 | Francis et al., arXiv:2511.20962 (2025) | full_text | confirmed |
| C-006 | Takei, Cox and Shirane, Phys. Rev. 129, 2008 (1963) | abstract | confirmed |
| C-007 | Fisher and Langer, Phys. Rev. Lett. 20, 665 (1968) | abstract | confirmed |
| C-008 | Kolincio et al., Proc. Natl. Acad. Sci. 118, e2023588118 (2021) | abstract | confirmed |
| C-009 | Min et al., Appl. Phys. Lett. 128, 242403 (2026) | abstract | confirmed |
| C-010 | Miyasato et al., Phys. Rev. Lett. 99, 086602 (2007); arXiv:cond-mat/0610324 | full_text | confirmed |
| C-011 | Polash et al., J. Mater. Chem. C 8, 4049 (2020) | abstract | corrected |
| C-012 | Kim et al., J. Phys. D: Appl. Phys. 59, 275001 (2026) | abstract | confirmed |
| C-013 | He et al., Joule 5, 3057 (2021) | abstract | confirmed |
| C-014 | Tsujii et al., Sci. Adv. 5, eaat5935 (2019) | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from figures; the numerical data are not available. Readings carry the uncertainties stated in `00_extraction.md`, and conclusions that depend on differences of about one error bar are stated as such.
- Ref. 36 was reached only as a two-sentence publisher summary, which supports what this review says of it but not the points the paper cites it for; refs. 35, 53, 51, 44, 45, 14 and 50 as abstracts; refs. 9, 57 and 58 not at all. Statements that rest on abstracts are marked in the claim blocks. No Critical or Major verdict rests on an unread source.
- The correction notices on refs. 12, 22, 36, 38 and 51 were not read; for refs. 36 and 51 the records were looked up in Phase 7 and give no text of the correction.
- The symmetry argument about the model (E-02) is the reviewer's own reasoning from the requirement that a Nernst response be odd in field and magnetization, supported by the structure of the cited template calculation; it was not checked against a derivation of the paper's vertex, which the paper does not give.
- The checklist item on cross-calibration of temperature scales (P-27) has no benchmark source and is a judgement.
- No experiment or re-analysis of raw data was possible.
