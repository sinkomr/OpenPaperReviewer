# Review of "Magnetic-field-induced detwinning of orientational domains in altermagnet α-MnTe: A single-crystal neutron diffraction study"

| | |
|---|---|
| Paper | arXiv:2610.13444, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that an in-plane field of about 2 T along [−1,1,0] aligns the antiferromagnetic orientation in bulk α-MnTe, with moments along [1,1,0], and describes a low-temperature anomaly. The alignment result holds: the intensity changes are large, follow the expected symmetry, and a structure-factor check made for this review reproduces the changes of the purely magnetic reflections. The weak part is the low-temperature anomaly. The d-spacing step rests on one reflection in one run and sample displacement is not excluded. The piezomagnetic origin offered as one possibility cannot produce a lattice change at zero field. The quoted moment error also leaves out systematic effects.

**In plain language.** MnTe is a magnet whose tiny atomic magnets cancel overall but can line up along three equivalent directions in different patches. The paper shows that a moderate magnetic field makes nearly all patches choose the same direction, and this is convincing. It also reports an odd change near 60–90 K; the data do not yet show that this is a real property of the material, and one proposed explanation does not work.

## 2. What the paper establishes

- A field along [−1,1,0] produces one dominant orientation, saturating by about 2 T (B-01, B-02).
- At 2 K and 2 T the field-perpendicular axis [1,1,0] fits far better than [−1,1,0] (C-01, C-05), with a population compatible with nearly complete alignment (C-03).
- The zero-field data are compatible with balanced domains and cannot fix the axis (C-04).
- Antiphase domains are not resolved, as the paper says (E-05); the control is useful for in-field experiments (E-06).
- The crystal is of good quality (A-02), the Néel temperature agrees between methods (D-01), and MnTe2 is not the source of the anomaly (D-08).
- Low-field magnetization independently indicates reorientation below about 1.5 T (A-04), and the small anisotropy inferred is consistent with other work (E-04).
- Raw rocking scans are shown for the key effects, which made several checks here possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The low-temperature anomaly is not yet shown to be an intrinsic event confined to 60–88 K (D-03, D-05, D-09)

- The FCC drop of (0,0,1) lies between about 73 and 61 K. But FCW lies about 15–17 % below FCC at 100, 140 and 240 K (Fig. 5a), which the text does not discuss.
- The d step uses one reflection and one run. The paper's use of the detector angle removes a crystal rotation as a cause, but not a displacement. The rocking centre shifts about 0.06–0.1° in the same scans, so the crystal also moved or tilted there.
- "Intrinsic" is argued from excluding MnTe2. The flat (1,1,0) reflection (Fig. 5b) argues against a plain scale artefact, not against movement or extinction changes.

What would resolve it: repeated cycles, and several d-spacings through 61 K with the orientation re-determined.

#### I-2: The moment uncertainty leaves out systematic effects (C-02)

4.62(8) µB comes from a refinement with no extinction correction mentioned and all displacement parameters fixed to zero. Table II implies that (0,0,1) intensity should fall by a factor 1.37 from 2 to 200 K; the FCC data in Fig. 5a fall by about 1.08, while the sparse FCW data agree with Table II. The branches agree at low temperature, so this questions reproducibility at higher temperature more than the 2 K value. A moment near 4.6 µB is plausible; its precision is not established. What would resolve it: refinement with extinction, tied to the same datasets as Fig. 5a.

## 4. Minor and cosmetic points

- Reversal (B-03): recovery at zero field and the −2 T value of (1,1,1) hold. The other three reflections differ at −2 T (230 K) from +2 T (2 K) by 5–16 points (Fig. 3c); the +2 T, 230 K data are not shown.
- The piezomagnetic explanation (D-06) is contradicted: it gives no strain at zero field [C-004], and the measured magnetostriction of about 30 ppm [C-005] is about 75 times smaller than the step. The paper offers it only as a possibility and leaves the origin open.
- MnTe2 fraction: 0.5 wt% in the text, below 0.05 % in the Fig. 2 caption (A-01).
- The H∥c ZFC/FCC curves keep diverging below the quoted 82.5–106.5 K window, down to 2 K (A-03).
- (−1,1,−2) has no magnetic intensity yet changes by +15 %; (−1,1,−1) is missing from the "most strongly affected" list; "(2,−1,−1)" is a wrong label (B-04).
- The percentages quoted for the four reflections are 6 T readings.
- "Strictly" in the basal plane means only below about 0.2 µB along c, far above the known weak moment of about 10⁻⁵ µB (C-07).
- β = 0.25732(45) is an effective value from one window; its difference from 0.317 is not established (D-02).
- The c-field-component and extinction idea has no data (D-07).
- Direction notation: earlier work points to a*, perpendicular to an Mn–Mn bond, not the [1,0,0] lattice direction the text names (E-02).
- The 90° magnetization-axis rotation is a low-field effect (E-03).
- The dM/dH axis unit should be per Oe.

## 6. References

[1] [C-001] and [2] [C-002] support the easy-axis family and moment range but not the [1,0,0] statement. [26] [C-003] supports the 83 K anomaly and magnetoelastic reading. [34] [C-004] supports piezomagnetism under stress and field, not a zero-field lattice step. [50] [C-006] supports the µSR sentence. [8] [C-005] supports field-driven domain effects and gives the strain scale. A relevant uncited study reports large spontaneous magnetostriction in MnTe [C-008].

## 7. Methods

Domain modelling is well designed and reproducible in outline (Topic 1). Extinction and error treatment are missing (Topic 2). The temperature study lacks repeats and a reference for the d-spacing (Topic 3). Characterization is sound apart from inconsistencies (Topic 4). Intensities and refinement inputs are not available (Topic 5).

## 8. What would settle the open questions

No Critical findings; the first three items address the Major ones.

1. Several d-spacings and orientation matrices on both sides of 61 K, repeated.
2. Extinction-corrected refinements at 2 and 200 K with their (0,0,1) intensities.
3. Repeat FCC/FCW with reference reflections.
4. +2 T and −2 T intensities at 230 K.
5. A fitted moment angle with error, and a full intensity table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field gives a common orientation | established |
| B-02: saturation near 2 T | established |
| C-01: M along [1,1,0] | established |
| C-02: moment 4.62(8) µB | established in part |
| C-03: populations, nearly complete alignment | established |
| D-03: anomaly in 60–88 K | established in part |
| E-05: not a single-domain state | established |
| E-06: practical complement for domain control | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MnTe2 0.5 wt% | 1 | Partially Supported | Minor | High |
| A-02 | Crystal quality | 1 | Supported |  | High |
| A-03 | c-axis splitting window | 1 | Partially Supported | Minor | High |
| A-04 | Low-field nonlinearity | 1 | Supported |  | High |
| B-01 | Common orientation | 2 | Supported |  | High |
| B-02 | Saturation 2 T | 1 | Supported |  | High |
| B-03 | Same state at −2 T | 2 | Partially Supported | Minor | Medium |
| B-04 | Equivalent reflections | 1 | Partially Supported | Minor | High |
| C-01 | M along [1,1,0] | 2 | Supported |  | Medium |
| C-02 | Moment 4.62(8) | 1 | Partially Supported | Major | Medium |
| C-03 | Populations | 2 | Supported |  | Medium |
| C-04 | Balanced zero field | 1 | Supported |  | High |
| C-05 | [−1,1,0] rejected | 1 | Supported |  | High |
| C-06 | Moment in literature range | 1 | Supported |  | Medium |
| C-07 | Strictly in plane | 1 | Partially Supported | Minor | Medium |
| D-01 | TN | 1 | Supported |  | Medium |
| D-02 | Exponent β | 2 | Partially Supported | Minor | Medium |
| D-03 | Anomaly 60–88 K | 2 | Partially Supported | Major | High |
| D-04 | Not reversible | 1 | Supported |  | Medium |
| D-05 | d step | 2 | Partially Supported | Major | Medium |
| D-06 | Piezomagnetic origin | 3 | Contradicted | Minor | High |
| D-07 | c-component explanation | 2 | Unsupported | Minor | Medium |
| D-08 | MnTe2 irrelevant | 1 | Supported |  | High |
| D-09 | Anomaly intrinsic | 2 | Unsupported | Major | Medium |
| E-01 | µSR axis | 1 | Supported |  | High |
| E-02 | [1,0,0] assumed | 1 | Contradicted | Minor | Medium |
| E-03 | 90° rotation | 1 | Partially Supported | Minor | High |
| E-04 | Small barrier | 1 | Supported |  | Medium |
| E-05 | Not single domain | 1 | Supported |  | High |
| E-06 | Practical complement | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kriegner 2017 | full_text | corrected |
| C-002 | Liu, strain AHE | full_text | confirmed |
| C-003 | Efrem D'Sa 2005 | full_text | corrected |
| C-004 | Aoyama and Ohgushi 2024 | full_text | confirmed |
| C-005 | Duan 2026 | full_text | confirmed |
| C-006 | Hicken 2025 | full_text | confirmed |
| C-007 | Mazin 2023 | full_text | confirmed |
| C-008 | Baral et al. | full_text | confirmed |
| C-009 | Orlova 2025 | full_text | confirmed |
| C-010 | Liu, polarized neutrons | full_text | confirmed |
| C-011 | Huynh 2026 | full_text | confirmed |
| C-012 | Weber 2026 | full_text | confirmed |
| C-013 | Povarov 2026 | full_text | confirmed |
| C-014 | Yumnam 2024 | abstract | unverified |
| C-015 | Burlet 1997 | abstract | unverified |
| C-016 | Neutron scattering lengths and Mn2+ form factor tables | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists and the intensity lists are not available; refinements were not repeated.
- Plot values were read from rendered figures (about ±2 % in Fig. 3c, ±60 counts in Fig. 5a).
- The structure-factor check uses point moments, one form factor, no extinction, and constants recalled and not checked [C-016].
- The β value in [C-014] and the MnTe2 transition temperature in [C-015] were not verified; Kunitomi (ref. 25) was not opened.
- Preprint copies were read for several published references.
