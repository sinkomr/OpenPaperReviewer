# Review of "Finite-element reconstruction of molten-zone dynamics and chemical segregation in optical floating-zone grown Ni–Mn–Ga"

| | |
|---|---|
| Paper | arXiv:2611.08250v1 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-18); no ancillary files |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: the bibliographic records of 42 of the 43 DOI-bearing references of the paper (the DOI of ref. [32] is not in Crossref and was not used) and of the benchmark sources used in this review (13 entries in citations.json, all matching) were looked up and match. Only one outside source, ref. [22], was read at the abstract level. The publishers' hosts could not be reached from this environment, so the full texts of refs. [29], [30], [39], [40], [42], [45], [35] and of the benchmark sources were not opened. No finding of this review rests on an unopened source: the Major findings rest on the paper itself and on this review's own calculations. The Zenodo data set named by the paper could not be reached either, and the paper says it is not yet public.

## 1. Summary

The paper reports one full-length (66 mm) Ni–Mn–Ga growth made by optical floating-zone heating inside a sapphire tube, an XRF composition profile along it, and a quenched ingot with EBSD maps; it then fits a transient COMSOL heat-transfer model, coupled to a lumped mass balance with effective partition coefficients, to the profile and presents the model's zone height and solidification velocity as a "reconstruction" of growth conditions that cannot be measured. What holds: the growth was completed, the composition varies by about 11 at.% Mn along the rod with the signature of K_Mn < 1, K_Ga > 1, and a fitted model with about ten adjustable numbers reproduces the profile to about 0.5 at.%. What does not yet hold: that the reconstructed zone height and velocity are right, that the EBSD interface check validates them, and that the departure from Scheil–Pfann is shown (by a control run in the paper) to be caused by the zone geometry; a simple check in this review suggests that a varying zone length is needed for the late reversal of the profile. The check is one curvature (a sag of 0.2 mm, about two mesh elements) of a boundary whose identity is described two ways in the text, and no run without the zone variation is shown. The single most important reason is that the model is calibrated, not tested, on the one observable that carries the headline.

**In plain language.** The authors grew a crystal inside a see-through sapphire tube and measured how its Mn and Ga content changed along its length. They built a computer model of the heat flow, tuned until its composition curve matched the measurement, and say that the model shows how fast the crystal really grew and why the composition deviates from the classical formula. The tuned model is plausible, and the growth itself is a useful demonstration. But the one independent check is weak, the model was not tested against a case where it could have failed, and the claimed speeds and the cause of the deviation remain model results, not measurements.

## 2. What the paper establishes

- A full-length growth of Ni50Mn28.5Ga21.5 in a 7 mm sapphire tube was completed, giving a straight rod, with a glossy molten zone seen through the tube (A-01, A-04). This is one run.
- The Mn profile varies from ≈ 22.5 to ≈ 34 at.% along 62 mm, and the final quenched melt is richer in Mn by ≈ 3.5 at.% than the solid that froze from it, so K_Mn ≈ 0.90 and K_Ga ≈ 1.065 at the end of the run (B-01, B-04; this review recomputes 0.895 and 1.068 from Fig. 4). The values agree to ≈ 1 % with those the paper quotes from a Bridgman study (C-05; that source was not opened).
- The coupled model, with the parameters tuned to this profile, follows its rise, reversal, kink and terminal jump to ≈ 0.5 at.% (C-02). The appendix is open about the manual identification, and the model is transparent: its equations and parameters are written out (App. A), so a reader can rebuild it.
- The model predicts a zone height varying between ≈ 8 and ≈ 20 mm and an interface speed between ≈ 4 and ≈ 10 mm/h (C-01, E-05); that a finite rod gives such variations is physically expected.
- EBSD shows the orientation near the interface of the quenched ingot and the twinned martensite and the cubic austenite (A-08 in part, A-09).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form the evidence supports.

### 3.2 Major

#### I-1: The EBSD interface check does not validate the thermal field (D-01, D-03, D-05, D-06)

The claim that EBSD "confirms" the calculated front and "validates the calculated temperature field" (Abstract; Highlights; Sec. 3.4, 5) rests on one scalar: the curvature of one boundary. (a) The boundary is described two ways (Sec. 3.4: crystal against "unremelted feed rod"; Sec. 4: "grown crystal and quenched melt"; the single-crystal region below it makes the second the likely one, so this wording is cosmetic); the substantive gap is that nothing is said of epitaxial regrowth during the quench, which would make the preserved shape that of the cooling field; the maps have no scale bar, position or time (D-01). (b) The sag is ≈ 0.2 mm over a 7 mm diameter. With a 0.1 mm mesh (0.5 mm in the fitting runs) this is about two elements (a contour is interpolated within elements, so this is not by itself a limit, but the paper shows no convergence test), and the 20 K mushy zone is ≈ 2 mm long axially at the ≈ 9 K/mm of the gradient kinks in Fig. 8. The agreement of the two radii to 1.3 % (R_exp = 31.1 mm, R_mod = 30.7 mm) asks for agreement of the sag to 0.003 mm (this review recomputes the arithmetic, which is right, and the sensitivity R ≈ a²/2h); no uncertainty is given and the caption of Fig. 5 reads "Qualitative comparison". In this review's readings of the map the boundary roughness is ≈ 0.09 mm and the sag lies between ≈ 0.05 and ≈ 0.2 mm depending on the method (a quadratic fit of a thresholded boundary gives 0.18 mm with an rms residual of 0.16 mm), so the paper's value is neither confirmed nor excluded and the measured radius is not constrained within a factor of two (D-03). (c) A front convex towards the melt is expected from any surface-heated rod; sign agreement does not discriminate this model from others. (d) The quantity used later, h_w(z_s) and v_s(z_s), depends on the axial history and the power balance, not on the radial shape of one front (D-06). Evidence in the paper: Fig. 5; Sec. 3.4; App. A, A.7. What would resolve it: a scaled EBSD map of the whole quenched zone with composition contrast across the boundary, the lamp-off cooling rate, uncertainties on both radii with a mesh-convergence test of the calculated sag, and a sensitivity of the sag to power, emissivity and the tube.

#### I-2: Zone height and solidification velocity are calibrated model outputs, not measurements (C-07, E-01, F-01)

The paper says the model "reproduces the molten-zone evolution" (Highlights), "reveals" that v_s varies strongly (Abstract) and is "a practical means of reconstructing otherwise inaccessible growth conditions". The only data the model reproduces are the composition profile (to which about ten numbers were tuned: power, bar length, start position, seed top, feed Mn and Ga, seed gradient, K*; App. A.7) and the sign of an interface curvature (I-1). No measured zone height or interface position in time is shown; the paper says the zone cannot be reliably monitored (Sec. 3.1), and its one visual number, a zone of ≈ 10 mm at melt-in (Sec. 2.2), is below the model's equivalent height of ≈ 15 mm at the start (different measures, not a clean contradiction). The model omits the sapphire tube and treats a 6 mm cast feed as a rigid 7 mm bar of fitted length (if the feed has its as-cast diameter of 6 mm, a volume difference of 26.5 %, C-08; the paper says only "slightly" undersized); Eq. (5) as printed is discontinuous at 1028 K (C-09, not resolvable without [30]). The size of the variation (v_s ≈ 3.8 to 9.7 mm/h, h_w ≈ 8.4 to 19.8 mm) is therefore a model result with unknown uncertainty; the qualitative statement that a finite rod gives v_s ≠ v_translation is expected and stands. This review's own mass-balance check is consistent with the model's numbers (the upper front moves at ≈ 4.8 mm/h), but is not independent. What would resolve it: a measured zone height against time (video through the sapphire) or two quenches at different times, and a sensitivity table (P, ε, the tube, the feed diameter) on h_w and v_s with uncertainties.

#### I-3: The paper does not show that zone geometry (rather than the seed, Mn loss or mixing) causes the departure from Scheil–Pfann (E-02)

The model with a varying zone matches the profile; no run of the same model with a constant zone (or of the classical equation with the real seed gradient, the melt-back and the feed composition the model uses) is shown. Fig. 2c uses C0 = 28 at.% without the seed, whereas the model uses 29.0 at.% with the seed profile, so part of the apparent departure in the first 10 mm is initial condition. Mn loss (named as a problem in Sec. 2.2) is not in the mass balance, and incomplete mixing is absorbed in K*. In this review's own check (a simple volume mass balance, K* fixed at 0.900 and 1.065, the paper's seed profile, a free start, feed composition and zone height, fitted to 26 points read from Fig. 4, ±0.3 at.%, z = 10 to 57 mm) a constant zone (≈ 13 mm) fits worse than a varying one (rms 0.53 against 0.44 at.% for a linear change and 0.39 at.% for the paper's own h_w(z_s) read from Fig. 6), with the misfit concentrated at the reversal near z = 44 to 46 mm (up to 1.6 at.%). So a varying zone length does appear to be needed for the late reversal in a simple model, but the first ≈ 15 mm is fitted equally well by a constant zone (it is the seed and melt-back), and this check is a rough, different model by the reviewer, not the control the paper should have shown. Evidence: Fig. 2, Fig. 4, App. A.7, Sec. 2.2. What would resolve it: the constant-zone control, a Mn-loss variant and a rate-dependent K* run with the same fitting procedure, with residuals and parameter uncertainties.

#### I-4: Optimisation and efficiency claims are not demonstrated (F-02, F-04)

"The model provides a method for growth optimisation" and "a practical basis for reducing trial-and-error ... and improving ... reproducibility" (Sec. 4, 5) are asserted. The inputs that optimisation would change (lamp power, diameter, heat sinks) are not what the model takes (absorbed power is a fitted 65 W; the tube is absent); K* and the feed composition are fitted to the run's own result; fluid flow is not modelled; no second growth was predicted. What would resolve it: a predicted and then measured profile for a second growth made at a different rate or length.

#### I-5: "Improved growth reproducibility" has no data (A-03)

The abstract states an improvement; the paper gives neither the number of growths nor a baseline or a measure. Two growths are described (one profile and one quenched ingot). What would resolve it: the number of growths and their outcomes under the same settings, with the unconfined failure rate.

## 4. Minor and cosmetic points

- A-02: viewing through the tube is possible; quantitative zone monitoring is not (Sec. 3.1 says so), so "visual monitoring" in the abstract is broader than the paper.
- A-05, A-06: the Mn-vapour mechanism of the crust is asserted; ref. [40], a general hydrogen-metallurgy review, is the sole support for the crust persisting under 5 % H2 and could not be opened.
- A-07, C-03: feed homogeneity is asserted without data; Sec. 3.3 says the feed profile was measured, App. A.2 and Table 2 give a fitted constant of 29.0 / 21.0 at.% (nominal 28.5 / 21.5; Fig. 2c uses 28).
- A-08: the EBSD shows the orientation near the interface only, not the seed junction or the full crystal.
- A-10, B-03: "overcoming several limitations" and "subtle" are stronger than the evidence (quantitative monitoring is lost; the dip is 1.3 at.% and the final rise starts ≈ 10 mm earlier than Scheil–Pfann).
- C-04: the Mn "after" value is not a plateau in the data (the last points rise from 31 to 34 at.%, and the scan stops 4 mm before the end); no uncertainty on K*.
- C-06: the 2 mm/h comparison is attributed to a "BS study [39]" while [39] is a floating-zone paper by its record; the Bridgman source is [29].
- C-08, C-09: the tube, the feed-to-tube gap and the 6 mm feed are not modelled; Eq. (5) is discontinuous at 1028 K (23.4 to 8.2 W m⁻¹ K⁻¹) as printed.
- D-02: the sign of the curvature agrees; the amplitude is not shown.
- E-03, E-04: attributions and the prediction for longer growths are not tested.
- F-03: adaptability is asserted; the model template is not yet available.
- G-02, B-02, C-09: references [45], [29], [30] could not be opened.
- Cosmetic: Fig. 2 caption labels the third panel "e." (the figure shows "c"); three different Zenodo identifiers (p. 10 and ref. [47]); the "Preprint submitted to Elsevier" running head is carried; ref. [35] (an anisotropy and twinning study) is an unusual source for a statement on zone melting.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given. The intake question was not asked because the run was automated.

## 6. References

Of the references the argument leans on, none could be read in full text. Ref. [22] was read at the abstract level and supports the qualitative statement it is cited for (G-01). Refs. [29] (K values), [30] (thermophysical data), [39] (2 mm/h comparison), [40] (crust under H2), [42] (equations), [45] (convex front), [35] (zone melting) were checked for their records only, which match; whether they say what they are cited for is unverified. Two labelling points were found from the records alone: the paper calls [39] a Bridgman study although its title is a floating-zone study, and [35] is by title an anisotropy and twinning-stress paper. Phase 4 files: ref_22, ref_29, ref_30, ref_35, ref_39, ref_40, ref_42, ref_45.

## 7. Methods

Sound: the set-up and the model are described in enough detail to follow and rebuild in outline; the appendix states that the parameter identification is manual and case-specific and names the remaining mismatch; the arithmetic of the interface radii, the power integral, the Gaussian width, the K arrows and the Pfann equation branches recompute. The EBSD pair (martensite and austenite maps) is a good way to confirm orientation. Gaps: one run and one profile, no uncertainty on K*, XRF calibration and radial position unstated, no convergence study or sensitivity analysis, no constant-zone control, no Mn-loss term, the tube and the feed diameter absent from the model, an EBSD boundary with an unstated identity and no scale, and data that are not yet public (05_methods.md).

## 8. What would settle the open questions

Most decisive first; the Major findings are 1 to 4. No finding is Critical.

1. The same model with a constant zone length and with Mn loss, fitted by the same procedure, with residuals and parameter uncertainties (I-3, and I-2 via the degeneracy).
2. A measured zone height or interface positions in time (video through the sapphire, or two quenches at different times) against h_w(z_s) (I-1, I-2).
3. A scaled EBSD map of the whole quenched zone with composition contrast across the boundary, the lamp-off cooling rate, and uncertainties on both radii with a mesh-convergence test (I-1).
4. A sensitivity table on h_w and v_s to P, ε, the tube and the 6 mm feed (I-2).
5. A second growth, predicted before it is made (I-4), with the number of growths and the baseline failure rate (I-5).
6. XRF standards and counting errors, an independent check, a radial scan, and the feed-rod scan (Topic 2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: sapphire confinement enables stable OFZ growth | established (one run) |
| C-02: the mass-balance calculation reproduces the dominant features of the profiles | established (as a calibration of about ten parameters) |
| D-05: the calculated front is independently supported by EBSD | established in part |
| D-06: the EBSD agreement validates the temperature field and its use for h_w and v_s | established in part |
| E-01: the solidification velocity varies strongly as the zone evolves | established in part |
| E-02: deviations from Scheil–Pfann arise from the evolving zone geometry | established in part |
| F-01: the model is a practical means of reconstructing growth conditions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sapphire confinement gives stable growth | 2 | Supported | none | Medium |
| A-02 | Visual monitoring preserved | 1 | Partially Supported | Minor | Medium |
| A-03 | Improved growth reproducibility | 2 | Unsupported | Major | High |
| A-04 | Controlled macroscopic geometry | 1 | Supported | none | High |
| A-05 | Cause of the oxide crust | 1 | Unsupported | Minor | Medium |
| A-06 | Crust persists under 5 % H2 [40] | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Feed rod dense and homogeneous | 1 | Unsupported | Minor | Medium |
| A-08 | Seed orientation retained | 1 | Partially Supported | Minor | Medium |
| A-09 | Martensite and austenite microstructure | 1 | Supported | none | Medium |
| A-10 | Overcoming limitations of conventional OFZ | 1 | Partially Supported | Minor | Medium |
| B-01 | Longitudinal segregation in the grown crystal | 1 | Supported | none | High |
| B-02 | Bridgman partition coefficients from [29] | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Scheil–Pfann captures the broad behaviour | 2 | Partially Supported | Minor | Medium |
| B-04 | Direction of partitioning | 1 | Supported | none | Medium |
| C-01 | The model predicts a varying zone size | 2 | Supported | none | High |
| C-02 | The model reproduces the dominant features | 2 | Supported | none | Medium |
| C-03 | How the initial composition was set | 1 | Contradicted | Minor | High |
| C-04 | K* constrained from the tail | 2 | Partially Supported | Minor | Medium |
| C-05 | K* close to the Bridgman values | 1 | Supported | none | Low |
| C-06 | Use of K* at similar growth rates | 2 | Partially Supported | Minor | Medium |
| C-07 | The model reproduces the molten-zone evolution | 2 | Partially Supported | Major | Medium |
| C-08 | A model that reproduces the experimental configuration | 1 | Partially Supported | Minor | Medium |
| C-09 | Thermophysical data from Brillo et al. | 2 | Cannot Evaluate | Minor | Low |
| D-01 | What the EBSD boundary is | 2 | Partially Supported | Major | Medium |
| D-02 | Model solidus consistent with the EBSD interface | 2 | Partially Supported | Minor | Medium |
| D-03 | R_exp = 31.1 mm against R_mod = 30.7 mm | 2 | Partially Supported | Major | High |
| D-04 | The interface shape was not fitted | 1 | Supported | none | Medium |
| D-05 | The calculated front geometry is independently supported by EBSD | 2 | Partially Supported | Major | Medium |
| D-06 | This validates the temperature field and its use for h_w and v_s | 2 | Partially Supported | Major | Medium |
| E-01 | The solidification velocity varies strongly | 2 | Partially Supported | Major | Medium |
| E-02 | The departures from Scheil–Pfann arise from the zone geometry | 2 | Partially Supported | Major | Medium |
| E-03 | The zone shrinks in the first half because of heat extraction | 1 | Partially Supported | Minor | Medium |
| E-04 | End effects in longer growths | 1 | Unsupported | Minor | Medium |
| E-05 | The zone moves off the focal position | 1 | Supported | none | Medium |
| F-01 | A practical means of reconstructing inaccessible growth conditions | 2 | Partially Supported | Major | Medium |
| F-02 | A method for growth optimisation | 2 | Unsupported | Major | High |
| F-03 | Readily adaptable to other configurations | 1 | Unsupported | Minor | Medium |
| F-04 | A practical basis for reducing trial and error | 2 | Unsupported | Major | High |
| F-05 | Higher rates push K* towards unity | 1 | Supported | none | Low |
| G-01 | Composition sensitivity of the martensitic transformation | 1 | Supported | none | Medium |
| G-02 | A slightly convex front favours boundary removal | 1 | Cannot Evaluate | Minor | Low |
| G-03 | Zone melting reduces longitudinal gradients | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Jin, M. Marioni, D. Bono, S. Allen, R. O'Handley, T. Hsu, Empirical mapping of Ni-Mn-Ga properties with com... | abstract | confirmed |
| C-002 | D. Schlagel, Y. Wu, W. Zhang, T. Lograsso, Chemical segregation during bulk single crystal preparation of Ni-M... | metadata | unverified |
| C-003 | J. Brillo, H. Behnken, A. Drevermann, Y. Plevachuk, E. Pagounis, V. Sklyarchuk, L. Sturz, Thermophysical prope... | metadata | unverified |
| C-004 | C. V. Eijk, H. Dalaker, J. Safarian, Possibilities and Limitations of the Use of Hydrogen in Different Metallu... | metadata | unverified |
| C-005 | P. Cejpek, L. Straka, M. Veis, R. Colman, M. Dopita, V. Holy, O. Heczko, Rapid floating zone growth of Ni2MnGa... | metadata | unverified |
| C-006 | A. G. Ostrogorsky, M. E. Glicksman, Segregation and Component Distribution, in Handbook of Crystal Growth, 2nd... | metadata | unverified |
| C-007 | N. Kobayashi, Power required to form a floating zone and the zone shape, J. Cryst. Growth 43, 417 (1978) | metadata | unverified |
| C-008 | N. Okamoto, T. Fukuda, T. Kakeshita, T. Takeuchi, Magnetocrystalline anisotropy constant and twinning stress i... | metadata | unverified |
| C-009 | J. A. Burton, R. C. Prim, W. P. Slichter, The distribution of solute in crystals grown from the melt. Part I. ... | metadata | unverified |
| C-010 | V. R. Voller, C. Prakash, A fixed grid numerical modelling methodology for convection-diffusion mushy region p... | metadata | unverified |
| C-011 | W. L. Oberkampf, T. G. Trucano, Verification and validation in computational fluid dynamics, Prog. Aerosp. Sci... | metadata | unverified |
| C-012 | F. J. Humphreys, Review Grain and subgrain characterisation by electron backscatter diffraction, J. Mater. Sci... | metadata | unverified |
| C-013 | B. Beckhoff, B. Kanngiesser, N. Langhoff, R. Wedell, H. Wolff (Eds.), Handbook of Practical X-Ray Fluorescence... | metadata | unverified |

## Appendix C: Limits of this review

- The full texts of refs. [29], [30], [39], [40], [41], [42], [45], [35] and of the five benchmark sources could not be reached (publisher and archive hosts refused by the network proxy). Verdicts B-02, C-09, A-06 and G-02 are Cannot Evaluate for that reason; C-05 and F-05 are Supported with Low confidence on the paper's own quotation or on the standard theory.
- The Zenodo data set and COMSOL template named by the paper were not reachable and, by the paper, are not yet public; the model could not be re-run, so the values of h_w and v_s were read from Fig. 6 (±0.3 mm, ±0.2 mm/h) and the model profile from Figs. 4 and 10.
- Values read from plots have the reading uncertainties given in 00_extraction.md. The EBSD boundary height was read by thresholding the embedded image of Fig. 5a; it is a rough number (±0.1 mm) and is used only to show that the amplitude is not constrained.
- The mass-balance checks of E-01 and E-02 use a simplified model and a profile digitised from Fig. 4 (±0.3 at.%); they show that a varying zone length is needed for the late reversal of the profile in a simple model, not what the true zone history was (a first version of the check had a units error in the seed gradient and was corrected in Phase 7).
- No supplementary material exists. No person has checked this review.
