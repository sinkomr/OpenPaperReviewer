# Review of "Exploring the proximity effect of thin tungsten-aluminum films for phonon-mediated kinetic inductance detectors"

| | |
|---|---|
| Paper | arXiv:2610.20082v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one phonon-mediated KID with a sputtered W(15 nm)/Al(35 nm) inductor. A working device, a kinetic inductance fraction of 0.36 from simulation comparison, and a gap well below aluminium's are shown or well indicated. The quantitative gap and Tc (95 µeV, 630 mK) depend on fixing that fraction in a single-gap fit, no control isolates what tungsten adds beyond lowering the gap, and the projected factor of 20 in responsivity omits the resonator ring time. The most important point is that nothing was measured independently to anchor the film properties (no Tc, sheet resistance or Al-only control).

**In plain language.** The authors built a new kind of very cold, very sensitive energy sensor using two thin metals, and it works. It is so far no more responsive than the ordinary aluminium version and somewhat noisier. Several of the numbers describing why it might become much better rest on assumptions that were not tested.

## 2. What the paper establishes

- A W/Al bilayer can be processed into a working resonator that registers optical pulses (A-02), apparently the first such W-Al phonon-mediated device (A-01).
- The measured resonance lies far below the zero-kinetic-inductance simulation, giving α = 0.36 (B-02) and 4.33 pH/sq (B-03); with the fitted Lk the simulated Qc agrees with the measured one. Active volume matches the comparison device (A-07), and resonator parameters are consistent (B-01).
- The responsivity ratio to the Al comparison follows from the quoted numbers (D-01), and low Q is an evident limit (D-05). The pulse rise-time remark is reasonable and hedged (C-03). Background statements A-03, A-04, A-06 stand.
- Good practice: magnetic shielding, a low-power temperature scan, an operating temperature near Tc/6, and explicit mention that BCS may be limited for bilayers.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Gap and Tc are conditional on a fixed α and single-gap BCS (B-07, B-08)

Tc is not measured; it is 2Δ0/3.5kB from the Fig. 2 fit with α fixed to the simulated value. A refit of the digitised points reproduces 95 µeV with α fixed (χ² 7.2 for 12 points), but with α free gives α ≈ 0.13 and Δ0 ≈ 77 (71-83) µeV, χ² 0.6, or Tc ≈ 0.51 K. The free values are not claimed to be right (α = 0.13 would need the simulation to be off by 14%); they show that the ±1.1 µeV is not the total uncertainty. The drawn curve of Fig. 2 is up to 9% steeper than the review's expression; matching it gives α ≈ 0.11 and Δ0 ≈ 74 µeV, so the conclusion does not depend on that difference. The comparison work measured Tc separately because α and Δ0 correlate [C-001]. A direct Tc measurement would settle it.

![Figure 2 of the paper](figures/fig2_refit.png)

*Fractional frequency shift digitised from Fig. 2 of Del Castello et al., arXiv:2610.20082v1, with the review's own single-gap fits (not the paper's drawn curve): α fixed at 0.357 (solid) and α free (dashed). Redrawn from the plotted points.*

#### I-2: The tungsten contribution and the "typical aluminium" comparison are not established (B-04, B-05, B-06)

The gap suppression is evidence of a proximity effect. But no Al-only film from the same process, no sheet resistance and no W phase identification are given. The 0.5 pH/sq benchmark is one 40 nm Al film [C-005]. One 20 nm Al LEKID array was designed for αk ≈ 0.4 and, at its measured 4 Ω/sq (about 4 pH/sq, review's calculation), has a stated αk ≈ 0.66 [C-002]. The paper's comparison does hold against a 40 nm film of similar thickness, so what fails is its generality. "Ten times" holds against the 60 nm wide-strip Calder17 film (14 times), not against Al in general.

#### I-3: The responsivity and noise behind the comparisons are not inspectable (C-01)

No calibration fit, event counts, systematics or operating-point Q and f are shown. The numbers are self-consistent (1.02 mrad / 5.9 mrad/keV = 173 eV).

#### I-4: The factor of up to 20 and the potential drawn from it (D-06, D-08)

Static scaling gives 1.02 × 147/8 ≈ 19. At Q = 147k and 715 MHz the ring time is 65 µs, longer than the 50 µs decay, so peak pulse response would gain only about 7 times (exponential decay, instantaneous rise). It also requires Qc to change by design and Qi to rise far above 31.7k. Today the device matches Al in responsivity with 1.7 times the noise in mrad.

## 4. Minor and cosmetic points

- D-02: η = V_KID/V_Metal predicts about 0.24 for Calder17 (with pair-breaking 0.57) against 7.4-9.4% measured [C-001]; support losses can be large [C-004]; the support contact area and substrate dimensions of the new device are not given; Δ0 alone moves the expected ratio from 1.6 to 2.4. The paper already calls this ratio its most uncertain input.
- D-03, D-04: the Si-W transmission explanation is not established. In the paper's metal-only model a transmission common to all metal (W underlies it all) cancels; dividing by 1.9 would apply only if other sinks dominated. A real efficiency deficit is plausible (implied 2.1% against 7.0% for Calder17, from Eq. 2), but its cause is not identified. No conclusion rests on this.
- A-08: the zero-Lk simulation gives Qc = 7.4k against 10.7k measured; it agrees only once Lk is fitted.
- A-05: R/Tc³ holds only for α << 1 at fixed Q, volume and efficiency.
- C-02: SNR optimum (110 mK, -66 dBm) asserted without the scan.
- C-04, D-07: causes of the short decay and low Qi are untested.
- N0 = 1.46e10 eV^-1 µm^-3 cannot be derived from what is printed.
- Cosmetic: refs 3 and 7 are the same article; Δ0 is called the "Cooper-pair binding energy" (that is 2Δ0); Qi = 31700 appears as 31k in Table I; "Q/πfr ≈ 3. µs" (3.56); "threatment".
- Substrate material and dimensions should be stated.

## 6. References

Calder17's α, Q, Qc, Qi and 5.8 mrad/keV in Table I agree with ref. 8 [C-001]; its 0.61 mrad noise follows from the 105 eV and 5.8 mrad/keV there. Ref. 35 supports 0.5 pH/sq for one 40 nm film only [C-005]. Ref. 40 supports a geometry-dependent efficiency including supports, not a metal-volume ratio alone [C-004]. Ref. 28 supports proximity tuning [C-003]. Ref. 7 supports eV-scale performance [C-006]. Refs 22, 25, 26, 39, 41 were not opened; nothing Major rests on them.

## 7. Methods

Simulation-based α is a reasonable first estimate with one route and a geometry-only error. The gap fit is model dependent. Material attribution lacks a control. The calibration is by a published method but its data are not shown. The phonon model omits sinks (Minor). The projection uses a static formula. No data statement.

## 8. What would settle the open questions

No Critical findings. In order of value: (1) Tc and sheet resistance of the bilayer by transport; (2) Al-only resonators (35 and 50 nm) from the same chamber, mask and substrate, measured in the same mount, which addresses I-2 and the phonon-efficiency question (D-03); (3) the calibration plot with operating-point Q and f; (4) joint fit of fr and Qi against temperature; (5) a pulse model including ring time (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first W-Al phonon-mediated KID | established (limited search) |
| A-02: W films can be integrated into KIDs | established |
| B-02: α = 36% | established |
| B-05: α ten times typical Al | established in part |
| B-06: Al's Tc with W's kinetic inductance | established in part |
| B-08: Tc ≈ 630 mK | established in part |
| C-01: responsivity 5.9 mrad/keV | established in part |
| D-06: up to 20x with higher Q | established in part |
| D-08: strong potential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | first W-Al phonon-mediated KID | 2 | Supported | none | Medium |
| A-02 | W films can be integrated into KID fabrication | 2 | Supported | none | High |
| A-03 | thresholds near 1 eV | 1 | Supported | none | Medium |
| A-04 | no phonon-mediated experiment has shown TES multiplexing | 1 | Supported | none | Low |
| A-05 | low Tc and high sheet resistance raise responsivity | 1 | Partially Supported | Minor | High |
| A-06 | α-W as the low-Tc candidate | 1 | Supported | none | Low |
| A-07 | thicknesses and matched active volume | 1 | Supported | none | High |
| A-08 | simulation describes Qc | 1 | Partially Supported | Minor | High |
| B-01 | base-temperature resonator parameters | 1 | Supported | none | Medium |
| B-02 | kinetic inductance fraction 36% | 2 | Supported | none | Medium |
| B-03 | sheet kinetic inductance 4.33 pH/sq | 2 | Supported | none | Medium |
| B-04 | order of magnitude above typical Al sheet inductance | 2 | Partially Supported | Major | Medium |
| B-05 | α about ten times typical Al values | 2 | Partially Supported | Major | Medium |
| B-06 | Al-like Tc combined with tungsten's kinetic inductance | 2 | Partially Supported | Major | Medium |
| B-07 | gap of about 95 µeV | 2 | Partially Supported | Major | Medium |
| B-08 | critical temperature about 630 mK | 2 | Partially Supported | Major | Medium |
| C-01 | calibrated responsivity and noise | 1 | Partially Supported | Major | Medium |
| C-02 | optimum operating point | 1 | Unsupported | Minor | Medium |
| C-03 | rise time and phonon lifetime | 1 | Supported | none | Low |
| C-04 | fast decay linked to low Qi | 2 | Unsupported | Minor | Medium |
| D-01 | measured responsivity ratio about 1 | 1 | Supported | none | Medium |
| D-02 | expected responsivity ratio 1.6 | 2 | Partially Supported | Minor | Medium |
| D-03 | discrepancy points to lower Si-W transmission | 2 | Unsupported | Minor | Medium |
| D-04 | 1.9 times smaller transmission gives 0.8 | 2 | Unsupported | Minor | Medium |
| D-05 | responsivity limited by low Q | 1 | Supported | none | Medium |
| D-06 | factor of up to 20 with Calder17-like Q | 2 | Partially Supported | Major | Medium |
| D-07 | low Qi possibly from sputtering | 1 | Unsupported | Minor | Medium |
| D-08 | strong potential for highly responsive KIDs | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cardani et al., High sensitivity phonon-mediated kinetic inductance detector with combined amplitude and phase read-out, Applied Physics Letters 110, 033504 (2017) | full_text | confirmed |
| C-002 | McCarrick et al., Horn-Coupled, Commercially-Fabricated Aluminum Lumped-Element Kinetic Inductance Detectors for Millimeter Wavelengths (2014), arXiv preprint | full_text | confirmed |
| C-003 | Catalano et al., Bi-layer Kinetic Inductance Detectors for space observations between 80-120 GHz, Astronomy and Astrophysics 580, A15 (2015) | full_text | confirmed |
| C-004 | Martinez et al., Measurements and simulations of athermal phonon transmission from silicon absorbers to aluminum sensors, Physical Review Applied 11, 064025 (2019) | full_text | confirmed |
| C-005 | Cardani et al., New application of superconductors: high sensitivity cryogenic light detectors, Nuclear Instruments and Methods A 845, 338 (2017) | full_text | confirmed |
| C-006 | Anthony-Petersen et al., Low energy backgrounds and excess noise in a two-channel low-threshold calorimeter, Applied Physics Letters 126, 102601 (2025) | full_text | confirmed |
| C-007 | Tsan et al., Development of microwave multiplexed readout for athermal phonon TES-based detectors (2026), arXiv preprint | full_text | confirmed |

## Appendix C: Limits of this review

Sources were read as arXiv versions, mostly by relevant passages. The calibration-method papers (refs 33, 34), refs 22, 25, 26, 39 and 41 and most background references were not opened. The novelty search was limited. The refit rests on points digitised from Fig. 2 (about ±3e-5 in Δf/f) with a simple single-gap expression, which does not exactly reproduce the paper's drawn curve (the paper's fit function is not printed). No raw data are available. The α-W phase values and acoustic impedances quoted in two blocks are recalled, not verified.
