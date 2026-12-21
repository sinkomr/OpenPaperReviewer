# Review of "Growth and anisotropic directional dependent transport properties of Altermagnetic CrSb"

| | |
|---|---|
| Paper | arXiv:2611.27072, v1 (20 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows CrSb single crystals by Sb self-flux, Bi flux and iodine vapour transport, and compares their structure, magnetization and magnetotransport. The descriptive results hold: all three routes give NiAs-type CrSb with distinct shapes, similar magnetization, metallic resistivity, positive non-saturating MR, and opposite Hall polarities for in-plane and out-of-plane current at 100–300 K, as reported elsewhere. The comparative conclusions are weaker than written. Each route is represented by one crystal, while two Sb-flux crystals differ in MR by a factor of about five, so growth-route effects are not separated from crystal-to-crystal variation. The "growth-dependent" resistivity anisotropy is not distinguished from geometric error. At 1.8–10 K the Bi-flux in-plane Hall response has the same sign as the out-of-plane one. The single most important reason is the lack of replicate crystals per route.

**In plain language.** The authors made crystals of a magnetic metal, CrSb, in three different ways and measured how well each conducts electricity. All three are the same material with different shapes, and they behave alike in most respects. One kind (grown in bismuth) conducts less cleanly. But only one crystal of each kind is compared, and two crystals made the same way already differ a lot. So the paper does not yet show that the growth method, rather than luck in each crystal, causes the differences.

## 2. What the paper establishes

- **Structure and morphology.** SC-XRD with low R values shows the NiAs-type structure for all three routes (B-01), confirmed by HAADF-STEM and SAED in-plane lattice parameters that agree within about 2σ (B-05). Sb flux gives rods, Bi flux needles and CVT plates, with c along the long axis of flux crystals and out of plane in CVT plates (A-01, A-02, A-03), consistent with habits reported elsewhere [C-001, C-003].
- **Magnetization.** χ(T) to 400 K shows no transition, decreases on cooling, and is anisotropic with χab > χc, consistently in χ(T) and M(B) and in agreement with [29] (C-01–C-05, C-08, C-09). The Bi-flux crystal shows an additional low-temperature c-axis contribution (C-05).
- **Resistivity and MR.** All crystals are metallic (D-01). RRR values (geometry-independent) of 6.3–6.7 for Sb-flux and CVT crystals and 2.6–4.0 for the Bi-flux crystal recompute from Fig. 4 (D-02, D-03), and together with the smaller Bi-flux MR show stronger residual scattering in that crystal (D-05, D-12). MR is positive, non-saturating and of the order reported in [28], [29] (D-08–D-11).
- **Hall.** Antisymmetrized Hall data with four-segment sweeps show nonlinear ρyx at low temperature in Sb-flux and CVT crystals and opposite polarities for I ∥ a, B ∥ c and I ∥ c, B ∥ b at 100–300 K in all three crystals (E-02, E-05, E-09), in agreement with [29] and [31] [C-001, C-003]. Table III's effective densities recompute from Fig. 6 and are correctly labelled as single-band estimates (E-04).
- **Disclosure.** The paper reports a second Sb-flux crystal that differs strongly from the first (D-14, Fig. 7), and acknowledges possible Ga-implantation effects in the FIB device.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**Growth-route effects are not separated from crystal-to-crystal variation (D-13, F-02, F-03; also D-15).** Every comparison uses one crystal per route. The paper's own second Sb-flux crystal has RRR 10.8 and MR ≈ 90 % against 6.7 and 16 % for the first (Figs. 4(a), 5(d), 7), a larger spread than between Sb flux and Bi flux. CVT crystals from three other laboratories span RRR 3.7–8.9 and MR 8–52.6 % [C-001, C-002, C-004]. MR tracks RRR across all these crystals, so "sensitivity of carrier scattering to crystal-growth conditions" holds only as sensitivity to the individual crystal. The number of crystals measured is not stated ("a subset", "most samples"). Resolve with several crystals from separate runs per route, reported with their spread.

**The growth-dependent resistivity anisotropy is not distinguished from geometric error (D-07).** The temperature-dependent part ρ(300 K) − ρ(1.8 K) for the same current direction differs by a factor of about two between crystals: ρzz 50, 58, 106 µΩ cm; ρxx 60, 103, 56 µΩ cm (Fig. 4). The outliers are the CVT ρzz bar, cut along c from a plate with c out of plane, and the micron-scale FIB device. In the CVT crystal ρzz/ρxx is nearly constant with temperature, as a geometric-factor error would give. No dimensions or uncertainties are given. An independent CVT crystal shows nearly coinciding in-plane and cross-plane resistivity [C-001]. Resolve by measuring both components on one specimen (Montgomery method) or on several bars, with dimensional uncertainties.

**The directional Hall response is not reproduced at low temperature in the Bi-flux sample (E-06, E-08).** At 1.8 and 10 K the Bi-flux in-plane ρyx (FIB device) has a positive slope at all fields (Fig. 6(b)), the same sign as ρxz (Fig. 6(e)). The Conclusion's "opposite Hall polarities ... and nonlinear field dependence at low temperatures" reproduced across all three routes therefore holds only at 100–300 K for all three, and at low temperature only for the Sb-flux and CVT crystals. [31] shows that 2 % hole doping removes the polarity contrast [C-001], so a defect or device effect can flip it. The intrinsic-origin interpretation (E-08) stands at and above 100 K. Resolve with low-field Hall coefficients versus temperature for every crystal and a bulk Bi-flux in-plane Hall bar.

**"Establish the reproducibility of anisotropic magnetotransport" is stated more strongly than shown (F-01).** What recurs in one crystal per route is the qualitative MR behaviour, the ordering of MR between configurations, and the 100–300 K Hall polarity. The resistivity anisotropy does not recur (D-06, D-07), the low-temperature Hall polarity does not (E-06), and there are no replicates.

## 4. Minor and cosmetic points

- SC-XRD temperature: Methods says 120 K, Table I lists 250.00 K for the CVT crystal (B-06, Contradicted). The CVT crystal's "largest c" is therefore not a same-temperature comparison (B-03), and the attribution of the c spread to growth is untested (B-04).
- No EDX compositions are reported although EDX is listed as the compositional analysis (A-04). Interpretations invoking stoichiometry or compositional variation have no compositional data behind them.
- The Bi-flux 1.8 K c-axis M(B) is described as a "weak deviation from linearity". In fact the moment at 7 T is about ten times that of the other crystals (C-06). Its extrinsic origin is untested (C-07). The 100 K curve listed in the legend of Fig. 3(h) is not visible.
- The statement that ρyx is pronouncedly nonlinear below ~200 K in all three crystals does not fit the Bi-flux device (E-01).
- The Introduction calls the Bi-flux RRR "slightly lower"; the Results give 2.6–4.0 against 6.3–6.7 (D-04, Cosmetic).
- The paper calls the mechanism "goniopolar", but [31] attributes it to a multicarrier mechanism and reserves "goniopolar" for the single-carrier case (E-10, Cosmetic).
- The CVT ρxx RRR is 6.4 in the text and 6.3 in Fig. 4(c).
- The field direction is labelled inconsistently: "I ∥ c (for simplicity b is used for [001])" alongside "b is used for [120]"; Fig. 7 uses "B ∥ ab".
- Hall-bar dimensions: the stated 0.40 mm width is larger than the 0.2 mm Bi-flux needle diameter, and how the CVT ρzz bar was cut is not described.
- No uncertainties are given for any resistivity, RRR, MR or n_H, and no field range for the R_H fits.
- References: [33] lacks its title; [34] is SHELXT (structure solution), and no refinement program is cited; [16]'s DOI does not resolve in Crossref; [21] and [28] lack article numbers.
- Literature disagreement not discussed: [28] reports a larger magnetization for B ∥ c, opposite to this paper and to [29] [C-002, C-003].
- No data, code or CIF availability statement.
- F-04 (no side-by-side comparison exists in the literature) could not be evaluated without a full literature search.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [31] Rai et al. (read as arXiv:2502.02231v2, full text): supports in part. It confirms holes along c and electrons in plane, but attributes the effect to a multicarrier mechanism, not goniopolarity. It also reports nearly isotropic resistivity in its CVT crystals, which bears on D-07, and loss of the polarity contrast under 2 % V doping [C-001].
- [28] Bai et al. (arXiv:2409.14855v2, full text): supports χ decreasing on cooling and MR of the same order (27 % at 10 K, 9 T) [C-002].
- [29] Urata et al. (arXiv:2403.19233, full text): supports multicarrier conduction, MR above 30 %, χ larger for H ⊥ c, and a field-dependent ρyx slope sign at 10 K [C-003].
- [30] Peng et al. (arXiv:2412.12263, full text): supports the theoretical MR analysis; it reports RRR 8.94 and MR 52.6 % in a CVT crystal [C-004].
- [37] Yuan et al. (abstract only): could not be assessed for the moment direction; the abstract gives a-axis negative thermal expansion at 360–600 K [C-005].
- Not read: [20] (Bi- and Sn-flux growth; publisher page closed and no abstract available) and the older neutron references [35], [36], [38], which were checked only as records (Phase 1).

## 7. Methods

Sound: the Sb-flux and CVT growth recipes, SC-XRD refinements, TEM/SAED cross-check, the two-mode magnetometry, Hall antisymmetrization with four-segment sweeps, and the explicit single-band caveat on n_H (Topics 2, 3, 4, 6). Gaps: no compositional data (Topic 1); an SC-XRD temperature inconsistency (Topic 2); no bar dimensions or uncertainties, which matters for the anisotropy (Topic 5); polarity judged visually without low-field coefficients (Topic 6); one crystal per route (Topic 7); no data availability statement (Topic 8).

## 8. What would settle the open questions

1. Several crystals from separate growth runs of each route, with RRR, MR and Hall measured and the within-route spread reported (D-13, D-15, F-01, F-02, F-03). This single addition would settle most of the Major findings.
2. ρxx and ρzz measured on one specimen per crystal (Montgomery) or on several bars, with dimensional uncertainties (D-07).
3. Low-field Hall coefficients versus temperature for every crystal, and a bulk Bi-flux in-plane Hall bar (E-06, E-08).
4. EDX/WDS compositions with Bi and I detection limits for each measured crystal (A-04, B-04, C-07).
5. Confirmation of the CVT SC-XRD temperature, or re-collection at 120 K (B-03, B-06).

No Critical findings; no minimal set is needed for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: three distinct morphologies | established |
| A-02: c along the long axis of flux crystals, out of plane in CVT plates | established |
| B-01: same NiAs-type structure for all three routes | established |
| C-05: broadly consistent AFM response, extra low-T contribution in Bi flux | established |
| C-08: magnetic response largely consistent across routes | established |
| D-01: metallic resistivity | established |
| D-02: Sb-flux and CVT RRR comparable | established |
| D-03: Bi flux higher residual resistivity, lower RRR | established |
| D-05: Bi-flux differences reflect stronger carrier scattering | established |
| D-08: positive, nonsaturating MR to 9 T | established |
| D-10: MR ≈ 16–20 % for Sb-flux and CVT | established |
| D-12: Bi-flux MR ≈ 8 % and 3.5 % | established |
| E-05: configuration-dependent Hall response with opposite polarities | established |
| E-06: directional Hall response reproduced across all three routes | established in part |
| E-08: Hall polarity set by intrinsic electronic structure | established in part |
| F-01: reproducibility of anisotropic magnetotransport across routes | established in part |
| F-02: sensitivity of carrier scattering to growth conditions | established in part |
| F-03: comparative framework for selecting crystals | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Rod, needle, plate morphologies | 1 | Supported | none | High |
| A-02 | c-axis orientation by route | 1 | Supported | none | Medium |
| A-03 | Growth method governs morphology | 1 | Supported | none | Medium |
| A-04 | Compositional analysis by EDX | 1 | Unsupported | Minor | High |
| B-01 | Same NiAs-type structure | 1 | Supported | none | High |
| B-02 | a spread < 0.06 %, c spread 0.67 % | 1 | Supported | none | High |
| B-03 | CVT has the largest c | 2 | Partially Supported | Minor | Medium |
| B-04 | c axis sensitive to growth conditions | 2 | Unsupported | Minor | Medium |
| B-05 | SAED a agrees with SC-XRD | 1 | Supported | none | High |
| B-06 | All SC-XRD at 120 K | 1 | Contradicted | Minor | High |
| C-01 | No transition below 400 K | 1 | Supported | none | High |
| C-02 | χ decreases on cooling | 1 | Supported | none | High |
| C-03 | χab > χc in all samples | 1 | Supported | none | High |
| C-04 | Consistent with moments along c | 1 | Supported | none | Medium |
| C-05 | Consistent AFM response; extra Bi-flux contribution | 1 | Supported | none | High |
| C-06 | "Weak deviation" at 1.8 K, Bi flux | 1 | Partially Supported | Minor | High |
| C-07 | Extrinsic origin of the deviation | 2 | Unsupported | Minor | Medium |
| C-08 | Magnetic response consistent across routes | 1 | Supported | none | High |
| C-09 | Linear M(B), no field-induced transitions | 1 | Supported | none | High |
| D-01 | Metallic, no anomalies | 1 | Supported | none | High |
| D-02 | Sb-flux and CVT RRR comparable | 1 | Supported | none | High |
| D-03 | Bi flux higher ρ0, lower RRR | 1 | Supported | none | High |
| D-04 | "Slightly lower" Bi-flux RRR | 1 | Contradicted | Cosmetic | High |
| D-05 | Enhanced residual scattering in Bi flux | 2 | Supported | none | Medium |
| D-06 | Resistivity anisotropy as plotted | 1 | Supported | none | High |
| D-07 | Growth-dependent resistivity anisotropy | 2 | Unsupported | Major | Medium |
| D-08 | Positive nonsaturating MR, quadratic at low field | 1 | Supported | none | High |
| D-09 | Orbital, multicarrier MR | 1 | Supported | none | High |
| D-10 | MR 16 % and 20 %, Sb-flux and CVT | 1 | Supported | none | High |
| D-11 | Comparable to earlier reports and theory | 1 | Supported | none | Medium |
| D-12 | Bi-flux MR 8 % and 3.5 % | 1 | Supported | none | High |
| D-13 | MR magnitude set by growth-dependent scattering | 2 | Partially Supported | Major | Medium |
| D-14 | Second Sb-flux crystal, RRR 10.8, MR 90 % | 1 | Supported | none | High |
| D-15 | Sensitive to growth method and sample variation | 2 | Partially Supported | Minor | Medium |
| E-01 | Pronounced nonlinear ρyx in all three | 1 | Partially Supported | Minor | High |
| E-02 | ρxz linear and positive | 1 | Supported | none | High |
| E-03 | Nonlinearity ranking CVT > Sb > Bi | 1 | Supported | none | Medium |
| E-04 | Effective Hall densities at 300 K | 1 | Supported | none | High |
| E-05 | Configuration-dependent Hall, opposite polarities | 2 | Supported | none | High |
| E-06 | Directional Hall response reproduced in all routes | 2 | Partially Supported | Major | High |
| E-07 | Electron-like in plane, hole-like out of plane [31] | 1 | Supported | none | High |
| E-08 | Polarity from intrinsic electronic structure | 2 | Partially Supported | Major | Medium |
| E-09 | Hall more linear at higher T | 1 | Supported | none | High |
| E-10 | Mechanism called goniopolar | 1 | Partially Supported | Cosmetic | High |
| F-01 | Reproducibility of anisotropic magnetotransport | 2 | Partially Supported | Major | High |
| F-02 | Carrier scattering sensitive to growth | 2 | Partially Supported | Major | Medium |
| F-03 | Comparative framework for selecting crystals | 1 | Partially Supported | Major | Medium |
| F-04 | No side-by-side comparison in the literature | 1 | Cannot Evaluate | Minor | Low |

Counts: 30 Supported, 11 Partially Supported, 4 Unsupported, 2 Contradicted, 1 Cannot Evaluate (48 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rai et al., Direction-dependent conduction polarity in altermagnetic CrSb, Adv. Sci. 12, 2502226 (2025); arXiv:2502.02231v2 | full_text | confirmed |
| C-002 | Bai et al., Nonlinear field dependence of Hall effect ... CrSb, APL 126 (2025); arXiv:2409.14855v2 | full_text | confirmed |
| C-003 | Urata, Hattori, Ikuta, High mobility charge transport in a multicarrier altermagnet CrSb, arXiv:2403.19233 | full_text | confirmed |
| C-004 | Peng et al., Scaling behavior of magnetoresistance and Hall resistivity in the altermagnet CrSb, PRB 111, 144402 (2025); arXiv:2412.12263 | full_text | confirmed |
| C-005 | Yuan et al., Magnetic structure and uniaxial negative thermal expansion in antiferromagnetic CrSb, Dalton Trans. 49, 17605 (2020) | abstract | confirmed |
| C-006 | Crossref record for the paper's reference [33], Krause et al., J. Appl. Cryst. 48, 3 (2015) | metadata | unverified |
| C-007 | Crossref lookup for the paper's reference [16] (doi:10.1038/s41567-024-02409-y) | none | unverified |

## Appendix C: Limits of this review

- One agent ran the whole method; no sub-agents were used, because this session had no tool for starting them. Phase 7 was therefore not run in a fresh context.
- The publisher pages for [31], [30] and [37] could not be opened. [31], [28] and [30] were read as their arXiv versions, and [37] only as an abstract.
- [20], [35], [36] and [38] were not read; the review relies on none of them.
- The review relies on two Crossref records that were checked only as metadata (C-006, C-007).
- No raw data, CIFs, EDX results or Laue images were available.
- Values read from figures carry reading errors of about ±2 µΩ cm (Fig. 4) and ±0.03 µΩ cm (Fig. 6).
- No systematic literature search was made (F-04).
