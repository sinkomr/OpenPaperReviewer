# Review of "Normal-state exponential muon-spin relaxation and its implications for time-reversal symmetry breaking in Sr2RuO4"

| | |
|---|---|
| Paper | arXiv:2611.27240, v1 (20 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field (ZF), transverse-field (TF) and longitudinal-field (LF) µSR on four unstrained Sr2RuO4 crystals. In all of them the extra exponential ZF relaxation usually read as a sign of time-reversal-symmetry-breaking (TRSB) superconductivity sets in near 1.1 K, below the bulk Tc of 1.35-1.51 K, and a relaxation with the same onset and about two-thirds of the amplitude appears in a c-axis field of 80 mT, which is above Hc2∥c. These observations are well supported, and they establish that in these crystals the ZF enhancement has a normal-state counterpart, so it cannot by itself be taken as a TRSB signature. The wider conclusion, that the ZF relaxation of Sr2RuO4 in general cannot be a unique TRSB signature, is established only in part. The main reason: every crystal tested belongs to the minority in which TΛ is already below Tc, and the 80 mT test was not made on a crystal whose onset coincides with Tc, the samples on which the TRSB case mainly rests. The proposed mechanism (static dilute or defect moments) is consistent with the data but not discriminated from alternatives, and the static nature of the developed low-temperature component is not shown. The Supplementary Information was not available, so eight claims could not be evaluated.

**In plain language.** Muons implanted in a superconductor feel tiny magnetic fields. In Sr2RuO4 a small extra field appears on cooling and has been taken as evidence of an exotic superconducting state. This paper shows that, in its four crystals, the extra field appears below the superconducting temperature and also when superconductivity is destroyed by a magnetic field, so in these crystals it probably comes from something else, such as sparse magnetic defects. Whether the same is true of the crystals used in the earlier studies has not yet been tested.

## 2. What the paper establishes

- **The superconducting boundary.** Tc of samples A-C from ac susceptibility (A-01), and Hc2∥c(T) from TF-µSR agreeing with ac susceptibility and with published data (A-05; Kittaka et al. [C-008] use µ0Hc2∥c = 0.075 T for a 1.5 K crystal). That 80 mT suppresses bulk superconductivity at all temperatures (A-06) is supported both by the Hc2 fits and by the absence at 80 mT of the large vortex contribution seen at every lower field (Fig. 4).
- **TΛ below Tc.** For samples A and C (and less sharply B), ΛZF is flat from ~1.2 K to Tc and rises only below ~1.1 K; gaps of 0.26-0.44 K are 4-7 times the fit uncertainty (B-01). Thermometer offsets are made unlikely because TF-µSR Tc(H) in the same cryostat extrapolates to the ac-susceptibility Tc. The literature compilation shows TΛ < Tc in roughly a quarter of the points (B-04), and the present samples join that group (B-06).
- **The central comparison.** At 80 mT a relaxation enhancement appears with onsets matching ZF within 0.01-0.07 K in three samples (C-01, C-02), with ΔΛZF/ΔΛTF ≈ 1.4-1.5, recomputed here from Fig. 3 as ≈1.4, 1.4 and 1.5 (C-03). Below Hc2 a vortex contribution adds to it, starting at the field-dependent Tc(H), and above Tc(H) the lower-field data follow the 80 mT curve (D-01, D-02). The temperature dependence above Hc2 rules out a static nuclear background as its source (D-04). Measuring ZF and 80 mT TF on the same crystals in the same cryostat is a well-designed control.
- **Consequence for attribution.** In these crystals a substantial part of the ZF enhancement cannot be assigned uniquely to superconducting fields (C-07), and the paper's call for a normal-state reference measurement before attributing the ZF signal to TRSB follows (G-02).
- **Normal-state fields are static.** At 2 K, LF of ~0.5-1 mT removes most of the relaxation, as expected for static fields of width ~0.04 mT (E-01, E-02).
- **Supporting numbers.** The muon site matches Ref. [45] (F-01, C-005); the ~800 ppm moment estimate is the right order (recomputed here as ~950 ppm, F-04); the LE-µSR numbers quoted from Ref. [50] match the source (F-09, C-006). The paper replicates its main observation in four crystals from four different growth rods.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The normal-state channel is shown only in samples where TΛ was already below Tc (G-01, C-06, C-08).** The abstract concludes that "the zero-field µSR relaxation in Sr2RuO4 cannot, by itself, be regarded as a unique signature of superconducting TRSB". The evidence supports this for these crystals, all of which sit in the grey region of Fig. 1, below the TΛ = Tc line. The TRSB interpretation in the literature rests mainly on samples where the onset coincides with Tc and follows it under hydrostatic pressure and La substitution (Ref. [16], C-003: "We observe T TRSB to track T c") and splits from it under stress (Ref. [22], C-004). Ref. [30] v2 (C-002) reads crystals like the present ones (TBTRS ~1 K, large ΔΛ) as carrying a magnetic contribution "unrelated to superconductivity", while interpreting Tc ≈ TBTRS samples within superconductivity. The present data cannot distinguish "one normal-state channel in all samples" from "two populations of samples". The paper's reconciliation with the pressure tracking is explicitly speculative (G-03). What would resolve it: the same ZF vs 80 mT TF comparison on a crystal whose ZF onset coincides with Tc, ideally one used in the pressure or stress studies.

**M2. The identity of the ZF and 80 mT channels is inferred, not measured (C-06, C-08).** The match of onsets in three samples is strong circumstantial evidence. But the TF channel is field dependent (its 2 K plateau rises from ≈0.014 to ≈0.036 µs^-1 between 80 and 500 mT, and its onset scale rises from 80 to 200 mT, Fig. 5), so the 80 mT channel need not be identical to the zero-field one. The 30-35% excess of ΔΛZF over ΔΛTF is attributed to geometry without a calculation of the expected ratio, so a superconducting share of the ZF enhancement is not excluded. What would resolve it: TF data at several fields above Tc(H) between 0 and 80 mT (e.g. in a Tc-suppressed crystal) showing TΛ(H) continuous to TΛZF, and a calculated ZF/TF ratio for static dilute fields.

**M3. The mechanism is not discriminated (F-08, E-03).** "The most natural explanations are dilute magnetic moments or defect-related magnetism" rests on static normal-state fields, an exponential lineshape, nuclear moments being insufficient (from an unseen simulation, F-03) and a three-sample impurity comparison on other pieces of the rods (F-07). The static nature of the developed low-temperature component is claimed from LF data at 2 K, which is above TΛ (E-03); below TΛ the only LF data are in the superconducting state, where ΛLF at 0.075 mT already exceeds ΛZF and rises with LF up to 2 mT (Fig. 6(a)). Defect density is never varied, and muon-induced effects are left open (although Ref. [45], C-005, argues they are unlikely in Sr2RuO4). What would resolve it: crystals with controlled defect density (e.g. electron irradiation), and LF scans below TΛ without superconductivity.

## 4. Minor and cosmetic points

- C-05: the finite relaxation above TΛ does not show that the enhancement below TΛ is the same channel; the paper's own Eq. (1) fits describe a sharp onset, and Ref. [22] (C-004) argues the onset is a transition, not a crossover.
- B-05: the Fig. 1 spread runs both ways (several literature points lie above TΛ = Tc by up to ~0.2 K), so part of it reflects how TΛ was refitted; the refit is undocumented.
- B-07 (cosmetic): Fig. 1 stars do not all sit at Table I values; sample D's star is at TΛ ≈ 1.04 K against 1.13(5) K in the table.
- A-04: ±0.1 mT on Hc2∥c(0) omits the extrapolation from ~0.3 K; the 6-13.5 mT margin to 80 mT is still ample.
- D-03: at 500 mT and 1 T the data show a field-enhanced, nearly flat relaxation below 2 K; an onset "shifted above 2 K" is one reading among others.
- G-03: "removes an apparent contradiction" overstates a speculation for which no pressure data on the normal-state channel exist.
- G-04: the explanation offered for the absence of thermodynamic anomalies is demonstrated for these crystals only.
- F-07: impurity comparison with three samples, on pieces other than the µSR specimens.
- B-03: n fixed at 2.5; the effect of n on TΛ is not shown.
- Residual mounting strain is not discussed as a cause of TΛ < Tc, although Ref. [30] v1 (C-001) attributes one zero-pressure split to residual strain.
- Thermometer calibration, field correction up to 1 T and equilibration are not described (Topic 4).
- Cannot Evaluate for lack of the SI: A-02 (sample D Tc; Ref. [16] gives an average of 1.30(6) K for pieces of the same rods), A-03, B-02 (sample D data, VMS repeat), B-03, F-02, F-03, F-05, F-06.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Deep-dives: Ref. [30] (both versions) supports the Hc2 scaling and the Fig. 1 data, and its v2 narrows the generalization (C-001, C-002). Ref. [16] supports the pressure statement and Eq. (1); the specific Tc of sample D could not be confirmed from its main text, and its supplement was unreachable (C-003). Ref. [22] supports what it is cited for, and argues for a sharp onset (C-004). Ref. [45] supports the muon site (C-005). Ref. [50] supports the LE-µSR numbers (C-006). Abstracts of Refs. [24]-[26] support their use (C-010 to C-012). The erratum on Ref. [33] concerns flux-lattice orientation, not the Hc2 data used (C-007). Refs. [31], [36], [37], [52] and the correction notice on [21] were not opened and are unverified; no verdict rests on them. All 59 identifiers in the reference list resolve to matching records.

## 7. Methods

Sound: same-crystal ZF/TF comparison in one cryostat; Tc and Hc2 cross-checked between ac susceptibility and µSR; four independent crystals; muon site consistent with published DFT. Gaps: fit functions, spectra, backgrounds and all characterization are in an unavailable SI; TΛ uncertainty omits the fixed-exponent choice; literature refit undocumented; LF below TΛ only in the superconducting state; impurity tests on other pieces; no thermometry details; data on request only. See 05_methods.md, Topics 1-8.

## 8. What would settle the open questions

1. ZF vs 80 mT TF-µSR on a crystal with TΛ ≈ Tc, ideally one from the pressure or stress studies (M1; G-01).
2. TF at several fields between 0 and 80 mT in a crystal with superconductivity suppressed without a field, showing TΛ(H) continuous to TΛZF; plus a calculated ZF/TF amplitude ratio for static dilute fields (M2; C-06, C-08).
3. LF scans below TΛ without superconductivity, and a defect-density series (M3; E-03, F-08).
4. 80 mT TF-µSR under hydrostatic pressure (G-03).
5. Posting the SI: sample D, VMS repeat, free-n fits, spectra and fit functions, Figs. S3, S4, S12-S15 (all Cannot Evaluate claims).

There are no Critical findings; items 1 and 2 are the smallest set that would resolve the Major findings on the headline.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: fields above ~75 mT suppress bulk superconductivity | established |
| B-01: TΛ below Tc in all four samples, without applied strain | established (sample D only in the unavailable SI) |
| C-01: quantitatively similar exponential relaxation at 80 mT | established |
| C-06: the characteristic relaxation persists in the normal state | established in part |
| D-01: additional mixed-state contribution below Hc2 | established |
| G-01: ZF relaxation cannot by itself be a unique TRSB signature | established in part |
| G-02: calls for reassessment of the signature | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc of A-C from ac susceptibility | 1 | Supported | none | Medium |
| A-02 | Tc of sample D = 1.35(2) K from [16] | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Samples of high quality | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Hc2∥c(0) = 74.0(1), 71.7(1), 66.5(1) mT | 1 | Partially Supported | Minor | Medium |
| A-05 | TF-µSR transitions are bulk | 1 | Supported | none | Medium |
| A-06 | >75 mT suppresses bulk superconductivity | 1 | Supported | none | Medium |
| B-01 | TΛ < Tc in all four samples | 2 | Supported | none | Medium |
| B-02 | Sample D and VMS repeat | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | Fixed n = 2.5 consistent with free fits | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Substantial fraction of literature TΛ < Tc | 2 | Supported | none | Medium |
| B-05 | Spread indicates nonuniversal relation | 2 | Partially Supported | Minor | Medium |
| B-06 | Present data follow separated samples | 2 | Supported | none | Medium |
| B-07 | Fig. 1 red stars are the present samples | 1 | Partially Supported | Cosmetic | High |
| B-08 | Consistent with published ZF data | 1 | Supported | none | Medium |
| C-01 | Similar exponential relaxation at 80 mT | 2 | Supported | none | High |
| C-02 | Similar onset temperatures | 2 | Supported | none | High |
| C-03 | ΔΛZF/ΔΛTF ≈ 1.4-1.5 | 2 | Supported | none | Medium |
| C-04 | Λ finite above TΛ | 1 | Supported | none | High |
| C-05 | Pre-existing channel enhanced below TΛ | 2 | Unsupported | Minor | Medium |
| C-06 | Relaxation persists in the normal state | 3 | Partially Supported | Major | Medium |
| C-07 | Cannot be assigned uniquely to SC fields | 2 | Supported | none | Medium |
| C-08 | Increase originates from normal-state mechanism | 3 | Partially Supported | Major | Medium |
| D-01 | Mixed-state contribution superposed | 2 | Supported | none | Medium |
| D-02 | Lower-field data rise near TΛTF,80mT | 2 | Supported | none | Medium |
| D-03 | Onset scale increases with field | 2 | Partially Supported | Minor | Medium |
| D-04 | Excludes temperature-independent nuclear background | 1 | Supported | none | High |
| E-01 | LF ~1 mT strongly reduces 2 K relaxation | 1 | Supported | none | High |
| E-02 | Normal-state fields static or quasistatic | 2 | Supported | none | High |
| E-03 | Static once low-T relaxation has developed | 2 | Unsupported | Minor | Medium |
| F-01 | Muon site 0.97 Å from apical O | 1 | Supported | none | High |
| F-02 | Zero-point energy removes local barrier | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | Nuclear moments cannot explain exponential form | 1 | Cannot Evaluate | Minor | Medium |
| F-04 | ~800 ppm of 1 µB moments | 1 | Supported | none | Medium |
| F-05 | Negligible Ru inclusions | 1 | Cannot Evaluate | Minor | Medium |
| F-06 | Sample A impurity levels 600 ppm, 1.3% | 1 | Cannot Evaluate | Minor | Medium |
| F-07 | Macroscopic 113/327 phases unlikely origin | 2 | Partially Supported | Minor | Low |
| F-08 | Dilute moments or defect magnetism most natural | 2 | Partially Supported | Major | Medium |
| F-09 | LE-µSR depths and onsets from [50] | 1 | Supported | none | Medium |
| G-01 | ZF relaxation not a unique TRSB signature | 3 | Partially Supported | Major | Medium |
| G-02 | Call for reassessment | 2 | Supported | none | Medium |
| G-03 | Removes contradiction with pressure results | 2 | Unsupported | Minor | Medium |
| G-04 | Possible explanation of thermodynamic discrepancy | 2 | Partially Supported | Minor | Medium |
| G-05 | New aspect: channel detected above Hc2 | 2 | Supported | none | Low |

Counts: 22 Supported, 10 Partially Supported, 3 Unsupported, 0 Contradicted, 8 Cannot Evaluate (43 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., arXiv:2512.24585v1 (Ref. [30]) | full_text | confirmed |
| C-002 | Li et al., arXiv:2512.24585v2 (Ref. [30], revised) | full_text | confirmed |
| C-003 | Grinenko et al., Nat. Commun. 12, 3920 (2021) (Ref. [16]) | full_text | confirmed |
| C-004 | Grinenko et al., Nat. Phys. 17, 748 (2021), arXiv:2001.08152 (Ref. [22]) | full_text | confirmed |
| C-005 | Huddart et al., PRL 127, 237002 (2021), arXiv:2105.13956 (Ref. [45]) | full_text | confirmed |
| C-006 | Fittipaldi et al., Nat. Commun. 12, 5792 (2021) (Ref. [50]) | full_text | confirmed |
| C-007 | Riseman et al., Correction, Nature 404, 629 (2000) (notice on Ref. [33]) | full_text | confirmed |
| C-008 | Kittaka et al., PRB 80, 174514 (2009), arXiv:0906.2513 (Ref. [34]) | full_text | confirmed |
| C-009 | Benhabib et al., Publisher Correction, Nat. Phys. (2020) (notice on Ref. [21]) | metadata | unverified |
| C-010 | Li et al., PNAS 118, e2020492118 (2021), arXiv:1906.07597 (Ref. [24]) | abstract | confirmed |
| C-011 | Li et al., Nature 607, 276 (2022), arXiv:2201.04147 (Ref. [25]) | abstract | confirmed |
| C-012 | Jerzembeck et al., PRB 110, 064514 (2024), arXiv:2406.04717 (Ref. [26]) | abstract | confirmed |
| C-013 | Maeno et al., PRL 81, 3765 (1998) (Ref. [52]) | metadata | unverified |
| C-014 | Hayano et al., PRB 20, 850 (1979) (Ref. [36]) | metadata | unverified |
| C-015 | Yaouanc and Dalmas de Réotier, Oxford University Press (2011) (Ref. [37]) | none | unverified |
| C-016 | Bobowski et al., Condens. Matter 4, 6 (2019) (Ref. [31]) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information was not available (not in the PDF; no arXiv ancillary files). Eight claims are Cannot Evaluate for that reason, and the fit models, spectra and characterization could not be checked.
- The supplement of Ref. [16] (per-piece Tc of rods C140/C171) could not be reached: the publisher's static-content host was blocked by this session's network.
- Refs. [31], [36], [37], [52] and the correction on [21] were not opened; Refs. [24]-[26] were read at abstract level; Refs. [22], [34], [45] were read in their arXiv versions, not the published versions.
- The F-04 recomputation uses the dilute-dipole Lorentzian width relation recalled from the µSR literature, not from a source opened in this run; it supports an order of magnitude only.
- Figure values were read from 100-300 dpi renderings; read-off uncertainty is about ±0.002 µs^-1 for Λ and ±0.01 K for temperatures.
- No systematic novelty search was made (G-05).
- The review ran as a single agent without a fresh-context verifier (see 07_verification.md).
