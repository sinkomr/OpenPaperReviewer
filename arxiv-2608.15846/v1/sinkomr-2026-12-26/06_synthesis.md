# Review of "Morphology-Guided Deterministic Fabrication of Low-Noise High-Temperature Superconducting Quantum Interference Devices"

| | |
|---|---|
| Paper | arXiv:2608.15846, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes choosing junction sites on a bicrystal grain boundary by AFM before lithography, ranking them by the fitted width of the boundary depression, and marking them with the AFM tip. In five junctions, critical current and IcRn fall monotonically as that width grows, and one SQUID shows a white flux-noise floor quoted as 40 fT/rtHz. The central step from there to a better fabrication process is not shown: the paper gives no data on the "iterative optimization" or "progressive refinement" it credits with the improved performance, and no comparison with devices placed without selection. The width scale also differs between figures (105-158 nm in Fig. 2, 48-98 nm in Fig. 3), so the proposed numerical screening bands cannot be carried from one figure to the other.

**In plain language.** The authors look at the seam in a superconducting film with a very fine probe and put their sensors where the seam looks narrowest. Five test junctions fit the idea that narrower is better. The paper does not show that this choice made better sensors, because it never compares them with sensors placed without looking. Some of the numbers in the text do not match the figures.

## 2. What the paper establishes

- AFM shows pores and width differences along the boundaries imaged (A-02, A-03), and an AFM tip can machine a mark nearby (A-01).
- Five junctions show Ic and IcRn falling monotonically with fitted width. The text states that this is not a universal law (B-08). For a rank ordering of five independent points the two-sided exact chance probability is 2/120 = 0.017, assuming no selection of the devices.
- Ic in Fig. 3b agrees within about 6% with an RSJ refit of the Fig. 3a curves made for this review (part of B-01).
- All five SQUID spectra are shown under DC and AC bias over the full band, including the low-frequency rise (C-03). The Ic(B) reading is worded cautiously and lists its own alternatives (C-02).
- The cited abstracts support the statement about earlier morphology studies (A-09).

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence for iterative optimization (D-01)

The abstract says iterative optimization "further improves junction and device performance", and the conclusions say progressive refinement "yields high-quality Josephson junctions and low-noise HTS SQUIDs". No iteration, changed parameter, fabrication order or before-and-after data appear anywhere. The device sets (D1-D5, J1-J3, S1-S5) carry no generation labels. The best junction has IcRn of 63 uV (about 72 uV from the plotted curves), against 95-139 uV reported for bicrystal YBCO junctions about 1 um wide at about 78 K [C-001]; the comparison is approximate because this paper gives no film, angle or width. Resolution: data against fabrication round, with what was changed, and unselected controls.

### 3.2 Major

#### I-2: Refinement is not shown to yield the result (D-02)

The Methods say junctions and SQUIDs were made after AFM inspection and marking, and one SQUID has a low white level, so the workflow was used to make a low-noise device. No refinement series shows that it produced that result (I-1), no criterion for "high-quality" is given, and junction IcRn is below published values [C-001].

#### I-3: The width scale is inconsistent and uncontrolled (A-05, B-05, B-06)

![Fig. 2d, fitted widths](figures/fig2d_widths.png)

*All five profiles are at 105 nm or more. From Fig. 2d of Xiang et al., arXiv:2608.15846v1; cropped to the width panel and reduced.*

- The text (p. 3) says the displayed examples include a narrow segment of "roughly 60–70 nm" and an ordinary one "near 100 nm". The figure has L5 at 105, L3 113, L4 121, L1 134 and the pore L2 158 nm.
- The Fig. 3 junctions are at 48-98 nm, although the Fig. 2 caption presents the same FWHM as the width used in subsequent analyses. The paper does not say whether film, scan settings or tip differ. All continuous segments in Fig. 2 would fail the "below 60 nm" and "60–80 nm" bands.
- No tip, pixel size, levelling or fit settings are given. The quoted errors are fit errors only. For depressions this shallow, tip shape [C-012] is likely to matter less than sampling, filtering and fitting. The Fig. 2d curves are Gaussian fits, not data (A-06).

A width may still order sites within one imaging set-up. A threshold in nanometres needs a fixed, stated imaging and fitting procedure. Resolution: settings, raw profiles for Figs. 2 and 3, repeat imaging of the same sites.

#### I-4: The correlation rests on five junctions of unstated width and origin (B-04)

Ic scales with junction cross-section, and no design width, film thickness, chip or batch is given for D1-D5. Rn varies by about 1.6 times, which neither establishes nor rules out equal areas. The paper states that the set is small; it does not address these confounds. Resolution: junction widths, chip identity and Jc for every junction patterned.

#### I-5: The benefit of selection is never tested (B-07, D-04, D-05)

No junction on a pore is measured, no device is placed without selection, and no asymmetry or yield figures are given. The claims that pores mark bad sites, that preselection reduces asymmetry and improves yield, and that this leads to uniform manufacturing are expectations. The five SQUIDs differ by about four times in flux noise at 1 kHz under AC bias, and, although the Methods place SQUID fabrication after AFM inspection, no site widths are given for them. Resolution: interleaved selected, random and pore sites of one design on one chip.

#### I-6: Transfer of the selected site into a device is not shown (D-03)

Fig. 2c shows a mark, but its 93 nm height range hides the roughly 1 nm boundary (A-07). No finished junction is imaged at a marked site and no overlay error is given.

#### I-7: The 40 fT/rtHz value is incompletely specified and the comparison is narrow (C-05, C-07)

S1 under AC bias is flat at about 7 uPhi0/rtHz above about 40 Hz (about 41 fT/rtHz) and rises to about 0.7 pT/rtHz at 10 Hz. Neither abstract nor text gives a frequency. From the figure's two axes:

A_eff = sqrt(S_Phi)/sqrt(S_B) = (17e-6 x 2.07e-15 Wb)/(1.0e-13 T) = 3.5e-7 m^2 = 0.35 mm^2.

This needs a large pickup structure; none is described (Fig. 1c shows a bare loop), nor is the calibration. The value itself is not anomalous: a magnetometer with an 8.6 x 9.2 mm pickup loop reaches 44 fT/rtHz at about 78 K [C-001], and 32 fT/rtHz with a 2 Hz 1/f corner was reported in 1998 [C-002]. A review gives magnetometer white noise as low as 10 fT/rtHz, increasing typically to 30 fT/rtHz at 1 Hz (abstract read) [C-007]. So S1 is comparable in white noise only. Of the other comparison references, three report 4.2 K devices [C-008, C-010, C-011] and one could not be read [C-019]. Resolution: geometry, measured effective area, bias scheme, shielding, spectra to 1 Hz.

## 4. Minor and cosmetic points

- A-05: the widths quoted on p. 3 (60-70, about 100 nm) do not match Fig. 2d (105-158 nm); the figure values should replace them.
- A-04: two positions do not show that width changes "continuously".
- A-06: Fig. 2d shows Gaussian fits, not the averaged profiles named in the caption.
- A-07: the boundary is not visible next to the mark in Fig. 2c.
- A-08: novelty of the selection-and-transfer step could not be judged.
- B-01: the lowest width is 48 nm, not about 40 nm.
- B-02: Fig. 3c Rn does not follow from Fig. 3a. An RSJ refit gives 0.50, 0.37, 0.50-0.52, 0.47, 0.53 ohm for D1-D5 against 0.48, 0.31, 0.45, 0.41, 0.49. For D2 at 199 uA the curve reads 72 uV; the plotted pair predicts 61 uV. The trend with width is unaffected.
- B-03: IcRn values inherit this; the decrease stands.
- B-06: the numerical screening bands are untested and do not fit the Fig. 2 widths; the paper calls them process-specific.
- C-01: differing transition widths are not quantified.
- C-06: no measurement links junctions J1-J3 to SQUIDs S1-S5; the text says the device-by-device correlation with width remains to be established, and the Conclusions do not use the link.
- C-04: AC bias does not lower the 10 Hz noise of S1 or S5, and raises the 1 kHz level of S5.
- Film material, thickness and bicrystal angle are never stated.
- A sentence on resistive tails (p. 5) cites earlier work without a reference.

## 6. References

Refs 16, 26, 31 and 32 support their use; ref 15 in part [C-003, C-002, C-009, C-001, C-004]. Refs 27, 28 and 30 are 4.2 K devices and support the comparison only in part. Ref 29 could not be read. Ref 25 concerns ac-bias electronics; the abstract of ref 24 concerns vortex noise and does not settle what it is cited for [C-005, C-006]. Ref 18 treats tunnel junctions and ref 19 flux focusing, each supporting the Ic(B) reading in part [C-017, C-018]; ref 19 has a published correction. No retraction was found on any of the 32 records.

## 7. Methods

AFM metrology lacks settings and raw profiles. There is no sample table and no control. The I-V data are clean enough to check, which shows Ic consistent and Rn low by 5-18%. Noise spectra are shown in full, but nothing lets a reader check the field scale. No overlay accuracy is reported. Data and code are on request only.

## 8. What would settle the open questions

Smallest set for the Critical issue (I-1):

1. One chip with junctions and SQUIDs of one design at AFM-selected, random and pore sites, with all devices reported.
2. The fabrication history behind "optimization": rounds, changes, results.

Then:

3. Widths, raw profiles and tip details for Figs. 2 and 3, with repeatability.
4. SQUID and pickup geometry, measured effective area, spectra to 1 Hz.
5. Overlay images of finished junctions on the pre-patterning map.
6. The Rn extraction procedure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: AFM maps, measures, rejects and marks | established |
| A-02: heterogeneity along boundaries | established |
| B-04: narrower gives larger Ic and IcRn | established in part |
| B-05: width is a practical metric | established in part |
| C-05: 40 fT/rtHz | established in part |
| D-01: iterative optimization improves performance | not established |
| D-02: refinement yields high-quality junctions and low-noise SQUIDs | established in part |
| D-03: selected regions transferred into fabrication | established in part |
| D-05: route to scalable, uniform manufacturing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Workflow steps | 1 | Supported | none | Medium |
| A-02 | Heterogeneity | 1 | Supported | none | High |
| A-03 | Pore profile broader | 1 | Supported | none | High |
| A-04 | Width changes continuously | 1 | Partially Supported | Minor | High |
| A-05 | Widths of displayed examples | 1 | Contradicted | Minor | High |
| A-06 | Fig. 2d shows averaged profiles | 1 | Contradicted | Minor | High |
| A-07 | Mark beside boundary | 1 | Partially Supported | Minor | High |
| A-08 | Gap in earlier work | 2 | Cannot Evaluate | Minor | Low |
| A-09 | Earlier morphology studies | 1 | Supported | none | Medium |
| B-01 | Width and Ic range | 2 | Partially Supported | Minor | High |
| B-02 | Rn range | 1 | Contradicted | Minor | High |
| B-03 | IcRn range | 2 | Partially Supported | Minor | High |
| B-04 | Narrower gives larger Ic, IcRn | 2 | Partially Supported | Major | Medium |
| B-05 | Width as metric | 2 | Partially Supported | Major | Medium |
| B-06 | Screening bands | 2 | Partially Supported | Minor | Medium |
| B-07 | Pores mark bad sites | 2 | Unsupported | Major | High |
| B-08 | Limits of five devices | 1 | Supported | none | High |
| C-01 | R(T) widths and tails | 1 | Partially Supported | Minor | Medium |
| C-02 | Ic(B) heterogeneity | 1 | Supported | none | Medium |
| C-03 | DC excess noise | 1 | Supported | none | High |
| C-04 | AC bias effect | 1 | Partially Supported | Minor | High |
| C-05 | 40 fT/rtHz | 2 | Partially Supported | Major | Medium |
| C-06 | Junction-SQUID link | 2 | Unsupported | Minor | High |
| C-07 | Competitive noise | 2 | Partially Supported | Major | High |
| D-01 | Iterative optimization | 2 | Unsupported | Critical | High |
| D-02 | Refinement yields quality | 2 | Partially Supported | Major | High |
| D-03 | Selection and transfer | 2 | Partially Supported | Major | High |
| D-04 | Asymmetry and yield | 2 | Unsupported | Major | High |
| D-05 | Scalable uniform route | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ruffieux 2020 | full_text (arXiv) | confirmed |
| C-002 | Beyer 1998 | abstract | confirmed |
| C-003 | Wu 2006 | abstract | confirmed |
| C-004 | Yu 1999 | abstract | confirmed |
| C-005 | Dantsker 1996 | abstract | confirmed |
| C-006 | Oukhanski 2003 | abstract | confirmed |
| C-007 | Koelle 1999 | abstract | corrected |
| C-008 | Nagel 2011 | full_text (arXiv) | confirmed |
| C-009 | Trabaldo 2019 | full_text (arXiv) | confirmed |
| C-010 | Schwarz 2013 | abstract | confirmed |
| C-011 | Lin 2020 | full_text (arXiv) | confirmed |
| C-012 | Villarrubia 1997 | abstract | corrected |
| C-013 | Hilgenkamp and Mannhart 2002 | abstract | removed |
| C-016 | Ayache 1998 | abstract | confirmed |
| C-017 | Dynes and Fulton 1971 | abstract | confirmed |
| C-018 | Rosenthal 1991 | abstract | confirmed |
| C-019 | Xu 2023 | metadata | unverified |
| C-020 | Carmody 2000 | abstract | confirmed |

## Appendix C: Limits of this review

- Values read from figures carry the reading uncertainties given in the extraction; the I-V digitization is from the embedded raster (about 1%). The noise values are read by eye (about 15%).
- Most cited works were read as abstracts only; refs 15, 16 and 26 may contain details not seen. Refs 27, 30, 31 and 32 were read as arXiv preprints.
- Ref 29 was not read. A citation of Hilgenkamp and Mannhart (C-013) for a checklist item was removed in verification.
- The correction to ref 19 was not read.
- Raw data and code are not available. No supplementary material exists.
- The search for earlier AFM-based site selection was a brief web search, not systematic.
