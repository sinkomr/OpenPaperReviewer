# Review of "Development of a Cryogenic Anti-Coincidence System Based on Scintillating Crystals Read Out with Kinetic Inductance Detectors for BULLKID-DM"

| | |
|---|---|
| Paper | arXiv:2611.17089v2 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the first millikelvin tests of BGO and GAGG crystals read out by KID light detectors for a dark-matter veto, and a two-bar BGO prototype with five multiplexed resonators. The hardware demonstration holds: both crystals give a 137Cs peak, the BGO resolution of 12.9 % reproduces from the figure, five resonances are read on a chained feedline, and background lines from 40K and 208Tl appear. Two points need narrowing. The GAGG width of 49.5 ± 4.7 % depends strongly on the fit window and continuum model (24–60 % on refitting the plotted histogram), and the upper edge of the peak suggests about 25 %. "Light yield half that of BGO" is an uncalibrated amplitude ratio. The decay constants and the simulation factors are given without the material needed to check them, but no conclusion rests on them.

**In plain language.** A detector meant to flag unwanted radiation was built and switched on at very low temperature, and it sees gamma rays. One of the two crystal materials clearly performed better as tested. How much better, and why, is less certain than the numbers suggest, and the device is not yet as sensitive as it needs to be.

## 2. What the paper establishes

- Both crystal assemblies operate with KID light detectors at a stage temperature near 10 mK (C-01).
- BGO resolution of 12.9 % FWHM at 662 keV, stable against fit choices (C-02), with a nominal threshold of 90 keV (C-03).
- Five resonators on a chained feedline are resolved and read together (D-01, D-04).
- Source and background runs show the 137Cs peak and environmental lines; the prototype resolution is consistent with a background-subtracted fit (D-05, D-06), and the best channel has a nominal 122 keV threshold (D-07, D-08).
- The statement that these tests support feasibility is appropriately worded (E-02); the 50 keV requirement is not yet met.
- The noise-reduction arithmetic (C-08), target mass (A-03), threshold table summary (B-04) and background citations (A-02, A-04, A-06) hold.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The GAGG resolution is not determined by the fit shown (C-04)

The GAGG peak is a shoulder on a continuum, and the drawn fit (about 58–73 mrad, no continuum) barely covers its low side. Refits of the histogram read from Fig. 3 give 55 % for that window, 30 % for 58–80 mrad and 24–28 % with a linear continuum over 46–84 mrad or 52–82 mrad. The same method returns the printed BGO σ. The fall-off on the high side of the peak, which needs no low-side continuum model, gives 13 % for BGO and 23–28 % for GAGG. The centroid also moves from 61 to 67 mrad, shifting the 162 keV threshold by up to about 9 % (C-06). The refits use approximate weights and simple continuum shapes, so they show sensitivity, not a corrected value. That BGO resolves better than GAGG is unaffected. A fit with a modelled Compton continuum would settle the value.

![GAGG refits](figures/gagg_fit_choice.png)

*The fitted width changes by about a factor of two with window and continuum. Redrawn from Fig. 3 (bottom) of T. Lari et al., arXiv:2611.17089v2: histogram read from the figure, fits added by this review.*

#### I-2: Amplitude ratio presented as a light-yield ratio (C-05, E-01)

The evidence is two peak positions in radians, 61.3 and 125.0 mrad. The paper says both crystals were read with the standard single-KID detector design and leaves the scintillation light yield to future work. It reports no result of the LED calibration it mentions, does not say whether one cooldown served both, and does not treat the effect of the very different pulse shapes (Table II) on a matched-filter amplitude. Established is that the BGO assembly gave about twice the signal amplitude and a clearly better resolution. Calibrated absorbed energy per keV for both would settle the light-yield statement.

## 4. Minor and cosmetic points

- A-01: the BULLKID-DM projection the paper cites [C-001] does not reach 10⁻⁴³ cm² at or below 1 GeV; its idealised case gives a few 10⁻⁴³ near 1 GeV, the realistic cases about 4×10⁻⁴² to 6×10⁻⁴¹.
- A-05: the 0.1 counts/(kg day keV) goal cannot be traced to any absolute rate.
- B-01: the crystal selection rests on a reference not opened.
- B-02, B-03: the γ and neutron factors rest on a reference that could not be opened; the muon factors, said to be new, come without statistics, errors or crystal dimensions. Absolute rates and a method summary would resolve this.
- B-05: the mixed layout has no simulated result.
- C-07: the Fig. 3 label 124.9 keV should be about 130 keV (cosmetic).
- C-09: pulse-tube attribution of spikes has no data.
- C-10: decay constants are quoted with statistical errors only, with no pulse, fit or impulse response. The GAGG fast constant, 10.9 µs, is shorter than the ring time of any resonator listed in Fig. 5 (12–64 µs; the small-crystal device's Q is not given). An independent 15 mK measurement on other GAGG:Ce crystals finds a fast decay near 60 ns [C-004]; its window could not see millisecond light, so it neither confirms nor excludes the slow term.
- D-08 (note on a Supported claim): the conclusion should repeat that 122 keV is the best-performing channel, as Sec. V, Fig. 6 and Table III state.
- D-02: linewidth is not what limits channel count; frequency scatter and loss do.
- D-03: coincidence rates lack a window and channel definition.
- The Fig. 6 curve appears to include the background; the caption should say so.
- The "Index Terms" line still holds the IEEEtran template text.
- The text places the 100 keV simulation row beside a 122 keV threshold; interpolation gives about 78–89 %.

## 6. References

[4] and [12] support their use (abstracts read). [7] does not bear out the 10⁻⁴³ cm² figure. [11] and [16] could not be opened. Mei and Hime (abstract-level and flux table) is consistent with the muon statement. An uncited 15 mK study of GAGG:Ce [C-004] is a useful comparison.

## 7. Methods

Sound: live-time-normalised background subtraction, source and background runs, BGO fit, thresholds labelled nominal. Gaps: GAGG fit model, unreported light-detector calibration, no response function for pulse fits, one prototype channel, thinly described simulation, no data statement.

## 8. What would settle the open questions

1. Refit GAGG with a continuum model and state windows (I-1).
2. Report LED calibration and absorbed energy per keV for both crystals, with device identity (I-2).
3. Give noise, threshold and spectrum for all five resonators and a module trigger.
4. Show pulses, impulse response, fits and residuals.
5. Describe the simulation with absolute rates and errors.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: crystals tested at about 10 mK | established |
| C-05: GAGG light yield half of BGO | established in part |
| D-01: five resonances resolved | established |
| D-04: multiplexed readout operates | established |
| D-08: prototype threshold 122 keV | established (best channel) |
| E-01: BGO higher light yield and better resolution | established in part |
| E-02: tests support feasibility | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 10⁻⁴³ cm² reach | 1 | Contradicted | Minor | Medium |
| A-02 | 200 eV threshold | 1 | Supported | none | High |
| A-03 | 0.79 kg | 1 | Supported | none | High |
| A-04 | muon suppression | 1 | Supported | none | Medium |
| A-05 | 0.1 counts goal | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | CALDER concept | 1 | Supported | none | High |
| B-01 | crystals identified | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | γ, neutron factors | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | muon suppression | 2 | Unsupported | Minor | Medium |
| B-04 | threshold retention | 1 | Supported | none | High |
| B-05 | mixed layout | 2 | Partially Supported | Minor | Medium |
| C-01 | tests at 10 mK | 1 | Supported | none | High |
| C-02 | BGO 12.9 % | 2 | Supported | none | High |
| C-03 | BGO 90 keV | 1 | Supported | none | High |
| C-04 | GAGG 49.5 % | 2 | Unsupported | Major | High |
| C-05 | GAGG half light yield | 2 | Partially Supported | Major | Medium |
| C-06 | GAGG 162 keV | 1 | Partially Supported | Minor | Medium |
| C-07 | 124.9 keV label | 1 | Contradicted | Cosmetic | High |
| C-08 | noise factors | 1 | Supported | none | High |
| C-09 | pulse-tube spikes | 1 | Unsupported | Minor | Medium |
| C-10 | decay constants | 2 | Unsupported | Minor | Medium |
| D-01 | five resonances | 1 | Supported | none | High |
| D-02 | 60 resonators | 2 | Partially Supported | Minor | Medium |
| D-03 | coincidence rates | 1 | Cannot Evaluate | Minor | Medium |
| D-04 | multiplexed operation | 2 | Supported | none | Medium |
| D-05 | 40K, 208Tl | 1 | Supported | none | High |
| D-06 | subtracted-spectrum fits | 1 | Supported | none | Medium |
| D-07 | about 120 keV | 2 | Supported | none | Medium |
| D-08 | conclusion 122 keV | 2 | Supported | none | Medium |
| E-01 | BGO better | 2 | Partially Supported | Major | Medium |
| E-02 | feasibility | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | arXiv:2601.13766 | full_text | confirmed |
| C-002 | arXiv:2308.14399 | full_text | confirmed |
| C-003 | arXiv:2104.06850 | abstract | confirmed |
| C-004 | arXiv:2508.13844 | full_text | confirmed |
| C-005 | arXiv:astro-ph/0512125 | abstract | confirmed |
| C-006 | [11], IEEE TAS 2026 | none | unverified |
| C-007 | [16], JINST 2026 | none | unverified |
| C-008 | arXiv:2602.20369 | abstract | confirmed |
| C-009 | arXiv:2510.17682 (not used as evidence) | abstract | removed |

## Appendix C: Limits of this review

- [11] and [16] were not read (hosts blocked or no open copy found).
- [2], [10] published versions and [1], [3], [5], [6], [8], [9], [13]–[15] were not read for content.
- Refits use histograms read from the figures (about 1 pixel) without the authors' bin errors.
- The sea-level muon flux used in A-04 is recalled, not verified.
- That KID phase responsivity depends on quality factor (C-05) is recalled.
- No raw data are available.
