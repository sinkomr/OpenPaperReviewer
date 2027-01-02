# Review of "Bridging Precision and Scalability in Van der Waals Assembly Engineering via Lens-Enhanced Optical Transfer"

| | |
|---|---|
| Paper | arXiv:2612.08347, version v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of doi:10.1002/smtd.202600011) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The arXiv listing gives a journal version (Small Methods, doi:10.1002/smtd.202600011) that could not be opened; findings apply to arXiv v1.

## 1. Summary

The paper mounts a 3 mm N-BK7 half-ball lens under a glass slide, covers it with PDMS, and uses it to view and transfer 2D flakes. The images show that this stamp can assemble a multi-flake stack and place flakes on electrodes, etched structures and a pillar array. The central performance claims are not established. The 34% resolution gain is calculated from NA_eff = n·NA, which belongs to a solid immersion lens in contact with the sample; here the curved face, not the flat face, is toward the flakes (Fig. 1a), and no resolution was measured. The success rates come with no trial counts or data, and the "10 µm placement accuracy" is a spacing between flakes.

**In plain language.** The authors put a small glass dome inside a soft rubber stamp so they can see and move very thin flakes. The pictures show that the stamp can move flakes. They do not show that it makes the microscope sharper by the stated amount, how often it succeeds, or how accurately it places a flake.

## 2. What the paper establishes

- The PDMS route is described without any heating step (B-02).
- A stack of several flakes was assembled on patterned electrodes, shown as an image sequence (C-01).
- Two h-BN flakes were placed one after the other on an etched substrate (C-08).
- The dry PDMS route avoids the solvent step, and its contamination risk, of polycarbonate transfer (C-05).
- In narrower form: selective placement in the examples shown (B-05); gaps of order 10 µm between some neighbouring flakes (B-06, B-07); transfers on three substrate types (C-07); one wrinkled flake after lateral motion (C-03); an encapsulated MoS2 stack on pillars made without solvents, emitting light (C-04, C-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The resolution gain and the resolved trade-off are not shown (A-01, A-02, A-03, A-04, A-07)

The 34% is 1 − 1/n from Eqs. 1-8, not a measurement. The factor n applies to a hemispherical solid immersion lens in contact with the sample [C-001]. In Fig. 1a and Sec. 4.1 the flat face is on the slide and the curved face points at the flakes. A paraxial estimate (methods, Topic 1) gives magnification m = 1/(1 − (n−1)s/R) for flakes a distance s below the stamp: 1.00 at contact, 1.52 only near s = 0.99 mm, with the NA scaling as m. So there is a gain at some heights, but it is not a fixed n and it vanishes at contact. No aberration is measured, the Fig. 1b lens image is sharp only near its centre, and the two Fig. 1b scale bars give different widths for the same electrode line (25-28 µm against 34-40 µm, reviewer reading). No dome stamp is compared, so the statement that a trade-off has been resolved has no measured side. A resolution target imaged with and without the lens-stamp at contact and at alignment height would settle this.

#### I-2: The success rate has no data (B-01)

"> 95% at 6 µm s−1" (p. 6) has no attempt count, success criterion or speed comparison. Even with no failures, at least 59 independent attempts would be needed to support it at 95% confidence. A trial table would settle it.

#### I-3: Scalable or industrial production is not demonstrated (D-01)

The work shows single devices assembled flake by flake. A motorized stage is mentioned; no automation, throughput, area or yield data are given.

### 3.2 Major

#### I-4: Rates and thresholds given without trials (B-03, B-04)

The ">98%" pick-up efficiency with lateral motion and the ≥10 µm isolation threshold have no counts, images or controls.

#### I-5: Placement and selectivity are narrower than stated (B-05, B-06)

Figs. 4e-g show gaps between neighbouring flakes (about 26 µm, 3-10 µm and 8-15 µm, reviewer reading), not offsets from intended positions; p. 7 says it was the minimum separation without overlap that was examined. Extra fragments appear in Figs. 3c and 4b. A published PDMS micro-stamper study reports 0.7 µm accuracy over 80 flakes per stamper [C-007]. Offsets from fiducial targets over many transfers would settle it.

#### I-6: PDMS cleanliness (C-04, D-02)

The paper calls PDMS stamps contamination-free, citing ref. [14]. That work reports substantial PDMS residue on transferred MoS2, including in transfers without heat, and reduces it by UV-ozone pre-treatment followed by annealing [C-004]. No such treatment is described here, and no AFM or spectroscopy of the surfaces is shown. The absence of solvents does remove the solvent-related risk the paper names (C-05).

#### I-7: Wrinkle control and universality rest on single examples (C-03, C-07)

One flake shows wrinkles; direction, repeatability and strain are not tested. Each substrate type has one or a few examples.

## 4. Minor and cosmetic points

- The 76× figure and working-distance argument are not backed by a 50× image (A-05).
- The ray drawings give no program, dimensions or efficiency (A-06).
- Table 1 dispersion values are in units of 10^-6 nm^-1, not nm^-1; no criterion for "best balance" (A-08).
- PDMS-dome chromatic degradation is asserted without evidence (A-09).
- The 10 µm figure is not shown for the 36 nm electrode (B-07).
- The ~20 µm separation attributed to ref. [40] could not be checked: it is not in the text of the arXiv version (B-08).
- The motorized-stage video was not available (B-09).
- h-BN minimizing wrinkles (C-02) and PVC-on-lens transfers (C-09) are asserted without data.
- PL "preserved" has no before-transfer comparison (C-06).
- Refs. [13] and [14] do not show that heating creates residue (D-03); [13] was read only as an abstract.
- The Fig. 4 caption labels panel (a) as "(c)".

## 6. References

[12] supports the contact-size figure (abstract). [14] contradicts the "contamination-free" use. [17] and [21] support a gain of up to n for solid-immersion arrangements, not for the geometry shown (abstracts). [13] and [40] could not be judged: the first was read only as an abstract, the second only as a preprint. Lens-shaped stamps for pinpoint pick-up [C-008] and the lensing of PDMS domes [C-009] are earlier work that is not cited. [15] and [19] could not be opened.

## 7. Methods

The optics rests on a formula for a different geometry. The transfer protocol omits PDMS grade, thickness and treatment. Rates and placement have no statistics. Cleanliness, layer number and strain are not characterized. Data are available on request. The assembly images are clear records of what was built.

## 8. What would settle the open questions

1. (Critical) Magnification and resolution on a calibrated target, with and without the lens, against stamp height.
2. (Critical) Attempt and success counts against release speed, with criteria.
3. (Critical) An automated run with throughput and yield, or removal of the scalability claim.
4. Offsets from fiducials over many transfers.
5. The same tests with a plain PDMS dome.
6. AFM of transferred surfaces; spectra before and after transfer.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 34% resolution improvement | not established |
| A-02: trade-off resolved | not established |
| B-01: > 95% success at 6 µm/s | not established |
| B-02: room-temperature PDMS method | established |
| B-05: selective pickup removes non-target material | established in part |
| B-06: 10 µm placement accuracy | established in part |
| C-07: universal compatibility | established in part |
| D-01: scalable production platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 34% resolution improvement | 2 | Unsupported | Critical | High |
| A-02 | Trade-off resolved | 3 | Unsupported | Critical | High |
| A-03 | Magnification by n | 1 | Unsupported | Major | Medium |
| A-04 | NA_eff = n·NA for this geometry | 1 | Contradicted | Major | High |
| A-05 | Effective 76× with long working distance | 1 | Unsupported | Minor | Medium |
| A-06 | Ray tracing shows better collection | 1 | Partially Supported | Minor | Medium |
| A-07 | Aberration reduction | 2 | Unsupported | Major | Medium |
| A-08 | N-BK7 best balance | 1 | Partially Supported | Minor | High |
| A-09 | Domes degrade resolution | 1 | Unsupported | Minor | Medium |
| B-01 | Over 95% success at 6 µm/s | 2 | Unsupported | Critical | High |
| B-02 | Room-temperature process | 1 | Supported | none | Medium |
| B-03 | Lateral motion raises pick-up above 98% | 2 | Unsupported | Major | High |
| B-04 | Single-flake isolation at ≥10 µm | 2 | Unsupported | Major | High |
| B-05 | Selective pick-up removes non-target material | 2 | Partially Supported | Major | Medium |
| B-06 | Placement accuracy 10 µm | 2 | Partially Supported | Major | High |
| B-07 | Independent of electrode thickness | 1 | Partially Supported | Minor | High |
| B-08 | Smaller than the ~20 µm of ref. 40 | 2 | Cannot Evaluate | Minor | Medium |
| B-09 | Motorized staging | 1 | Cannot Evaluate | Minor | High |
| C-01 | Six-layer gated stack fabricated | 1 | Supported | none | Medium |
| C-02 | h-BN pick-up minimizes wrinkles | 1 | Unsupported | Minor | High |
| C-03 | Deterministic wrinkle formation | 2 | Partially Supported | Major | Medium |
| C-04 | Encapsulated MoS2 on pillars without chemicals | 2 | Partially Supported | Major | High |
| C-05 | No contamination risk | 2 | Supported | none | Medium |
| C-06 | PL preserved | 1 | Partially Supported | Minor | High |
| C-07 | Universal compatibility | 2 | Partially Supported | Major | High |
| C-08 | Etched-substrate transfers | 1 | Supported | none | High |
| C-09 | PVC stamp on the lens | 1 | Unsupported | Minor | High |
| D-01 | Scalable industrial platform | 3 | Unsupported | Critical | High |
| D-02 | PDMS stamps are contamination-free | 2 | Contradicted | Major | High |
| D-03 | Heating introduces residue | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | SIL design preprint, arXiv:1905.13027 | full_text | confirmed |
| C-002 | Mansfield and Kino 1990 | abstract | confirmed |
| C-003 | Mansfield et al. 1993 | abstract | corrected |
| C-004 | Jain et al. 2018 | full_text | confirmed |
| C-005 | Liu et al. 2020 | abstract | confirmed |
| C-006 | Wakafuji et al. 2020 | abstract | confirmed |
| C-007 | Patil et al. 2022 | full_text | confirmed |
| C-008 | Toyoda et al., arXiv:1904.13047 | full_text | confirmed |
| C-009 | Dome-stamp preprint, arXiv:1908.01857 | full_text | confirmed |
| C-010 | Ref. [15], supplier page for the half-ball lens | none | unverified |
| C-011 | Ref. [19], objective specification page | none | unverified |
| C-012 | Ref. [6], Zhao et al. 2025 | none | removed |
| C-013 | Ref. [7], Masubuchi et al. 2020 | none | removed |

## Appendix C: Limits of this review

- The published journal version and its supplementary material, including the video, were not opened.
- Refs. [13], [17], [21] and [12] were read as abstracts; [14] and [40] as arXiv preprints.
- Supplier pages ([15] [C-010], [19] [C-011]) were blocked, so lens data and objective specifications are as the paper states them and remain unverified.
- Image measurements were made on figure images resampled in the PDF; they carry uncertainties of a few pixels.
- The optics estimate is paraxial and ignores aberrations; the working heights used by the authors are not stated.
- No raw data were available.
