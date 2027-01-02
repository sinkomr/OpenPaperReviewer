# Review of "Imaging short- and long-range magnetic order in a quantum anomalous Hall insulator"

| | |
|---|---|
| Paper | arXiv:2603.18906v1, with its ancillary Supplemental Material |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images the stray field of a V-doped (Bi,Sb)2Te3 mesa through magnetic reversal at 5 K, reconstructs a magnetization map, and concludes that grain-scale interactions coexist with long-range ferromagnetic coupling, unlike in Cr-doped films. The imaging holds, the fitted areal magnetization survives independent checks, and newly reversed regions do appear next to old ones more often than chance. The interpretation goes further than this. At the resolution used, domain sizes similar to grain sizes also arise for input grain sizes that differ widely, as the reviewer's simplified null test shows, and neighbour-correlated reversal does not by itself identify wall motion or coupling between grains. Separately, the conversion of the fitted magnetization to 1.4–1.8 µB per V ion does not follow from the paper's own inputs, which give about 0.4 µB.

**In plain language.** The team took magnetic pictures of a thin film while flipping its magnetization with a field. The pictures are informative and show that flipped patches tend to appear beside earlier ones. They are too blurry to show whether the patches follow the film's tiny crystal grains, or why neighbours flip together. One number derived from the data, the magnetic strength of each vanadium atom, appears to be three to four times too large.

## 2. What the paper establishes

- Stray-field contrast of both signs appears and disappears through reversal, with a coercive field of about 0.2 T at the edge region used (B-01, B-04). The field series shows dense, individual scans with visible scan noise (Fig. S3).
- The saturation field of about 300 mT and the probe description hold (A-03, A-04; Fig. S3).
- The reconstruction fit is reproducible: the reviewer's forward calculation from the digitized Fig. 2c map returns Fig. 2d (r = 1.00, amplitude within 6%), and the dc field map and the saturated edge signal support an areal magnetization of order 2–4 µB/nm² (C-01). Disclosing the d–Msat degeneracy (Fig. S5) is good practice.
- A companion Hall bar shows a quantized Hall effect on the scale of the plot at 30 mK (A-02, in part).
- In the early field steps, newly reversed area touches already reversed area far more often than random placement predicts (0.67 against 0.18; 0.81 against 0.34), so reversal is spatially correlated at this resolution (E-01, E-02, in part).
- A simulation with intergrain exchange gives independent, cascading and system-wide switching regimes (E-03).
- The summary of the earlier tunnelling study's domain-size estimate is fair (F-05).

## 3. Main problems

No finding is Critical: each headline claim survives in a narrower form. The four below are Major.

### Major

#### I-1: Neighbour-correlated reversal is shown; expansion by wall motion is not (E-02)

The abstract says reversal proceeds by domain expansion "rather than through nucleation at random sites". The evidence is that newly reversed area in binarized difference images lies mostly next to already reversed area (Figs. 4, S7), at a probe height of 260 nm, well above the 50–100 nm grain size. The paper gives no null for this.

- The reviewer's tests (05_methods.md, Topic 4) find the adjacency is above chance: 67% and 81% in the first two steps against 10–46% for uncoupled grains imaged the same way. Later steps (80–100%) are close to the uncoupled-grain values (66–97%).
- Isolated new patches make up 19–33% of newly reversed area in the first three steps.
- Spatially correlated switching fields or drift between scans could also give adjacency; neither is tested.
- Fig. S7 leaves out the 159 and 200 mT images without saying why.

![Differential images with isolated new patches](figures/figS7ab.png)

*Dark red (newly reversed) patches, some attached to light red (previously reversed) areas and some isolated. From Fig. S7a,b of Vervelaki et al., arXiv:2603.18906v1; cropped and resized.*

What is established: reversal at this resolution is not spatially random. MFM on related films reports both nucleation and wall motion [C-013, C-014]. What would resolve the mechanism: imaging at a height that resolves single grains.

#### I-2: Grain-scale domains and the two-scale picture are not isolated by the measurement (F-01, D-01, D-05)

- Stand-off (157 nm), loop (80 nm) and reconstruction filter (109 nm) are as large as or larger than the grains. In the reviewer's null test at the paper's filter, uncorrelated 10 nm input, 60, 90 and 150 nm grains give median reconstructed sizes of 139, 161, 167 and 192 nm (Topic 3). The signal amplitude does disfavour structure much finer than the grains, so a same-order statement (roughly 100–200 nm) survives (D-01).
- The AFM-grain model map is compared without passing through the instrument and reconstruction (D-01 to D-03).
- The excess of large domains, read by eye as intergrain coupling, disappears when the random grain map is filtered like the data (D-05).
- No measurement registers a domain wall to a grain boundary; the topography comes from a different, uncapped film.

The abstract's "coexistence" therefore holds only as a compatible picture: neighbour-correlated reversal of structure on a 100–200 nm scale (F-01).

#### I-3: Moment per vanadium is inconsistent with the paper's own inputs (C-04, C-05)

With 0.1 V per formula unit, a ≈ 0.428 nm [C-021] and 9 nm thickness, the V areal density is 5.6 nm⁻². So 2.3 µB/nm² is 0.41 µB per V (0.36–0.50 for the quoted range), not 1.4–1.8 µB. The cited room for agreement disappears: ref. 3 reports 1.5 µB per V for a related composition [C-003]. Either the V content is far below nominal, the moments are largely not aligned, or the magnetization is underestimated; the reviewer's dc-field and edge checks do not support the last by the needed factor (about 8 µB/nm² would be required). An independent magnetometry measurement of this wafer would decide. This matters beyond the arithmetic, since the agreement was offered as support for the reconstruction.

#### I-4: The contrast with Cr-doped films is not like for like (F-03)

The Cr studies [C-011, C-012] imaged at 250–300 mK with different compositions, probe heights and, in ref. 11, much finer field steps; this work images at 5 K. Ref. 14 reports that singly doped V and Cr films at 5 K showed no clear ferromagnetic behaviour by MFM [C-014], which the paper does not mention. The persistent, neighbour-correlated reversal seen here does differ in appearance from the random events reported for those films, but no like-for-like test was made.

## 4. Minor and cosmetic points

- "95% confidence intervals" (p. 4) are, per the supplement, the range within 5% of the minimum MSE (C-02, contradicted).
- The imaging and transport coercive fields differ (about 0.20 T against the quoted ∼0.25 T); "agrees well" and the temperature explanation are not supported by data (B-06, B-07).
- The edge signal measures Mz near one 0.4 µm edge strip, not the integral over the sample (B-05).
- Quantization is shown on another device at 30 mK with no numbers; at the imaging temperature the film is not quantized (A-02).
- A match of the binary map to the data does not show it is unique (C-03).
- Histogram tails run to 500 nm, not 300 nm; no domain counts (D-03, D-04, D-02).
- "Switching too fast to see at 5 K" does not follow from ref. 19's fit, whose τ0 is 10 ms (F-04) [C-019].
- Islands at "≈130 mT" are cited to the 160 mT panel; island number does not rise monotonically (B-02, B-03).
- Crystal-boundary pinning is stated as fact with no measurement of it (F-02).
- The simulation is compared with the data only by eye, before any instrument response (E-04).
- Adjacency is reported without a null, and the 159 and 200 mT images are omitted from Fig. S7 (E-01).
- Colour bars of Fig. 3b,c are reversed relative to Fig. 2.
- Supplement: anisotropy is given in J m⁻¹ (should be J/m³); read as J/m³ it puts 2K/Ms at 211 mT, so it appears set to the switching field.
- No data or code availability statement.

## 6. References

Refs. 11, 12, 13, 23 and 24 support their use. Refs. 3, 10, 14, 19 and 21 support it in part (see `04_references/`). Ref. 26 could be read only as an abstract, which gives no moment. Refs. 20 and 25 were read as abstracts only. All 30 bibliographic records matched after DOIs were supplied by the reviewer; no retraction notices were reported.

## 7. Methods

Sound: the probe and gradient detection; the reproducibility of the fit; showing raw scan series. Gaps: height calibration and lock-in convention not described; filter chosen between two minima by eye, and it sets the apparent domain size; no like-for-like model comparison; no null for adjacency in the paper; one mesa and no repeated loop reported; no data or code.

## 8. What would settle the open questions

The smallest set for I-1 and I-2 is items 1 and 2, which need no new measurements.

1. Pass uncoupled and coupled grain models, with several grain sizes, through the same imaging and analysis code, and compare amplitude, size distribution and adjacency with the data.
2. Quantify adjacency and new-site fractions for all field pairs, including 159 and 200 mT, against that null.
3. Image at smaller stand-off, ideally on an uncapped or thinly capped area with registered topography.
4. Show the moment conversion and measure Ms of the wafer by magnetometry.
5. Image matched Cr- and V-doped films with one protocol and temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: domains mapped through reversal | established |
| D-01: domains and grains of similar size | established in part |
| E-02: reversal by expansion, not random nucleation | established in part |
| F-01: coexisting grain-scale and long-range coupling | established in part |
| F-03: markedly distinct from Cr-doped films | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample description | 1 | Supported | — | High |
| A-02 | precise quantization in companion device | 1 | Partially Supported | Minor | High |
| A-03 | SQUID probe | 1 | Supported | — | High |
| A-04 | ac signal-to-noise | 1 | Supported | — | High |
| B-01 | domains mapped through reversal | 1 | Supported | — | High |
| B-02 | onset at 130 mT | 1 | Partially Supported | Cosmetic | Medium |
| B-03 | island number and area grow | 1 | Partially Supported | Cosmetic | High |
| B-04 | coercive field 200 mT | 1 | Supported | — | High |
| B-05 | edge field and magnetization | 1 | Partially Supported | Minor | High |
| B-06 | loop agrees with transport | 1 | Partially Supported | Minor | High |
| B-07 | temperature explains difference | 1 | Unsupported | Minor | Medium |
| C-01 | best-fit parameters | 2 | Supported | — | High |
| C-02 | 95% intervals | 1 | Contradicted | Minor | High |
| C-03 | binary profile validated | 2 | Partially Supported | Minor | High |
| C-04 | 1.4–1.8 µB per V | 1 | Contradicted | Major | High |
| C-05 | overlaps literature moments | 1 | Contradicted | Major | High |
| D-01 | domains and grains similar size | 2 | Partially Supported | Major | High |
| D-02 | qualitative agreement | 1 | Partially Supported | Minor | Medium |
| D-03 | histogram shapes | 2 | Partially Supported | Minor | Medium |
| D-04 | twin sizes as further evidence | 2 | Unsupported | Minor | Medium |
| D-05 | larger domains imply coupling | 2 | Unsupported | Major | High |
| E-01 | reversal along edges | 2 | Partially Supported | Minor | Medium |
| E-02 | expansion, not random nucleation | 2 | Partially Supported | Major | Medium |
| E-03 | three simulated regimes | 1 | Supported | — | Medium |
| E-04 | simulation reproduces Fig. 4 | 2 | Partially Supported | Minor | Medium |
| F-01 | coexisting couplings | 2 | Partially Supported | Major | Medium |
| F-02 | boundaries pin walls | 2 | Unsupported | Minor | High |
| F-03 | distinct from Cr-doped | 2 | Partially Supported | Major | Medium |
| F-04 | fast switching averaged | 2 | Unsupported | Minor | Medium |
| F-05 | summary of ref. 19 | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-003 | Chang et al. 2015 (ref. 3) | full text (arXiv) | confirmed |
| C-009 | Patel et al. 2024 (ref. 9) | full text (arXiv) | confirmed |
| C-010 | Grauer et al. 2015 (ref. 10) | full text (arXiv) | confirmed |
| C-011 | Lachman et al. 2015 (ref. 11) | full text (arXiv) | confirmed |
| C-012 | Lachman et al. 2017 (ref. 12) | full text (arXiv) | confirmed |
| C-013 | Wang et al. 2016 (ref. 13) | full text | confirmed |
| C-014 | Wang et al. 2018 (ref. 14) | full text (arXiv) | confirmed |
| C-019 | Fijalkowski et al. 2023 (ref. 19) | full text (arXiv) | confirmed |
| C-020 | Tarakina et al. 2013 (ref. 20) | abstract | confirmed |
| C-021 | Winnerlein et al. 2017 (ref. 21) | full text (arXiv) | confirmed |
| C-023 | Weber et al. 2025 (ref. 23) | full text (arXiv) | confirmed |
| C-024 | Broadway et al. 2020 (ref. 24) | full text (arXiv) | confirmed |
| C-025 | Dyck et al. 2002 (ref. 25) | abstract | unverified |
| C-026 | Tcakaev et al. 2020 (ref. 26) | abstract | unverified |
| C-027 | Vansteenkiste et al. 2014 (ref. 27) | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Movie I was not obtained.
- No raw data or code: the reviewer's checks use panels digitized from the PDFs (colour-scale inversion), a thin-sheet forward model, and the reviewer's own segmentation and switching models. The forward-model amplitudes carry perhaps 15% uncertainty; the edge signal is less tightly constraining; the null tests are simplified and show what the diagnostics can distinguish, not what the sample does.
- Several sources were read only as arXiv versions. Refs. 25, 26 and 27 remain unverified; no negative verdict rests on them. Supplementary information of ref. 14 was not opened.
- The test scripts are described in 05_methods.md and are not part of this folder.
