# Review of "Field-induced magnetic quantum phase transitions in a bilayer triangular lattice antiferromagnet K2Co2(HPO3)2(C2O4)(H2O)2"

| | |
|---|---|
| Paper | arXiv:2611.13532, version v1 (10 Nov 2026) |
| Notices on the paper | none found on the arXiv listing; the publisher page (doi:10.1088/1674-1056/ae6b3b) could not be read, so notices on the published version were not checked |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 31P NMR (spectra, Knight shift and 1/T1) on a polycrystalline sample of the bilayer triangular antiferromagnet K2Co2(HPO3)2(C2O4)(H2O)2 from 0.06 K to 50 K and 0.5 to 26 T, and maps an (H, T) phase diagram with a gapless low-field ordered phase (suggested to be a spin supersolid), a gapped high-field ordered phase with line splitting, slope changes of the shift-derived magnetization at ≈ 10, 15.5 and 18 T read as 1/3 and 2/3 plateaus, and a transition to full polarization at ≈ 18 T. What holds: a transition near 1.8–2.3 K at 0.5–2 T with gapless 1/T1 below it, its suppression by ≈ 4 T, a second ordered phase with clear three-peak splitting at 8 and 15.5 T, and an S-shaped M(H) that saturates near 20 T. What does not: the magnetization plateaus (at 10 T the derivative is at its maximum, the opposite of a plateau), the field range of the high-field phase, a full spin gap in it, and the location of the transition to full polarization at 18 T. The most important reason is that the plateau, gap and transition-field assignments rest on a sparse, interpolated shift curve and on activated fits made just below TN, without bulk magnetization, thermodynamic data, or the lowest-temperature 1/T1 points that the paper's own cryostat could reach.

**In plain language.** The authors used nuclear magnetic resonance to follow how the magnetic state of a cobalt compound changes as a strong magnetic field is applied. They show convincingly that the material orders magnetically at low temperature in two different ways, one at low fields and one at high fields. Their further conclusions, that the magnetization pauses at one-third and two-thirds of its maximum, that the high-field state has an energy gap, and that the low-field state is an exotic "supersolid", go beyond what their measurements show; the one-third claim reads the data backwards. Bulk magnetization measurements and lower-temperature data would settle most of these points.

## 2. What the paper establishes

- **A low-field transition.** A 1/T1 peak at TN ≈ 1.8 K at 0.5 T, with broader maxima at 1 and 2 T (C-02; C-01 in its narrower form), and a modest spectral broadening below TN at 0.5 T that is visible in Fig. 2(a).
- **Gapless relaxation below it.** 1/T1 ∝ T over ≈ 0.3–1.5 K at 1–4 T (C-03), which excludes a gap larger than ≈ 0.65 K at 2 T.
- **Suppression of the low-field order near 4 T** (C-06): the 4 T curve has no peak to 0.3 K.
- **A second, high-field ordered phase** (D-02): resolved three-peak line splitting at 8 and 15.5 T below well-defined onset temperatures (Fig. 4), and spectral TN points at 10–13.5 T. This is the paper's strongest evidence.
- **Fast relaxation suppression below TN at 8–18 T** fitted by an activation energy of ≈ 7–9 K, flat in field to 18 T and rising above (D-07 narrower form, D-09); our recomputation at 11.5 T gives Δ ≈ 7.9 ± 0.4 K from the 1–2.5 K points.
- **A short-range-ordered regime below Tx** in the paramagnetic phase (B-03, D-06), and a 1/T1 maximum near 11.5 T at 3 K (D-11).
- **Site assignment of the high-field double peak** to inequivalent P sites, supported by the 26 T temperature series and the 30 K spectra (D-13).
- **The bilayer framing** (F-04, F-05): weak intra-bilayer coupling without a gapped dimer phase, and the material as a new member of the Co2+ bilayer triangular family.
- **Sound practice in the methods.** The field is calibrated against the 27Al resonance of an aluminium foil; the high-field spectra at 26 T and 30 K serve as references where no splitting is expected; the derivative in Fig. 8 is shown together with the points it is computed from; and the paper states its own limits on the powder and on the 2/3 phase ("needs to be verified by high-field magnetization measurements", "further confirmation would require single-crystal measurements").

## 3. Main problems

### 3.1 Critical

No claim was judged Critical.

### 3.2 Major

#### I-1: The low-field order and its identification as a supersolid (C-01, C-05)

The abstract states that 1/T1 peaks "in the field range of 0.5 T to 4 T"; Fig. 3 shows a clear peak at 0.5 T, a broad maximum at 1 T, a shoulder at 2 T and no peak at 4 T, as the text itself says ("disappears near 4 T"). Long-range order is inferred from 1/T1 alone: the 0.5 T line broadens below TN by ≈ 20–40 % on our reading of Fig. 2(a), but the paper's FWHM plot (Fig. 2c) stops at 2 K and no line shape below TN is analysed, so freezing is not excluded (Methods Topic 1). On this basis the gapless relaxation is said to suggest a spin supersolid. Gaplessness is necessary for a supersolid but is shared by any ordered state with Goldstone modes, and no measurement addresses the three-sublattice order or the U(1) symmetry about the field that define the Y-type supersolid. The comparison system, Na2BaCo(PO4)2, was identified from line splitting in single crystals with H ∥ c, and its 1/T1 is a "slow decrease", not a linear law [C-001]. The theoretical citation, ref. 41, does not concern supersolids [C-005]. The paper's own argument for the high-field gap (field mostly in the ab plane of the powder grains) would also remove the U(1) symmetry at low field. The paper does state that "further confirmation would require single-crystal measurements". Resolution: the line shape (FWHM or second moment) below TN at 0.5–2 T; specific heat or μSR on the same sample; single-crystal NMR or neutron diffraction with H ∥ c.

#### I-2: The field range of the high-field ordered phase (D-01)

"Between 6 T and 18 T, clear splittings of the NMR spectra are observed" (abstract). Splitting is documented in temperature only at 8 and 15.5 T (Fig. 4); Fig. 9 adds spectral TN points at 10–13.5 T without spectra. At 6 T and 18 T no splitting is shown: the 1.6 K spectra of Fig. 6(a) are single lines with an asymmetry or shoulder, although on that compressed scale the 8 T line, split into three peaks at 1.6 K in Fig. 4(a), is not resolved either, so Fig. 6(a) does not show that splitting is absent; and the paper gives three ranges for the same phase: 6–18 T (abstract), 4–18 T (Sec. V A) and 5–18 T (Summary). Resolution: temperature series of spectra at 6 and 18 T down to the lowest available temperature.

#### I-3: A full spin gap in the high-field ordered phase (D-08)

Below TN at 10–18 T, 1/T1 falls by two to three decades within 1–3 K, and an activated law describes that range. At the fields where data extend below 1 K the law fails: at 8 T, 1/T1 falls by a factor ≈ 15 between 1.0 and 0.3 K (Fig. 5), whereas exp(Δ/T) with Δ ≈ 7.5 K predicts ≈ 4 × 10^7; the data follow T^α with α ≈ 2.2 (8 T) and ≈ 1.6 (6 T). No fit window or uncertainty is given for any Δ, and the fits begin just below TN (Methods Topic 2). The contrast the paper draws between a gapless AFM1 and a gapped high-field phase is thus a contrast of power laws below 1 K plus a fast drop just below TN at high fields. Magnon processes in an ordered antiferromagnet give such power laws [C-008, unverified]. Resolution: 1/T1 at 10–15 T down to 0.1 K, fitted with stated windows below 0.5 TN, and a comparison of gapped and power-law fits on the lowest-temperature points.

#### I-4: The features of the shift derivative and their magnetization values (E-03, E-04)

The derivative in Fig. 8 is the analytical derivative of a smooth interpolation through 15 points, which the paper itself calls "only as a guide to the eye". Finite differences of the plotted points resolve the broad slope maximum near 9–10 T (0.078 per T at 8–10 T) and the steep step at 18–20 T (0.075 per T); the "dip" at 15.5 T (0.063 → 0.034–0.038 per T) is within the plotted bars of ± 0.04, whose meaning (linewidth or uncertainty of the mean) is not stated. It is also the derivative of Δf, not of Kn as stated. The magnetization at 10 T, Δf/Δf(26 T) = 0.38 ± 0.04, holds within the orbital-shift (≤ 0.03) and normalisation (≤ 0.05) corrections we estimate (E-01, E-02); the 2/3 correspondence rests on the unresolved 15.5 T feature, although M(15.5 T) ≈ 0.68 Ms is itself correct. Resolution: a finely stepped or continuous field sweep at fixed T between 8 and 22 T, or bulk M(H), with stated uncertainties.

#### I-5: The 1/3 and 2/3 magnetization plateaus (E-05, E-07)

"the magnetization reaches approximately 1/3 MS around 10 T, where a pronounced peak in dM/dH is also observed, indicating a field-induced stabilization of a fractional magnetization state" (Sec. VI). A plateau is a field interval of nearly constant M, a minimum of dM/dH, protected by a gap [C-003]; in the sister compounds the plateaus appear as flat regions of finite slope located by high-field magnetization [C-002, C-004]. At 10 T, Fig. 8 shows the maximum of the derivative, so the inference is inverted (E-05, Contradicted). Powder averaging with an anisotropic g could wash out a single-crystal plateau, but the powder data would then be silent on it; the magnetization actually measured at 10 T is changing fastest, not stabilized. Near 15.5 T the slope is reduced but more than twice the near-saturation slope, a shoulder rather than a flat region (E-06). The introduction nevertheless states that the shift "reveals plateaus at approximately 1/3 and 2/3", "consistent with the gapped excitations observed in the corresponding field regions" (E-07); the fitted gap is ≈ 7–9 K throughout 8–18 T, including 10–13 T where M rises fastest, so the gap is not tied to plateau fields. The 2/3 phase is labelled "AFM3?" in Fig. 9 and the paper asks for magnetization to verify it; the 1/3 phase carries no such caveat. Resolution: high-field magnetization of the powder, and single-crystal M(H) with H ∥ c and H ⊥ c.

#### I-6: The transition to the fully polarized state at 18 T (E-08)

The last derivative feature is said to mark "a quantum phase transition from the second ordered phase to the fully polarized state". No TN or spectral determination exists between 15.5 and 20 T, so the end of the ordered phase is not observed (Methods Topic 6). The phase below HC2 is "the second ordered phase" in the abstract, "AFM3" in Sec. VI, "the paramagnetic phase" in the Fig. 8 caption, while the Fig. 9 caption puts the FP phase "above 20 T". The fitted gap is flat to 18 T and rises from 20 T, which places the change between 18 and 20 T, not at 18 T; a least-squares line through the 20–26 T gaps has slope 2.43 K/T (g ≈ 3.6 for Δ = gμB(H − Hs)/kB) and reaches zero at ≈ 14.7 T; a gap closing at 18 T with that slope would give Δ(20 T) ≈ 4.9 K, not 13.5 K. In a powder with anisotropic g there is no single saturation field, which the paper acknowledges. The approach to saturation between ≈ 18 and 22 T is supported; the field and character of the transition are not. In the S = 1/2 triangular antiferromagnet Ba8CoNb6O24 the ordering boundary near saturation is fitted by Tm ∝ (Hs − H)^1/2 [C-007], so TN(H) near Hs is what locates the transition. Resolution: spectra and 1/T1 at 16–22 T in 1 T steps down to the lowest available temperature; a fit of Δ(H) above 18 T with g free.

## 4. Minor and cosmetic points

- **Frustration factor** (B-04, Contradicted): θCW/TN = 52.3/1.8 = 29, not "≈ 20".
- **Curie-Weiss window** (B-01): 15–50 K starts at the Kn maximum and ends below θCW; two-point estimates from the plotted data give 32–48 K, so θCW carries at least ± 10 K; no χ0 term (Methods Topic 4).
- **FWHM step at 5 K** (B-02): coincides with the change from a double- to a single-Lorentzian fit (Methods Topic 5).
- **Sample quality and site weights** (A-02, A-03, Unsupported): β ≈ 1 is stated but no β values are shown, and none below TN; the 2:1 P1:P2 weight is given without integrated intensities, and at 26 T the two peaks look of similar weight.
- **Structure** (A-01, Cannot Evaluate): taken from an unpublished reference [C-011]; no diffraction shown.
- **Linear T at 4 T as a property of AFM1** (C-04): 4 T is outside the ordered dome by the paper's own account. **HC1 ≈ 4 T as a QPT** (C-07): no uncertainty, no measurement between 2 and 6 T other than 4 T.
- **TN consistency** (D-03, D-04 Contradicted, D-05, D-12 Contradicted): at 8 T, TN is 2.0 ± 0.2 K (text), ≈ 1.85 K (Fig. 4c), ≈ 1.6 K (Fig. 9) and ≈ 2.5 K (1/T1); at 15.5 T, 4.0 K (spectra) vs ≈ 3.0 K (1/T1), against the stated agreement; the largest spectral TN is at 15.5 T, not at 11.5 T as the text says.
- **Gap value and origin** (D-07, D-10 Unsupported): Δ ≈ 7.73 K is reproducible but carries no uncertainty or window; the "most probable orientation" of a random powder is not a mechanism for a gap, and no grain alignment is described.
- **Shift as magnetization** (E-01, E-02): no orbital shift subtracted; Δf/Δf(26 T) still rises from 0.91 to 1.01 between 20 and 26 T, so "constant" is approximate. **Flat region at 15.5 T** (E-06): a shoulder, not flat. **HC2 ≈ 18 T from the gap** (E-09): the change lies between 18 and 20 T.
- **Phase diagram labels** (F-01): Fig. 3 caption "up to 2 T" includes 4 T; "as verified in Fig. 6(a)" refers to Fig. 6(b); the Fig. 7(b) inset axis reads "K_B (K)" for Δ/kB; the Fig. 8 left axis reads "f(H)/f(26 T)" for Δf(H)/Δf(26 T); the high-field setup is said to reach 1.8 K while 1.6 K data are shown.
- **Citations** (F-02 Unsupported, F-03 Unsupported, Cosmetic): refs. 15 and 42 do not address how rare 2/3 plateaus are [C-012, C-006], and ref. 42's authors are Momoi, Sakamoto and Kubo, not Momoi and Totsuka; the plateau sequence of Rb2Co2(SeO3)3 is attributed to refs. 39 and 43, which study Na2BaCo(PO4)2 and K2Co2(SeO3)3 [C-001, C-002]; the source that reports it is Zhang et al., arXiv:2601.19882 [C-004].

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- **Support their use:** ref. 40 (dome-shaped TN(H) in Ba8CoNb6O24) [C-007].
- **Support in part:** ref. 39, for gapless 1/T1 in a supersolid Y phase, but in a single-layer compound, in single crystals with H ∥ c, identified from spectra the paper lacks, and with a slow decrease rather than a linear law [C-001]; ref. 43, which reports the 1/3–1/2–2/3–5/6 sequence for K2Co2(SeO3)3 rather than for the Rb compound named [C-002]. Ref. 39 does not support the plateau statement on p. 6.
- **Do not support:** ref. 41, an exact-diagonalization study of the 1/3 plateau and the kagome ramp, cited for supersolid phases [C-005]; ref. 42, a 1/2 plateau in a multiple-spin-exchange model, with an author mismatch [C-006]; ref. 15, a spin-liquid candidate with a susceptibility plateau [C-012].
- **Could not read:** ref. 37 (unpublished structure paper) [C-011]; ref. 30 (metadata only) [C-010].
- **Brought in by the review:** Honecker, Schulenburg and Richter (2004), for the meaning of a plateau [C-003]; Zhang et al. (2026) on Rb2Co2(SeO3)3, the correct source for F-03 [C-004].
- Of the 43 references, 39 records were found on Crossref or arXiv and match on first author and year; among them, ref. 42 has the wrong author list and the journal reference of ref. 43 could not be confirmed. Refs. 10, 29 and 36 were not found as cited, and ref. 37 is unpublished; none of these four carries a claim except ref. 37 (A-01). No notices were found on any reference.

## 7. Methods

- **Spectra as evidence of order** (Topic 1): sound at 8 and 15.5 T, where line splitting is clear; absent below 4 T, where no line shape below TN is analysed, and at the ends of the high-field range.
- **1/T1 and gap fitting** (Topic 2): stretched-exponential fits with β only for the paramagnetic phase; activated fits just below TN without windows or uncertainties, and contradicted below 1 K at 6–8 T by power laws; low-field linear-T over less than a decade.
- **Shift as magnetization** (Topic 3): no orbital shift subtracted (a small effect, ≤ 0.03 in M/Ms) and no K–χ check; the derivative is taken from an interpolation through 15 points, with error bars of unstated meaning; no bulk M(H).
- **Curie-Weiss analysis** (Topic 4): a window below θCW, no χ0, no window sensitivity.
- **Linewidth processing** (Topic 5): fit-model change at the temperature of the reported FWHM increase.
- **Consistency across methods** (Topic 6): TN values from spectra and 1/T1 differ by up to ≈ 1 K against stated ± 0.2 K; HC1 and HC2 carry no uncertainties; the field calibration with an 27Al reference is sound.
- **Sample and availability** (Topic 7): one powder sample, structure from an unpublished source, no diffraction, no supplementary material, no data statement; the effect of anisotropic g on field scales in a powder is not treated.

## 8. What would settle the open questions

No claim is Critical, so no set is needed to resolve Critical findings. Most decisive first:

1. **High-field magnetization of the powder** to ≥ 26 T at ≤ 1.6 K (and, if crystals can be grown, with H ∥ c and H ⊥ c): settles I-4, I-5 and most of I-6, and fixes E-01, E-02.
2. **1/T1 at 6–15 T down to 0.06–0.1 K** in the dilution refrigerator, with stated fit windows, uncertainties and β(T): settles I-3 and D-07, D-10.
3. **Spectra and 1/T1 at 16–22 T in 1 T steps** down to the lowest available temperature, and temperature series at 6 T: settle I-2 and I-6, D-03 to D-05, F-01.
4. **Line shape below TN at 0.5–2 T** (FWHM or second moment to 0.06 K), with **specific heat or μSR** on the same sample: settles C-01 and the order part of I-1.
5. **Single-crystal NMR or neutron diffraction with H ∥ c**: the only route to the supersolid part of I-1 (C-05).
6. **Disclosures:** fit windows and uncertainties for Δ, θCW, TN, HC1, HC2; what the Fig. 8 error bars represent; powder diffraction or the structure paper; corrected θCW/TN, figure labels and citations.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: 1/T1 peak at 0.5–4 T signals magnetic order | established in part |
| C-03: gapless 1/T1 in the low-field ordered phase | established |
| C-05: gapless AFM1 suggests a spin supersolid | established in part |
| C-06: ordering suppressed around 4 T | established |
| D-01: line splitting between 6 and 18 T | established in part |
| D-02: a second ordered phase (AFM2) | established |
| E-03: slope changes at ≈ 10, 15.5 and 18 T | established in part |
| E-04: the features sit at 1/3 and 2/3 of saturation | established in part |
| E-08: 18 T marks the QPT to the fully polarized state | established in part |
| F-05: a platform for field-induced QPTs in bilayer TLAFMs | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bilayer crystal structure | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | β ≈ 1 indicates sample quality | 1 | Unsupported | Minor | Medium |
| A-03 | P1:P2 weight 2:1 | 1 | Unsupported | Minor | Medium |
| B-01 | θCW ≈ 52.3 K from Kn(T) | 1 | Partially Supported | Minor | Medium |
| B-02 | FWHM increase coincides with the Kn maximum | 1 | Partially Supported | Minor | Medium |
| B-03 | Short-range-ordered regime below Tx | 2 | Supported | — | Medium |
| B-04 | Frustration factor ≈ 20 | 1 | Contradicted | Minor | High |
| C-01 | 1/T1 peak at 0.5–4 T signals magnetic order | 2 | Partially Supported | Major | Medium |
| C-02 | TN ≈ 1.8 K | 1 | Supported | — | High |
| C-03 | Gapless 1/T1 in the low-field ordered phase | 2 | Supported | — | Medium |
| C-04 | Linear-T at 1, 2 and 4 T as a property of AFM1 | 1 | Partially Supported | Minor | High |
| C-05 | Gapless AFM1 suggests a spin supersolid | 3 | Partially Supported | Major | Medium |
| C-06 | Ordering suppressed around 4 T | 2 | Supported | — | Medium |
| C-07 | QPT at HC1 ≈ 4 T | 2 | Partially Supported | Minor | Medium |
| D-01 | Line splitting between 6 T and 18 T | 2 | Partially Supported | Major | High |
| D-02 | A second ordered phase (AFM2) | 2 | Supported | — | Medium |
| D-03 | TN = 2.0 ± 0.2 K (8 T) and 4.0 ± 0.2 K (15.5 T) | 1 | Partially Supported | Minor | High |
| D-04 | TN from 1/T1 agrees with TN from spectra | 1 | Contradicted | Minor | High |
| D-05 | Domed TN(H) | 1 | Partially Supported | Minor | High |
| D-06 | Tx marks a crossover into short-range order | 1 | Supported | — | Medium |
| D-07 | Activated 1/T1 below TN; Δ ≈ 7.73 K at 11.5 T | 2 | Partially Supported | Minor | Medium |
| D-08 | AFM1 gapless versus gapped high-field ordered phase | 2 | Partially Supported | Major | Medium |
| D-09 | Gap field-independent to 18 T, rising above | 1 | Supported | — | Medium |
| D-10 | Gap caused by field along the ab plane | 2 | Unsupported | Minor | Medium |
| D-11 | 1/T1 at 3 K peaks near 11.5 T | 1 | Supported | — | High |
| D-12 | Strongest fluctuations at 11.5 T match the largest TN from line splitting | 1 | Contradicted | Minor | High |
| D-13 | High-field double peak from inequivalent P sites | 1 | Supported | — | High |
| E-01 | Δf(H) ∝ M(H) | 1 | Partially Supported | Minor | Medium |
| E-02 | Δf constant from 20 T to 26 T | 1 | Partially Supported | Minor | Medium |
| E-03 | Slope changes at ≈ 10, 15.5 and 18 T | 2 | Partially Supported | Major | Medium |
| E-04 | The features sit at 1/3 and 2/3 of saturation | 2 | Partially Supported | Major | Medium |
| E-05 | 1/3 plateau at 10 T from a dM/dH peak | 2 | Contradicted | Major | Medium |
| E-06 | Flat region near 15.5 T at ≈ 2/3 Ms | 2 | Partially Supported | Minor | Medium |
| E-07 | Plateaus at 1/3 and 2/3, consistent with gaps | 2 | Unsupported | Major | Medium |
| E-08 | 18 T marks the QPT to the fully polarized state | 2 | Partially Supported | Major | Medium |
| E-09 | HC2 ≈ 18 T from the gap | 1 | Partially Supported | Minor | Medium |
| F-01 | Phases identified in the (H, T) diagram | 2 | Partially Supported | Minor | Medium |
| F-02 | 2/3 plateau rare in single-layer TLAFMs | 1 | Unsupported | Minor | Medium |
| F-03 | Plateau sequence in Rb2Co2(SeO3)3 | 1 | Unsupported | Cosmetic | High |
| F-04 | Intra-bilayer dimerization too weak for a gapped dimer phase | 1 | Supported | — | Medium |
| F-05 | A platform for field-induced QPTs in bilayer TLAFMs | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu X Y et al., Phys. Rev. B 112, 125163 (2025) [ref. 39], arXiv:2504.08570 | full_text | corrected |
| C-002 | Fu Y et al., K2Co2(SeO3)3 [ref. 43], arXiv:2501.09619 | full_text | confirmed |
| C-003 | Honecker, Schulenburg and Richter, J. Phys.: Condens. Matter 16, S749 (2004) | full_text | confirmed |
| C-004 | Zhang S et al., Rb2Co2(SeO3)3, arXiv:2601.19882 | full_text | confirmed |
| C-005 | Sakai and Nakano, Phys. Rev. B 83, 100405 (2011) [ref. 41] | full_text | confirmed |
| C-006 | Momoi, Sakamoto and Kubo, Phys. Rev. B 59, 9491 (1999) [ref. 42] | full_text | confirmed |
| C-007 | Cui Y et al., Phys. Rev. Materials 2, 044403 (2018) [ref. 40] | full_text | confirmed |
| C-008 | Beeman and Pincus, Phys. Rev. 166, 359 (1968) | metadata | unverified |
| C-009 | Clogston and Jaccarino, Phys. Rev. 121, 1357 (1961) | metadata | unverified |
| C-010 | Xu X H et al., Chem. Mater. 36, 4157 (2024) [ref. 30] | metadata | unverified |
| C-011 | Lu, Yin and Wang, to be published [ref. 37] | none | unverified |
| C-012 | Li Y S et al., Sci. Rep. 5, 16419 (2015) [ref. 15] | full_text | confirmed |
| C-013 | Cui Y et al., Science 380, 1179 (2023) [ref. 38] | metadata | unverified |

## Appendix C: Limits of this review

- One reviewer model, no human check; Phase 7 verification by a separate sub-agent.
- No supplementary material exists, and no data are available, so every number taken from a figure was read from the plots at 300–800 dpi, with reading uncertainties of ≈ 5–15 % stated in the claim blocks.
- The structure paper (ref. 37) is unpublished and could not be read; ref. 30 and ref. 38 were reached as metadata only.
- C-008 and C-009 are standard textbook-level results used as benchmarks from the review's own knowledge; they were not opened and are marked unverified.
- The publisher page of the paper could not be read, so notices on the published version and any published supplementary material were not checked.
- References not deep-dived beyond the record check: refs. 1–14, 16–29, 31–36, 38; none carries a claim verdict of this review.
