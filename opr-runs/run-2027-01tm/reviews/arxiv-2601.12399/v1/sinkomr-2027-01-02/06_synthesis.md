# Review of "Sub-domain structure in a single crystal of the magnetic topological insulator MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2601.12399v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper decorates a cleaved MnSb2Te4 crystal (TC about 45 K, 160 µm thick) with iron nanoparticles and finds, in some areas, fine stripes of period about 2-3 µm inside coarse domains of period about 10-15 µm. That observation stands and is visible in the unprocessed images. The interpretation does not: the abstract reads the two scales as two weakly coupled magnetic subsystems, surface and bulk, caused by antisite inhomogeneity and surface symmetry breaking. A thick uniaxial ferromagnet can show this kind of two-scale surface pattern through ordinary domain branching, which the paper does not discuss, and a rough estimate with a published branching relation reproduces the coarse scale from the fine one. No measurement of coupling, depth or defects is presented. In addition, the binarized "small-scale texture" (Fig. 3f) fills areas where the raw image has no stripes.

**In plain language.** The pictures really do show small magnetic patterns nested inside bigger ones. But thick magnets of this type are known to do that on their own, near their surface. The paper does not show that there are two separate magnetic layers, or what would cause them. One of the processed images draws stripes where the original picture is blank.

## 2. What the paper establishes

- The measured specimen orders ferromagnetically near 45 K (A-01, A-03) and is a soft ferromagnet with a coercive field of order 100 Oe or less (A-02). The Hall saturation field of about 0.1 T agrees with an estimate of µ0Ms from the cited moment and lattice constants.
- Bitter decoration resolves stray-field patterns on this compound (B-03), and the same field seen optically and by SEM agrees (C-06).
- In some areas of one crystal there are two well-separated length scales, coarse about 10-15 µm and fine about 2-3 µm (C-01). The text states these areas cover under 10 % of the surface; the abstract does not.
- The supporting statements on antisite-induced ferromagnetism, the TC of Mn-rich films and the lack of reported stacking faults hold (E-01, E-02, D-06).
- The conclusion says the interpretation is qualitative and needs verification.

## 3. Main problems

### 3.1 Critical

#### I-1: Two scales do not show two weakly coupled subsystems (D-01, D-02)

In uniaxial ferromagnets much thicker than the domain width, domains branch: coarse domains in the interior divide into fine ones near the surface, within one fully coupled magnet. This has been imaged in 300 µm Nd2Fe14B (Kreyssig et al., arXiv:0901.3515) and in UMn2Ge2 (Tan et al., arXiv:1709.05007). The latter gives a relation derived from Hubert and Schäfer, W_b = [(4/π²)(0.0185 W_s)D²]^(1/3). With D = 160 µm and W_s = 0.9-1.3 µm (half the fine period) this gives W_b = 5.6-6.3 µm, a coarse period of 11-13 µm, against 10-15 µm observed (14-16 µm if W_s is taken as the whole period). This is a calculation with a coefficient borrowed from another material, so it shows plausibility, not proof. Branching alone does not explain why only under 10 % of the surface shows two scales, and the paper's majority pattern is not shown. The paper presents no measurement that distinguishes the two readings; its reading of two separate structures rests on Fourier-filtering one image. The decisive test is a thickness series: branching predicts a coarse scale shrinking roughly as D^(2/3) and merging with the fine one.

#### I-2: The proposed causes are not measured (D-03, D-04)

No antisite, composition or depth measurement is reported. The STEM and neutron study cited on this compound (ref [17]) found antisites nearly randomly distributed on the atomic sites, in other crystals; it does not test variation over micrometres. Ref [24] does report several transition temperatures in some crystals, so inhomogeneity is possible but not shown here. The surface effects cited (refs [30]-[32]) act over the top one or few septuple layers, mostly in MnBi2Te4 or in theory; if they alone were to set the fine period, thickness scaling would require a layer of a few micrometres (reviewer's estimate). The analogy to CrBr3 concerns stacking faults in flakes under 1 µm thick. The abstract also says "ferromagnetic well" where the text says "magnetic barrier". The body and conclusion word both mechanisms as possibilities that need verification; the abstract drops that caveat. They are rated Critical because they are headline claims and no data here support them in a narrower form. As hypotheses to test they remain open.

### 3.2 Major

#### I-3: Fig. 3(f) shows stripes where the image has none (C-05)

The binarized small-scale image is a labyrinth over the whole field, including large areas where Fig. 3a has no decoration. The density of colour boundaries there (0.094 per pixel) is about the same as in the busiest areas (0.106) and as in band-pass-filtered white noise (0.103). Thresholding a filtered background produces such patterns. An amplitude mask would fix it.

![Crops of Fig. 3(a) and 3(f) beside filtered noise](figures/fig3_filter_control.png)

*Compare the blank parts of the left column with the middle column, and with the right column. Left and middle: crops from Fig. 3 of Tyutvinov et al., arXiv:2601.12399v1, cropped and enlarged. Right: white noise band-pass filtered and thresholded by the reviewer.*

## 4. Minor and cosmetic points

- λ1 and λ2 are quoted with uncertainties but no method; on the embedded images λ2 depends on the filter (1.8 µm from the filtered spectrum, 2.65 µm from line crossings in Fig. 3f), so the ratio lies between about 4 and 8 (C-04).
- Self-similarity is not demonstrated; only two levels are shown (C-03).
- Particle density is not shown to be proportional to flux density (B-04); the 50 Oe field is comparable with Hc (B-01).
- The Nb control, repeat-after-exfoliation images and the majority stripe pattern are not shown (B-02, B-05, C-02).
- No characterization data for this crystal (A-04). Whether the transport specimen is the decorated crystal is not stated (A-01).
- No scaling law or layer thickness behind "scale quantitatively with the effective layer thickness" (D-05).
- The suggested link between TC and domain morphology compares crystals and an 84 nm flake studied by MFM (refs [21], [22]) with decoration on a 160 µm crystal; thickness, technique, field history and scan location all differ, and no lower-TC sample was decorated here. The paper offers it only as a possibility (D-07).
- "Direct visualization of a sub-domain structure" had not been achieved only in CrBr3, if the term means two spatial scales as in the paper's conclusion: such surface patterns have been imaged in other uniaxial ferromagnets (see I-1) (E-05).
- TC agreement with ref [19] does not confirm an antisite route (D-08).
- Ref [29] reports relatively weak correlations but no lack of sensitivity (E-06). Ref [28] studied V-doped (Bi,Sb)2Te3 films, not "doped vanadium crystals" (E-07). Ref [20] is on MnBi2Te4, not MnSb2Te4, and ref [22] studied a flake, not a film (E-03). Ref [9] is printed with a different first author from its record (record lookup only).

## 6. References

Refs [16], [17], [21], [24] support their use. Refs [18], [19], [22], [28]-[32] support it in part: a different system, form or a narrower statement. Refs [23], [25], [26], [27] and the background references [1]-[15] and [20] were checked only as records, or not opened.

## 7. Methods

Deposition conditions are reported in detail and a control film was decorated, though not shown. Raw and processed images are shown together. Gaps: filter and threshold parameters, numbers of regions and runs, composition of the crystal, and any test of the main alternative.

## 8. What would settle the open questions

1. **Thickness series** on the decorated crystal (e.g. 160, 60, 20 µm), both periods measured each time. This with item 2 would resolve the Critical findings.
2. **Depth-resolved composition** (STEM/EDS) of two-scale and single-scale areas.
3. A whole-face decoration map with the two kinds of region marked, and repeats after exfoliation.
4. Filter script, parameters and an amplitude mask for Fig. 3.
5. Decoration at several fields and doses; MFM on the same area to follow field evolution of each scale.
6. M(H,T) of the decorated crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TC ≈ 45 K | established |
| A-02: soft ferromagnet, Hc ∼ 100 Oe | established |
| C-01: two spatial scales | established |
| D-01: weakly coupled surface and bulk subsystems | not established |
| D-02: superposition of two self-similar structures | not established |
| D-03: ferromagnetic well from antisite inhomogeneity | not established |
| D-04: contribution from near-surface symmetry breaking | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TC ≈ 45 K | 1 | Supported | none | Medium |
| A-02 | soft FM, Hc ∼ 100 Oe | 1 | Supported | none | High |
| A-03 | ρ maximum marks transition | 1 | Supported | none | Medium |
| A-04 | XRD and Raman characterization | 1 | Cannot Evaluate | Minor | High |
| B-01 | advantages over MFM | 1 | Partially Supported | Minor | Medium |
| B-02 | Nb control | 1 | Cannot Evaluate | Minor | High |
| B-03 | patterns reflect stray flux | 1 | Supported | none | Medium |
| B-04 | density proportional to flux | 2 | Unsupported | Minor | Medium |
| B-05 | reproducible after exfoliation | 2 | Cannot Evaluate | Minor | High |
| C-01 | two spatial scales | 2 | Supported | none | High |
| C-02 | majority stripes and bubbles | 2 | Cannot Evaluate | Minor | High |
| C-03 | self-similarity | 2 | Partially Supported | Minor | Medium |
| C-04 | λ1, λ2 values | 2 | Partially Supported | Minor | High |
| C-05 | Fig. 3(e,f) textures | 2 | Contradicted | Major | High |
| C-06 | optical and SEM agree | 1 | Supported | none | High |
| D-01 | two weakly coupled subsystems | 3 | Unsupported | Critical | High |
| D-02 | superposition of two structures | 3 | Unsupported | Critical | High |
| D-03 | antisite ferromagnetic well | 2 | Unsupported | Critical | High |
| D-04 | near-surface symmetry breaking | 2 | Unsupported | Critical | Medium |
| D-05 | scaling with layer thickness | 2 | Unsupported | Minor | Medium |
| D-06 | no stacking-fault evidence | 1 | Supported | none | Medium |
| D-07 | link between TC and morphology | 2 | Unsupported | Minor | High |
| D-08 | confirms antisite route to TC | 2 | Unsupported | Minor | High |
| E-01 | antisites induce FM | 1 | Supported | none | High |
| E-02 | TC up to 45-50 K | 1 | Supported | none | High |
| E-03 | previous MFM studies | 1 | Partially Supported | Cosmetic | High |
| E-04 | Bitter decoration not yet used | 1 | Supported | none | Low |
| E-05 | sub-domains only in CrBr3 | 2 | Contradicted | Minor | Medium |
| E-06 | CrBr3 effect weak, sensitivity | 1 | Partially Supported | Minor | High |
| E-07 | doped vanadium crystals | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kreyssig et al., arXiv:0901.3515 | full_text | confirmed |
| C-002 | Tan et al., arXiv:1709.05007 | full_text | corrected |
| C-003 | Ge et al. [21] | full_text (arXiv) | confirmed |
| C-004 | Webb et al. [22] | full_text (arXiv) | confirmed |
| C-005 | Liu et al. [17] | full_text (arXiv) | confirmed |
| C-006 | Zverev et al. [24] | full_text | confirmed |
| C-007 | Grebenchuk et al. [29] | full_text | confirmed |
| C-008 | Wimmer et al. [19] | full_text (arXiv) | confirmed |
| C-009 | Fijalkowski et al. [28] | full_text (arXiv) | confirmed |
| C-010 | Sass et al. [30] | full_text (arXiv) | confirmed |
| C-011 | Shikin et al. [31] | full_text (arXiv) | confirmed |
| C-012 | Rusinov et al. [32] | full_text (arXiv) | confirmed |
| C-013 | Yan et al. [16] | full_text (arXiv) | confirmed |
| C-014 | Hu et al. [18] | full_text (arXiv) | confirmed |
| C-015 | Vinnikov et al. [23] | metadata | unverified |
| C-016 | Durán et al. [25] | metadata | unverified |
| C-017 | Hubert and Schäfer [26] | metadata | unverified |
| C-018 | Sakurai and Shimada [27] | metadata | unverified |
| C-019 | Maksimov et al. [12] | metadata | unverified |
| C-020 | Record of ref [9] | metadata | unverified |
| C-021 | Record of ref [20] | metadata | unverified |

## Appendix C: Limits of this review

- The statements on the records of refs [9] and [20] rest on record lookups only.
- Refs [23], [25], [26], [27] and [12] were not opened (no open copy found; [26] is a book). The branching relation is taken from its quotation in Tan et al., not from Hubert and Schäfer.
- Most cited sources were read as arXiv versions, and mainly the parts bearing on the cited statement.
- Image measurements were made on the raster images embedded in the arXiv PDF, not on raw data; the reviewer's filters are not the authors' (which are not stated). The scale is 74 px per 5 µm, read from the scale bar.
- No supplementary material exists. No magnetization or composition data for the crystal are available.
- Reading Hc from Fig. 1b is limited by the line width.
- The search for earlier decoration work and for branching literature was brief.
