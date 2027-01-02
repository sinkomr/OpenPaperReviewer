# Review of "Position-Dependent response of a SuperCDMS HVeV detector using a MEMS-based calibration system"

| | |
|---|---|
| Paper | arXiv:2612.00299v1 |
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

The paper steers LED light across a two-channel, 1 cm², 4 mm Si HVeV detector with a cryogenic MEMS mirror and reports position maps, fitted response parameters against radius, and lateral fiducial cuts. The deployment, the flat summed response and collection efficiency, and an inner/outer position discriminator are shown. Several headline statements do not follow from the paper's own figures. Fitted charge trapping is not uniform in the bulk: it rises steadily with radius (Fig. 4). The resolution is about 6% worse beyond r ≈ 5 mm than at mid-radius, with no steady rise toward the edge, and nothing measured links this to clamping vibration. No measurement bears on the defect explanation for trapping. The exposure gain of about 2.5 is a gain in accepted events relative to an example cut, with 3-4 times more leakage of outside events, not the "without sacrificing background rejection" result stated (Fig. 7).

**In plain language.** The instrument works and can tell whether a light pulse hit near the middle or nearer the rim of the chip. The paper's statements about how uniform the chip is, why parts of it differ, and how much more useful data the new cuts recover are stronger than, or at odds with, its own plots.

## 2. What the paper establishes

- The MEMS source was operated on an HVeV detector at about 15 mK and produces maps that resolve wirebonds, the paper shadow and the holder outline (A-01, B-01). The beam size is consistent with the value measured warm for the same optics (A-02).
- Single electron-hole-pair peaks are resolved (A-03).
- The summed amplitude and the radially averaged phonon collection efficiency are flat (B-01, C-11), and the radially averaged resolution out to r ≈ 4.5 mm is flat to about ±3% (C-01).
- The reconstructed radius is most accurate near the channel boundary (D-03), and a network with bias voltage as an input performs on a held-out 90 V set much as on the training voltages (D-04).
- Methods done well: the simulation is compared with data at three biases; the data cuts and the voltage-drift correction are described (App. A); the noise spectrum is compared with an earlier run (Fig. 11); 90 V was held out from training; the authors' own caveat that the network radius is mainly an inner/outer estimator is stated (App. C).

## 3. Main problems

### 3.1 Critical

#### I-1: The cause given for the edge resolution is not tested, and the degradation is weaker than written (C-03, C-02)

Read from Fig. 4 (±0.05 eV), the resolution in seven radial bins is 5.98, 5.83, 5.68, 5.61, 5.70, 6.09, 5.78 eV. The two bins beyond r ≈ 5 mm are about 6% worse than the mid-radius ones, so a weaker form of the degradation stands (C-02, Major). The outermost bin, nearest the corner clamps, is not the worst, and the center is nearly as high. The cause offered, vibration coupled at the clamping points (C-03, Critical), is not measured, and readout vibration noise does not depend on where the LED points unless it varies with scan time. The abstract's "consistent with" does not change that.

![Radial profiles of fitted parameters](figures/fig4_middle.png)

*What to look at: the dashed red resolution curve has no steady rise toward large radius (highest at r ≈ 5.3 mm, nearly as high at the center), while the two trapping curves (blue, green) rise from the center outward. From Fig. 4 (middle) of Fu et al., arXiv:2612.00299v1 (arXiv non-exclusive distribution licence); cropped, otherwise unchanged; shown for comment.*

A resolution map against distance to edge and clamp, and random-trigger noise against scan position and time, would settle it.

#### I-2: Trapping is not uniform in the bulk, and its cause is not shown (C-06, C-08, C-07)

P_ct rises from 0.17 to 0.36 and P_st from 0.21 to 0.32 between r ≈ 0.5 and 6.3 mm, with bars of about 0.005-0.015; within r ≤ 4.5 mm the rise is already 0.17 to 0.30 and 0.21 to 0.31, and leaving out the central bins (which the paper attributes to heating, untested) it is still 0.24 to 0.30 and 0.25 to 0.31 from r ≈ 1.5 mm. The abstract's "uniform charge transport probabilities across the detector bulk" is contradicted (C-06). Trapping is higher at large radius, but the rise is not an edge-localized enhancement (C-07, Major). Nothing measured bears on defects or dicing damage (C-08), and a rise over several millimetres does not look like a shallow damage layer. Time-dependent space charge during the two-week run (Fig. 10), the central bright spot and fit-parameter correlations are not excluded. A short, randomized-order scan and fit covariances would show whether the trend is a detector property.

### 3.2 Major

#### I-3: The exposure gain is not free of background cost (E-05, E-10, E-06)

Surface rejection is 0.92-0.95 at passage fraction 0.2 and 0.76-0.81 at 0.5, so the leaked fraction of outside events grows 3-4 times. It is not "approximately constant" (E-05), and the looser cut does sacrifice rejection (E-10). The factor 2.5 is the ratio of passage fractions, 50%/20%; accepted inside events rise about 2.6-2.8 times between those points (reviewer calculation, f·A), relative to one example cut with a 4 mm square (16% of the area). For the edge region outside the 7 mm square, the paper's own curves imply that leakage grows by at least about 1.9-2.5 times between the two settings (reviewer calculation, uniform events). It is not a demonstrated gain in search sensitivity (E-06). A figure of merit for a stated background, and leakage from a fixed edge ring, would settle it.

#### I-4: ML and analytic cuts are not shown on a common footing (E-02)

For one event set with a fraction p inside the fiducial square, f = pA + (1-p)(1-R). Analytic 100 V curves obey this with p ≈ f. The 3 e-h ML curve has higher rejection and lower acceptance than the analytic one at the same f (at f = 0.64: R 0.68 vs 0.61, A 0.72 vs 0.79), which implies p = 0.80 against 0.63, although App. C picks ML points so that passage fraction equals the square's area fraction. The claim of superior ML rejection at high signal-to-noise cannot be read from these curves. Event counts for both methods on one test set would settle it. The same check affects the lesser ML statements (E-01, E-03).

#### I-5: Lateral, face-illuminated calibration does not give general surface rejection or position reconstruction (D-01, E-07, E-08)

The network reconstructs radius only; its output is near 1.5-2 mm for true radii below 1 mm and saturates near 4.3-5 mm (Fig. 18). The data support an inner/outer classifier (D-01). All calibration events are optical photons absorbed near a face, so depth and face-surface rejection are not measured. Sec. VII gives a rule for choosing a cut when a background's volume is known, but no exposure is maximized or computed for a background model (E-07). Using these labels in place of knowledge of volume events needs a transfer test (E-08).

#### I-6: The simulation agreement does not validate the transport model (B-04)

The Al transmission probability is set to 90, 50 and 35% at 0, 50 and 100 V and each curve is shifted to the data mean; the text says imperfect-mounting losses do not reproduce the timing gradient; the simulated and measured 50 V delay maps of Fig. 15 differ visibly. An out-of-sample prediction would settle it.

## 4. Minor and cosmetic points

- The quoted mean resolution of 5.33 eV lies below all plotted bins (5.61-6.09 eV) (C-04).
- Earlier resolution appears as 0.6 eV and as 0.90 eV; these are ref. 1's two facilities and are not labelled (C-05).
- "∼45%" efficiency in the introduction is ref. 1's CUTE value, not the SLAC one (61 ± 20%) (C-12).
- 20 ± 6% against 61 ± 20% is a 2.0σ difference (2.7σ against 45 ± 7%), described as consistent (C-12).
- Parasitic loads as the reason for low efficiency: no load measured (C-13).
- Pulse-tube origin of the worse resolution is likely but not isolated (C-05).
- Central dip in trapping attributed to heating without a test (C-09).
- P_ii is about 30% higher in the outermost bin (C-10).
- Space charge is not separated from gain drift (A-04).
- Chromatic aberration and the gradient flip on rotation are asserted with data not shown (B-02, B-05).
- Energy-partition agreement holds after tuning and offset (B-03).
- ML advantage at 0 V is small and may not be like-for-like; ML rejection at 100 V is not reduced; the train-test explanation is untested (E-01, E-03, E-04).
- Diff vs Sum is better only for loose 0 V cuts (D-02); the 100 V degradation's cause is untested (D-05).
- The time-delay cut is below random at 0 V, which timing resolution alone does not explain (D-06).
- The low-energy-excess outlook applies to lateral sources only (E-09).
- Which LED wavelength and scan mode produced each data set is not stated; no data or code availability statement.

## 6. References

Ref. 1 (read as arXiv v2) gives the earlier values quoted, but the two facilities are mixed (supports in part) [C-001]. Refs. 19, 26 and 38 (read as arXiv copies) support their use. Ref. 25 (corner-contact holder) has no open copy found and was not read; no finding rests on it. Record checks on 24 references with identifiers matched; ref. 17 carries a publisher correction, cited only as background.

## 7. Methods

Sound: described cuts and corrections, a held-out bias voltage, a noise comparison with an earlier run, a rotated-detector run (not shown). Gaps: per-pixel fits under a drifting bias without covariances or robustness checks; radius used as a proxy for edge and clamp distance; no uncertainties on the cut curves; possible leakage of scan time through the baseline input (a hypothesis); calibration events that probe lateral position only.

## 8. What would settle the open questions

Smallest set for the Critical findings (first two items):

1. Radial and edge-distance profiles of resolution and trapping from a short randomized-order scan, with fit covariances and the rejected pixels mapped.
2. Random-trigger noise width against beam position and time, ideally with the pulse tube off and a second mounting.
3. Leakage from a fixed edge region, and signal/√background for a stated background, at the two cut settings.
4. ML and analytic confusion-matrix counts on one held-out set; the ML result without the baseline input, on held-out pixels.
5. An edge comparison between devices with different edge treatment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first deployment on an HVeV detector | established |
| C-01: uniform resolution in the bulk | established |
| C-11: uniform collection efficiency | established |
| C-06: uniform charge transport in the bulk | contradicted |
| C-02: resolution degrades near edges | established in part |
| C-03: caused by clamping vibration | not established |
| C-07: trapping increases near edges | established in part |
| C-08: caused by edge defects | not established |
| D-01: event-by-event reconstruction and fiducial definition | established in part |
| E-06: about 2.5 times the exposure | established in part |
| E-07: framework maximizing effective exposure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | first deployment on an HVeV detector | 1 | Supported | none | Medium |
| A-02 | beam spot of about 100 µm | 1 | Supported | none | Medium |
| A-03 | quantised peaks | 1 | Supported | none | High |
| A-04 | bias polarisation and its correction | 1 | Partially Supported | Minor | Medium |
| B-01 | summed amplitude independent of position | 1 | Supported | none | High |
| B-02 | bright spot from chromatic aberration | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | quantitative agreement of energy partition | 1 | Partially Supported | Minor | High |
| B-04 | agreement validates the transport model | 2 | Unsupported | Major | Medium |
| B-05 | gradient flips on rotation | 1 | Cannot Evaluate | Minor | High |
| C-01 | uniform resolution in the bulk | 2 | Supported | none | Medium |
| C-02 | resolution degrades near the edges | 2 | Partially Supported | Major | Medium |
| C-03 | clamping vibration as the cause | 2 | Unsupported | Critical | High |
| C-04 | mean resolution of 5.33 eV | 1 | Contradicted | Minor | High |
| C-05 | worse resolution from pulse-tube vibration | 1 | Partially Supported | Minor | Medium |
| C-06 | uniform charge transport in the bulk | 2 | Contradicted | Critical | High |
| C-07 | trapping increases near the edges | 2 | Partially Supported | Major | Medium |
| C-08 | defects and dicing damage as the cause | 2 | Unsupported | Critical | Medium |
| C-09 | central reduction from local heating | 2 | Unsupported | Minor | Medium |
| C-10 | impact ionisation roughly constant | 1 | Partially Supported | Minor | High |
| C-11 | uniform collection efficiency | 1 | Supported | none | High |
| C-12 | 20 ± 6% consistent with 61 ± 20% | 1 | Unsupported | Minor | High |
| C-13 | parasitic loads lower the efficiency | 1 | Unsupported | Minor | Medium |
| D-01 | event-by-event reconstruction and fiducial volumes | 2 | Partially Supported | Major | High |
| D-02 | Diff vs Sum is the best analytic cut | 1 | Partially Supported | Minor | High |
| D-03 | best reconstruction near the channel boundary | 1 | Supported | none | High |
| D-04 | interpolation to 90 V | 1 | Supported | none | Medium |
| D-05 | 100 V degradation from noise and baseline shift | 1 | Unsupported | Minor | Medium |
| D-06 | time-delay cut limited by timing resolution | 1 | Partially Supported | Minor | Medium |
| E-01 | ML better than analytic at 0 V | 2 | Partially Supported | Minor | Medium |
| E-02 | ML superior rejection at high signal-to-noise | 2 | Unsupported | Major | Medium |
| E-03 | ML degraded on the full 100 V data | 1 | Partially Supported | Minor | Medium |
| E-04 | train-test shift as the cause | 1 | Unsupported | Minor | Medium |
| E-05 | rejection and acceptance constant to 50% | 2 | Contradicted | Major | High |
| E-06 | 2.5 times the exposure | 3 | Partially Supported | Major | High |
| E-10 | no loss of background rejection | 3 | Contradicted | Major | High |
| E-07 | framework that maximizes effective exposure | 2 | Partially Supported | Major | High |
| E-08 | no dependence on knowledge of bulk events | 2 | Partially Supported | Major | Medium |
| E-09 | low-energy excess could be identified | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kennard et al., Nucl. Instrum. Methods A 1091:171753 (2026), doi:10.1016/j.nima.2026.171753; read as arXiv:2601.16307v2 | full_text | corrected |
| C-002 | Stifter et al., J. Opt. Microsyst. 5:024503 (2025), doi:10.1117/1.JOM.5.2.024503; read as arXiv:2405.02258v1 | full_text | confirmed |
| C-003 | Tabassum et al., Rev. Sci. Instrum. 96:103101 (2025), doi:10.1063/5.0287214; read as arXiv:2504.06995v2 | full_text | confirmed |
| C-004 | Wilson et al., Phys. Rev. D 109:112018 (2024), doi:10.1103/physrevd.109.112018; read as arXiv:2403.01259v2 | full_text | confirmed |
| C-005 | Simchony et al., J. Low Temp. Phys. 216:363 (2024), doi:10.1007/s10909-024-03148-4; record only | metadata | unverified |
| C-006 | Abele et al., Eur. Phys. J. C 86:831 (2026), doi:10.1140/epjc/s10052-026-15950-3, with correction; record only | metadata | unverified |

## Appendix C: Limits of this review

- No data or code were available; all numbers come from the text and from reading figures, with the uncertainties given.
- Preprint versions of refs. 1, 19, 26 and 38 were read, in the relevant parts; published versions were not opened.
- Ref. 25 was not read (no open copy in OpenAlex or an arXiv title search). Refs. 3-8, 10-13, 22, 28-30, 33 and 37 were not record-checked.
- The remark that dicing damage is shallow is general knowledge, not checked against a source.
- The ML training and the simulation could not be rerun.
