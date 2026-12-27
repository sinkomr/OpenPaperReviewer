# Review of "In-plane magnetic field control of anomalous Hall response enabled by magnetic anisotropy engineering"

| | |
|---|---|
| Paper | arXiv:2609.11017v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Hall and longitudinal resistivity of a [Tb/Co]×5 Hall bar and argues that a slightly tilted anisotropy axis lets a nominally in-plane field control the anomalous Hall signal. The temperature-driven loss of perpendicular anisotropy is well shown, and the in-plane data decompose cleanly into a two-fold planar Hall term and a one-fold term. The tilt origin of the one-fold term is not established: a field-angle error of a few degrees would give a signal of this size and no measurement excludes it. At both temperatures the paper's polar sweep also disagrees with its in-plane sweep where the two should share a field. The model uses a magnetization that was not measured on this film, about three times that of a nominally similar film measured earlier.

**In plain language.** The authors turn a magnet's field around within the plane of a thin film and see a voltage that flips sign. They say a built-in slant of the film's preferred magnetic direction causes this. It might, but a slightly crooked measurement setup would look much the same, and some of the paper's own curves do not agree with each other.

## 2. What the paper establishes

- Out-of-plane loops change from square (120–220 K) to nearly linear (280–300 K), a reorientation of the effective anisotropy (B-01, B-07).
- Polar sweeps show the magnetization does not follow the field, with no planar Hall term in that geometry (C-01, C-03, C-05, C-06).
- In-plane sweeps show AMR in ρxx and, in ρxy, a two-fold term that matches the planar Hall effect expected from that AMR plus a one-fold term of anomalous Hall size (D-01, D-06). This internal agreement is a good check.
- Loop polarity is unchanged, consistent with a Co-dominated film (A-04).

## 3. Main problems

No finding is Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Tilt origin not separated from field misalignment (E-03, D-07)

From the polar sweeps, ρxy changes near 90° by about 0.022 µΩcm per degree (280 K) and 0.095 µΩcm per degree (190 K). The in-plane one-fold amplitudes, 0.089 and 0.57 µΩcm, therefore correspond to roughly 4° and 6° (±2°) of out-of-plane field angle (this review's calculation), compatible with one misalignment at both temperatures. No alignment calibration or bound is given, and the model agreement cannot settle it, since its angles were chosen to fit. In favour of a tilt, the ratio of the signals between temperatures (6.4) is nearer the model's (about 7) than the slope ratio (about 4) that misalignment alone would give, and earlier films of this family were fitted with a similar tilt [C-001]. Neither is decisive. A field-magnitude series and a remount would decide.

#### I-2: The two rotation geometries do not agree, and the polar model curve misses the data where they meet (E-02)

θH = ±90° and φH = 0°/180° are nominally the same field. The polar sweep gives ρxy of about ±0.03 µΩcm at 280 K and +0.16/−0.13 at 190 K; the in-plane sweep gives ±0.09 and ±0.55, and the dashed polar model follows the latter (±0.09, ±0.5; Figs. 2c,d, 3c,d). ρxx differs by about 0.22 µΩcm at both temperatures. The polar values are closer to the in-plane values for ±y, so the polar sweep may have been taken in or near the y–z plane, not x–z as stated; an angle-zero offset or hysteresis are other possibilities. The paper states that one parameter set was used and addresses none of this. The model also covers only two temperatures.

#### I-3: Magnetization input not established (E-01)

The text says 600 kA/m agrees with films magnetized in plane in refs. [22, 23]. Ref. [22] (full text) reports perpendicular magnetization at every composition [C-002]. Ref. [23] (abstract only) does report in-plane states in more Co-rich films, but its values could not be read [C-010]. The cited growth study [10] gives about 200 kA/m near room temperature for 0.91 nm Tb, with perpendicular anisotropy [C-001]. The film here behaves differently and may have a different magnetization, but none is measured. MS at 190 K, Ku, Ks and transport coefficients are not given, and the fitted tilt depends on MS (E-04).

#### I-4: Wedge growth as the cause of the tilt is assumed (A-02)

The abstract states that the wedge tilts the axis. No control or orientation test is shown, and ref. [10] calls the origin of the tilt not conclusively identified [C-001].

## 4. Minor and cosmetic points

- For field-free switching (F-03): the current is along x and the fitted tilt lies in, or 10° from, the x–z plane. That arrangement breaks little symmetry; current transverse to the tilt plane would be needed [C-008]. The claim is hedged and the azimuth is a design choice, so a caveat suffices.
- The summary says Tb(1.9); elsewhere 0.9 nm (A-03).
- Fig. 2 shows minima, not "broad peaks", at θH = 0° (C-02).
- AMR is 0.13–0.17%, not about 0.3% (D-02).
- The 280 K in-plane ρxy is the mixed trace and 190 K the near one-fold one; the text says harmonic and square-wave (D-05).
- The signal ratio is about 6, not five (E-06). φK = 45° raises the peak by only about 7% and lowers peak-to-peak (E-07).
- The 190 K polar harmonics fall as about n^-1.45, not n^-1 (C-04).
- The zero-field plateau (Fig. 1c) is about half the loop remanence (B-06); ρxx(T) is not shown (B-05); 240 K is not yet hard-axis (B-03).
- "Closely follows" holds for azimuth only (D-03); tilt-insensitivity of ρxx, and field or thickness routes to larger Mz, are not shown (D-04, E-08).
- θK has no uncertainty (E-04). Tilted anisotropy by deposition is established, so "difficult to realize" does not hold (F-02); the novelty statement needs prior work (F-01). No sensor metrics (F-04).
- Temperatures are swapped in the text for Figs. 2a/b and 3a–d; the Fig. 3 caption says θH for φH; Fig. 2 caption panel letters are off; the Fourier axis unit "1/°" should be harmonic number.

## 6. References

Ref. [22] does not support its use; [23] could be judged only from its abstract. Ref. [10] supports the method and a small tilt, not an established wedge origin. Refs. [17] (abstract) and [11] support in part; [12], [7], [8] support. Values attributed to [16, 19] for resistivity and [14–16] for coercivity trends were not checked. See 04_references/.

## 7. Methods

Sound: a complete loop series, both rotation geometries, harmonic analysis, one tilt angle at two temperatures. Gaps: field alignment, cross-geometry consistency, unmeasured model inputs, one device, no data statement.

## 8. What would settle the open questions

1. In-plane first harmonic versus field magnitude, plus a 180° remount and a stated alignment bound (smallest set for I-1).
2. State rotation planes and angle zero, overlay shared points, repeat both sweeps in one cooldown (I-2).
3. Magnetometry of this film at 190 and 280 K, then a joint fit with all parameters and uncertainties (I-3).
4. Hall bars at several azimuths, or a uniformly grown control (I-4).
5. SOT switching with current transverse to the tilt plane (F-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: wedge growth tilts the axis | established in part |
| B-07: spin reorientation transition | established |
| D-07: in-plane control of AHE, sign included | established in part |
| E-02: macrospin model reproduces the angular response | established in part |
| E-03: in-plane AHE originates from the tilt | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stack and growth | 1 | Supported | none | High |
| A-02 | Gradient growth as the origin of the tilt | 2 | Partially Supported | Major | High |
| A-03 | Composition in the summary | 1 | Contradicted | Minor | High |
| A-04 | Co-dominant AHE | 1 | Supported | none | Medium |
| B-01 | Square loops below 220 K | 1 | Supported | none | High |
| B-02 | Coercivity rises on cooling | 1 | Supported | none | Medium |
| B-03 | Hard axis from 240 K | 1 | Partially Supported | Minor | High |
| B-04 | PHE small in OOP loops | 1 | Supported | none | Medium |
| B-05 | Zero-field curve and ρxx | 1 | Partially Supported | Minor | High |
| B-06 | Continuous rotation OOP to IP | 2 | Partially Supported | Minor | Medium |
| B-07 | Spin reorientation transition | 1 | Supported | none | Medium |
| C-01 | ρxx departs from sin²θH | 1 | Supported | none | High |
| C-02 | Sharp and broad peaks | 1 | Contradicted | Minor | High |
| C-03 | Square and triangular ρxy(θH) | 1 | Supported | none | High |
| C-04 | Harmonic decay laws | 1 | Partially Supported | Cosmetic | Medium |
| C-05 | No PHE in polar sweep | 1 | Supported | none | High |
| C-06 | M not aligned with H | 1 | Supported | none | High |
| D-01 | In-plane ρxx is AMR | 1 | Supported | none | High |
| D-02 | AMR magnitude | 1 | Contradicted | Minor | High |
| D-03 | M closely follows H | 1 | Partially Supported | Minor | Medium |
| D-04 | ρxx insensitive to tilt | 1 | Unsupported | Minor | Medium |
| D-05 | Harmonic and square-wave shapes | 1 | Contradicted | Minor | High |
| D-06 | First harmonic is AHE | 2 | Supported | none | Medium |
| D-07 | In-plane field control of AHE, sign included | 2 | Partially Supported | Major | Medium |
| E-01 | Magnetization input | 1 | Cannot Evaluate | Major | Medium |
| E-02 | Model reproduces the full angular response | 2 | Partially Supported | Major | High |
| E-03 | Origin of the in-plane AHE | 2 | Partially Supported | Major | Medium |
| E-04 | Fitted angles | 2 | Partially Supported | Minor | Medium |
| E-05 | Easy plane at 280 K, easy axis at 190 K | 1 | Supported | none | Medium |
| E-06 | Deflection and signal ratio | 1 | Contradicted | Cosmetic | Medium |
| E-07 | Larger signal at φK = 45° | 2 | Contradicted | Minor | Medium |
| E-08 | Other ways to raise Mz | 2 | Unsupported | Minor | Medium |
| F-01 | Novelty in ferrimagnetic multilayers | 2 | Partially Supported | Minor | Low |
| F-02 | Difficult by conventional approaches | 2 | Contradicted | Minor | Medium |
| F-03 | Field-free SOT switching | 2 | Partially Supported | Minor | High |
| F-04 | Hall-sensor route | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rodriguez E. et al. (2026) [10] | full_text | confirmed |
| C-002 | Alebrand et al. (2012) [22] | full_text | confirmed |
| C-003 | Garreau et al. (1996) [17] | abstract | confirmed |
| C-004 | Salomoni et al. (2023) [11] | full_text | confirmed |
| C-005 | Sankar et al. (2025) [12] | full_text | confirmed |
| C-006 | Kim et al. (2022) [7] | abstract | confirmed |
| C-007 | Hu et al. (2024) [8] | full_text | confirmed |
| C-008 | You et al. (2015) | full_text | confirmed |
| C-009 | Kim and Gambino (2000) [19] | abstract | confirmed |
| C-010 | Thórarinsdóttir et al. (2023) [23] | abstract | confirmed |

## Appendix C: Limits of this review

- Preprint versions, not publisher versions, were read for C-001, C-002, C-004, C-005, C-007 and C-008.
- Refs. [1]–[6], [9], [13]–[16], [20], [21] were not read; their records were checked only where the lookup answered.
- Plotted values were read from rendered figures; no raw data or model code is available.
- Why the polar sweeps differ from the in-plane sweeps (rotation plane, angle offset, hysteresis) cannot be determined from the paper.
- The full text of ref. [23] was not accessible.
