# Review of "AFM metrology for 3D high aspect ratio semiconductor structures"

| | |
|---|---|
| Paper | arXiv:2611.34507v1 (related DOI 10.1117/12.3054048) |
| Notices on the paper | none found on the arXiv listing; the publisher page was not reached |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper shows AFM topography of GAAFET-type structures about 300 nm deep and extracts gate heights and depth-resolved gate widths (CD) after removing tip broadening. The images and cross-sections establish that individual lines and spaces are resolved and that the tip reaches floors at the expected depth. The lateral CD values are not validated: only a representative probe is shown, and the tip shape used for correction, the algorithm and a reference measurement are not given, while the tip correction (about 6 nm) is several times the regional differences reported. The statistics come from one imaged region, with a single dummy gate line in the height analysis.

**In plain language.** A very fine needle can reach the bottom of these deep, narrow trenches and trace their shape. The depth looks sensible. The widths depend on a software correction for the needle's own size that the paper does not check against another method. The numbers come from a very small patch.

## 2. What the paper establishes

- Line and space profiles are resolved on and between the nanosheets (D-01).
- Trench floors are reached near 300 nm in two cross-section directions (B-03).
- Gate heights agree between device and dummy lines: about 302 nm off the nanosheets and 206 nm on them (B-04, B-06).
- Reconstructed gate width grows strongly with depth in every region, from about 18 to 53 nm (C-01); gate-only lines are about 1.5-2.3 nm wider near the top in the plotted means (C-02); the largest plotted pairwise difference is 1.24 nm (C-04).
- Raw and corrected profiles are shown side by side (Fig. 2), which lets a reader see the size of the correction.
- Background statements on scaling, process control and AFM being non-destructive stand (A-01, A-02, A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Lateral accuracy is not established (B-02, A-07, D-03)

The Fig. 2 caption says "Accurate lateral dimensions are obtained" by deconvolution. Fig. 1 shows a representative probe, but the paper gives no reference measurement, no statement of the tip shape used in deconvolution, no algorithm and no wear check. Reconstruction needs a tip model and cannot recover what the tip did not touch ([Villarrubia 1997](https://pmc.ncbi.nlm.nih.gov/articles/PMC4882144/), C-001). With a correct model the reconstructed surface contains the true one, so gate widths are upper bounds.

Read from Fig. 2 (+-1 nm), the correction widens the trench by 5.5-7 nm. That is about the representative probe's width near its apex, which is what a sound correction would give where walls are touched near the apex. Deeper down the case is less clear. The probe of Fig. 1 (+-3 nm, assuming the one used is like it) has a flank half-angle near 1.5 degrees, against gate sidewalls of 1.6-2.0 degrees from vertical, and with its apex at the floor it fills the corrected trench to within reading error up to about 200 nm above the floor. **Hypothesis:** part of the deep sidewall slope is the probe's own flank, so the true trench is wider (the gate narrower) there than plotted; a TEM section or a markedly sharper probe showing the same walls would falsify it. This is not a demonstration that the CDs are wrong. The growth of CD over the top 60 nm does not depend on it. Differences between regions partly cancel, but tip-limited regions could also agree because one tip sets them all.

What would resolve it: TEM or calibrated CD-AFM at several depths on the same structures, plus the tip shape measured before and after scanning. Agreement within a stated uncertainty would confirm the claim.

#### I-2: The statistics are from one imaged region (D-02)

Means and sigmas are given for ten line segments of one imaged area, without sample counts, repeat scans or other fields or dies; Fig. 5 shows a single dummy gate line. The on-NS points at -220 nm in Fig. 6d, below the 206 nm nanosheet top, are not explained. The data support descriptive statistics of this field, not a comprehensive evaluation.

What would resolve it: counts behind each value, repeat scans, and per-line CD and CDU over several fields and dies.

## 4. Minor and cosmetic points

- A-03: "rapid and reliable" comes with no scan time or repeatability. It is introductory framing that no conclusion uses.
- C-05: device CDU exceeds dummy CDU at every depth, but typically by about 1.25-1.6 nm (read from Fig. 6d; 0.5 nm at the top, up to 3.5 nm deeper), not "roughly 2 nm". Fig. 5 shows four device lines and one dummy line. **Hypothesis:** if the device lines are pooled, a spread of about 2.8 nm in their mean widths would produce a 1.4 nm gap; this is falsified if each device line alone shows a CDU near 3.7 nm.
- B-05: the gate-only height is 302.1 +- 1.2 nm in the text and +- 1.6 nm in Fig. 5 (Contradicted).
- B-01: deconvolution reduces tip effects where the tip touched; it does not in general remove them.
- C-03: "all regions" differences within about 1 nm leaves out gate-only, which differs by 1.5-2.3 nm near the top.
- A-04: the limits stated for electron-beam metrology have no citation or numbers.
- A-11: the process-monitoring and reliability benefit is asserted without evidence.
- A-06, A-08, A-09, A-10: instrument features (straight Z motion, throughput, noise, scanner performance) cannot be evaluated from what is shown or could be opened.
- Sigma is not defined as roughness, line-to-line spread or repeatability; X, Y, Z calibration is not described.

## 6. References

[1] (Sadeghian et al., read as [arXiv:1611.06582](https://arxiv.org/abs/1611.06582)) supports a four-unit parallel AFM proof of principle, not the present system's performance. [2] (Herfst et al.) and [3] (patent WO2023121463) could not be read; the claims that rest on them are marked Cannot Evaluate.

## 7. Methods

A force-distance curve per pixel with high-aspect-ratio probes is suited to deep trenches, and raw data are shown beside corrected data. Missing: acquisition settings and height definition; tip characterization and deconvolution details; sample counts and repeatability; calibration and an uncertainty budget; data or code availability.

## 8. What would settle the open questions

1. TEM or CD-AFM cross-sections of the same structures, compared with depth and CD at several depths (most decisive).
2. The tip shape used, measured before and after the scan, with unreachable pixels marked.
3. Repeat load-scan cycles for repeatability and time per field.
4. Per-line CD and CDU with counts, over several dummy lines, fields and dies.
5. A corrected gate-only sigma and a definition of sigma.

There are no Critical findings; items 1 and 2 would address the lateral-accuracy finding (I-1).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: individual line and space profiles clearly resolved | established |
| D-02: comprehensive statistical evaluation of CDs | established in part |
| D-03: full depth and lateral CD captured | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | architectural scaling | 1 | Supported |  | Medium |
| A-02 | complexity demands process control | 1 | Supported |  | Medium |
| A-03 | AFM is rapid, reliable and statistically robust | 2 | Unsupported | Minor | Medium |
| A-04 | limits of electron-beam metrology | 1 | Unsupported | Minor | Low |
| A-05 | AFM is non-destructive with in-line potential | 1 | Supported |  | Medium |
| A-06 | FFTP gives nearly straight Z motion | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | probes and FFTP ensure accurate top and bottom profiling | 2 | Partially Supported | Major | Medium |
| A-08 | 300 mm handling and tens of wafers per hour | 2 | Cannot Evaluate | Minor | Medium |
| A-09 | charge robustness and low noise | 1 | Cannot Evaluate | Minor | Medium |
| A-10 | high-bandwidth Z-scanners | 1 | Cannot Evaluate | Minor | Medium |
| A-11 | significantly enhances monitoring and ensures reliability | 2 | Unsupported | Minor | High |
| B-01 | deconvolution removes the tip impact | 1 | Partially Supported | Minor | High |
| B-02 | deconvolved lateral dimensions are accurate | 2 | Unsupported | Major | High |
| B-03 | trench depth of 300 nm reached | 2 | Supported |  | Medium |
| B-04 | gate heights, device and dummy | 2 | Supported |  | Medium |
| B-05 | gate-only height uncertainty | 1 | Contradicted | Minor | High |
| B-06 | height from gate top to nanosheet top | 2 | Supported |  | Medium |
| C-01 | gate CD grows with depth | 1 | Supported |  | Medium |
| C-02 | gate-only CD slightly larger at shallow depths | 2 | Supported |  | Medium |
| C-03 | CD differences small in all regions | 2 | Partially Supported | Minor | Medium |
| C-04 | largest difference 1.24 nm | 2 | Supported |  | Medium |
| C-05 | device CDU about 2 nm above dummy | 2 | Partially Supported | Minor | Medium |
| D-01 | line and space profiles clearly resolved | 2 | Supported |  | Medium |
| D-02 | comprehensive statistical evaluation | 2 | Partially Supported | Major | Medium |
| D-03 | full depth and lateral CD captured | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Villarrubia, J. Res. NIST 102, 425 (1997) | full_text | confirmed |
| C-002 | Sadeghian et al. (2017), read as arXiv:1611.06582v1 | full_text | confirmed |
| C-003 | Herfst et al., Rev. Sci. Instrum. 86, 113703 (2015) | metadata | unverified |
| C-004 | WO2023121463 | none | unverified |
| C-005 | Published SPIE version of the paper | metadata | unverified |

No Critical or Major finding rests on C-003, C-004 or C-005. The Cannot Evaluate verdicts on A-06 and A-10 reflect that C-004 and C-003 could not be opened.

## Appendix C: Limits of this review

- References [2] and [3] and the published SPIE version were not reached (hosts blocked by the network policy); publisher notices were not checked.
- [1] was read as a preprint.
- No data, tip model or code was available. No supplementary material exists or is referred to.
- Plot and SEM readings carry the reading uncertainties stated; the tip-geometry estimate uses a representative probe image, not the probe used.
