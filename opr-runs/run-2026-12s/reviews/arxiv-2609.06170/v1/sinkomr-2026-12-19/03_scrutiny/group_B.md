# Group B: The model and its comparison with data

### B-01: Eq. 1 follows from its assumptions

**Check.** Under the three stated assumptions κσ ∝ λ(d)², so FOM = (λ(d)/λ_bulk)² = 1/(1 + λ_bulk/d)². I evaluated Eq. 1 and compared it with the plotted curves (Fig. 2a): Cu (λ = 39.9 nm) gives 0.51 at 100 nm (plot 0.51); Ru (6 nm) 0.89 (0.885); Ir (7.1 nm) 0.87 (0.875); Mo (11.2 nm, read from the plot) 0.81. The algebra is correct. The scale-free result depends on λ_bulk/d alone, so the "model" has no parameter besides λ_bulk and cannot rank metals by anything else. (The step S8, κ_bulk σ_bulk ∝ λ_bulk² across metals, is not needed and not valid across metals, because σ/λ depends on the Fermi surface; within one metal it cancels.) Whether the assumptions describe the films is judged in B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. 1 is the algebraic consequence of the assumptions and reproduces the Cu, Ru, Ir curves of Fig. 2a.

### B-02: The FOM as a predictor of scattering-limited performance

**Claim (verbatim).** "we establish a predictive figure of merit (FOM) that quantifies how intrinsic scattering mechanisms limit the overall transport performance of candidate interconnect metals" (p. 2)

**Internal evidence.** The FOM contains one scattering channel: boundary scattering through 1/d, with a diffusive-like form and no specularity parameter. It contains no grain-boundary or impurity scattering, which dominate the resistivity of polycrystalline PVD films of 25-100 nm (the Cu films in [C-001] show grain size, segregation and annealing changing κ at fixed thickness). It applies the scaling κ(d) ∝ λ(d) to the total measured κ in κσ, although the authors' measured κ exceeds the electronic part (Fig. S5), and their earlier study reports a phonon part of 25.5 ± 2.7 W/m·K (Ru) and 47.1 ± 12.5 W/m·K (W) that does not change with thickness [C-005]; that part does not scale with λ(d). It has no fitted parameter and is compared with data only qualitatively (B-05). It is applied to λ_bulk values from [12]; the Co curve in Fig. 2a does not match the stated Co value (B-04). The paper does state that the model rests on WF for the electronic part and neglects interface and adhesion-layer effects (p. 2; SI p. 7), but it does not state the omission of grain-boundary scattering, and Fig. 2b and Fig. 3 use the measured total κ (defence pass: severity kept).

**Literature.** [C-003] lists grain-boundary reflection and interface specularity as the quantities that govern narrow-line resistivity; [C-002] (full text) models size-dependent κ and ρ with the Mayadas-Shatzkes framework and experimentally calibrated reflection and specularity parameters and states that phonon contributions remain below 15% "for relevant interconnect dimensions".

**Alternatives.** Thickness dependence in these films may come from grain size that scales with thickness rather than from boundary scattering at d alone; nothing in the paper separates them.

**Standard practice.** A predictive size-effect model carries specularity and grain-boundary parameters, or is shown to match data (P-27).

**Strongest reading.** Eq. 1 is a zero-parameter estimate of the surface-scattering-limited fall of the electronic κσ with thickness; it describes the ordering of Cu against the others but is not shown to be predictive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, SI Eqs S4-S9, Fig. S5; C-005; C-003; C-002
- **Would settle it:** a fit of a Mayadas-Shatzkes/Fuchs-Sondheimer model to the κ and σ data separately, with grain sizes from the films, compared with Eq. 1.
- **Summary:** One-parameter boundary-scattering estimate; omits grain boundaries and the thickness-independent phonon part; not validated quantitatively.

### B-03: Bulk mean free paths and the Cu curve

**Check.** Eq. 1 with λ = 39.9 nm gives 0.511 at 100 nm, equal to the plotted Cu curve (0.51). [C-005] quotes Cu ≈ 39 nm, Ru ≈ 6.0 nm and W ≈ 15.5 nm from the same sources; the W curve in Fig. 2a corresponds to λ ≈ 15.5 nm (calculation). The value in [12] itself was not opened beyond its abstract [C-011], which states that Mo, Co and Ru approximately match Cu in ρ₀λ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Cu curve follows Eq. 1 with 39.9 nm; the value from [12] was checked only against the authors' earlier paper.

### B-04: Which metals "retain" performance below 10 nm

**Claim (verbatim).** "metals with shorter mean free paths, including Ru (≈ 6 nm), Co (≈ 11.8 nm), and Ir (≈ 7.1 nm), retain their transport performance even below 10 nm" (p. 2)

**Internal evidence.** Eq. 1 at d = 10 nm gives 0.39 (Ru), 0.34 (Ir) and 0.21 (Co, with 11.8 nm); the plot reads ≈0.37, 0.37 and 0.43 (Fig. 2a, ±0.02). A fall of 60-65% (Ru, Ir) or 79% (Co) is not "retained"; the statement is a comparison with Cu (0.04) presented as an absolute. Co (11.8 nm) is also not "shorter" than Mo (11.2 nm), which is left out of the list. Fig. 2a's Co curve (0.90 at 100 nm; 0.62 at 20 nm) does not correspond to 11.8 nm (0.80; 0.40 by Eq. 1) but to about 5.4 nm (calculation, from both points); either the stated Co value or the curve is wrong.

**Literature.** None needed: the paper's own equation decides.

**Alternatives.** None.

**Standard practice.** Figures should be generated with the parameters stated (P-17).

**Strongest reading.** Ru and Ir lose about 60% of κσ at 10 nm in the model, against about 96% for Cu; the Co curve uses an undisclosed λ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 2a, p. 2
- **Would settle it:** the λ_bulk used for each curve in Fig. 2a, tabulated.
- **Summary:** Eq. 1 gives 0.2-0.4 of bulk at 10 nm, and the Co curve does not match the stated 11.8 nm.

### B-05: Agreement of experiment with the model

**Claim (verbatim).** "The experimental results qualitatively agree with the model predictions and support the selection of alternative interconnect metals beyond Cu at nanoscale dimensions, as shown in Fig. 2(b)." (p. 3)

**Internal evidence.** (1) Cu is the most degraded metal in both panels: measured 0.38 (as-deposited) and 0.12 (annealed) at 27 nm against a model ratio f(27 nm)/f(110 nm) = 0.30 (calculation). That part agrees. (2) For the other metals the model ratio d = 25 nm relative to 100 nm is 0.59 (Mo), 0.70 (Ir), 0.58 or 0.75 (Co, depending on which λ), 0.73 (Ru) (calculation, Eq. 1); measured 1.00 (Mo), 0.94 (Ir), 0.74 (Co), 0.71 (Ru at 30 nm). Mo and Ir show no degradation, Ru and Co show the predicted size. (3) The ordering among the five alternatives at ≈25 nm is Co ≥ Ru > Ir > Mo > W in the model (plotted Co curve) and Mo > Ir > W > Co ≈ Ru in the data: nearly reversed. (4) Mo and Ir exceed 1 at 50 nm (1.20, 1.10) where the model is monotonic. (5) No uncertainties are plotted; the κ uncertainty alone is ±45-50% at 25 nm (Fig. S5), so the Mo, Ir points are compatible with both no degradation and the predicted 0.6-0.7, and the ordering of the alternatives is not resolved. (6) The plotted ratio is normalized to the thickest film, not bulk (B-06), which is the reference the model uses (model value 0.51-0.89 at 100 nm). "support the selection of alternative interconnect metals beyond Cu" does not follow from this comparison. The paper claims only "qualitative" agreement (p. 3); that holds for the Cu contrast and is the narrower form given below (defence pass: severity kept).

**Literature.** [C-005] reports that the phonon part of κ is independent of thickness for Ru, W, which weakens the model's scaling for those two.

**Alternatives.** Experimental noise at 25 nm; film-quality differences between PVD runs (grain size, oxidation); a thickness-independent phonon part of κ (Ir, Mo have κ well above κ_e).

**Standard practice.** A model comparison states the uncertainty and uses the same reference for data and model (P-3, P-21).

**Strongest reading.** The data confirm that Cu degrades far more than the alternatives, as the model says; they neither confirm nor refute the model's size and ordering for the alternatives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Figs 2a, 2b, S5; Eq. 1
- **Would settle it:** Fig. 2b with error bars and normalized to the same reference as the model, with data for 10-20 nm films of the alternative metals.
- **Summary:** Only the Cu contrast is tested; for the alternatives the sizes and ordering disagree or are within the ±45-50% uncertainty.

### B-06: What the "normalized" axis is normalized to

**Claim (verbatim).** "Normalized figures of merit facilitate comparisons relative to bulk properties but can obscure differences in the absolute transport performance relevant to practical interconnect applications." (p. 3; Fig. 2b y-axis "[κ(d)·σ(d)]/[κbulk·σbulk]")

**Internal evidence.** Every series that includes a film of about 100 nm takes exactly 1.00 there: Cu as-deposited (110 nm), Cu annealed (118 nm), Ru, Ir, Co, Mo (100 nm), and W reaches 1.00 at ≈30 nm (Fig. 2b). Mo (1.20 at 50 nm) and Ir (1.10) exceed 1. If the axis were relative to bulk, bulk-normalized κσ of 100 nm films of different metals could not all equal 1.00, and values above 1 would mean a film outperforming its bulk. The absolute data in Fig. 3a confirm the gap: at 100 nm κσ is ≈2.3-3.5e8 W S m^-2 K^-1 for Ir, Mo, Ru, Co ≈5.9e8, whereas handbook bulk values (recalled, not opened) give about 1.6e9 (Co) to 3e9 (Ir), i.e. ratios of ≈0.07-0.4. No bulk κ or σ is given anywhere in the paper. The data are therefore normalized to each series' thickest film; the axis label and Eq. S7 say bulk. The paper never states a thickest-film reference, and p. 3 describes the metric as "relative to bulk behavior"; B-05 therefore compares the data with Eq. 1 on ratios to the 100 nm value (defence pass: the label error alone does not block the Cu result, but the panel cannot be read as bulk-normalized, which the p. 3 text and the Mo, Ir values above 1 rely on).

**Literature.** None needed.

**Alternatives.** The label is wrong and "bulk" was meant as "thickest film" (then the plot is internally coherent but is not what Eq. S7 defines).

**Standard practice.** A normalization should be stated with its reference values (P-9, P-18).

**Strongest reading.** Fig. 2b shows κσ relative to the thickest film of each series, not relative to bulk.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 3a, SI Eq. S7
- **Would settle it:** the reference values used in the denominator of Fig. 2b.
- **Summary:** All thickest films sit at 1.00 and Mo, Ir exceed 1, so Fig. 2b is not normalized to bulk as labelled, and cannot be compared with Eq. 1 (which is).

### B-07: Thickness dependence of the alternative metals

**Claim (verbatim).** "Ru, W, Co, and Ir exhibit substantially weaker thickness dependence, consistent with their shorter electron mean free paths. Among these materials, Mo and Ir retain the highest transport performance over the investigated thickness range." (p. 3)

**Internal evidence.** In Fig. 2b the alternatives fall less than Cu (0.71-1.00 at 25-30 nm against 0.12-0.38). "consistent with their shorter electron mean free paths" does not distinguish Mo (11.2 nm, no fall) from Co (11.8 nm, 0.74) or Ir (7.1 nm, 0.94) from Ru (6 nm, 0.71): within the alternatives the data do not follow λ_bulk (B-05). "Retain the highest transport performance" is true of the normalized-to-thickest ratio but in absolute κσ (Fig. 3a, 3c) Ir is lowest and Mo is below Co and annealed Ru (C-06). No uncertainties are shown.

**Literature.** None needed.

**Alternatives.** Differences in film microstructure.

**Standard practice.** P-3, P-21.

**Strongest reading.** Ru, W, Co, Ir, Mo lose less κσ than Cu between 25-30 nm and 100 nm; their relative order is not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 2b, 3a, 3c
- **Would settle it:** the same comparison with uncertainties.
- **Summary:** The alternatives fall less than Cu; the λ-based explanation and the "highest" ranking are not shown.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06
- Registry changes made in this phase: none
