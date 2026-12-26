# Review of "Improved aluminum film transport properties and enhanced TES response in athermal phonon detectors: implications for quasiparticle dynamics"

| | |
|---|---|
| Paper | arXiv:2610.22856v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares two silicon QET phonon detectors whose Al collectors were sputtered in different systems. What stands: the AJA-recipe witness films have about twice the RRR of the SEGI-recipe films (about 18 and 9), the AJA characterization film is far rougher, and the AJA detector's channel C gives larger, longer pulses in uncalibrated readout units. What does not stand is the step from these to quasiparticle physics. No diffusion length, lifetime or absorbed energy was measured. The two tungsten sensors differ by a factor of two in bias current and in Tc (29 against 37 mK), and either difference changes pulse size or shape with no change in the aluminum. The conclusion that QETs can be made four times larger uses a scaling that the paper's own Eq. 4 contradicts.

**In plain language.** A new way of depositing aluminum gave films that conduct better at low temperature, and the detector made with it gave bigger raw signals. The two detectors' temperature sensors were not operating under the same conditions, so the bigger signal does not yet show that the new aluminum collects more energy. The claims about how long energy carriers survive, and how much larger the sensors could be made, are not backed by a measurement.

## 2. What the paper establishes

- Film results: witness RRR of about 18 and 9 (A-05) and roughness values for one 300 nm film per recipe (A-06).
- Pulse results: the AJA templates decay more slowly (C-01, C-06), and the lower AJA bias current is consistent with its lower Tc (B-05).
- Statements the paper bounds well: the association "does not establish either mechanism" (D-06), the AJA route is a candidate for further work (E-03), and the gain from better film is framed as an expectation (D-07).
- Methods done well: identical masks and wet processing, deposition settings tabulated, a four-wire RRR with its temperature stated, roughness formulas given, the 300 nm films flagged as not being the detector films, and a plain statement that the 22Na source gives no energy calibration.

Also supported: that only the Al deposition differs in fabrication (A-01), though the sensors still differ; the QET principle and fin-length constraint (A-10, D-08) and the reported switching currents (B-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Lifetime gain and four-times-larger QETs are not shown (D-04, E-02, E-01)

Sec. 6.2 states that the higher-RRR film gives longer inelastic diffusion lengths and recombination lifetimes, and Sec. 9 designs from "the higher quasiparticle lifetime". Sec. 8 says RRR does not measure lifetime and lists the measurements as future work. RRR bears on elastic scattering and diffusivity [C-006]. Sec. 9 then says area scales as the square of the lifetime factor. Eq. 4 gives L^2 = D tau, so at fixed D the area scales linearly; the source the paper builds on uses the same relation [C-001]. The "four times" therefore has neither a measured factor nor the right exponent. Diffusion length measurements on both films, as Sec. 8 proposes, would resolve it.

#### I-2: The slower tail is not shown to come from quasiparticles (D-05)

Sec. 9 sets aside the "small" Tc difference. Calculation: tau0 = C/G with C proportional to T and G = 5 Sigma V T^4 gives tau0 proportional to T^-3, using the electron-phonon exponent n = 5 for tungsten [C-002]. (37/29)^3 = 2.08, larger than the roughly 1.5 ratio of template decay times read from Fig. 6. The effective time also depends on the unmeasured loop gain alpha, so this does not prove that Tc is the cause; it shows Tc cannot be dismissed. Time constants measured electrically on each channel would settle it. Sensors this cold can plausibly be slow enough: scaling the roughly 100 us pulses reported at about 80 mK [C-007] by T^-3 gives of order 1 ms, whereas quasiparticle transit across a 200 um collector at the diffusivity of [C-006] takes about 20 us. Both are rough, from other films and devices. A measurement showing equal sensor time constants would falsify this alternative.

### 3.2 Major

#### I-3: The two detectors' signals are not on a common scale (D-02, D-01, B-04)

The sensors were biased at 16.1 and 32 uA with Tc of 29 and 37 mK (Sec. 5.1). Calculation: in strong electrothermal feedback the absorbed energy is the bias voltage times the integrated current drop [C-003]. If bias voltage follows bias current, the same energy gives a current integral about 1.99 times larger in the AJA sensor. The Fig. 6 templates have an area ratio of about 1.45, so for peak amplitude the same assumption gives about 1.37, against an observed ratio near 2. Assumptions: equal shunt and SQUID gain, equal resistance fraction, no saturation. The result is linear in the bias-voltage ratio and fails if the two sensors sit at different points of their transitions, which is not measured, or saturate (the sharp upper edge of the AJA spectrum may be saturation). Ratios read from Figs. 7 and 8 are about 1.6-2.1 for amplitudes and 1.5-2.3 for integrals: the bias alone could cover the integrals, while amplitudes exceed the 1.37 estimate. Sec. 9 calls the settings the steepest part of the transition while Sec. 5.1 defines them as the onset of resistance. So the shift may include better collection, but the data do not show how much, if any. The fabrication parameters may well have been identical apart from the Al deposition (A-01), but that does not make the sensors equivalent. IV curves and an energy-calibrated source on each detector would resolve this.

#### I-4: Event sample, trigger and medians (C-03, C-02, C-04)

Digitizing Fig. 7 gives medians of about 3.06e-8 (AJA) and 0.02e-8 a.u. (SEGI), not 3.454e-8 and 1.639e-8. The quoted values require removing over half of the AJA entries and about 84% of the SEGI entries, if the cut is on amplitude; Sec. 7 calls the distributions "selected" without saying how. The two Fig. 8 histograms hold 6748 and 6747 records, which points to a shared trigger set, and most SEGI records are near zero; the trigger channel is not stated. A common amplitude cut of 0.1 to 1.0 x 1e-8 a.u. on both channels gives ratios from about 1.9 to 2.4, so a factor near two in readout units survives, but not the precision of 2.108 [2.060, 2.156]. The selection rule, the trigger channel and self-triggered spectra would resolve it.

#### I-5: Grain size was not measured (A-03, A-07)

Table 4 gives height roughness, which has no lateral length in it, and Sec. 9 says it "directly shows the grain size". Films can differ strongly in roughness with similar grains [C-004]. Fig. 4 does show much larger surface features on the AJA film. Grain statistics on the 600 nm films would resolve it.

#### I-6: RRR improvement rests on one baseline (A-02)

A factor of about two on three witness samples per recipe, without spread, against the SEGI recipe only. "Systematically" larger than past detectors needs those data.

## 4. Minor and cosmetic points

- The "strong correlation between RRR and grain size" from a designed study (Sec. 1) has no data in the paper (A-04).
- The Fig. 7 caption reads the shift as transport and interface transmission alone; Sec. 8 says neither is established (D-03).
- Fig. 5's drawn labels put AJA above SEGI; the text and caption say the reverse (A-08).
- Tc values are operational estimates with 5 mK thermometer accuracy and no curves (B-02); the annealing explanation has no control (B-03).
- "The primary limiting factors" at 600 nm omits thickness or surface effects seen at 300 nm [C-001] (A-09).
- The window comparison for Fig. 8 is described but only one window is shown (C-05).
- An Rq of 132 nm on a 300 nm film deserves comment (A-06).
- RRR uncertainties and the witness thickness are not given (A-05).

## 6. References

[9] supports its uses; read as a preprint. [14] supports the lifetime method; read as a preprint. [1] and [6] support their uses as far as their abstracts show. The other ten were checked for record and notices only; [10] has an erratum that does not bear on its use here.

## 7. Methods

RRR and fabrication are reported clearly. The gaps that decide the conclusions are in TES characterization (no IV, operating resistance or time constants) and event handling (trigger, selection, pairing). There is one device per recipe, no source-off or position-swapped run, and no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Diffusion length (position-resolved) or lifetime (resonator) for both films.
2. Electrical measurement of each TES: IV, operating resistance, time constant.

Then:

3. Absorbed-energy spectra with a calibration source on each detector, self-triggered, with cuts stated.
4. Grain-size measurement on 600 nm films.
5. A repeat with positions swapped and, if possible, a second device per recipe.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: only the Al deposition differs | established, though the sensors still differ (I-3) |
| A-02: RRR larger than before | established in part |
| A-03: grain size larger than before | established in part |
| C-02: AJA spectrum at larger amplitudes | established in part |
| D-01: higher signal strength | established in part |
| D-02: consistent with better energy transfer | established in part |
| D-04: longer diffusion length and lifetime | not established |
| D-05: slow tail from quasiparticle lifetime | not established |
| E-02: four times larger QETs | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Only the Al deposition differs | 2 | Supported | none | Medium |
| A-02 | RRR higher than in past films | 2 | Partially Supported | Major | Medium |
| A-03 | Grain size larger than in past films | 2 | Partially Supported | Major | Medium |
| A-04 | Correlation of RRR with grain size | 2 | Unsupported | Minor | High |
| A-05 | Witness RRR values | 1 | Supported | none | Medium |
| A-06 | AFM roughness values | 1 | Supported | none | Medium |
| A-07 | Roughness as grain size | 2 | Unsupported | Major | High |
| A-08 | Detector positions in the tower | 1 | Contradicted | Minor | High |
| A-09 | Which factors limit transport at 600 nm | 2 | Partially Supported | Minor | Medium |
| A-10 | QET operating principle | 1 | Supported | none | Medium |
| B-01 | Switching currents | 1 | Supported | none | Medium |
| B-02 | Transition temperatures | 2 | Partially Supported | Minor | Medium |
| B-03 | Cause of the Tc shift | 2 | Unsupported | Minor | High |
| B-04 | Operating point on the transition | 2 | Unsupported | Major | High |
| B-05 | Lower bias current follows lower Tc | 2 | Supported | none | Medium |
| C-01 | AJA pulses decay more slowly | 1 | Supported | none | High |
| C-02 | AJA amplitude spectrum lies higher | 2 | Partially Supported | Major | Medium |
| C-03 | Median amplitudes | 2 | Unsupported | Major | High |
| C-04 | Response ratio and its interval | 2 | Partially Supported | Major | Medium |
| C-05 | Integration window effect | 2 | Unsupported | Minor | High |
| C-06 | Late-time contribution to AJA | 1 | Supported | none | High |
| D-01 | Higher signal strength | 2 | Partially Supported | Major | High |
| D-02 | Consistent with better energy transfer | 2 | Partially Supported | Major | Medium |
| D-03 | Fig. 7 shows transport and interface | 2 | Unsupported | Minor | High |
| D-04 | Longer diffusion length and lifetime | 2 | Unsupported | Critical | High |
| D-05 | Slow tail from quasiparticles, not Tc | 2 | Unsupported | Critical | Medium |
| D-06 | Association without mechanism | 2 | Supported | none | Medium |
| D-07 | Expected gain from better film | 2 | Supported | none | Medium |
| D-08 | Fin length set by diffusion length | 1 | Supported | none | High |
| E-01 | Area scales as lifetime squared | 2 | Contradicted | Major | High |
| E-02 | Four times larger QETs | 2 | Unsupported | Critical | High |
| E-03 | A candidate for further work | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yen et al. 2014 (preprint) | full_text | confirmed |
| C-002 | Shank et al. 2014 (preprint) | full_text | confirmed |
| C-003 | CDMS Collaboration 2002 (preprint) | full_text | confirmed |
| C-004 | Hedrick et al. 2026 (preprint) | full_text | corrected |
| C-005 | Barends et al. 2008 (preprint) | full_text | confirmed |
| C-006 | Hsieh and Levine 1968 | abstract | confirmed |
| C-007 | Irwin et al. 1995 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data or code; histogram values were read from the figure images embedded in the PDF (bin resolution, log-scale counts rounded to integers). Entries outside the plotted ranges are not seen.
- [1] and [6] were read as abstracts; [1]'s repository copy was refused by network settings. [2]-[5], [7], [8], [10]-[13] were not opened.
- Sources C-001, C-002, C-003 and C-005 were read as preprints.
- The bias-voltage and time-constant estimates rest on assumptions about the circuit and operating points that the paper does not report.
