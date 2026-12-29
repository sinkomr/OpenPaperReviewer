# Review of "Geometry-Dependent High-Energy Particle Detection in Superconducting Microwire Arrays"

| | |
|---|---|
| Paper | arXiv:2612.01776v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares four WSi microwire detector arrays (5 nm film with 0.41, 0.72 and 1 µm wires; 10 nm film with 0.41 µm wires) in one 120 GeV hadron beam run with a tracking telescope. The measurements themselves largely stand: at the operating points the 10 nm sensor is clearly the most efficient (about 22–24 % against 14–19 %), it is still rising at the highest current, and the 0.41 µm, 5 nm sensor is higher than the two wider ones. What is stated more firmly than the data allow is the pattern built on top: a plateau in all three 5 nm sensors (not shown for 0.72 µm), a trend with width down to the 0.72 versus 1 µm step, and headline numbers, including 24.4 % below 10^4 dark counts per second, that cannot be found in the plots. The most important reason is that the quoted maxima and plateaus are not defined, so they cannot be traced from Fig. 8.

**In plain language.** The authors put four kinds of very thin superconducting strip detectors in a particle beam and counted how often each one noticed a passing particle. The thicker one noticed particles most often, and that is well shown. Some of the finer conclusions, about how strip width matters and why, are less certain than the paper says. One headline number does not appear in the plots with the noise level it is quoted with.

## 2. What the paper establishes

- Four geometries were measured together against tracked particles (A-01, A-02), with bias-current uncertainty carried into the table and plots (A-03).
- Position-dependent pulse delay and shape are seen, larger for longer wires, with a matching double-peaked amplitude distribution (B-01, B-02, B-03, B-05, B-06); attributing them to reflections follows a published model for a much shorter device (B-04).
- Dark counts do not contribute measurably to the efficiencies, and the fiducial region is well chosen (C-01, C-02, C-03).
- The 5 nm sensors are similar at the operating points (C-07).
- The 10 nm sensor is the most efficient and does not saturate within the scanned currents (D-06); combining thicker films and narrower wires is a reasonable thing to try (E-04).
- The relevance to future trackers and the narrow priority statement raise no problem (E-06, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A plateau is not shown for all 5 nm sensors (D-01, D-02)

For 0.41 µm the points above about 11 µA are flat within errors (weighted mean 19.3 ± 0.4 %, χ² = 9.4 for 7 degrees of freedom). For 1 µm there is no trend above 33 µA, with pixel-to-pixel scatter beyond the errors. For 0.72 µm, values near 28 µA are 15–16 %, those at 34–35 µA are 16–21 %, and at 37.7–38.8 µA two of the three pixels drop to about 10 %. Leaving those two out, the points above 27 µA are compatible with a constant (χ² = 11.8 for 9), but also with a rise of about 3 points (2.6 σ between 27–30 and 33–40 µA). The drop is not mentioned (for pixel 4 it coincides with a dark-count rate near 10^6 Hz, Fig. 9), and no plateau criterion is given. Saturated internal efficiency, inferred from the plateau (the cited support is for monoenergetic photons with long plateaus, C-004), is therefore compatible with two widths and not shown for the third. Finer current steps with more statistics, plotted against current over switching current, would settle it.

![Efficiency against bias current for the four sensors](figures/fig8_bias_scans.png)

*What to look at: top right, where pixels 2 and 4 fall by about half at the highest current. From Fig. 8 of C. Wang et al., arXiv:2612.01776v1; cropped to the four panels, caption removed.*

#### I-2: The 24.4 % headline, like the quoted maxima, cannot be traced to the plots (D-05; D-03)

The markers in the vector Fig. 8 were read out directly. No point is 24.4 ± 0.6 %. At the currents for which a dark-count rate is given (about 34.8 µA, 3.7–5.1 kHz) the 10 nm pixels read 22.2–23.2 %. The two points near 25 % are at 35.8–36.1 µA, where no dark-count rate is shown; for the one 10 nm pixel plotted in Fig. 9 the rate rose eightfold in the last microampere. The quoted 5 nm maxima (21.5, 19.9, 16.2 %) are 0.8–0.9 points below the highest plotted points, and the estimator is not stated (21.5 ± 1.2 % may be the 21.6 ± 1.3 % point at 13.0 µA). For the maxima alone this is a correction that leaves the width ordering as it is (Minor, D-03); the Major finding is the 24.4 % headline. Naming the pixel, current and estimator for each number, with the measured dark-count rate there, would resolve this.

#### I-3: The width trend and its explanation go further than the data (D-04, E-01)

The 0.41 µm sensor is higher than the other two. The 0.72 and 1 µm sensors differ by about 1.2 points in upper-range averages, less than the spread among 1 µm pixels (13.9–17.0 % at the operating points), with one chip per width. The quoted maxima for these two (19.9 and 16.2 %) differ by about 2.4 σ, but their definition is not given. The explanation by a lower hotspot threshold in narrow wires is not tested, and it sits uneasily with the claim of saturation: if every deposit that can fire a wire already does, lowering the threshold should not raise the plateau. The same group's 4.7 nm, 1 µm device reported 75 % fill-factor-normalized efficiency (C-002), against about 40 % here at 5 nm and 1 µm; the paper does not discuss this, and it indicates that something other than width and nominal thickness changes the efficiency by nearly a factor of two. The devices differ in fill factor, composition, lithography and critical temperature.

## 4. Minor and cosmetic points

- A-04: 12.3 µm was measured at a detector behind the cryostat; at the sensor edges the paper finds 14.5 ± 0.5 µm.
- D-03: the quoted maxima are not defined and sit about 1 point below the highest Fig. 8 points; the ordering with width is the same either way.
- E-03: path length is a hedged reading with a stated assumption. The gain from 5 to 10 nm is only about 1.2-fold and efficiencies across the group's devices do not follow thickness; a thickness series from one recipe with an energy-deposit simulation would test it.
- A-05: 18.8 % / 75 % belongs to the 4.7 nm device and 24 % / 60 % to the 3 nm one; the sentence reads the other way round.
- B-07: Fig. 5 puts the baseline-noise peak near 5 mV, so a 5 mV level cannot remove it; the amplitude cut values are not given.
- C-04: two 1 µm pixels differ by 3.5 σ at their operating points.
- C-05: the 10 nm value 23.6 % is about 1 point above the Fig. 8 markers.
- C-06: Fig. 8 gives 13.9–18.5 % for the 5 nm pixels, not 15.1–19.5 %.
- E-02: a higher threshold in the thicker film is plausible but no estimate is given.
- E-05: no systematic budget, and Fig. 7 shows an unexplained floor of about 1 % outside the pixel.

## 6. References

[26] and [27] report the quoted earlier efficiencies (C-001, C-002), with the thickness assignment noted above; [27] itself suggests thicker films deposit more energy. [34] models pulse echoes in a much shorter nanowire device and supports the attribution in part (C-003). [35] supports reading a long photon-count plateau as saturation, for photons (C-004). [36] could be read only as an abstract, which does not address plateaus (C-005). [31] states the edge-sharpness assumption the paper uses (C-006). All full texts read were arXiv versions; the published versions were not opened.

## 7. Methods

- **Tracking:** sound, with a margin of about 2 σ to the pixel edge; the abstract quotes the off-plane resolution.
- **Selection:** timing windows are described; amplitude cuts are not, and the off-pixel floor is not addressed.
- **Bias scans:** showing every pixel is informative; no plateau criterion, and dark-count rates stop at 34.8 µA for 10 nm.
- **Consistency:** Table 2 agrees with Fig. 9; efficiencies in the text differ from Fig. 8 by about 1 point.
- **Comparisons:** measuring four geometries together removes run-to-run differences; switching currents, critical temperatures and replicate chips are missing.
- **Uncertainties and data:** statistical only for efficiency; no track counts and no data statement.

## 8. What would settle the open questions

1. A table per pixel and current of track counts, efficiency and dark-count rate, with the estimator for maxima and plateaus stated (I-1, I-2).
2. Finer, higher-statistics scans against current over switching current, especially for 0.72 µm (I-1).
3. An off-time or shuffled-event efficiency and a scan of the amplitude cut (E-05).
4. Thickness and width series from one recipe, with switching currents and critical temperatures, and a second chip per geometry (I-3, E-03).
5. A particle-transport simulation including substrate and cap layers (E-03).

There are no Critical findings; items 1, 2 and 4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: all 5 nm sensors plateau | established in part |
| D-02: consistent with saturated internal efficiency | established in part |
| D-04: plateau efficiency rises as width narrows | established in part |
| D-05: 24.4 % below 10^4 dark counts per second | established in part |
| D-06: 10 nm highest and not saturating | established |
| E-04: thicker plus narrower is a promising route | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | four arrays in a 120 GeV hadron beam | 1 | Supported | none | High |
| A-02 | same fabrication process | 1 | Supported | none | Medium |
| A-03 | bias-current systematic | 1 | Supported | none | Medium |
| A-04 | 12.3 µm tracker resolution | 1 | Partially Supported | Minor | High |
| A-05 | earlier results of the same group | 1 | Partially Supported | Minor | High |
| B-01 | ~1 ns position-dependent delay | 1 | Supported | none | Medium |
| B-02 | longer delay for longer wires | 1 | Supported | none | High |
| B-03 | distortion near readout end | 1 | Supported | none | High |
| B-04 | attribution to reflection | 2 | Supported | none | Medium |
| B-05 | amplitude linear in bias | 1 | Supported | none | Medium |
| B-06 | bimodal amplitude peak | 1 | Supported | none | High |
| B-07 | 5 mV threshold removes baseline noise | 1 | Contradicted | Minor | Medium |
| C-01 | dark-count occupancy below 1 % | 1 | Supported | none | High |
| C-02 | dark counts negligible | 1 | Supported | none | High |
| C-03 | fiducial region removes resolution effect | 1 | Supported | none | Medium |
| C-04 | uniformity across pixels | 1 | Partially Supported | Minor | High |
| C-05 | 10 nm value at the map biases | 2 | Partially Supported | Minor | High |
| C-06 | range of 5 nm efficiencies | 2 | Contradicted | Minor | High |
| C-07 | 5 nm sensors comparable at these biases | 1 | Supported | none | High |
| D-01 | all 5 nm sensors plateau | 2 | Partially Supported | Major | Medium |
| D-02 | consistent with saturated internal efficiency | 2 | Partially Supported | Major | Medium |
| D-03 | maximum efficiencies per width | 2 | Partially Supported | Minor | High |
| D-04 | plateau efficiency rises as width narrows | 2 | Partially Supported | Major | Medium |
| D-05 | 24.4 % below 10^4 Hz | 2 | Partially Supported | Major | High |
| D-06 | 10 nm highest and unsaturated | 2 | Supported | none | High |
| E-01 | width trend from lower threshold | 2 | Unsupported | Major | Medium |
| E-02 | 10 nm threshold above typical deposit | 2 | Partially Supported | Minor | Medium |
| E-03 | thicker film gains from path length | 2 | Partially Supported | Minor | Medium |
| E-04 | thick and narrow is promising | 2 | Supported | none | Medium |
| E-05 | absolute, calibrated efficiency | 2 | Partially Supported | Minor | Medium |
| E-06 | first simultaneous study | 1 | Supported | none | Low |
| E-07 | informs future trackers | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Peña et al., JINST 20 (2025) P03001, read as arXiv:2410.00251v2 | full_text | confirmed |
| C-002 | Wang et al., JINST 20 (2025) P12033, read as arXiv:2510.11725v2 | full_text | confirmed |
| C-003 | Marvinney et al., Supercond. Sci. Technol. 34 (2021) 035020, read as arXiv:2006.00126v1 | full_text | confirmed |
| C-004 | Paul et al., Nano Lett. 26 (2026) 10227, read as arXiv:2604.18155v2 | full_text | confirmed |
| C-005 | Chen et al., Opt. Express 26 (2018) 14859 | abstract | unverified |
| C-006 | Heller et al., JINST 17 (2022) P05001, read as arXiv:2201.07772v2 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; arXiv versions were read. [36] was read only as an abstract (its PubMed Central page, repository and publisher copies could not be reached).
- No data, code or event counts are available, so efficiencies were not recomputed from events. Figure values were extracted from the PDF's vector graphics; weighted means are the reviewer's own and use statistical errors only, ignoring correlations.
- Standard-practice items without a benchmark source are unverified judgement.
- Whether priority statements are correct was not searched exhaustively.
