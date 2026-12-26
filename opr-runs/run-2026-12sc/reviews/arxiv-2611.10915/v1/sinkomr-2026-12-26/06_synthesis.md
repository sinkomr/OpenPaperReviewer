# Review of "Bias-free superconducting microwave nonreciprocity from a passive nonlinear resonator"

| | |
|---|---|
| Paper | arXiv:2611.10915v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a single NbN kinetic-inductance resonator, asymmetrically coupled to its two ports, whose Fano lineshape turns a direction-dependent resonance shift into large transmission contrast without bias, pump or junctions. The central demonstration holds: swept continuous-wave data give 53.0 dB (52.8 dB in the other sweep direction) at 4.6 dB insertion loss, and the two directions collapse onto each other under a power shift. The one major qualification concerns pulses: the more than 30 dB routing is a late-time value in a different device configuration, with about 9.6 dB forward loss at the showcased setting, and even the best 2 µs setting passes 30 dB only after about 0.6 µs. Smaller problems are a mechanism description that does not fit the measured operating point, a photon number that disagrees with the power balance, and a 2 µs statement that conflicts with the figure.

**In plain language.** The chip passes strong microwave signals one way much better than the other, with no magnet or extra power source, and the measurements for steady tones support this. For short bursts it also works, but it loses most of the signal power even in the "open" direction and takes a moment to open.

## 2. What the paper establishes

- Passive, bias-free, junction-free nonreciprocity above a threshold power, with reciprocity at low power as the null check (A-01, A-02).
- The mechanism: port-dependent drive of a Kerr-shifted Fano resonance, tested by the power-rescaling collapse (A-08, A-09) and by a second mode with opposite Fano orientation that shows only a few dB (D-01).
- 53.0 dB at 4.6 dB insertion loss with swept tones and the DC port unbonded (B-01), about 10 MHz above 20 dB (B-02), loss near the limit set by the low-power response (B-04).
- A transmission zero deeper than a two-port single-loss resonator allows (A-03, A-05), and a further deepening at high power, reported without an assigned mechanism (B-05).
- 33 dB held flat through 1 ms pulses (C-03), and a delayed part of the resonance shift that slows switching well beyond the Kerr-only prediction (C-04, C-05).

Methods done well include the up/down sweeps, equal-chip-power pairing, noise-thermometry calibration, detection-floor checks for long pulses and a withheld-trace test of the linear model.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Pulse routing is narrower than stated (C-01)

The abstract says the device routes pulses from 2 µs to 1 ms with more than 30 dB of contrast; the conclusions repeat it. Three things narrow this.

1. At the setting shown (10.0245 GHz, +0.5 dBm) the forward pulse ends at -9.6 dB, so about 89 % of the forward power is not delivered. The 4.6 dB insertion loss belongs to continuous-wave data with the DC port unbonded.
2. In the 5 µs trace of Fig. 5e the forward signal completes switching only after about 3 µs, and until about 1.1 µs it is below the backward signal. Fig. 5f, the best value over the whole grid, passes 30 dB for 2 µs pulses only after about 0.6 µs, and no 2 µs trace at a single setting is shown.
3. The 2 µs statement in the text conflicts with Fig. 5e at the same setting (C-02, Minor).

The paper does state the -9.6 dB level and the switching delays in its time-domain section; the conclusions nevertheless place the pulse claim beside the -4.6 dB continuous-wave value. The 1 ms result (33.3 to 33.6 dB throughout) is well supported. Stating the forward loss and pulse-integrated contrast at one setting per pulse width would resolve this.

## 4. Minor and cosmetic points

- The backward wave does not "barely shift" the resonance at the measured optimum: the drive is 1.23 half-linewidths below the linear zero, so the backward wave shifts the resonance by about 6.6 MHz to place the zero on it (A-10).
- The "few times 10^7" photons conflicts with power balance: 60 nW, the fitted rates and -4.6 dB transmission give about 1.6 to 2.6 x 10^8 (at least 1.1 x 10^8 whatever the loss, from the far-port output alone). The smaller number corresponds to the model's -8 dB upper branch. The quoted -42 dBm also recomputes to -40.9 dBm from +0.7 dBm and 41.6 dB (B-06).
- The three-channel fit is co-calibrated with the device model and has no leakage term; the port-1 withheld prediction is good only to 5 dB (A-04). Its physical origin is not established (A-06).
- The upward-sweep high-contrast window above about 0.2 dBm opens at a switching event at 10.016 GHz (a source transient in the Fig. 4 caption, of unclear origin in Methods). Downward sweeps give a similar width (Fig. 5d); the paper does not say which sweep the 9.7 MHz comes from (note to B-02).
- The "41 dB" for reversed mode 1 applies above the measured shift range, and the model gives only about half the measured mode-2 contrast in dB at one half-linewidth of shift (D-02).
- Raising Qi to 3 x 10^4 lowers the loss limit to 1.9 dB but, with the same leakage, also lowers the linear contrast ceiling to about 39 dB (note to D-04).
- Tuning by DC current is shown only at low power, and bonding the port already reduced CW contrast to about 35 dB (D-05).
- "Unlike other on-chip approaches" needs "superconducting microwave": the cited silicon photonic isolator also uses no junction or auxiliary resource (E-03).
- The collapse shift is 2.43 dB for CW and about 3.3 dB for pulses, without explanation; 10 log10 ρ is 3.8 dB (stated for CW by the paper).

## 6. References

Upadhyay et al. [34], Gaiser et al. [35], Yang et al. [30] and Niepce et al. [37] support their use; Malnou et al. [40] supports the pump-power comparison in part. Cotrufo et al. [23] supports passive bias-free Fano nonreciprocity in photonics, with a thermo-optic contribution. Shi et al. [31], Fan et al. [21] and Fan, Suh and Joannopoulos [25] could not be read; statements resting on them (the dynamic-reciprocity limit attributed to [31], the coupled-mode theory of [25]) are unverified. All 49 identifiers resolve to records that match, apart from two harmless author-name forms.

## 7. Methods

Calibration of transmission ratios is sound; reflection-derived parameters depend on a self-calibration [C-001, C-002]. The swept measurement is sound for the peak value. Several drive-ratio measures disagree by about 1.4 dB, which the paper partly discusses. One device and two configurations are studied. The supplement, software and data were not available.

## 8. What would settle the open questions

1. (Smallest set for I-1) Pulse-integrated forward transmission and contrast at one stated frequency and power for 2 µs, 5 µs and 1 ms, with the 2 µs trace shown.
2. Bandwidth per sweep direction without event-triggered states, and with fixed-frequency turn-on.
3. Stored energy from measured input, reflected and transmitted power, reconciled with the Kerr coefficient.
4. Independent cryogenic calibration and a two-bridge control chip for the third channel.
5. Upload of the supplement, software and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: passive, bias-free, junction-free nonreciprocity | established |
| A-08: direction-dependent shift converted by Fano lineshape | established |
| B-01: 53.0 dB at 4.6 dB insertion loss | established (swept CW) |
| B-02: more than 20 dB over 9.7 MHz | established (swept CW) |
| C-01: pulses 2 µs to 1 ms above 30 dB, switching within a few µs | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single passive junction-free resonator | 2 | Supported |  | High |
| A-02 | linear Fano profile and reciprocity | 1 | Supported |  | High |
| A-03 | two-port model cannot fit | 2 | Supported |  | Medium |
| A-04 | third channel fits all traces | 2 | Partially Supported | Minor | Medium |
| A-05 | channel makes the zero deeper | 2 | Supported |  | High |
| A-06 | layout model origin of the channel | 2 | Partially Supported | Minor | Medium |
| A-07 | coupling asymmetry from geometry | 2 | Cannot Evaluate | Minor | Low |
| A-08 | direction-dependent storage mechanism | 2 | Supported |  | High |
| A-09 | power-rescaling collapse | 2 | Supported |  | Medium |
| A-10 | backward wave barely shifts the resonance | 1 | Contradicted | Minor | Medium |
| B-01 | 53.0 dB contrast at 4.6 dB insertion loss | 2 | Supported |  | High |
| B-02 | 20 dB bandwidth | 2 | Supported |  | Medium |
| B-03 | minimal nonlinear model agrees | 2 | Supported |  | Medium |
| B-04 | insertion loss near the linear loss limit | 1 | Supported |  | High |
| B-05 | excess over the linear ceiling | 2 | Supported |  | High |
| B-06 | photon number at the contrast maximum | 1 | Contradicted | Minor | Medium |
| B-07 | DC bond lowers CW contrast | 1 | Supported |  | Medium |
| B-08 | contrast window in power | 1 | Supported |  | Medium |
| C-01 | pulse routing with more than 30 dB | 2 | Partially Supported | Major | Medium |
| C-02 | 2 µs pulses give the same value | 1 | Contradicted | Minor | Medium |
| C-03 | contrast stable through 1 ms | 1 | Supported |  | High |
| C-04 | switching delay far exceeds Kerr-only prediction | 2 | Supported |  | Medium |
| C-05 | delayed part of the resonance shift | 2 | Supported |  | Medium |
| C-06 | origin of the delayed part | 2 | Cannot Evaluate | Minor | Low |
| C-07 | power needed for short pulses | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Fano orientation rule | 2 | Supported |  | High |
| D-02 | orientation alone explains the difference | 2 | Partially Supported | Minor | Medium |
| D-03 | orientation alternates between modes | 2 | Cannot Evaluate | Minor | Low |
| D-04 | route to lower insertion loss | 1 | Supported |  | High |
| D-05 | DC tuning preserves operation | 2 | Partially Supported | Minor | Medium |
| E-01 | earlier superconducting work needs junctions or bias | 2 | Supported |  | Medium |
| E-02 | first time-resolved measurements | 2 | Cannot Evaluate | Minor | Low |
| E-03 | no resource besides the signal | 2 | Partially Supported | Minor | High |
| E-04 | limits on use | 2 | Supported |  | Medium |
| E-05 | operating power relative to other tones | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rieger et al. 2023 | full_text | confirmed |
| C-002 | Probst et al. 2015 | full_text | confirmed |
| C-004 | Niepce et al. 2019 | full_text | confirmed |
| C-005 | Upadhyay et al. 2024 | full_text | confirmed |
| C-006 | Gaiser et al. 2026 | full_text | confirmed |
| C-007 | Cotrufo et al. 2024 | full_text | corrected |
| C-008 | Yang et al. 2020 | full_text | confirmed |
| C-009 | Siddiqi et al. 2005 | full_text | removed |
| C-010 | Fan, Suh, Joannopoulos 2003 | metadata | unverified |
| C-011 | Shi, Yu, Fan 2015 | metadata | unverified |
| C-012 | Malnou et al. 2021 | full_text | confirmed |
| C-013 | Fan et al. 2012 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information and Software were not available; claims resting on them are Cannot Evaluate.
- No raw data; values read from figures carry the stated reading errors.
- [21], [25], [31] were not read; [27] was not read and no finding rests on it. Preprint versions were read for [30], [34], [37], [40] and for C-001, C-002, C-007 and C-009 (dropped).
- Recomputations use linear coupled-mode relations from the paper and are not a refit of its data.
- Priority claims were checked only by a few web searches.
